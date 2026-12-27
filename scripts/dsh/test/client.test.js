import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { runInNewContext } from 'node:vm'
import { defaultResolution, resolutionContext, resolutionPolicy, styleContext } from '../styles.js'

const source = readFileSync(new URL('../client.js', import.meta.url), 'utf8')

async function mount(reply, form) {
  let init, index, registration
  const slots = new Map()
  const values = [], calls = []
  const react = {
    useSyncExternalStore: (_, snapshot) => snapshot(),
    createElement: (type, props, ...children) => ({ type, props, children }),
    useState(value) {
      const key = index++
      if (key >= values.length) values.push(value)
      return [values[key], next => { values[key] = next }]
    },
    useEffect(effect) { init ??= effect },
  }
  runInNewContext(source, { window: { __ModuleLoader__: { load(module) { registration = module } } } })
  registration.factory(() => react).apply({
    configForms: { get(name) { assert.equal(name, 'minecraft-modding-context'); return form } },
    slots: {
      inject(name, fn) { fn(); assert.ok(slots.has(name)) },
      register(options, fn) {
        slots.set(options.name, { options, fn })
      },
    },
    get() {},
    connection: { rpc: { async call(path, name, args) {
      assert.equal(path, '/minecraft-mcp')
      assert.equal(name, 'pairing_settings')
      calls.push(JSON.parse(JSON.stringify(args)))
      return reply(args)
    } } },
  })
  const detail = slots.get('plugins.bundle.config')
  assert.equal(detail.options.key, '@local/minecraft-modding-context')
  const nav = slots.get('sidebar.panellist'), main = slots.get('main')
  assert.equal(nav.options.label, 'Modding Guide')
  assert.equal(nav.options.id, main.options.key)
  const settings = main.fn(main.options.inject()).children[0].children[1]
  assert.equal(settings.type, detail.fn)
  assert.equal(settings.props.host, detail.options.inject().host)
  const child = settings.type(settings.props).children[form ? 0 : 1]
  const render = () => { index = 0; return child.type(child.props) }
  if (form) return { render, calls, rejection: slots.get('conversation.chat.markdown.fence'), resolution() {
    const node = render().children.find(c => c.type.name === 'ResolutionSettings')
    return node.type(node.props)
  } }
  assert.equal(render(), null)
  init()
  await new Promise(resolve => setImmediate(resolve))
  return { render, calls }
}

test('Guide rejections start collapsed and show the original report as wrapping plain text', async () => {
  const { rejection: { options, fn } } = await mount(null, {})
  assert.equal(options.key, 'minecraft-guide-rejection')
  const code = '【Minecraft Guide】交付未通过：未结 1 项。\n审查记录：\n<img> ' + 'a'.repeat(500) + '\n台账：ledger'
  const props = { ...options.inject(), code, children: 'ordinary code block' }
  for (const streaming of [true, false]) {
    const notice = fn({ ...props, streaming })
    assert.equal(notice.type, 'details')
    assert.ok(!notice.props.open)
    const [summary, body] = notice.children
    assert.equal(summary.type, 'summary')
    assert.equal(summary.children[0], '交付驳回')
    assert.equal(body.children[0], code)
    assert.equal(body.props.style.whiteSpace, 'pre-wrap')
    assert.equal(body.props.style.overflowWrap, 'anywhere')
  }
  assert.equal(fn({ ...props, code: '普通示例：交付未通过' }), props.children)
})

test('style selections reach the host independently of Minecraft MCP', async () => {
  const value = { pixelStyle: '自动', modelStyle: '自动', codeStyle: '自动' }
  const form = {
    getSnapshot: () => ({ status: 'ready', writable: true, value }),
    async set(key, next) { value[key] = next; return true },
  }
  const { render, calls } = await mount(null, form)
  for (const [i, key] of Object.keys(value).entries()) {
    const select = render().children.filter(c => c.type === 'label')[i].children[1]
    for (const option of select.children) {
      const next = option.props.value
      await select.props.onChange({ target: { value: next } })
      assert.equal(value[key], next)
      const context = styleContext({ [key]: { get: () => value[key] } })
      assert.equal(next === '自动' ? !context : context.includes(`=${next}`), true)
    }
  }
  form.set = async () => false
  await render().children[1].children[1].props.onChange({ target: { value: '自动' } })
  assert.equal(render().children.at(-1).props.role, 'alert')
  assert.deepEqual(calls, [])
})

