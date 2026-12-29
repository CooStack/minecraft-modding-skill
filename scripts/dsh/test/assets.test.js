import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { copyFileSync, existsSync, lstatSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmdirSync,
  symlinkSync, unlinkSync, writeFileSync } from 'node:fs'
import { basename, join, resolve, sep } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath, pathToFileURL } from 'node:url'

const source = fileURLToPath(new URL('../../../', import.meta.url))
const sha = text => createHash('sha256').update(text).digest('hex')

// 只替代资产后端，保持真实 apply、Host 回调、UTF-8 子进程、参数边界与错误出口。
const fixtureCli = `import json, sys
from pathlib import Path
assert sys.flags.ignore_environment and sys.flags.no_user_site and sys.flags.utf8_mode and sys.dont_write_bytecode
assert sys.argv[1:3] == ['--host', '--root'] and len(sys.argv) == 4
root = Path(sys.argv[3])
assert root.is_dir() and root.is_absolute()
request = json.load(sys.stdin)
assert request['user'] == (__name__ != '__main__')
def run(*, confirmed):
    assert confirmed and request['user']
args, action = request['args'], request['action']
plan = (root/'version').read_text() if (root/'version').exists() else 'initial'
if args.get('plan', plan) != plan or args.get('query') == '拒绝':
    print(json.dumps({'error': '计划已变化或查询失败'}))
    sys.exit(2)
result = dict(request=request, root=str(root), token='secret-edit', resumeKey='secret-resume')
if action in ('list','search'):
    result.update(items=[dict(name=args.get('query','全部'), id='a-10', type=args.get('type','model'), version=2,
                             status=args.get('status','draft'), files=[dict(path='src/forge.png',role='source')])], total=2, nextOffset=1)
if action in ('plan','scan','cleanup'):
    result.update(plan=plan, files=['文件.png'], impact='变'* (8300 if args.get('work') == 'long' else 1))
print(json.dumps(result, ensure_ascii=False))`

function clean(root) {
  assert.ok(root.startsWith(join(tmpdir(), 'mc-assets-host-')))
  const paths = []
  function visit(dir) {
    for (const file of readdirSync(dir)) {
      const path = resolve(dir, file)
      assert.ok(path.startsWith(root + sep))
      const directory = lstatSync(path).isDirectory()
      if (directory) visit(path)
      paths.push({ path, directory })
    }
  }
  visit(root)
  for (const { path, directory } of paths) directory ? rmdirSync(path) : unlinkSync(path)
  rmdirSync(root)
}

