import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { runInNewContext } from 'node:vm'
import { styleContext } from '../styles.js'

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
  if (form) return { render, calls }
  assert.equal(render(), null)
  init()
  await new Promise(resolve => setImmediate(resolve))
  return { render, calls }
}

test('style selections reach the host independently of Minecraft MCP', async () => {
  const value = { pixelStyle: '自动', modelStyle: '自动', codeStyle: '自动' }
  const form = {
    getSnapshot: () => ({ status: 'ready', writable: true, value }),
    async set(key, next) { value[key] = next; return true },
  }
  const { render, calls } = await mount(null, form)
  for (const [i, key] of Object.keys(value).entries()) {
    const select = render().children[i + 1].children[1]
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