test('workspace picks are stable, weighted and independent of input order', () => {
  assert.equal(defaultResolution, '16:80,32:10,64:7.5,128:2.5')
  assert.match(resolutionContext(undefined), /本工作区首选 16x/)
  const counts = { 16: 0, 32: 0, 64: 0, 128: 0 }
  for (let i = 0; i < 10000; ++i) {
    const text = resolutionContext(undefined, `project-${i}`)
    counts[/本工作区首选 (\d+)x/.exec(text)[1]]++
  }
  for (const {x, percent} of resolutionPolicy().nodes) assert.ok(Math.abs(counts[x] / 100 - percent) < 1)
  const custom = resolutionContext('48:45,24:55', 'same')
  assert.equal(custom, resolutionContext('24:55,48:45', 'same'))
  assert.match(custom, /本工作区首选 (24|48)x.*中间值.*优先精确节点/)
  for (const bad of ['','16:0,32:100','15:100','129:100','32:10,32:90','24:100,48:100','16:99.999','32:99','16:100,32:bogus']) {
    assert.equal(resolutionPolicy(bad), null)
    assert.match(resolutionContext(bad, 'test'), /配置无效/)
  }
})

test('edit, validate, lock and reset UV preferences through the shared config form', async () => {
  const value = { modelStyle: '精细方块' }
  let writable = true, accept = true
  const form = {
    getSnapshot: () => ({ status: 'ready', writable, value }),
    async set(key, next) { if (accept) value[key] = next; return true },
  }
  const { resolution, calls } = await mount(null, form)
  const field = (i, col) => resolution().children[2 + i].children[col].children[0].props
  const change = (i, col, value) => field(i, col).onChange({ target: { value } })
  const action = i => resolution().children.at(-2).children[i].props
  const message = () => resolution().children.at(-1).children[0]
  assert.equal([0,1,2,3].map(i => `${field(i,0).value}:${field(i,1).value}`).join(','), defaultResolution)
  change(2,1,'7.500')
  assert.match(message(), /两位小数/)
  assert.equal(action(1).disabled, false)
  action(1).onClick()
  assert.equal(field(2,1).value, '7.5')
  action(0).onClick()
  assert.equal(field(4,0).autoFocus, true)
  change(4,0,'32'); change(4,1,'15')
  assert.equal(field(4,0)['aria-invalid'], true)
  assert.match(message(), /重复/)
  change(4,0,'24')
  assert.match(message(), /115%/)
  assert.ok(action(2).disabled)
  change(0,1,'65')
  accept = false
  await action(2).onClick()
  assert.match(message(), /未能保存/)
  assert.equal(field(4,0).value,'24')
  accept = true
  const pending = action(2).onClick()
  assert.ok(field(0,0).disabled)
  await pending
  assert.equal(value.modelResolution, '16:65,24:15,32:10,64:7.5,128:2.5')
  change(0,1,'100'); change(1,1,'100')
  assert.ok(action(2).disabled)
  change(1,1,'15')
  await action(2).onClick()
  assert.match(message(), /仅使用 16x/)
  assert.equal(resolution().children[2].children[3].children[0], '独占')
  assert.equal(resolution().children[3].children[3].children[0], '暂停')
  assert.deepEqual(resolutionPolicy(value.modelResolution).nodes, [{ x:16, percent:100 }])
  const locked = resolutionContext(value.modelResolution, 'test')
  assert.match(locked, /硬锁定为 16x.*--expect-x 16/)
  assert.doesNotMatch(locked, /24x|32x|128x|中间值/)
  resolution().children[3].children[2].props.onClick()
  assert.equal(field(1,0).value, '32')
  action(1).onClick()
  await action(2).onClick()
  assert.equal(value.modelResolution, defaultResolution)
  assert.equal(value.modelStyle, '精细方块')
  writable = false
  assert.ok(field(0,0).disabled && action(0).disabled && action(2).disabled)
  assert.deepEqual(calls, [])
})

