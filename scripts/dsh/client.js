window.__ModuleLoader__.load({
  id: '@local/minecraft-modding-context',
  factory(require) {
    const bundle = '@local/minecraft-modding-context'
    const { createElement: h, useEffect, useState, useSyncExternalStore } = require('react')
    const valid = n => Number.isInteger(n) && n >= 512 && n <= 20000
    const control = { minHeight: 34, padding: '6px 12px', font: 'inherit', color: 'inherit',
      background: 'transparent', border: '1px solid color-mix(in srgb,currentColor 25%,transparent)', borderRadius: 8 }

    function StyleSettings({ host }) {
      const form = host.form
      const state = useSyncExternalStore(fn => form.subscribe(fn), () => form.getSnapshot())
      const [status, setStatus] = useState('')
      const zh = host.zh()
      const t = (cn, en) => zh ? cn : en
      if (state.status === 'loading') return null
      if (state.status !== 'ready') return h('div', { role: 'alert' }, t('风格设置不可用，请检查插件是否启用', 'Style settings unavailable. Check that the plugin is enabled.'))
      const save = async (key, value) => {
        setStatus('saving')
        try {
          const ok = await form.set(key, value)
          setStatus(ok && form.getSnapshot().value?.[key] === value ? 'saved' : 'error')
        } catch { setStatus('error') }
      }
      const field = (key, label, options) => h('label', { style: { display: 'grid', gap: 6, minWidth: 0 } }, label,
        h('select', { value: state.value[key], disabled: !state.writable || status === 'saving',
          style: { ...control, minWidth: 0, width: '100%', backgroundColor: 'Canvas', color: 'CanvasText' },
          onChange: e => save(key, e.target.value) },
        ...[['自动', 'Auto'], ...options].map(([value, en]) => h('option', { key: value, value }, t(value, en)))))
      return h('section', { style: { display: 'grid', gap: 12, minWidth: 0, paddingBlock: 16 } },
        h('div', { style: { color: 'var(--dsw-alias-label-secondary)', fontSize: 13 } },
          t('选择后自动保存到当前配置档。自动模式按用途和项目选择，本次明确要求优先。', 'Changes save to this profile. Auto follows the task and project. Explicit requests take priority.')),
        field('pixelStyle', t('像素画画风', 'Pixel art'), [['原版校准', 'Vanilla'], ['偏像素', 'Bold pixels'], ['偏写实', 'Natural materials'], ['卡通色块', 'Cartoon'], ['复古限色', 'Retro palette']]),
        field('modelStyle', t('建模风格', 'Modeling'), [['原版方块', 'Vanilla cuboids'], ['精细方块', 'Detailed cuboids'], ['结构写实', 'Realistic structure'], ['夸张造型', 'Exaggerated shapes']]),
        field('codeStyle', t('代码风格', 'Code'), [['跟随项目', 'Match project'], ['简洁直写', 'Direct'], ['数据驱动', 'Data-driven'], ['模块分层', 'Modular']]),
        h('span', { role: status === 'error' ? 'alert' : 'status', style: { minHeight: '1.5em', fontSize: 13 } },
          !state.writable ? t('当前配置档只读', 'Read-only profile') : status === 'error' ? t('未能确认保存，请重新选择', 'Save not confirmed. Select again.')
            : status === 'saving' ? t('正在保存…', 'Saving…') : status === 'saved' ? t('已保存', 'Saved') : ''))
    }

    function MemorySettings({ host }) {
      const [saved, setSaved] = useState(null)
      const [text, setText] = useState('')
      const [status, setStatus] = useState('')
      const zh = host.zh()
      const t = (cn, en) => zh ? cn : en
      useEffect(() => {
        let active = true
        host.settings({}).then(value => {
          if (!active || !valid(value)) return
          setSaved(value)
          setText(String(value))
        }).catch(() => {})
        return () => { active = false }
      }, [host])
      if (saved === null) return null
      const n = Number(text)
      const saving = status === 'saving'
      const disabled = saving || n === saved || !valid(n)
      const save = async event => {
        event.preventDefault()
        if (disabled) return
        setStatus('saving')
        try {
          const value = await host.settings({ guiMemoryTokens: n })
          if (value !== n) throw new Error()
          setSaved(value)
          setStatus('saved')
        } catch { setStatus('error') }
      }
      const error = !valid(n) ? t('请输入 512 到 20000 之间的整数。', 'Enter an integer from 512 to 20000.')
        : status === 'error' ? t('保存未确认，请检查 Minecraft MCP 连接后重试。', 'Could not confirm the save. Check the Minecraft MCP connection and retry.') : ''
      return h('form', { onSubmit: save, style: { display: 'grid', gap: 8, minWidth: 0, paddingBlock: 16 } },
        h('label', { htmlFor: 'mc-guide-memory', style: { fontWeight: 500 } }, t('GUI 长期记忆上限', 'GUI long-term memory limit')),
        h('div', { id: 'mc-guide-memory-hint', style: { color: 'var(--dsw-alias-label-secondary)', fontSize: 13 } },
          t('设置 Minecraft MCP 界面操作记忆的 token 预算。范围 512–20000，默认 20000。', 'Token budget for Minecraft MCP interface memory. Range 512–20000, default 20000.')),
        h('div', { style: { display: 'flex', flexWrap: 'wrap', gap: 10, alignItems: 'center' } },
          h('input', { id: 'mc-guide-memory', type: 'number', min: 512, max: 20000, step: 1, value: text, disabled: saving,
            'aria-invalid': !valid(n), 'aria-describedby': 'mc-guide-memory-hint', style: { ...control, width: 124, maxWidth: '100%', boxSizing: 'border-box' },
            onChange: e => { setText(e.target.value); setStatus('') } }),
          h('button', { type: 'submit', disabled, style: { ...control, opacity: disabled ? 0.55 : 1, cursor: disabled ? 'default' : 'pointer' } },
            saving ? t('正在保存…', 'Saving…') : t('保存', 'Save')),
          h('span', { role: error ? 'alert' : 'status', style: { fontSize: 13 } }, error || (status === 'saved' ? t('已保存', 'Saved') : ''))))
    }

    function Settings(props) {
      return h('div', null, h(StyleSettings, props), h(MemorySettings, props))
    }

    return {
      inject: ['slots', 'connection', 'configForms'],
      apply(ctx) {
        const host = {
          form: ctx.configForms.get(bundle.split('/').pop()),
          zh: () => (ctx.get('locale')?.getLocale().active ?? 'zh').startsWith('zh'),
          async settings(args) {
            const reply = await ctx.connection.rpc.call('/minecraft-mcp', 'pairing_settings', args)
            return reply?.ok ? reply.value?.guiMemoryTokens : undefined
          },
        }
        const inject = () => ({ host })
        const panel = 'modding-guide'
        ctx.slots.inject('plugins.bundle.config', () => ctx.slots.register({
          name: 'plugins.bundle.config', key: bundle, inject,
        }, Settings))
        ctx.slots.inject('main', () => ctx.slots.register({
          name: 'main', key: panel, inject,
        }, props => h('div', { style: { height: '100%', width: '100%', overflow: 'auto', minWidth: 0 } },
          h('div', { style: { maxWidth: 680, marginInline: 'auto', padding: '48px clamp(16px, 5vw, 40px)' } },
            h('h1', { style: { fontSize: 22, fontWeight: 500, margin: 0 } }, host.zh() ? 'Modding Guide 设置' : 'Modding Guide settings'),
            h(Settings, props)))))
        ctx.slots.inject('sidebar.panellist', () => ctx.slots.register({
          name: 'sidebar.panellist', id: panel, label: 'Modding Guide', order: 32,
        }, ({ size }) => h('svg', { width: size, height: size, viewBox: '4 4 28 28', fill: 'currentColor', 'aria-hidden': true },
          h('path', { d: 'M18 6 29 12 18 18 7 12Z M7 13.5 17.3 19v11L7 24.5Z M29 13.5 18.7 19v11L29 24.5Z' }))))
      },
    }
  },
})
