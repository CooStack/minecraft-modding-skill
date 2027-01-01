import { execFile } from 'node:child_process'
import { createHash, randomBytes } from 'node:crypto'
import { closeSync, constants, fstatSync, lstatSync, openSync, readFileSync, realpathSync, writeFileSync } from 'node:fs'
import { basename, dirname, isAbsolute, join, relative, resolve, sep } from 'node:path'
import { fileURLToPath } from 'node:url'
import { assetCall, assetMeta, assetResult, fields, readable, renderAsset } from './asset-view.js'
import { hasLedger } from './review-history.js'

const scripts = dirname(dirname(realpathSync(fileURLToPath(import.meta.url))))
const python = process.env.MC_DSH_PYTHON || (process.platform === 'win32' ? 'python' : 'python3')
const queries = ['search', 'list', 'inspect', 'locate', 'read', 'status', 'history', 'dependencies', 'scan', 'plan', 'cleanup']
const actions = [...queries, 'create', 'checkout', 'renew', 'delegate', 'native', 'track', 'scratch', 'commit',
  'release', 'recover', 'repair', 'archive', 'restore', 'pin', 'link', 'unlink', 'rename']
const manual = ['authorize', 'takeover', 'configure']
const object = value => value !== null && typeof value === 'object' && !Array.isArray(value)
const digest = bytes => createHash('sha256').update(bytes).digest('hex')
const writable = (action, args) => !queries.includes(action) || (action === 'cleanup' && args.apply === true)
const humanOnly = (action, args) => manual.includes(action) || (action === 'cleanup' && args.apply && args.history === true) ||
  (action === 'pin' && args.keep === false) || (action === 'repair' && args.adopt === true)

function inside(base, path) {
  const part = relative(base, path)
  return !isAbsolute(part) && part !== '..' && !part.startsWith(`..${sep}`)
}

function projectRoot(cwd, project) {
  if (project === undefined || project === '.') return cwd
  if (typeof project !== 'string' || !project || /[:\x00-\x1f]|^[/\\]/.test(project)) throw Error('project 须为工作区子目录')
  let root = cwd
  for (const part of project.split(/[/\\]/)) {
    if (!part || part !== part.trim() || part.endsWith('.')) throw Error('project 含无效路径段')
    root = join(root, part)
    if (!lstatSync(root).isDirectory() || relative(root, realpathSync(root))) throw Error('project 不能经过链接或非目录')
  }
  if (!inside(cwd, root)) throw Error('project 越出工作区')
  return root
}

// 不从模型参数、工作单或聊天文字解析身份。旧轮次的子会话不能自动继承新台账。
function caller(ctx, getTask, exec, readOnly = false) {
  const { agent } = exec
  const session = agent?.session
  if (!session?.id || session.id !== agent.id) throw Error('资产管理需要有效的 DSH 会话')
  if (exec.host || exec.parent?.host || ctx.workingDirectory.host(session)) throw Error('资产管理只支持本地工作区')
  const directory = ctx.workingDirectory.get(session)
  if (!isAbsolute(directory) || /^[/\\]{2}/.test(directory)) throw Error('需要本地工作区绝对路径')
  const cwd = realpathSync(directory)
  let owner = session.id, name = 'lead'
  if (session.header?.origin === 'subagent') {
    const team = ctx.get('subagents')
    const root = team?.rootOf(agent)
    name = team?.namesOf(agent).self
    if (!root?.id || root.id === session.id || !name || name === 'lead' || ctx.workingDirectory.host(root.session) ||
      relative(cwd, realpathSync(ctx.workingDirectory.get(root.session)))) throw Error('无法核实委派来源或工作区')
    owner = root.id
  }
  let task = getTask(owner)
  const member = name === 'lead' || task?.members?.has(name) || task?.children?.get(session.id) === name
  if (task && (relative(cwd, realpathSync(task.cwd)) || !member)) {
    if (!readOnly) throw Error('当前工作区或委派与本轮台账不匹配')
    task = undefined // 只查当前工作区，不继承其他任务的台账或委派。
  }
  return { session, task, cwd, actor: { session: owner, agent: name, task: task ? basename(task.state) : owner } }
}