async function setup(t, packaged = false, real = false) {
  const root = mkdtempSync(join(tmpdir(), 'mc-assets-host-'))
  const before = { HOME: process.env.HOME, USERPROFILE: process.env.USERPROFILE, MC_HOOK_CACHE: process.env.MC_HOOK_CACHE }
  const disposers = []
  t.after(() => {
    while (disposers.length) disposers.pop()()
    for (const [key, value] of Object.entries(before)) if (value === undefined) delete process.env[key]; else process.env[key] = value
    clean(root)
  })
  process.env.HOME = process.env.USERPROFILE = root
  process.env.MC_HOOK_CACHE = 'off'
  const skill = packaged ? join(root, 'skills/minecraft-modding-guide') : root
  const scripts = join(skill, 'scripts')
  const cwd = join(root, '测试 工程')
  mkdirSync(join(scripts, 'dsh'), { recursive: true })
  mkdirSync(cwd)
  writeFileSync(join(root, 'package.json'), '{"type":"module"}')
  for (const file of ['assets.js', 'review.js', 'styles.js', 'index.js']) {
    copyFileSync(join(source, 'scripts/dsh', file), join(scripts, 'dsh', file))
  }
  if (packaged) {
    copyFileSync(join(source, 'packaging/guide/index.js'), join(root, 'index.js'))
    copyFileSync(join(source, 'SKILL.md'), join(skill, 'SKILL.md'))
  }
  writeFileSync(join(scripts, 'mc_hook.py'), '')
  if (real) {
    mkdirSync(join(scripts, 'mc_assets'))
    copyFileSync(join(source, 'scripts/asset_manager.py'), join(scripts, 'asset_manager.py'))
    for (const file of readdirSync(join(source, 'scripts/mc_assets')).filter(name => name.endsWith('.py'))) {
      copyFileSync(join(source, 'scripts/mc_assets', file), join(scripts, 'mc_assets', file))
    }
  } else writeFileSync(join(scripts, 'asset_manager.py'), fixtureCli)
  const entry = packaged ? join(root, 'index.js') : join(real ? source : root, 'scripts/dsh/index.js')
  const { apply, inject } = await import(pathToFileURL(entry))
  assert.ok(inject.includes('tools'))
  const steers = []
  const lead = { id: 'main', session: { id: 'main', header: {} }, steer: message => steers.push(message) }
  const child = { id: 'child', session: { id: 'child', header: { origin: 'subagent', parentSession: lead.id } } }
  const listeners = {}, installed = new Map(), config = {}
  const signal = new AbortController().signal
  const f = { root, cwd, scripts, lead, child, config, steers, mode: 'danger-full-access', calls: [] }
  const services = {
    sandboxPolicy: { resolve: ({ session }) => ({ mode: f.mode, sessionId: session.id, workspaceRoot: cwd }) },
    sandbox: { confine(argv, policy) { f.calls.push(policy); return { argv } } },
    subagents: { rootOf(agent) { assert.equal(agent, child); return lead }, namesOf: () => ({ self: 'artist', parent: 'lead' }) },
  }
  const registry = { register(value) {
    assert.ok(!installed.has(value.name))
    installed.set(value.name, value)
    return () => installed.delete(value.name)
  } }
  const ctx = {
    tools: registry, commands: registry, skills: { register: () => () => {} }, systemPrompt: { section() {} },
    workingDirectory: { get: () => f.cwd, host: () => f.remote }, get: key => services[key],
    effect(setup) { disposers.push(setup()) }, inject(keys, fn) { assert.deepEqual(keys, ['commands']); fn(ctx) },
    on(name, fn, opts) { (listeners[name] ??= [])[opts?.prepend ? 'unshift' : 'push'](fn) },
  }
  apply(ctx, config)
  const tool = installed.get('asset_manager'), command = installed.get('mc-assets')
  assert.equal(tool.output.schema.type, 'object')
  assert.equal(command.recordInput, false)
  f.tool = (action, args, extra = {}, agent = lead, exec = {}) => tool.execute({ action, args, ...extra }, { agent, signal, ...exec })
  f.cmd = (rawInput, agent = lead) => command.handler({ agent, rawInput, signal })
  f.fire = (event, ...args) => { for (const fn of listeners[event]) fn(...args) }
  f.done = (name, value, args = {}, agent = lead, isError = false) => f.fire('tools/result', { name, agent, arguments: args }, { value, isError })
  f.reply = async turn => {
    const stream = listeners['llm/stream'][0]({ sessionId: lead.id, toolHistory: [], signal }, async function* () {
      yield { type: 'text-delta', index: 0, text: '验收完成' }
      yield { type: 'finish', reason: { kind: 'stop' } }
    })
    const output = await Array.fromAsync(stream)
    f.fire('agent/turn-stopping', { agent: lead, turn, signal })
    return output.find(item => item.type === 'text-delta').text
  }
  f.start = async (turn = 1, text = 'MC 修改披风纹理') => {
    const messages = [{ id: 'user', source: { kind: 'user' }, content: [{ type: 'text', text }] }]
    let next = async () => ({ kind: 'enter', messages })
    for (const fn of [...listeners['agent/pre-step']].reverse()) {
      const inner = next
      next = () => fn({ agent: lead, messages, turn, signal }, inner)
    }
    const hint = (await next()).messages.find(m => m.source.kind === 'minecraft-delivery-review')
    f.state = hint.content[0].text.match(/--state "([^"]+)"/)[1]
    assert.ok(f.state.startsWith(root + sep) && !f.state.startsWith(cwd + sep))
  }
  f.init = () => {
    mkdirSync(f.state, { recursive: true })
    writeFileSync(join(f.state, 'review.json'), JSON.stringify({ root: cwd }))
  }
  f.rows = file => readFileSync(join(f.state, `${file}.jsonl`), 'utf8').trim().split('\n').map(row => JSON.parse(row))
  return f
}

