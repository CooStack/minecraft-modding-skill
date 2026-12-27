window.__ModuleLoader__.load({
  id: '@local/minecraft-modding-context',
  factory(require) {
    const bundle = '@local/minecraft-modding-context'
    const { createElement: h, useEffect, useState, useSyncExternalStore } = require('react')
    const valid = n => Number.isInteger(n) && n >= 512 && n <= 20000
    const control = { minHeight: 34, padding: '6px 12px', font: 'inherit', color: 'inherit',
      background: 'transparent', border: '1px solid color-mix(in srgb,currentColor 25%,transparent)', borderRadius: 8 }
    const defaults = '16:80,32:10,64:7.5,128:2.5'
    const rowStyle = { display: 'flex', flexWrap: 'wrap', alignItems: 'center', gap: 8 }
    const hint = { fontSize: 13, color: 'var(--dsw-alias-label-secondary)' }

    function RejectionNotice({ code, children, host }) {
      if (!code?.startsWith('【Minecraft Guide】交付未通过：')) return children
      return h('details', { style: { minWidth: 0 } },
        h('summary', { style: { ...hint, display: 'list-item', listStylePosition: 'inside',
          cursor: 'pointer', fontWeight: 500, lineHeight: '24px' } }, host.zh() ? '交付驳回' : 'Delivery rejected'),
        h('div', { style: { whiteSpace: 'pre-wrap', overflowWrap: 'anywhere', marginBlockStart: 4 } }, code))
    }

    function useSwitchHeader(key, title, enabled, disabled, save, t) {
      const [toggleStatus, setToggleStatus] = useState('')
      const toggle = async () => {
        if (disabled) return
        setToggleStatus('saving')
        setToggleStatus(await save(key, !enabled) ? '' : 'error')
      }
      return h('div', null,
        h('div', { style: { ...rowStyle, justifyContent: 'space-between' } }, title,
          h('label', { style: { ...rowStyle, cursor: disabled ? 'default' : 'pointer' } },
            h('input', { type: 'checkbox', role: 'switch', 'aria-label': title, 'aria-checked': enabled,
              checked: enabled, disabled, onChange: toggle, style: { margin: 0, width: 16, height: 16 } }),
            h('span', { role: 'status' }, toggleStatus === 'saving' ? t('保存中…', 'Saving…')
              : enabled ? t('已开启', 'On') : t('已关闭', 'Off')))),
        toggleStatus === 'error' && h('div', { role: 'alert' }, t('未能确认开关状态，请重试', 'Could not confirm the change. Try again.')))
    }

    function ReviewGateSettings({ enabled, disabled, save, t }) {
      const title = t('交付审查门禁', 'Delivery review gate')
      const header = useSwitchHeader('reviewGateEnabled', title, enabled, disabled, save, t)
      return h('div', { role: 'group', 'aria-label': title, style: { display: 'grid', gap: 8, minWidth: 0 } }, header,
        h('div', { style: hint }, t('开启时，未通过交付审查会拦截最终回复。关闭后不拦截，智能体可按需使用审查脚本。',
          'When on, final replies are blocked until the delivery review passes. When off, replies are not blocked and the agent can use review scripts as needed.')))
    }

    function ResolutionSettings({ enabled, saved = defaults, disabled, save, t }) {
      const [draft, setDraft] = useState(null)
      const [status, setStatus] = useState('')
      const title = t('分辨率偏向 · 模型 UV', 'Resolution preferences · Model UVs')
      const header = useSwitchHeader('modelResolutionEnabled', title, enabled, disabled, save, t)
      const group = { role: 'group', 'aria-label': title, style: { display: 'grid', gap: 8, minWidth: 0 } }
      if (!enabled) return h('div', group, header, h('div', { style: hint },
        t('关闭时不应用分辨率偏向或锁定。重新开启后沿用已保存的节点和比例。', 'Preferences and locks are inactive. Turning this back on restores saved nodes and weights.'),
        draft !== null && t(' 切换开关不会保存草稿。', ' Toggling does not save your draft.')))
      const rows = draft ?? (typeof saved === 'string' ? saved : '').split(',').map(token => token.split(':'))
      const edit = next => { setDraft(next); setStatus('') }
      const values = rows.map(([x, p]) => [Number(x), Number(p)])
      const locks = values.filter(([, p]) => p === 100)
      const total = values.reduce((sum, [, p]) => sum + Math.round(p * 100), 0) / 100
      const errors = values.map(([x, p], i) => [
        !Number.isInteger(x) || x < 16 || x > 128 ? t('分辨率须为 16–128 之间的整数', 'Enter a whole number from 16 to 128.')
          : values.findIndex(([other]) => other === x) !== i ? t('分辨率不能重复', 'Use each resolution only once.') : '',
        rows[i].length !== 2 || !/^\d{1,3}(?:\.\d{1,2})?$/.test(rows[i][1]) || p <= 0 || p > 100
          ? t('比例须为 0.01%–100%，最多两位小数', 'Enter 0.01–100% with up to two decimal places.')
          : locks.length > 1 && p === 100 ? t('只能锁定一个节点', 'Only one node can be locked.') : '',
      ])
      const invalid = errors.findIndex(pair => pair.some(Boolean))
      const error = invalid >= 0 ? t(`节点 ${invalid + 1}：`, `Node ${invalid + 1}: `) + errors[invalid].find(Boolean)
        : !locks.length && total !== 100 ? t(`当前合计 ${total}%，请调整至 100%`, `Total: ${total}%. Adjust to 100%.`) : ''
      const encoded = values.sort(([a], [b]) => a - b).map(row => row.join(':')).join(',')
      const button = (label, onClick, off, aria) => h('button', { type: 'button', onClick, disabled: disabled || off,
        'aria-label': aria, style: { ...control, opacity: disabled || off ? 0.55 : 1, cursor: disabled || off ? 'default' : 'pointer' } }, label)
      const field = (i, col, label, min, max, step, unit) => h('label', { style: { ...rowStyle, gap: 4 } },
        h('input', { type: 'number', value: rows[i][col] ?? '', min, max, step, disabled,
          autoFocus: col === 0 && rows[i][0] === '' && draft !== null, 'aria-invalid': !!errors[i][col],
          'aria-label': `${label} ${i + 1}`, style: { ...control, width: 88, paddingInline: 8, boxSizing: 'border-box' },
          onChange: e => edit(rows.map((row, j) => j !== i ? row : col ? [row[0], e.target.value] : [e.target.value, row[1]])) }), unit)
      const submit = async () => {
        if (disabled || error || encoded === saved) return
        setStatus('saving')
        if (await save('modelResolution', encoded)) { setDraft(null); setStatus('saved') }
        else setStatus('error')
      }
      return h('div', group, header,
        h('div', { style: hint }, t('16x 表示每格 16 个纹素，不限制整张贴图尺寸。比例决定工作区首选档，相近时优先选节点。单项 100% 时只允许该档。',
          '16x means 16 texels per block, not the atlas size. Weights set the workspace preference. Nearby values favor exact nodes. Set one to 100% to lock it.')),
        ...rows.map((row, i) => h('div', { key: i, style: rowStyle },
          field(i, 0, t('分辨率', 'Resolution'), 16, 128, 1, 'x'),
          field(i, 1, t('首选比例', 'Share'), 0.01, 100, 0.01, '%'),
          button(t('移除', 'Remove'), () => edit(rows.filter((_, j) => i !== j)), rows.length === 1, t(`移除节点 ${i + 1}`, `Remove node ${i + 1}`)),
          !error && locks.length === 1 && h('span', { style: hint }, +row[1] === 100 ? t('独占', 'Exclusive') : t('暂停', 'Paused')))),
        h('div', { style: rowStyle },
          button(t('添加节点', 'Add node'), () => edit([...rows, ['', '']]), rows.length >= 128 - 16 + 1),
          button(t('恢复默认', 'Reset'), () => edit(defaults.split(',').map(token => token.split(':'))), !error && encoded === defaults),
          button(t('保存偏向', 'Save preferences'), submit, !!error || encoded === saved)),
        h('div', { role: error || status === 'error' ? 'alert' : 'status', style: { fontSize: 13 } },
          error || (status === 'error' ? t('未能保存，请重试', 'Save failed. Try again.')
            : status === 'saving' ? t('正在保存…', 'Saving…')
            : (encoded !== saved ? t('未保存 · ', 'Unsaved · ') : status === 'saved' ? t('已保存 · ', 'Saved · ') : '') +
              (locks.length ? t(`仅使用 ${locks[0][0]}x，其他节点暂停`, `Only ${locks[0][0]}x. Other nodes are paused.`)
                : t('合计 100% · 可选 16x–128x 之间的值', 'Total: 100% · Intermediate values from 16x to 128x allowed.')))))
    }

    function StyleSettings({ host }) {
      const form = host.form
      const state = useSyncExternalStore(fn => form.subscribe(fn), () => form.getSnapshot())
      const [status, setStatus] = useState('')
      const zh = host.zh()
      const t = (cn, en) => zh ? cn : en
      if (state.status === 'loading') return null
      if (state.status !== 'ready') return h('div', { role: 'alert' }, t('风格设置不可用，请检查插件是否启用', 'Style settings unavailable. Check that the plugin is enabled.'))
      const save = async (key, value) => {
        const localStatus = key === 'modelResolution' || key === 'modelResolutionEnabled' || key === 'reviewGateEnabled'
        setStatus(localStatus ? 'pending' : 'saving')
        try {
          const ok = await form.set(key, value)
          const confirmed = ok && form.getSnapshot().value?.[key] === value
          setStatus(localStatus ? '' : confirmed ? 'saved' : 'error')
          return confirmed
        } catch { setStatus(localStatus ? '' : 'error'); return false }
      }
      const disabled = !state.writable || status === 'saving' || status === 'pending'
      const field = (key, label, options) => h('label', { style: { display: 'grid', gap: 6, minWidth: 0 } }, label,
        h('select', { value: state.value[key], disabled,
          style: { ...control, minWidth: 0, width: '100%', backgroundColor: 'Canvas', color: 'CanvasText' },
          onChange: e => save(key, e.target.value) },
        ...[['自动', 'Auto'], ...options].map(([value, en]) => h('option', { key: value, value }, t(value, en)))))
      return h('section', { style: { display: 'grid', gap: 12, minWidth: 0, paddingBlock: 16 } },
        h('div', { style: { color: 'var(--dsw-alias-label-secondary)', fontSize: 13 } },
          t('下拉选项和开关自动保存到当前配置档。自动模式按用途和项目选择。', 'Dropdowns and switches save automatically to this profile. Auto follows the task and project.')),
        field('pixelStyle', t('像素画画风', 'Pixel art'), [['原版校准', 'Vanilla'], ['偏像素', 'Bold pixels'], ['偏写实', 'Natural materials'], ['卡通色块', 'Cartoon'], ['复古限色', 'Retro palette']]),
        field('modelStyle', t('建模风格', 'Modeling'), [['原版方块', 'Vanilla cuboids'], ['精细方块', 'Detailed cuboids'], ['结构写实', 'Realistic structure'], ['夸张造型', 'Exaggerated shapes']]),
        h(ResolutionSettings, { enabled: state.value.modelResolutionEnabled !== false, saved: state.value.modelResolution ?? defaults, disabled, save, t }),
        field('codeStyle', t('代码风格', 'Code'), [['跟随项目', 'Match project'], ['简洁直写', 'Direct'], ['数据驱动', 'Data-driven'], ['模块分层', 'Modular']]),
        h(ReviewGateSettings, { enabled: state.value.reviewGateEnabled !== false, disabled, save, t }),
        h('span', { role: status === 'error' ? 'alert' : 'status', style: { minHeight: '1.5em', fontSize: 13 } },
          !state.writable ? t('当前配置档只读', 'Read-only profile') : status === 'error' ? t('未能确认保存，请重新选择', 'Save not confirmed. Select again.')
            : status === 'saving' ? t('正在保存下拉选项…', 'Saving selection…') : status === 'saved' ? t('下拉选项已保存', 'Selection saved') : ''))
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
        ctx.slots.inject('conversation.chat.markdown.fence', () => ctx.slots.register({
          name: 'conversation.chat.markdown.fence', key: 'minecraft-guide-rejection', id: `${bundle}/rejection`, inject,
        }, RejectionNotice))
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