function validate(input, user) {
  if (!object(input) || Object.keys(input).some(key => !['action', 'args', 'project'].includes(key))) {
    throw Error('只接受 action、args 和可选的 project')
  }
  const { action, args = {} } = input
  if (!object(args) || (!actions.includes(action) && !manual.includes(action))) throw Error('请检查资产动作和 args 对象')
  if (['action', 'actor', 'session', 'task', 'state', 'user', 'confirmed', 'reviewers', 'host', 'root', 'sandbox_permissions',
    'writeKey', 'origin', 'ownership', 'approved', 'approvedProtected', '__proto__'].some(key => Object.hasOwn(args, key)) || (action !== 'delegate' && Object.hasOwn(args, 'agent')) ||
    (action !== 'recover' && Object.hasOwn(args, 'resumeKey'))) {
    throw Error('身份、权限、台账与内部密钥由宿主提供')
  }
  for (const key of ['apply', 'history', 'adopt', 'keep']) {
    if (key === 'history' && action === 'cleanup' && args.history === 'agent') continue
    if (Object.hasOwn(args, key) && typeof args[key] !== 'boolean') throw Error(`${key} 必须为布尔值`)
  }
  if (!user && humanOnly(action, args)) throw Error(`请用户通过 /mc-assets ${action} 核对并确认`)
  if (action === 'cleanup' && args.apply && (typeof args.plan !== 'string' || !args.plan)) throw Error('先预览 cleanup，再携 plan 提交')
  return args
}

function invoke(argv, data, signal) {
  return new Promise((resolve, reject) => {
    const [program, ...params] = argv
    const child = execFile(program, params, { cwd: scripts, signal, timeout: 120000, maxBuffer: 8 * 1024 * 1024, windowsHide: true },
      (error, stdout) => {
        let result
        try { result = JSON.parse(stdout) } catch { /* 不回显可能含敏感内容的原始进程输出。 */ }
        if (typeof result?.error === 'string') return reject(Error(result.error))
        if (error || !object(result)) return reject(Error(`资产管理没有完整回执（${error?.code ?? 'JSON'}）。请核对状态，不要重放写入。`))
        resolve(result)
      })
    child.stdin.on('error', () => {}) // 启动失败或取消由 execFile 的完成回调统一收口。
    child.stdin.end(JSON.stringify(data))
  })
}

async function dispatch(ctx, getTask, input, exec, user, binding) {
  const args = validate(input, user)
  const { session, actor, task, cwd } = caller(ctx, getTask, exec, !writable(input.action, args))
  const root = projectRoot(cwd, input.project)
  if (binding && (root !== binding.root || actor.task !== binding.task)) throw Error('会话任务或工程已变化，请重新预览')
  if (task && writable(input.action, args) && !hasLedger(task.state)) {
    throw Error('本轮须先使用宿主指定的 --state 运行 mc_review.py init，核对工程目录后再写入')
  }
  const policy = ctx.get('sandboxPolicy')?.resolve({ session, parent: exec.parent?.token })
  if (writable(input.action, args) && !['workspace-write', 'danger-full-access'].includes(policy?.mode)) {
    throw Error('当前 DSH 文件权限仅允许查询资产')
  }
  // 只有人机命令消费已展示的计划后才走确认入口。脚本、模块名和 Python 代码均不接受输入。
  const entry = user && binding ? ['-c', 'import sys; sys.path[0] = sys.argv.pop(1); from asset_manager import run; run(confirmed=True)', scripts]
    : [join(scripts, 'asset_manager.py')]
  let argv = [python, '-E', '-s', '-B', '-X', 'utf8', ...entry, '--host', '--root', root]
  if (policy && policy.mode !== 'danger-full-access') {
    const sandbox = ctx.get('sandbox')
    if (!sandbox || !['read-only', 'workspace-write'].includes(policy.mode) || !inside(realpathSync(policy.workspaceRoot), root)) {
      throw Error('无法核实本地 DSH 沙箱及工作区边界')
    }
    argv = (await sandbox.confine(argv, policy, exec.signal)).argv
  }
  exec.signal.throwIfAborted()
  const reviewers = [...(task?.reviewers ?? [])].filter(([, followed]) => followed).map(([name]) => name)
  for (const [name, stage] of task?.stages ?? []) if (stage === 'partial') reviewers.push({partial:name})
  return invoke(argv, { action: input.action, args, actor, state: task?.state, user, reviewers }, exec.signal)
}