for (const packaged of [false, true]) test(`两种入口：${packaged ? '完整 Guide' : '检索插件'} 同源查询、权限与命令分页`, async t => {
  const f = await setup(t, packaged)
  mkdirSync(join(f.cwd, 'sub'))
  f.mode = 'read-only'
  const result = await f.tool('search', { query: '小 雪', type: 'icon' }, { project: 'sub' })
  assert.equal(result.root, join(f.cwd, 'sub'))
  assert.deepEqual(result.request.actor, { session: 'main', agent: 'lead', task: 'main' })
  assert.equal(result.request.user, false)
  assert.equal(f.calls[0].mode, 'read-only')
  const query = await f.cmd('  小 雪 type=icon project=sub')
  assert.equal(query.kind, 'success')
  assert.match(query.text, /小 雪 · icon · v2 · draft/)
  assert.match(query.text, /source  src\/forge\.png/)
  assert.match(query.text, /下一页.*"project":"sub".*"offset":1/)
  assert.match((await f.cmd('')).text, /authorize/)
  assert.match((await f.cmd('locate 蜂箱')).text, /蜂箱/)
  assert.equal((await f.cmd('拒绝')).kind, 'error')
  await assert.rejects(f.tool('checkout', { asset: 'a' }), /权限/)
  const preview = await f.cmd('authorize work-A')
  assert.match((await f.cmd(preview.text.match(/confirm \w+/)[0])).text, /权限/)
  f.mode = 'workspace-write'
  assert.ok((await f.tool('checkout', { asset: 'a' })).token)
  assert.equal(f.calls.at(-1).mode, 'workspace-write')
  const canceled = AbortSignal.abort()
  await assert.rejects(f.tool('status', {}, {}, f.lead, { signal: canceled }), /abort/i)
  f.remote = { id: 'ssh' }
  assert.equal((await f.cmd('status')).kind, 'error')
  await assert.rejects(f.tool('status'), /本地/)
})

test('禁止远端、越界、链接、自签和借用身份；纯临时回收、重新签出与授权目标保留', async t => {
  const f = await setup(t)
  symlinkSync(f.scripts, join(f.cwd, 'jump'), process.platform === 'win32' ? 'junction' : 'dir')
  for (const project of ['..', '../scripts', 'jump', '/absolute', 'C:dir', '\\\\server\\share']) {
    await assert.rejects(f.tool('status', {}, { project }))
  }
  await assert.rejects(f.tool('status', {}, {}, f.lead, { host: { id: 'ssh' } }), /本地/)
  for (const field of ['actor', 'session', 'agent', 'user', 'confirmed', 'state', 'task', 'reviewers', 'root', 'host', 'writeKey']) {
    await assert.rejects(f.tool('commit', { [field]: true }))
    await assert.rejects(f.tool('commit', {}, { [field]: true }))
  }
  for (const [action, args] of [['takeover'], ['authorize'], ['configure'], ['repair', { adopt: true }],
    ['pin', { keep: false }], ['cleanup', { history: true, apply: true, plan: 'initial' }]]) {
    await assert.rejects(f.tool(action, args), /用户/)
  }
  await assert.rejects(f.tool('cleanup', { apply: 'true', history: true }))
  await assert.rejects(f.tool('cleanup', { apply: true }), /预览/)
  assert.equal((await f.tool('cleanup', { apply: true, plan: 'initial' })).request.user, false)
  assert.equal((await f.tool('recover', { work: 'w', resumeKey: 'retain' })).request.args.resumeKey, 'retain')
  const grant = await f.tool('delegate', { work: 'w', agent: 'artist', assets: ['a'] })
  assert.equal(grant.request.actor.agent, 'lead')
  assert.equal(grant.request.args.agent, 'artist')
})

