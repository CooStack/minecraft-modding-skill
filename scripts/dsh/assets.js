import { execFile } from 'node:child_process'
import { createHash, randomBytes } from 'node:crypto'
import { closeSync, constants, fstatSync, lstatSync, openSync, readFileSync, realpathSync, writeFileSync } from 'node:fs'
import { basename, dirname, isAbsolute, join, relative, resolve, sep } from 'node:path'
import { fileURLToPath } from 'node:url'

const scripts = dirname(dirname(realpathSync(fileURLToPath(import.meta.url))))
const python = process.env.MC_DSH_PYTHON || (process.platform === 'win32' ? 'python' : 'python3')
const queries = ['search', 'list', 'inspect', 'locate', 'status', 'history', 'dependencies', 'scan', 'plan', 'cleanup']
const actions = [...queries, 'create', 'checkout', 'renew', 'delegate', 'native', 'track', 'scratch', 'commit',
  'release', 'recover', 'repair', 'archive', 'restore', 'pin', 'link', 'unlink', 'rename']
const manual = ['authorize', 'takeover', 'configure']
const object = value => value !== null && typeof value === 'object' && !Array.isArray(value)
const digest = bytes => createHash('sha256').update(bytes).digest('hex')
const writable = (action, args) => !queries.includes(action) || (action === 'cleanup' && args.apply === true)
const humanOnly = (action, args) => manual.includes(action) || (action === 'cleanup' && args.apply && args.history) ||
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
function caller(ctx, getTask, exec) {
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
  const task = getTask(owner)
  if (task && (relative(cwd, realpathSync(task.cwd)) || (name !== 'lead' && !task.members?.has(name)))) {
    throw Error('当前工作区或委派与本轮台账不匹配')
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
    'writeKey', '__proto__'].some(key => Object.hasOwn(args, key)) || (action !== 'delegate' && Object.hasOwn(args, 'agent')) ||
    (action !== 'recover' && Object.hasOwn(args, 'resumeKey'))) {
    throw Error('身份、权限、台账与内部密钥由宿主提供')
  }
  for (const key of ['apply', 'history', 'adopt', 'keep']) {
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
  const { session, actor, task, cwd } = caller(ctx, getTask, exec)
  const root = projectRoot(cwd, input.project)
  if (binding && (root !== binding.root || actor.task !== binding.task)) throw Error('会话任务或工程已变化，请重新预览')
  if (task && writable(input.action, args) && !lstatSync(join(task.state, 'review.json'), { throwIfNoEntry: false })?.isFile()) {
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
  return invoke(argv, { action: input.action, args, actor, state: task?.state, user, reviewers }, exec.signal)
}

// 宿主只追加自己的回执，不创建、修复或重定向审查台账。
function append(task, file, rows) {
  if (!rows.length || inside(task.cwd, task.state) || relative(task.state, realpathSync(task.state)) ||
    !lstatSync(join(task.state, 'review.json')).isFile()) return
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
function changedFile(cwd, { path, after }) {
  const info = localFile(cwd, path)
  if (after === null && info === null) return { path, sha256: null }
  if (!info || typeof after !== 'string' || info.size > 2 * Buffer.byteLength(after)) return
  const bytes = readFileSync(path)
  if (bytes.equals(Buffer.from(after)) || bytes.equals(Buffer.from(after.replaceAll('\n', '\r\n')))) return { path, sha256: digest(bytes) }
}

function nativeResult({ cwd, task, actor }, { name, arguments: args }, value) {
  let tool, project, revision, files = []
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
      const { project, revision, path, codec, also } = args
      task.queued ??= new Map()
      task.queued.set(queued[1], { name, agent: actor.agent, args: { project, revision, path, codec, also } })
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
    if (!match) return
    tool = 'blockbench'
    project = match[1]
    revision = match[2]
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
        files.push({ path, codec, bytes: Number(bytes), sha256 })
      }
      if (Object.keys(targets).length) return
    }
  }
  if (args.project != null && args.project !== project) return
  const checked = []
  for (const { path, sha256, bytes, codec } of files) {
    const absolute = resolve(cwd, path)
    const info = localFile(cwd, absolute)
    if (!info || info.size !== bytes || !/^[\da-f]{64}$/.test(sha256)) return
    checked.push({ path: absolute, sha256, bytes, codec })
  }
  return { tool, project, revision, files: checked, ok: true, ...(tool === 'pixel_bench' && checked.length ? { plan: false } : {}) }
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
    append(task, 'writes.jsonl', files.map(({ path, sha256 }) => ({ path, sha256, ...by })))
  } catch { /* 来源、权限或落盘不明，保留为未归属，不改变原工具结果。 */ }
}