// 宿主只追加自己的回执，不创建、修复或重定向审查台账。
function append(task, file, rows) {
  if (!rows.length || inside(task.cwd, task.state) || relative(task.state, realpathSync(task.state)) || !hasLedger(task.state)) return
  const path = join(task.state, file)
  const prior = lstatSync(path, { throwIfNoEntry: false })
  if (prior && (!prior.isFile() || prior.nlink !== 1)) throw Error('回执路径不安全')
  const fd = openSync(path, constants.O_WRONLY | constants.O_APPEND | constants.O_CREAT | (constants.O_NOFOLLOW ?? 0), 0o600)
  try {
    const stat = fstatSync(fd)
    if (!stat.isFile() || stat.nlink !== 1 || relative(path, realpathSync(path))) throw Error('回执目标已变化')
    writeFileSync(fd, rows.map(row => JSON.stringify(row) + '\n').join(''))
  } finally { closeSync(fd) }
}

function localFile(cwd, path) {
  if (typeof path !== 'string' || !isAbsolute(path) || !inside(cwd, path) || relative(dirname(path), realpathSync(dirname(path)))) return
  const info = lstatSync(path, { throwIfNoEntry: false })
  if (!info) return null
  if (info.isFile() && info.nlink === 1 && !relative(path, realpathSync(path))) return info
}

// 回执的 after 使用 LF；摘要按磁盘实际字节记。发生并发改写时不把新内容算给先写者。
function changedFile(cwd, { path, before, after }) {
  const info = localFile(cwd, path)
  if (after === null && info === null) return { path, sha256: null }
  if (!info || typeof after !== 'string' || info.size > 2 * Buffer.byteLength(after)) return
  const bytes = readFileSync(path)
  if (bytes.equals(Buffer.from(after)) || bytes.equals(Buffer.from(after.replaceAll('\n', '\r\n')))) {
    return { path, sha256: digest(bytes), ...(before === null ? { created: true } :
      typeof before === 'string' ? { before: digest(before) } : {}) }
  }
}

// The BB adapter prints the source once, separately from any sidecars. Never parse descriptive text as a path.
export function managedPaths(text) {
  return [...new Set([...text.matchAll(/^(?:源工程|保存位置|资产)：([^\r\n]+\.(?:bbmodel|animation\.json|png))\r?$/gmi)].map(m => m[1]))]
}

function observeManaged(task, cwd, name, args, text, project, revision) {
  const created = (name === 'bb_create' || name === 'bb_edit' && args.newProject) &&
    !text.includes('已复用') && /\n已打开 [^\r\n]+ · \d+ 个元素\r?\n/.test(text) && /^源工程：.+\.bbmodel\r?$/mi.test(text)
  const binding = created || ['bb_load', 'bb_attach', 'bb_inspect', 'bb_create'].includes(name) || name === 'bb_edit' && args.newProject
  const prior = task.bbManaged?.get(project)
  const edit = !binding && ['bb_edit', 'bb_call', 'bb_motion'].includes(name) && prior &&
    args.revision === prior.revision && Number(revision) === Number(args.revision) + 1
  if (!binding && !edit) return { files: [] }
  const reported = managedPaths(text).filter(isAbsolute)
  const paths = reported.length ? reported : edit ? [...prior.files.keys()] : []
  if (!paths.length) return { files: [] }
  const current = new Map(), files = []
  let loaded
  for (const path of paths) {
    const info = localFile(cwd, path)
    if (!info || !info.size || info.size > 32 * 1024 * 1024) continue
    const sha256 = digest(readFileSync(path)), before = prior?.files.get(path)
    current.set(path, sha256)
    if (name === 'bb_load' && args.path && resolve(cwd, args.path) === path && /\.bbmodel$/i.test(path)) loaded = { path, sha256 }
    if (created || edit && before !== sha256 && (before || reported.includes(path))) {
      files.push({ path, bytes: info.size, sha256, managed: true, exists: !created && Boolean(before), before: created ? undefined : before })
    }
  }
  task.bbManaged ??= new Map()
  task.bbManaged.set(project, { revision, files: current })
  return { files, loaded }
}