test('人工先核对完整计划，同会话一次确认；过期摘要、跨会话、跳页、重放均拒绝', async t => {
  const f = await setup(t)
  for (const line of ['authorize w', 'takeover w', 'cleanup history=true', 'pin 项目 version=2 keep=false',
    'repair adopt=true', 'configure {"autoClean":false,"historyLimit":5}']) {
    const preview = await f.cmd(line)
    assert.equal(preview.kind, 'success', preview.text)
    assert.doesNotMatch(preview.text, /secret-/)
    assert.match(preview.text, /待确认/)
    const confirm = preview.text.match(/confirm \w+/)[0]
    assert.equal((await f.cmd(confirm, { id: 'other', session: { id: 'other', header: {} } })).kind, 'error')
    const accepted = await f.cmd(confirm)
    assert.equal(accepted.kind, 'success', accepted.text)
    assert.match(accepted.text, /"user": true/)
    assert.doesNotMatch(accepted.text, /secret-/)
    assert.equal((await f.cmd(confirm)).kind, 'error')
  }
  assert.equal((await f.cmd('authorize w plan=forged')).kind, 'error')
  assert.equal((await f.cmd('cleanup work-A history=true')).kind, 'error')
  assert.equal((await f.cmd('cleanup typo=work-A')).kind, 'error')
  assert.equal((await f.cmd('takeover w', f.child)).kind, 'error')
  const stale = (await f.cmd('takeover w')).text.match(/confirm \w+/)[0]
  writeFileSync(join(f.cwd, 'version'), 'changed')
  assert.match((await f.cmd(stale)).text, /计划已变化/)
  const long = await f.cmd('authorize long')
  assert.match(long.text, /文件.png/)
  const next = long.text.match(/next \w+/)[0]
  assert.equal((await f.cmd(next.replace('next', 'confirm'))).kind, 'error')
  assert.match((await f.cmd(next)).text, /还有 1 页/)
  assert.match((await f.cmd(next)).text, /confirm/)
  await f.start()
  assert.equal((await f.cmd(next.replace('next', 'confirm'))).kind, 'error')
})

test('同轮真实委派、独立跟进与成功写入归属；关闭和新轮次不继承旧身份', async t => {
  const f = await setup(t)
  await f.start()
  await assert.rejects(f.tool('checkout', { asset: 'a' }), /init/)
  f.init()
  const path = join(f.cwd, '名称.txt'), other = join(f.cwd, 'new.txt'), removed = join(f.cwd, 'old.txt')
  writeFileSync(path, '文本\r\n')
  writeFileSync(other, 'new')
  const receipt = { path, after: '文本\n' }
  f.done('read', receipt)
  f.done('write', receipt, {}, f.child)
  f.done('edit', receipt, {}, f.lead, true)
  f.done('write', { ...receipt, after: '旧文本' })
  f.done('pwsh', receipt, { command: 'private' })
  assert.ok(!existsSync(join(f.state, 'writes.jsonl')))
  f.done('write', receipt, { file_path: '/different', content: 'private' })
  f.done('subagent_fork', { kind: 'activation', name: 'artist' }, { name: 'artist' })
  f.done('subagent', { kind: 'activation', name: 'reader' }, { name: 'reader' })
  f.done('send_message', { messageId: 'm1' }, { agent: 'reader' })
  f.done('send_message', { messageId: 'm2' }, { agent: 'artist' })
  const child = (await f.tool('status', {}, {}, f.child)).request
  assert.deepEqual(child.reviewers, ['reader'])
  assert.equal(child.state, f.state)
  assert.deepEqual(child.actor, { session: 'main', agent: 'artist', task: basename(f.state) })
  f.done('apply_patch', { phase: 'commit', operations: [
    { status: 'completed', changes: [{ path: removed, after: null }] },
    { status: 'failed', changes: [{ path: other, after: 'new' }] },
    { status: 'unknown', changes: [receipt] }, { status: 'skipped', changes: [receipt] },
  ] }, {}, f.child)
  assert.deepEqual(f.rows('writes'), [
    { path, sha256: sha('文本\r\n'), session: 'main', agent: 'lead' },
    { path: removed, sha256: null, session: 'main', agent: 'artist' },
    { path: other, sha256: sha('new'), session: 'main', agent: 'artist' },
  ])
  f.config.reviewGateEnabled = false
  f.fire('loader/volatile-update')
  f.done('write', receipt)
  assert.equal(f.rows('writes').length, 3)
  assert.equal((await f.tool('status')).request.state, undefined)
  f.config.reviewGateEnabled = true
  await f.start(2)
  f.init()
  f.done('edit', receipt, {}, f.child)
  assert.ok(!existsSync(join(f.state, 'writes.jsonl')))
  assert.deepEqual((await f.tool('status')).request.reviewers, [])
})