const help = `用 /mc-assets 关键词 搜索，或 /mc-assets search type=texture tag=冬季 status=editing。
inspect、locate、history、dependencies 后接资产名或 ID；status、plan 后接工作单号。可加 project=子目录、limit=数量、offset=起点。
authorize 工作单号、takeover 工作单号、cleanup history=true、repair adopt=true、pin 资产名 version=版本 keep=false 和 configure JSON 先显示影响，再按提示确认。`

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
      const option = /^([a-zA-Z]+)=(.+)$/.exec(item)
      if (!option) { if (item) words.push(item); continue }
      const [, key, text] = option
      if (Object.hasOwn(args, key)) throw Error(`参数重复：${key}`)
      args[key] = ['history', 'adopt', 'keep', 'autoClean'].includes(key) && ['true', 'false'].includes(text)
        ? text === 'true' : ['offset', 'limit', 'version', 'historyLimit', 'maxBytes'].includes(key) ? Number(text) : text
      if (typeof args[key] === 'number' && !Number.isSafeInteger(args[key])) throw Error(`${key} 必须为整数`)
    }
    const key = ['authorize', 'takeover', 'status', 'plan', 'cleanup'].includes(action) ? 'work' : ['search', 'list'].includes(action) ? 'query' : 'asset'
    if (words.length && Object.hasOwn(args, key)) throw Error(`参数重复：${key}`)
    if (words.length) args[key] = words.join(' ')
  }
  const { project, ...fields } = args
  const accepted = { authorize: ['work'], takeover: ['work'], configure: ['historyLimit', 'maxBytes', 'autoClean'],
    cleanup: ['work', 'history'], repair: ['adopt'], pin: ['asset', 'version', 'keep'] }[action]
    ?? ['asset', 'query', 'type', 'tag', 'status', 'namespace', 'work', 'limit', 'offset']
  const unknown = Object.keys(fields).find(key => !accepted.includes(key))
  if (unknown) throw Error(`${action} 不接受 ${unknown}，请查看 /mc-assets help`)
  return { action, args: fields, project }
}

function display(value) {
  return JSON.stringify(value, (key, item) => /^(?:token|resumeKey|writeKey|secret)$/i.test(key) ? undefined : item, 2)
}

function readable(input, value) {
  const notice = [value.warning, value.interruptedPublication && '检测到中断的发布，请先核对并恢复。'].filter(Boolean)
  if (input.action === 'locate' && Array.isArray(value.files)) {
    return [...notice, `${value.name} · ${value.id} · v${value.version}`, value.sourceNotice,
      value.native && `原生工程：${value.native.tool} · ${value.native.project} · revision=${value.native.revision}`,
      ...value.files.map(f => `${f.role}  ${f.location}${f.externalChange ? '（有外部变化）' : ''}`)].filter(Boolean).join('\n')
  }
  if (!Array.isArray(value.items)) return display(value)
  const rows = value.items.map(item => {
    if (input.action === 'status' && item.groups) {
      return [`${item.title} · ${item.work}`, ...item.groups.flatMap(group => [
        `  ${group.holder.agent} · ${group.state}${group.dirty ? ' · 有未提交修改' : ''}${group.reason ? ' · ' + group.reason : ''}`,
        ...(group.files ?? []).filter(f => f.copy).map(f => `    ${f.role}  ${f.copy}`),
      ])].join('\n')
    }
    if (input.action === 'history' && item.by) {
      return [`v${item.version} · ${item.action} · ${item.by.agent} · ${new Date(item.time * 1000).toISOString()}`,
        item.keep ? '已固定' : item.pruned ? '仅留摘要' : '', item.summary].filter(Boolean).join(' · ')
    }
    if (!item.id || !item.name) return display(item)
    const locks = (item.working ?? []).map(group => `${group.work} ${group.state}`).join('、')
    const files = (item.files ?? []).map(file => `  ${file.role}  ${file.path}`).join('\n')
    return `${item.name} · ${item.type} · v${item.version} · ${item.status}  ${item.id}${item.resourceId ? ' · ' + item.resourceId : ''}${locks ? `（${locks}）` : ''}\n${files}`
  })
  const next = value.nextOffset == null ? '' : `\n下一页：/mc-assets ${input.action} ${JSON.stringify({ ...input.args, project: input.project, offset: value.nextOffset })}`
  const hint = !rows.length && ['list', 'search'].includes(input.action) ? '，可用 /mc-assets scan 检查未登记原件' : ''
  return [...notice, `共 ${value.total ?? rows.length} 条${hint}`, ...rows].join('\n') + next
}