function nativeResult({ cwd, task, actor }, { name, arguments: args }, value) {
  let tool, project, revision, loaded, files = []
  if (name === 'pixel_bench' || name === 'pixel_draw') {
    if (value?.ok !== true || value.duplicate || value.candidateId || value.fragment || args.dryRun || args.candidate ||
      !/^[a-zA-Z0-9_-]{1,64}$/.test(value.project ?? '') || !Number.isSafeInteger(value.revision) || value.revision < 0) return
    tool = 'pixel_bench'
    project = value.project
    revision = value.revision
    if (args.action === 'export') {
      if (value.plan !== false || !value.files?.length) return
      files = value.files
    }
  } else {
    // 当前 BB 插件的规范回执是首个 text 块末行；不在工程名、历史、报错或图片说明中搜索。
    const text = Array.isArray(value) && value[0]?.type === 'text' && value[0].text
    const queued = typeof text === 'string' && /^已排队[^\n]*\nbb_status id=([\da-f-]{36})$/i.exec(text)
    if (queued && name !== 'bb_status') {
      const { project, revision, path, codec, also, ifMatch, newProject } = args
      task.queued ??= new Map()
      task.queued.set(queued[1], { name, agent: actor.agent, args: { project, revision, path, codec, also, ifMatch, newProject } })
      return
    }
    if (name === 'bb_status') {
      const original = task.queued?.get(args.id)
      if (!original || queued || original.agent !== actor.agent) return
      task.queued.delete(args.id)
      name = original.name
      args = original.args
    }
    const match = typeof text === 'string' && /\n(?:\/\/ )?project=([\da-f]{8}-(?:[\da-f]{4}-){3}[\da-f]{12}) revision=(\d+)$/i.exec(text)
    if (!match || /^历史回执（/m.test(text) || (args.project != null && args.project !== match[1])) return
    tool = 'blockbench'
    project = match[1]
    revision = match[2]
    const saved = observeManaged(task, cwd, name, args, text, project, revision)
    files = saved.files
    loaded = saved.loaded
    if (name === 'bb_export') {
      if (args.revision != null && args.revision !== revision) return
      const targets = { [args.codec ?? 'project']: args.path }
      for (const [codec, path] of Object.entries(args.also ?? {})) if (path != null) targets[codec] = path
      for (const line of text.split('\n')) {
        const saved = /^已保存 (.+) · (\w+) (\d+) B sha256=([\da-f]{64})$/.exec(line)
        if (!saved) continue
        const [, path, codec, bytes, sha256] = saved
        if (!Object.hasOwn(targets, codec) || resolve(cwd, targets[codec]) !== resolve(cwd, path)) return
        delete targets[codec]
        files.push({ path, codec, bytes: Number(bytes), sha256, exists: Boolean(args.ifMatch?.[codec]), previous: args.ifMatch?.[codec] })
      }
      if (Object.keys(targets).length) return
    }
  }
  if (args.project != null && args.project !== project) return
  const checked = []
  for (const { path, sha256, bytes, codec, exists, managed, before, previous } of files) {
    const absolute = resolve(cwd, path)
    const info = localFile(cwd, absolute)
    if (!info || info.size !== bytes || !/^[\da-f]{64}$/.test(sha256) || digest(readFileSync(absolute)) !== sha256) return
    const prior = managed ? before : previous
    checked.push({ path: absolute, sha256, bytes, codec, ...(managed ? { managed: true } : {}),
      ...(exists === false ? { created: true } : /^[\da-f]{64}$/.test(prior) ? { before: prior } : {}) })
  }
  return { tool, project, revision, files: checked, ok: true, ...(loaded ? { loaded } : {}),
    ...(tool === 'pixel_bench' && checked.length ? { plan: false } : {}) }
}