test('原生回执去除内容、图片和历史重放；只将正式导出记为写入', async t => {
  const f = await setup(t)
  await f.start(); f.init()
  const path = join(f.cwd, 'texture.png'), bytes = Buffer.from('fixture')
  writeFileSync(path, bytes)
  const files = [{ path: 'texture.png', bytes: bytes.length, sha256: sha(bytes) }]
  const result = { ok: true, project: 'texture', revision: 3, previewAttachment: 'private', files }
  f.done('pixel_bench', { ...result, plan: true }, { action: 'export' })
  f.done('pixel_draw', { ...result, duplicate: true })
  f.done('pixel_draw', result, { dryRun: true })
  f.done('pixel_draw', result, { project: 'texture' })
  f.done('pixel_bench', { ...result, plan: false }, { action: 'export' })
  const project = 'cffed101-7777-4444-8000-123456789abc'
  const blocks = [{ type: 'text', text: `保存\n已保存 texture.png · texture ${bytes.length} B sha256=${sha(bytes)}\nproject=${project} revision=4` }]
  f.done('bb_export', blocks, { path: 'unrelated.png', codec: 'texture' })
  f.done('bb_export', blocks, { path: 'texture.png', codec: 'texture' })
  f.done('bb_status', blocks)
  const native = f.rows('native')
  assert.deepEqual(native.map(r => [r.tool, r.project, r.revision, r.files.length]), [
    ['pixel_bench', 'texture', 3, 0], ['pixel_bench', 'texture', 3, 1], ['blockbench', project, '4', 1],
  ])
  assert.doesNotMatch(JSON.stringify(native), /private/)
  assert.equal(native[1].plan, false)
  assert.equal(native[2].files[0].path, path)
  assert.equal(f.rows('writes').length, 2)
  const id = 'cffed101-7777-4444-8000-123456789abd'
  const queue = [{ type: 'text', text: `已排队\nbb_status id=${id}` }]
  f.done('bb_export', queue, { project, path: 'texture.png', codec: 'texture' })
  f.done('bb_status', queue, { id })
  f.done('bb_status', blocks, { id })
  f.done('bb_status', blocks, { id })
  assert.equal(f.rows('writes').length, 3)
})

test('未发布或存在范围阻断的报告即使 complete=true 也须继续', async t => {
  const f = await setup(t)
  await f.start(); f.init()
  const { inspectGate } = await import(pathToFileURL(join(f.scripts, 'dsh/review.js')))
  writeFileSync(join(f.scripts, 'mc_review.py'), `import json\nprint(json.dumps(dict(complete=True, checks={}, missing=[], blocked=['归属冲突'], pending=['材料.json'])))`)
  const open = await inspectGate({ state: f.state, cwd: f.cwd })
  assert.deepEqual(open.map(x => x.status), ['BLOCKED', 'PENDING'])
  assert.match(open[1].title, /材料\.json/)
  writeFileSync(join(f.scripts, 'mc_review.py'), `import json
print(json.dumps(dict(complete=False, checks={'risk.result':dict(status='BLOCKED', title='结果', evidence={'proof':'abc'}, permissionBlock=dict(noAlternative='required', evidence='proof',permission='测试权限'))}, missing=[], pending=['材料.json'])))`)
  const waiting = await inspectGate({ state: f.state, cwd: f.cwd })
  assert.deepEqual(waiting.map(row => row.permission), ['测试权限'])
  const project = '子目录 有空格'
  const root = join(f.cwd, project)
  mkdirSync(root)
  writeFileSync(join(f.scripts, 'mc_review.py'), `import json\nprint(json.dumps(dict(root=${JSON.stringify(root)}, complete=False, checks={}, missing=[], pending=['说明.txt'], needsAuthorization='w-test')))`)
  const [approval] = await inspectGate({ state: f.state, cwd: f.cwd })
  const preview = await f.cmd(approval.permission.slice('/mc-assets'.length))
  assert.equal(preview.kind, 'success', preview.text)
  assert.ok(preview.text.includes(root) && preview.text.includes('w-test'))
})

