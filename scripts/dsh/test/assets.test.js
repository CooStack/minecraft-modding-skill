import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { copyFileSync, existsSync, lstatSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmdirSync,
  symlinkSync, unlinkSync, writeFileSync } from 'node:fs'
import { basename, join, resolve, sep } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { reviewEvents } from './history-fixture.js'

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
  const bundle = JSON.parse(readFileSync(join(source, 'scripts/dsh/package.json'), 'utf8'))
  for (const file of bundle.files.filter(file => /^[\w-]+\.(?:js|json)$/.test(file))) {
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
  f.definition = tool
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
    f.marker = hint
    f.state = hint.content[0].text.match(/--state "([^"]+)"/)[1]
    assert.ok(f.state.startsWith(root + sep) && !f.state.startsWith(cwd + sep))
  }
  f.review = async () => {
    const h=reviewEvents(lead.session, f.cwd, f.marker)
    h.spawn();h.answer('匿名首读');h.follow();h.answer('画风对照')
    for (const fn of listeners['agent/pre-step']) await fn({agent:lead,messages:[],turn:1,signal},async()=>({kind:'enter',messages:[]}))
  }
  f.init = (file = 'review.json') => {
    mkdirSync(f.state, { recursive: true })
    writeFileSync(join(f.state, file), JSON.stringify({ root: cwd }))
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
  assert.match(query.text, /小 雪 · 图标 · v2 · 草稿/)
  assert.match(query.text, /源文件：src\/forge\.png/)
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

for (const packaged of [false, true]) test(`真实${packaged ? '分发' : '本地'}入口：草稿简报、跨会话读取和卡片保护`, async t => {
  const f = await setup(t, packaged, true)
  const tool = f.definition
  const render = (action, args, value) => tool.output.render({action,args},value)
  const text = (action, args, value) => render(action,args,value).map(row=>row.text).join('\n')
  assert.ok(tool.parameters.properties.action.enum.includes('read'))
  assert.equal(tool.isConcurrencySafe({action:'read'}),true)
  assert.equal(tool.isConcurrencySafe({action:'checkout'}),false)
  assert.equal(tool.isConcurrencySafe({action:'cleanup',args:{apply:true}}),false)
  const example = { name:'雪松原木端面',type:'texture',filename:'cedar.pixel.json',resourceId:'grove:block/cedar',
    exports:['src/main/resources/assets/grove/textures/block/cedar.png'] }
  const draft = await f.tool('create',example)
  const before = JSON.stringify(draft)
  const summary = text('create',example,draft)
  assert.equal(JSON.stringify(draft),before)
  assert.ok(draft.created.by.session && draft.files[0].location)
  assert.match(summary,/已创建.*雪松原木端面.*贴图.*v0.*草稿.*更新 \d{4}-\d{2}-\d{2} .* [+-]\d{2}:\d{2}/)
  assert.ok(summary.includes(draft.id) && summary.includes(example.resourceId))
  assert.match(summary,/源文件：mod-assets\/textures\/cedar\.pixel\.json/)
  assert.match(summary,/导出：src\/main\/resources\/assets\/grove\/textures\/block\/cedar\.png/)
  assert.equal(summary.split(example.filename).length,2)
  assert.ok(summary.split('\n').length <= 6 && summary.length < before.length/2)
  assert.doesNotMatch(summary,/\{|\[\]|null|undefined|created|externalChange|session|sha256/)
  const inspect = await f.tool('inspect',{asset:draft.id})
  assert.match(text('inspect',{detail:'full'},inspect),/ownership：new/)
  assert.doesNotMatch(text('inspect',{},inspect),/ownership|session/)
  const file = join(f.cwd,'文字.txt')
  writeFileSync(file,'原始文本 · 第二页')
  const entry = await f.tool('create',{ name:'文字 说明',source:'文字.txt',type:'project',register:true })
  const ticket = await f.tool('checkout',{asset:entry.id})
  const {work,token,resumeKey} = ticket
  writeFileSync(ticket.files[0].copy,'草稿')
  const blocks = render('checkout',{asset:entry.id},ticket)
  assert.ok(blocks[0].text.includes(ticket.files[0].copy) && blocks[0].text.includes(work))
  assert.ok(blocks[1].text.includes(token) && blocks[1].text.includes(resumeKey))
  const call = tool.presentCall({action:'recover',args:{asset:entry.id,work,resumeKey,token}})
  const card = tool.presentResult({action:'checkout'},{content:blocks,isError:false})
  assert.equal(card.content[0].text,blocks[0].text)
  assert.ok([token,resumeKey].every(k=>!JSON.stringify([card,call]).includes(k)))
  const reader = { id:'reader',session:{id:'reader',header:{}} }
  const index = join(f.cwd,'mod-assets/.guide/index.json'), frozen = sha(readFileSync(index))
  f.mode = 'read-only'
  const q = {asset:entry.id}
  const saved = await f.tool('read',q,{},reader)
  assert.equal(saved.content,'原始文本 · 第二页')
  assert.equal(saved.updatedAt,entry.versionUpdatedAt)
  assert.match(text('read',q,saved),/只读可用.*编辑中/)
  const trial = await f.tool('read',{...q,work},{},reader)
  assert.equal(trial.content,'草稿')
  assert.match(text('read',{...q,work},trial),/工作稿（未发布）/)
  const verbose = text('read',{...q,work,detail:'full'},trial)
  assert.match(verbose,/versionUpdatedAt：/)
  assert.match(verbose,/diskUpdatedAt：/)
  assert.match(verbose,/state：editing/)
  assert.doesNotMatch(verbose,/resumeKey|token=/)
  assert.equal((await f.cmd(`read 文字 说明 work=${work}`)).text.includes('草稿'),true)
  const first = await f.cmd(`read ${entry.id} version=1 limit=7`)
  assert.match(first.text,/历史版.*更新/)
  assert.match(first.text,/本段 6 B/)
  assert.match(first.text,/原始\n续读/)
  const next = first.text.split('续读：/mc-assets ')[1]
  assert.match((await f.cmd(next)).text,/文本/)
  const status = await f.cmd(`status ${work}`)
  assert.ok(status.text.includes('更新') && !status.text.includes(token) && !status.text.includes(resumeKey))
  assert.match(status.text,/查看工作单 · w-/)
  assert.match((await f.cmd(`history ${entry.id}`)).text,/查看历史 · 文字 说明 · a-/)
  assert.equal(sha(readFileSync(index)),frozen)
  await assert.rejects(f.tool('checkout',q,{},reader),/权限/)
  f.mode = 'workspace-write'
  await f.start(1,'MC 修改项目说明文字')
  assert.equal((await f.tool('read',q,{},f.child)).content,saved.content)
  await assert.rejects(f.tool('renew',{work,token},{},f.child),/委派/)
  assert.equal(sha(readFileSync(index)),frozen)
  const oldCwd = f.cwd
  f.cwd = join(oldCwd,'empty-workspace')
  mkdirSync(f.cwd)
  assert.match((await f.cmd('help')).text,/read 资产名/)
  assert.match((await f.cmd('status')).text,/共 0 条/)
  assert.match((await f.cmd(`read ${entry.id}`)).text,/索引未命中/)
  assert.equal((await f.cmd(`takeover ${work}`)).kind,'error')
  assert.equal(existsSync(join(f.cwd,'mod-assets')),false)
  f.cwd = oldCwd
})

test('工作单、扫描、清理、原生导出与提交保留真实操作参数而不倾倒对象', async t => {
  const f = await setup(t)
  const show = (action,value,args={}) => f.definition.output.render({action,args},value)[0].text
  const file = { role:'export',path:'assets/a.png',copy:'draft/a.png',base:'a',current:'b',changed:true,sha256:'c' }
  const plan = 'd'.repeat(64)
  const preview = show('plan',{work:'w-test',plan,files:[file],protectedOverwrites:['assets/a.png']})
  assert.match(preview,/正式件有外改/)
  assert.ok(preview.includes(plan) && preview.includes('需用户决定'))
  assert.match(show('plan',{plan,files:[{...file,selected:false,copy:null}]}),/assets\/a.png.*未选中.*外改/)
  const item = {name:'雪松',id:'a-4',version:3,files:[{...file,role:'native',workingOnly:true,externalChange:true,formalObject:'x'}]}
  assert.match(show('pin',{...item,pinnedVersion:1,keep:true}),/已固定 · 雪松 · v1.*当前 v3/)
  assert.match(show('inspect',item),/磁盘与登记版不同.*有快照/)
  assert.doesNotMatch(show('inspect',item),/磁盘为工作稿/)
  assert.match(show('inspect',{...item,files:[{...item.files[0],diskUpdatedAt:null}]}),/磁盘缺件/)
  assert.match(show('scan',{added:[file],plan}),/未登记 1 项.*\nassets\/a.png/)
  assert.match(show('cleanup',{files:[file],plan,bytes:24}),/回收预览.*24 B/)
  assert.match(show('native',{native:{tool:'pixel_bench',project:'leaf',revision:12},exportTargets:{[file.path]:file.copy}}),/leaf.*revision=12\n可导出：assets\/a.png → draft\/a.png/)
  assert.match(show('commit',{published:{'a-27':2},work:'w-x',revision:plan}),/已发布 · w-x\na-27 → v2\n.*gate/)
  const binary = {view:'current',name:'image',role:'source',content:'aaabbbccc',encoding:'base64',size:7,offset:0,bytes:7}
  assert.doesNotMatch(show('read',binary),/aaabbbccc|undefined/)
  assert.match(show('read',binary,{encoding:'base64'}),/aaabbbccc/)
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
  assert.equal((await f.tool('cleanup', { history: 'agent', apply: true, plan: 'initial' })).request.user, false)
  await assert.rejects(f.tool('cleanup', { history: 'all', apply: true, plan: 'initial' }))
  for (const key of ['origin', 'ownership', 'approvedProtected']) await assert.rejects(f.tool('create', { [key]: 'agent' }))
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
    assert.match(accepted.text, /user：true/)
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
  f.init('review.sqlite')
  assert.equal((await f.tool('checkout', {asset:'a'})).request.state, f.state)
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
  assert.deepEqual((await f.tool('status')).request.reviewers, [])
  await f.review()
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

test('重载后凭本轮委派事件恢复原子会话的台账，拒绝同名其他会话', async t => {
  const f = await setup(t)
  await f.start(); f.init('review.sqlite')
  f.fire('agent/disposed', {agent:f.lead})
  const h = reviewEvents(f.lead.session, f.cwd, f.marker)
  h.spawn('artist')
  await f.start(1, '继续补验')
  assert.equal((await f.tool('renew', {}, {}, f.child)).request.state, f.state)
  const path = join(f.cwd, 'output.txt')
  writeFileSync(path, 'result')
  f.done('write', {path, after:'result'}, {}, f.child)
  assert.equal(f.rows('writes')[0].agent, 'artist')
  f.child.session.id = f.child.id = 'unrelated'
  await assert.rejects(f.tool('renew', {}, {}, f.child), /台账不匹配/)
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

test('原生新建回执可追溯，重用、内容不符和仅查看不能获得创建身份', async t => {
  const f = await setup(t)
  await f.start(); f.init()
  const path = join(f.cwd, 'icon.png'), bytes = Buffer.from('fixture')
  writeFileSync(path, bytes)
  const file = { path: 'icon.png', bytes: bytes.length, sha256: sha(bytes), exists: false }
  const send = data => f.done('pixel_bench', { ok: true, project: 'test', revision: 2, plan: false, files: [data] }, { action: 'export' })
  send({ ...file, sha256: '0'.repeat(64) })
  send({ ...file, exists: true })
  send(file)
  const bb = '5e96baa8-4e7e-47cd-b7b2-5b1fcccb6b13'
  const model = join(f.cwd, 'stone.bbmodel') // text-only marker: no editor project is generated in this test
  const blocks = [{ type:'text', text:`已保存\n源工程：${model}\n已打开 stone · 1 个元素\n资产：${path}\nproject=${bb} revision=1` }]
  const { managedPaths } = await import('../assets.js')
  assert.deepEqual(managedPaths(blocks[0].text), [model, path])
  assert.deepEqual(managedPaths(`保存位置：${model}\n资产：${path}\n贴图 · ${path}`), [model, path])
  f.done('bb_inspect', blocks, { project: bb })
  f.done('bb_create', [{ type:'text', text:`已复用 stone，未新建标签。\n${blocks[0].text}` }], { name: 'stone' })
  f.done('bb_create', blocks, { name: 'stone' })
  f.done('bb_edit', blocks, { newProject: 'stone' })
  f.done('bb_edit', [{ type:'text', text:`历史回执（版本 1），用 bb_inspect 读取最新版本\n${blocks[0].text}` }], { newProject: 'stone' })
  const writes = f.rows('writes')
  assert.equal(writes.length, 4)
  assert.equal(writes[0].created, undefined)
  assert.ok(writes.slice(1).every(x => x.created === true && x.time > 0 && x.sha256 === sha(bytes)))
  writeFileSync(path, 'new managed bytes')
  f.done('bb_edit', [{ type:'text', text:`已应用\nproject=${bb} revision=2` }], { project:bb, revision:'1' })
  assert.deepEqual(f.rows('native').at(-1).files, [{ path, bytes:17, sha256:sha('new managed bytes'), managed:true, before:sha(bytes) }])
  assert.equal(f.rows('writes').at(-1).before, sha(bytes))
  writeFileSync(path, 'outside edit')
  f.done('bb_inspect', [{ type:'text', text:`资产：${path}\nproject=${bb} revision=2` }], { project:bb })
  assert.deepEqual(f.rows('native').at(-1).files, [])
  assert.equal(f.rows('writes').length,5)
})

test('宿主创建、连续修改、原位接入和换轮签出共用逐文件归属', async t => {
  const f = await setup(t, false, true)
  const py = process.env.MC_DSH_PYTHON || (process.platform === 'win32' ? 'python' : 'python3')
  const path = join(f.cwd, 'palette.txt'), external = join(f.cwd, 'imported.txt')
  writeFileSync(external, 'handmade')
  for (const turn of [1, 2]) {
    const prompt = 'MC 修改项目说明文字'
    await f.start(turn, prompt)
    const init = spawnSync(py, ['-E','-s','-B','-X','utf8', join(source,'scripts/mc_review.py'),
      'init','--state',f.state,'--root',f.cwd,'--prompt',prompt], { cwd:f.cwd, encoding:'utf8', timeout:30000 })
    assert.equal(init.status,0,init.stderr)
    if (turn === 1) {
      writeFileSync(path, 'draft')
      f.done('write',{ path, before:null, after:'draft' })
      writeFileSync(path, 'final')
      f.done('edit',{ path, before:'draft', after:'final' })
      writeFileSync(external, 'one approved edit')
      f.done('edit',{ path:external, before:'handmade', after:'one approved edit' })
      const files = ['palette.txt','imported.txt'].map(path => ({ role:'source', path }))
      const item = await f.tool('create',{ name:'palette', type:'project', register:true, files })
      assert.deepEqual(item.files.map(row => row.ownership),['agent-write','protected'])
    } else {
      const ticket = await f.tool('checkout',{ asset:'palette' })
      writeFileSync(ticket.files[0].copy,'another version')
      assert.deepEqual((await f.tool('plan',{ work:ticket.work })).protectedOverwrites,[])
      writeFileSync(ticket.files[1].copy,'different')
      assert.deepEqual((await f.tool('plan',{ work:ticket.work })).protectedOverwrites,['imported.txt'])
    }
  }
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

test('同一资产的画源、导出、原生句柄只计一次，未通过与授权单列', async t=>{
  const f=await setup(t)
  await f.start();f.init()
  const {inspectGate}=await import(pathToFileURL(join(f.scripts,'dsh/review.js')))
  const pendingAssets={'native:a1':'a1','brush.pixel.json':'a1','brush.png':'a1','bar.png':'a2'}
  const report={complete:false,checks:{'risk.result':{status:'FAIL',title:'配方'},'ingame.run':{status:'PENDING',title:'联调'}},
    missing:[],pending:Object.keys(pendingAssets),pendingAssets}
  writeFileSync(join(f.scripts,'mc_review.py'),`print(${JSON.stringify(JSON.stringify(report))})`)
  const rows=await inspectGate({state:f.state,cwd:f.cwd})
  assert.equal(rows.filter(r=>r.id.startsWith('work:')).length,2)
  const notice=await f.reply(1)
  assert.match(notice,/1 项未通过/);assert.match(notice,/2 件待提交/);assert.match(notice,/联调/)
  report.checks['risk.result'].status='PASS'
  report.checks['extra.compat']={status:'PENDING',title:'兼容'}
  writeFileSync(join(f.scripts,'mc_review.py'),`print(${JSON.stringify(JSON.stringify(report))})`)
  const next=await f.reply(1)
  assert.match(next,/兼容/);assert.doesNotMatch(next,/联调|brush|bar.png/)
  report.checks={}
  report.needsAuthorization='w-test'
  report.protectedOverwrites=['bar.png']
  writeFileSync(join(f.scripts,'mc_review.py'),`print(${JSON.stringify(JSON.stringify(report))})`)
  const consent=await f.reply(1)
  assert.match(consent,/2 件待提交.*1 项待授权.*mc-assets authorize/)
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
  assert.ok(status.text.includes('编辑中') && !status.text.includes(token) && !status.text.includes(resumeKey))
  assert.ok(status.text.includes(stage))
  const noApproval = await f.cmd(`authorize ${work}`)
  assert.doesNotMatch(noApproval.text, /confirm |待确认/)
  const preview = await f.cmd(`takeover ${work}`)
  assert.equal(preview.kind, 'success', preview.text)
  assert.ok(preview.text.includes(sha('初稿')))
  writeFileSync(stage, '新稿')
  assert.equal((await f.cmd(preview.text.match(/confirm \w+/)[0])).kind, 'error')
  for (const action of ['takeover']) {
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

test('已审贴图接入普通构建前提示原件授权，接入后仍须集成验收', async t => {
  const f = await setup(t, false, true)
  await f.start()
  const review = (action, args = [], input) => {
    const py = process.env.MC_DSH_PYTHON || (process.platform === 'win32' ? 'python' : 'python3')
    const result = spawnSync(py, ['-E', '-s', '-B', '-X', 'utf8', join(source, 'scripts/mc_review.py'),
      action, '--state', f.state, ...args], { cwd:f.cwd, input:JSON.stringify(input), encoding:'utf8', timeout:30000 })
    assert.equal(result.status, 0, result.stderr)
    return JSON.parse(result.stdout)
  }
  const path = 'assets/test/textures/item/button.png'
  mkdirSync(join(f.cwd, 'assets/test/textures/item'), {recursive:true})
  writeFileSync(join(f.cwd, path), 'original')
  review('init', ['--root', f.cwd, '--prompt', 'MC 修改物品图标', '--category', 'ingame'])
  const {id} = await f.tool('create', {type:'icon', name:'button', exports:[path], register:true})
  const {work, token, files} = await f.tool('checkout', {asset:id})
  const pixels = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=', 'base64')
  writeFileSync(files[0].copy, pixels)
  writeFileSync(join(f.state, 'sample.png'), pixels)
  const pass = {verdict:'PASS',reason:'fixture'}
  const item = {asset:path, sha256:sha(pixels), view:'sample.png', blind:'button', reference:'fixture',
    kind:'icon', scores:{form:4, beauty:4, material:4, style:4}, identity:pass, material:pass, style:pass}
  writeFileSync(join(f.state, 'receipt.json'), JSON.stringify({method:'subagent',reviewer:'reader',items:[item]}))
  review('record', [], {revision:review('status').revision, results:[{id:'risk.texture',status:'PASS',note:'fixture',
    expected:'button',observed:'button',inputs:[path],authors:['lead'],textureReview:'receipt.json',evidence:['sample.png','receipt.json']}]})
  const commit = () => f.tool('commit', {work, token, summary:'fixture', texturesOnly:true})
  await assert.rejects(commit(), /独立纹理委派/)
  f.done('subagent', {kind:'activation', name:'reader'}, {name:'reader'})
  f.done('send_message', {messageId:'second'}, {agent:'reader'})
  await assert.rejects(commit(), /独立纹理委派/)
  await f.review()
  await assert.rejects(commit(), /authorize/)
  assert.doesNotMatch(await f.reply(1), /验收完成/)
  assert.match(await f.reply(1), /button.png.*mc-assets authorize/)
  const preview = await f.cmd(`authorize ${work}`)
  assert.equal((await f.cmd(preview.text.match(/confirm \w+/)[0])).kind, 'success')
  await f.start(2, '继续补验')
  assert.equal((await commit()).texturesOnly, true)
  assert.deepEqual(readFileSync(join(f.cwd,path)), pixels)
  const result = review('status')
  assert.equal(result.complete, false)
  assert.equal(result.checks['ingame.run'].status, 'PENDING')
  assert.equal(result.checks['risk.texture'].status, 'PASS')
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
  assert.ok((await gate()).some(issue => issue.id === `work:${item.id}`))
  const result = await f.tool('commit', { work, token, summary: '调整说明' })
  assert.equal(result.published[item.id], 1)
  assert.equal(readFileSync(join(f.cwd, path), 'utf8'), '新说明')
  assert.equal(await gate(), '')
  assert.match((await f.cmd(`history ${item.id}`)).text, /v1.*调整说明/)
  assert.equal(await f.reply(1), '验收完成')

  await f.start(2, prompt)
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
  assert.equal(next.needsAuthorization, null)
  assert.deepEqual(next.protectedOverwrites, [])
  assert.deepEqual((await f.tool('plan', { work: edit.work })).overwrites, [path])
  assert.doesNotMatch((await f.cmd(`authorize ${edit.work}`)).text, /confirm|确认码|继续补验/)
  assert.doesNotMatch(await f.reply(2), /待授权|确认码|\/mc-assets|输入|回复/)
  assert.equal(f.steers.length, 1)
  assert.match(JSON.stringify(f.steers.at(-1)), /直接 commit/)
  const published = await f.tool('commit', { work: edit.work, token: edit.token, summary: 'AI 直接提交' })
  assert.equal(published.published[item.id], 2)
  assert.equal(await f.reply(2), '验收完成')
  assert.equal(readFileSync(join(f.cwd, path), 'utf8'), '说明修订')

  // 原位登记的既有文件不是 AI 新建件；只有受保护路径需要用户决定。
  writeFileSync(join(f.cwd, 'original.txt'), '原件')
  await f.start(3, prompt)
  const oldState = f.state
  review('init', '--root', f.cwd, '--prompt', prompt)
  const existing = await f.tool('create', { name: '原件', type: 'project', source: 'original.txt', register: true })
  const safe = await f.tool('checkout', { asset: existing.id })
  writeFileSync(safe.files[0].copy, '新内容')
  const protect = review('status')
  assert.deepEqual(protect.protectedOverwrites, ['original.txt'])
  review('record', '--revision', protect.revision, '--note', '核对受保护文本', '--evidence', evidence)
  const paused = await f.reply(3)
  assert.ok(paused.includes(`/mc-assets authorize ${safe.work}`) && paused.includes('original.txt'), paused)
  assert.equal(f.steers.length, 1)
  const authorization = await f.cmd(`authorize ${safe.work}`)
  assert.equal(authorization.kind, 'success', authorization.text)
  const confirmed = await f.cmd(authorization.text.match(/confirm \w+/)[0])
  assert.equal(confirmed.kind, 'success', confirmed.text)
  assert.match(confirmed.text, /继续补验/)
  await f.start(4, '继续补验')
  assert.equal(f.state, oldState)
  assert.ok((await gate()).some(issue => issue.id === `work:${existing.id}` && !issue.permission))
  await f.tool('commit', { work: safe.work, token: safe.token, summary: '确认后发布' })
  assert.equal(await f.reply(4), '验收完成')
  assert.equal(readFileSync(join(f.cwd, 'original.txt'), 'utf8'), '新内容')
})