function observe(ctx, getTask, exec, result) {
  if (result.isError !== false || !exec.agent?.session) return
  const { name } = exec
  const delegation = ['subagent', 'subagent_fork', 'send_message'].includes(name)
  const text = ['write', 'edit', 'apply_patch'].includes(name)
  if (!delegation && !text && !['pixel_bench', 'pixel_draw', 'bb_create', 'bb_attach', 'bb_load', 'bb_inspect', 'bb_edit',
    'bb_call', 'bb_motion', 'bb_export', 'bb_render', 'bb_status'].includes(name)) return
  try {
    if (exec.agent.session.header?.origin !== 'subagent' && !getTask(exec.agent.id)) return
    const { task, actor, cwd, session } = caller(ctx, getTask, exec)
    if (!task) return
    const { value } = result
    if (delegation) {
      const target = name === 'send_message' ? value?.messageId && exec.arguments.agent : value?.kind === 'activation' && value.name
      if (typeof target === 'string' && target) {
        const member = name !== 'send_message' && actor.agent !== 'lead' && !target.includes('/') ? `${actor.agent}/${target}` : target
        task.members ??= new Set()
        task.members.add(member)
      }
      return
    }
    if (!['workspace-write', 'danger-full-access'].includes(ctx.get('sandboxPolicy')?.resolve({ session, parent: exec.parent?.token }).mode)) return
    const by = { agent: actor.agent, session: actor.session }
    let files
    if (text) {
      if (name === 'apply_patch' && value?.phase !== 'commit') return
      const changes = name === 'apply_patch' ? value.operations.flatMap(op =>
        ['completed', 'failed'].includes(op.status) ? op.changes ?? [] : []) : [value]
      files = changes.flatMap(change => {
        try { return changedFile(cwd, change) ?? [] } catch { return [] }
      })
    } else {
      const receipt = nativeResult({ cwd, task, actor }, exec, value)
      if (!receipt) return
      append(task, 'native.jsonl', [{ ...receipt, ...by }])
      files = receipt.files
    }
    append(task, 'writes.jsonl', files.map(({ path, sha256, created, before }) => ({ path, sha256, ...by,
      ...(created || before ? { created, before, time: Date.now() / 1000 } : {}) })))
  } catch { /* 来源、权限或落盘不明，保留为未归属，不改变原工具结果。 */ }
}

const help = `用 /mc-assets 关键词 搜索，或 /mc-assets search type=texture tag=冬季 status=editing。
read 资产名 读取登记版和更新时间，编辑锁不限制读取。可加 path=逻辑路径、work=工作单号 或 version=版本；查询加 detail=full 看明细。
inspect、locate、history、dependencies 后接资产名或 ID；status、plan 后接工作单号。可加 project=子目录、limit=数量、offset=起点。
AI 自制资产验收后由持锁者直接提交。仅修改受保护原件用 authorize 工作单号；接管用 takeover 工作单号。
cleanup history=true、repair adopt=true、pin 资产名 version=版本 keep=false 和 configure JSON 先列影响，再由用户核对。`