test('实际 CLI：登记、定位、提取、过期计划、授权、保护接管、恢复签发和旧凭据失效', async t => {
  const f = await setup(t, true, true)
  const name = '合成效果 工程'
  assert.equal((await f.tool('list')).total, 0)
  assert.ok(!existsSync(join(f.cwd, 'mod-assets')))
  const item = await f.tool('create', { name, type: 'project', tags: ['雨天'], filename: 'sample.dat',
    native: { tool: 'pixel_bench', project: 'rain', revision: 3 } })
  assert.equal(item.name, name)
  const byTag = await f.cmd('search type=project tag=雨天')
  assert.ok(byTag.text.includes(item.id) && byTag.text.includes(name), byTag.text)
  const located = await f.cmd(`locate ${name}`)
  assert.ok(located.text.includes('sample.dat'))
  assert.match(located.text, /pixel_bench · rain · revision=3/)
  const { token, work, resumeKey, files } = await f.tool('checkout', { asset: name })
  assert.ok(token && resumeKey && files[0].copy.startsWith(f.cwd + sep))
  const stage = files[0].copy
  writeFileSync(stage, '初稿')
  const snapshot = await f.tool('plan', { work })
  const forged = spawnSync(process.env.MC_DSH_PYTHON || (process.platform === 'win32' ? 'python' : 'python3'),
    ['-E', '-s', '-B', '-X', 'utf8', join(f.scripts, 'asset_manager.py'), '--host', '--root', f.cwd], {
      input: JSON.stringify({ action: 'takeover', args: { work, plan: snapshot.plan }, actor: { session: 'main', agent: 'lead', task: 'main' },
        user: true, confirmed: true }), encoding: 'utf8', timeout: 10000,
    })
  assert.equal(forged.status, 2, forged.stderr)
  assert.ok(JSON.parse(forged.stdout).error)
  const status = await f.cmd(`status ${work}`)
  assert.ok(status.text.includes('editing') && !status.text.includes(token) && !status.text.includes(resumeKey))
  assert.ok(status.text.includes(stage))
  const preview = await f.cmd(`authorize ${work}`)
  assert.equal(preview.kind, 'success', preview.text)
  assert.ok(preview.text.includes(sha('初稿')))
  writeFileSync(stage, '新稿')
  assert.equal((await f.cmd(preview.text.match(/confirm \w+/)[0])).kind, 'error')
  for (const action of ['authorize', 'takeover']) {
    const before = await f.cmd(`${action} ${work}`)
    assert.ok(before.text.includes(sha('新稿')), before.text)
    const result = await f.cmd(before.text.match(/confirm \w+/)[0])
    assert.equal(result.kind, 'success', result.text)
    assert.ok(!result.text.includes(token) && !result.text.includes(resumeKey))
  }
  await assert.rejects(f.tool('renew', { work, token }), /凭证/)
  const resumed = await f.tool('recover', { work })
  assert.notEqual(resumed.token, token)
  assert.notEqual(resumed.resumeKey, resumeKey)
  assert.notEqual(resumed.files[0].copy, stage)
  assert.equal(readFileSync(resumed.files[0].copy, 'utf8'), '新稿')
})