function impact(action, args) {
  if (action === 'authorize') return '只批准当前工作单所列修改覆盖正式版。验收通过后仍需提交，工作稿变化须重新确认。'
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
    name: 'mc-assets', description: '搜索、定位 Minecraft 资产，查看历史、占用和授权计划',
    input: { hint: '关键词 / type=分类 / history 资产 / status / authorize 单号 / help' }, recordInput: false,
    async handler({ agent, rawInput, signal }) {
      try {
        const exec = { agent, signal }
        const { session, actor, cwd } = caller(ctx, getTask, exec)
        if (actor.agent !== 'lead') throw Error('请在本地主会话使用资产命令')
        const raw = rawInput.trim()
        const ok = text => ({ kind: 'success', text })
        if (raw === 'help') return ok(help)
        if (/^(?:confirm|next)(?:\s|$)/.test(raw)) {
          const request = pending.get(session)
          if (!request || ![`confirm ${request.code}`, `next ${request.code}`].includes(raw) ||
            request.task !== actor.task || request.root !== projectRoot(cwd, request.input.project)) throw Error('确认码、会话或工程已变化，请重新预览')
          if (raw.startsWith('next ') && request.pages.length) return ok(showPage(request))
          if (request.pages.length || raw.startsWith('next ')) throw Error('请按上一页提示逐页核对并确认')
          pending.delete(session)
          const result = await run(request.input, exec, true, request)
          return ok(`${request.input.action} 完成\n${display(result)}`)
        }
        const input = parseCommand(raw)
        const { action, args, project } = input
        validate(input, true)
        if (queries.includes(action) && action !== 'cleanup') {
          const value = await run(input, exec, false)
          return ok(`${readable(input, value)}${raw ? '' : '\n' + help}`)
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
          args.plan = plan.plan
          if (action === 'cleanup') args.apply = true
        }
        const text = `待确认 ${action} · ${request.root}\n${impact(action, args)}\n${display({ args, plan })}`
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
    description: '本地 Minecraft 资产查找、签出工作副本与提交。先查已有资产；画板/BB 用原生工具。接管、授权和历史清理由用户 /mc-assets 确认。',
    parameters: { type: 'object', required: ['action'], additionalProperties: false, properties: {
      action: { type: 'string', enum: actions },
      args: { type: 'object', additionalProperties: true, description: '查询 query/type/tag/status/asset/work/limit/offset；checkout 传 asset 或 assets；commit 传 work/token/summary。cleanup 先预览。' },
      project: { type: 'string', description: '工作区内的相对子工程目录' },
    } },
    output: { schema: { type: 'object', additionalProperties: true }, render: (_, value) => [{ type: 'text', text: JSON.stringify(value) }] },
    execute: (input, exec) => run(input, exec, false),
  }))
  const install = scope => scope.effect(() => scope.commands.register(commands(ctx, getTask, run)))
  if (ctx.inject) ctx.inject(['commands'], scope => { install(scope) })
  else if (ctx.commands) install(ctx)
  ctx.on('tools/result', (exec, result) => observe(ctx, getTask, exec, result))
}