function parseCommand(raw) {
  const [word = '', ...rest] = raw.trim().split(/\s+/)
  const action = [...queries, ...manual, 'pin', 'repair'].includes(word) ? word : word ? 'search' : 'list'
  const tail = word === action ? raw.trim().slice(word.length).trim() : raw.trim()
  let args = {}
  if (tail.startsWith('{')) {
    try { args = JSON.parse(tail) } catch { throw Error('请检查命令中 JSON 的引号和括号') }
  } else {
    const words = []
    for (const item of word === action ? rest : [word, ...rest]) {
      const option = /^([a-zA-Z][a-zA-Z0-9]*)=(.+)$/.exec(item)
      if (!option) { if (item) words.push(item); continue }
      const [, key, text] = option
      if (Object.hasOwn(args, key)) throw Error(`参数重复：${key}`)
      args[key] = ['history', 'adopt', 'keep', 'autoClean', 'disk'].includes(key) && ['true', 'false'].includes(text)
        ? text === 'true' : ['offset', 'limit', 'version', 'historyLimit', 'maxBytes'].includes(key) ? Number(text) : text
      if (typeof args[key] === 'number' && !Number.isSafeInteger(args[key])) throw Error(`${key} 必须为整数`)
    }
    const key = ['authorize', 'takeover', 'status', 'plan', 'cleanup'].includes(action) ? 'work' : ['search', 'list'].includes(action) ? 'query' : 'asset'
    if (words.length && Object.hasOwn(args, key)) throw Error(`参数重复：${key}`)
    if (words.length) args[key] = words.join(' ')
  }
  const { project, ...fields } = args
  const accepted = { authorize: ['work'], takeover: ['work'], configure: ['historyLimit', 'maxBytes', 'autoClean'],
    read: ['asset', 'query', 'work', 'version', 'path', 'limit', 'offset', 'sha256', 'encoding', 'disk', 'detail'],
    cleanup: ['work', 'history'], repair: ['adopt'], pin: ['asset', 'version', 'keep'] }[action]
    ?? ['asset', 'query', 'type', 'tag', 'status', 'namespace', 'work', 'limit', 'offset', 'detail']
  const unknown = Object.keys(fields).find(key => !accepted.includes(key))
  if (unknown) throw Error(`${action} 不接受 ${unknown}，请查看 /mc-assets help`)
  return { action, args: fields, project }
}

function impact(action, args) {
  if (action === 'authorize') return '仅确认 protectedOverwrites 所列的受保护原件。inPlaceEdits 是本次持锁期间允许原生工具原位保存的文件；其他文件仅限清单中的候选字节。'
  if (action === 'takeover') return '保护已选工作稿，撤销旧凭据并挂起工作单。当前主会话之后用 recover 继续。'
  if (action === 'cleanup') return args.history ? '回收清单中的临时文件与历史正文，保留版本摘要。' : '只回收清单中的临时文件。'
  if (action === 'repair') return '原位登记扫描到的新文件和可确认的移动，采纳清单中的外部修改，保留未验收状态。'
  if (action === 'pin') return args.keep === false ? '取消这一版本的保留标记，后续可能回收历史正文。' : '保留这一版本的文件正文。'
  return '修改本工程的历史保留及自动清理策略。'
}

function showPage(request) {
  const page = request.pages.shift()
  const next = request.pages.length ? `还有 ${request.pages.length} 页，请输入 /mc-assets next ${request.code}`
    : `确认执行 ${request.input.action}：/mc-assets confirm ${request.code}；不确认则不执行。`
  return `${page}\n${next}`
}