test('实际本地插件：同一台账的工作副本通过验收仍待提交，发布后方可交付', async t => {
  const f = await setup(t, false, true)
  const { inspectGate } = await import('../review.js')
  const prompt = 'MC 修改项目说明文字'
  await f.start(1, prompt)
  const review = (action, ...args) => {
    const py = process.env.MC_DSH_PYTHON || (process.platform === 'win32' ? 'python' : 'python3')
    const result = spawnSync(py, ['-E', '-s', '-B', '-X', 'utf8', join(source, 'scripts/mc_review.py'),
      action, '--state', f.state, ...args], { cwd: f.cwd, encoding: 'utf8', timeout: 30000 })
    assert.equal(result.status, action === 'gate' && !args.includes('--candidate') ? 1 : 0, result.stderr)
    return JSON.parse(result.stdout)
  }
  review('init', '--root', f.cwd, '--prompt', prompt)
  const item = await f.tool('create', { type: 'project', name: '说明', filename: '说明.txt' })
  const { work, token, files } = await f.tool('checkout', { asset: item.id })
  const [{ path, copy }] = files
  assert.ok(copy.startsWith(f.cwd + sep))
  writeFileSync(copy, '新说明')
  f.done('write', { path: copy, after: '新说明' })
  const report = review('status')
  assert.equal(report.work, work)
  assert.ok(report.pending.includes(path))
  assert.equal(report.manifest[path], sha('新说明'))
  const proof = join(f.state, 'review.txt')
  writeFileSync(proof, '核对 UTF-8 内容与逻辑路径：' + path)
  const accepted = review('record', '--revision', report.revision, '--note', '核实同版说明文字', '--evidence', proof)
  assert.equal(accepted.complete, false)
  assert.equal(accepted.candidateReady, true)
  assert.equal(review('gate').complete, false)
  assert.equal(review('gate', '--candidate').complete, true)
  const gate = () => inspectGate({ state: f.state, cwd: f.cwd })
  assert.ok((await gate()).some(issue => issue.id === `work:${path}`))
  const result = await f.tool('commit', { work, token, summary: '调整说明' })
  assert.equal(result.published[item.id], 1)
  assert.equal(readFileSync(join(f.cwd, path), 'utf8'), '新说明')
  assert.equal(await gate(), '')
  assert.match((await f.cmd(`history ${item.id}`)).text, /v1.*调整说明/)
  assert.equal(await f.reply(1), '验收完成')

  await f.start(2, prompt)
  const oldState = f.state
  review('init', '--root', f.cwd, '--prompt', prompt)
  const edit = await f.tool('checkout', { asset: item.id })
  const updated = edit.files[0].copy
  assert.ok(updated.startsWith(f.cwd + sep))
  writeFileSync(updated, '说明修订')
  f.done('edit', { path: updated, after: '说明修订' })
  const next = review('status')
  const evidence = join(f.state, 'comparison.txt')
  writeFileSync(evidence, '正文对照：' + sha('说明修订'))
  review('record', '--revision', next.revision, '--note', '同路径覆盖核对', '--evidence', evidence)
  const paused = await f.reply(2)
  assert.ok(paused.includes(`/mc-assets authorize ${edit.work}`), paused)
  assert.equal(f.steers.length, 0)
  const authorization = await f.cmd(`authorize ${edit.work}`)
  assert.equal(authorization.kind, 'success', authorization.text)
  const confirmed = await f.cmd(authorization.text.match(/confirm \w+/)[0])
  assert.equal(confirmed.kind, 'success', confirmed.text)
  await f.start(3, '继续补验')
  assert.equal(f.state, oldState)
  assert.ok((await gate()).some(issue => issue.id === `work:${path}` && !issue.permission))
  const published = await f.tool('commit', { work: edit.work, token: edit.token, summary: '确认后发布' })
  assert.equal(published.published[item.id], 2)
  assert.equal(await f.reply(3), '验收完成')
  assert.equal(readFileSync(join(f.cwd, path), 'utf8'), '说明修订')
})