test('UV switch defaults on, saves separately and preserves locked nodes and drafts', async () => {
  const value = { modelResolution: '24:100,48:5', modelStyle: '精细方块' }
  let writable = true, accept = true
  const form = {
    getSnapshot: () => ({ status: 'ready', writable, value }),
    async set(key, next) {
      assert.equal(key, 'modelResolutionEnabled')
      if (accept) value[key] = next
      return accept
    },
  }
  const { resolution } = await mount(null, form)
  const toggle = view => view().children[0].children[0].children[1].children[0].props
  assert.equal(toggle(resolution).checked, true)
  assert.match(resolution().children.at(-1).children[0], /仅使用 24x/)
  resolution().children[2].children[0].children[0].props.onChange({ target: { value: '36' } })
  const pending = toggle(resolution).onChange()
  assert.ok(toggle(resolution).disabled)
  await pending
  assert.equal(toggle(resolution)['aria-checked'], false)
  assert.equal(resolution().children.length, 2)
  assert.match(resolution().children[1].children[0], /不应用/)
  assert.match(resolution().children[1].children[1], /不会保存草稿/)
  assert.deepEqual(value, { modelResolution: '24:100,48:5', modelStyle: '精细方块', modelResolutionEnabled: false })
  const reopened = (await mount(null, form)).resolution
  assert.equal(toggle(reopened).checked, false)
  accept = false
  await toggle(resolution).onChange()
  assert.equal(toggle(resolution).checked, false)
  assert.equal(resolution().children[0].children.at(-1).props.role, 'alert')
  accept = true
  await toggle(resolution).onChange()
  assert.match(resolution().children.at(-1).children[0], /未保存.*36x/)
  assert.match(reopened().children.at(-1).children[0], /仅使用 24x/)
  writable = false
  assert.ok(toggle(resolution).disabled)
})

test('delivery gate defaults on and confirms volatile profile changes through both settings entries', async () => {
  const value = { modelResolutionEnabled: false, codeStyle: '模块分层' }
  let writable = true
  const writes = []
  const form = {
    getSnapshot: () => ({ status: 'ready', writable, value }),
    async set(key, next) { writes.push([key, next]); value[key] = next; return true },
  }
  const { render, calls } = await mount(null, form)
  const header = view => {
    const node = view().children.find(c => c.type.name === 'ReviewGateSettings')
    const group = node.type(node.props)
    assert.match(group.children[1].children[0], /关闭后不拦截.*按需/)
    return group.children[0]
  }
  const toggle = (view = render) => header(view).children[0].children[1].children[0].props
  assert.equal(toggle().checked, true)
  assert.equal(toggle()['aria-label'], '交付审查门禁')
  const pending = toggle().onChange()
  assert.equal(toggle().disabled, true)
  await pending
  assert.equal(toggle()['aria-checked'], false)
  const reopened = (await mount(null, form)).render
  assert.equal(toggle(reopened).checked, false)
  const save = form.set
  for (const failure of [async () => true, async () => false, async () => { throw new Error('rejected') }]) {
    form.set = failure
    await toggle().onChange()
    assert.equal(toggle().checked, false)
    assert.equal(header(render).children.at(-1).props.role, 'alert')
  }
  form.set = save
  await toggle().onChange()
  assert.equal(toggle(reopened).checked, true)
  writable = false
  assert.equal(toggle().disabled, true)
  await toggle().onChange()
  assert.deepEqual(writes, [['reviewGateEnabled', false], ['reviewGateEnabled', true]])
  assert.deepEqual(value, { modelResolutionEnabled: false, codeStyle: '模块分层', reviewGateEnabled: true })
  assert.deepEqual(calls, [])
})

test('missing, denied or outdated MCP does not expose a memory field', async () => {
  for (const reply of [() => { throw new Error('absent') }, () => ({ ok: false }), () => ({ ok: true, value: {} })]) {
    assert.equal((await mount(reply)).render(), null)
  }
})

test('only explicit save writes a bounded integer and verifies the response', async () => {
  const { render, calls } = await mount(({ guiMemoryTokens = 20000 }) => ({ ok: true, value: { guiMemoryTokens } }))
  const controls = () => render().children[2].children
  assert.equal(controls()[0].props.value, '20000')
  const submit = () => render().props.onSubmit({ preventDefault() {} })
  for (const value of ['511', '20001', '512.5', '']) {
    controls()[0].props.onChange({ target: { value } })
    await submit()
    assert.equal(controls()[1].props.disabled, true)
  }
  controls()[0].props.onChange({ target: { value: '512' } })
  assert.deepEqual(calls, [{}])
  const pending = submit()
  assert.equal(controls()[0].props.disabled, true)
  await pending
  assert.deepEqual(calls, [{}, { guiMemoryTokens: 512 }])
  assert.equal(controls()[2].children[0], '已保存')
})

test('a rejected or stale save preserves the draft', async () => {
  const { render } = await mount(() => ({ ok: true, value: { guiMemoryTokens: 20000 } }))
  render().children[2].children[0].props.onChange({ target: { value: '1024' } })
  await render().props.onSubmit({ preventDefault() {} })
  const [input, button, message] = render().children[2].children
  assert.equal(input.props.value, '1024')
  assert.equal(button.props.disabled, false)
  assert.equal(message.props.role, 'alert')
})