function commands(ctx, getTask, run) {
  const pending = new WeakMap()
  return {
    name: 'mc-assets', description: '读取 Minecraft 资产，查看更新时间、版本和编辑状态',
    input: { hint: '关键词 / read 资产 / history 资产 / status / help' }, recordInput: false,
    async handler({ agent, rawInput, signal }) {
      try {
        const exec = { agent, signal }
        const raw = rawInput.trim()
        const continuation = /^(?:confirm|next)(?:\s|$)/.test(raw)
        const input = continuation || raw === 'help' ? null : parseCommand(raw)
        const query = input && queries.includes(input.action) && input.action !== 'cleanup'
        const { session, actor, cwd } = caller(ctx, getTask, exec, raw === 'help' || query)
        if (actor.agent !== 'lead') throw Error('请在本地主会话使用资产命令')
        const ok = text => ({ kind: 'success', text })
        if (raw === 'help') return ok(help)
        if (continuation) {
          const request = pending.get(session)
          if (!request || ![`confirm ${request.code}`, `next ${request.code}`].includes(raw) ||
            request.task !== actor.task || request.root !== projectRoot(cwd, request.input.project)) throw Error('确认码、会话或工程已变化，请重新预览')
          if (raw.startsWith('next ') && request.pages.length) return ok(showPage(request))
          if (request.pages.length || raw.startsWith('next ')) throw Error('请按上一页提示逐页核对并确认')
          pending.delete(session)
          const result = await run(request.input, exec, true, request)
          const resume = request.input.action === 'authorize' && getTask(session.id)?.paused ? '\n回复「继续补验」可接续原任务。' : ''
          return ok(`${request.input.action} 完成\n${fields(result)}${resume}`)
        }
        const { action, args, project } = input
        validate(input, true)
        if (query) {
          const value = await run(input, exec, false)
          return ok(`${readable(input, value, true)}${raw ? '' : '\n' + help}`)
        }
        if (action === 'repair' && !args.adopt) throw Error('先用 scan 检查变更，采纳外改用 repair adopt=true')
        if (action === 'pin' && (!args.asset || !Number.isSafeInteger(args.version))) throw Error('请指定资产和 version')
        if (action === 'configure' && !Object.keys(args).length) throw Error('请指定 historyLimit、maxBytes 或 autoClean')
        if (action === 'cleanup' && args.history && args.work) throw Error('历史回收按工程计算，不能限定工作单；请用 cleanup history=true 核对完整清单')
        const request = { input, root: projectRoot(cwd, project), task: actor.task, code: randomBytes(6).toString('hex') }
        pending.delete(session)
        const preview = ['authorize', 'takeover'].includes(action) ? 'plan' : action === 'repair' ? 'scan' : action === 'cleanup' ? 'cleanup' : null
        let plan
        if (preview) {
          if (preview === 'plan' && !args.work) throw Error('请指定工作单号，先用 status 查询')
          const filter = preview === 'plan' ? { work: args.work } : preview === 'cleanup' ? { ...args } : {}
          plan = await run({ action: preview, args: filter, project }, exec, false, request)
          if (typeof plan.plan !== 'string' || !plan.plan) throw Error('缺少计划摘要，请重新核对')
          if (action === 'authorize' && plan.protectedOverwrites?.length === 0) return ok(plan.needsRecovery
            ? '当前无可确认项，先由原持有者恢复工作单再核对。' : '当前没有需要你确认的原件，持锁智能体完成验收后可直接提交。')
          args.plan = plan.plan
          if (action === 'cleanup') args.apply = true
        }
        const text = `待确认 ${action} · ${request.root}\n${impact(action, args)}\n${fields({ args, plan })}`
        request.pages = text.match(/[\s\S]{1,4000}/gu)
        pending.set(session, request)
        return ok(showPage(request))
      } catch (error) { return { kind: 'error', text: error.message } }
    },
  }
}

export function registerAssets(ctx, getTask) {
  if (!ctx.tools) return
  const life = new AbortController()
  ctx.effect(() => () => life.abort())
  const run = (input, exec, user, binding) => dispatch(ctx, getTask, input,
    { ...exec, signal: AbortSignal.any([life.signal, exec.signal]) }, user, binding)
  ctx.effect(() => ctx.tools.register({
    name: 'asset_manager',
    description: 'MC 资产：有锁也可 read，修改才签出。AI 稿验后直接提交；保护原件和接管由用户确认。画板/BB 用原生工具。',
    parameters: { type: 'object', required: ['action'], additionalProperties: false, properties: {
      action: { type: 'string', enum: actions },
      args: { type: 'object', additionalProperties: true, description: 'read 传 asset，可选 path、work 或 version；明细 detail:full。checkout 传 asset(s)；native 取 exportTargets；commit 用 work/token/summary，普通构建需已盲审贴图时加 texturesOnly:true 先接入再终验。cleanup 先预览，AI 旧版 history:agent。' },
      project: { type: 'string', description: '工作区内的相对子工程目录' },
    } },
    output: { schema: { type: 'object', additionalProperties: true }, render: renderAsset, presentationMeta: assetMeta },
    presentCall: assetCall, presentResult: assetResult,
    isConcurrencySafe: ({action,args = {}}) => !writable(action,args),
    execute: (input, exec) => run(input, exec, false),
  }))
  const install = scope => scope.effect(() => scope.commands.register(commands(ctx, getTask, run)))
  if (ctx.inject) ctx.inject(['commands'], scope => { install(scope) })
  else if (ctx.commands) install(ctx)
  ctx.on('tools/result', (exec, result) => observe(ctx, getTask, exec, result))
}
