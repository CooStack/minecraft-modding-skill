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
    // 整条回执跟随宿主的次级字号，按钮外的常驻提醒也不继承聊天正文样式。
    const toolRow = {
      minWidth: 0, overflowWrap: 'anywhere', color: hint.color, fontWeight: 400,
      fontSize: 'var(--dsh-content-font-size-secondary, 13px)',
      lineHeight: 'calc(24px + var(--dsh-content-font-delta-secondary, 0px))',
    }
    // 沿用文件预览的代码卡片样式，长路径和报告正文仍可直接折行阅读。
    const toolPreview = {
      marginBlock: 4, marginInlineStart: 4, padding: '12px 22px', borderRadius: 'var(--dsw-radius-lg, 16px)',
      background: 'var(--dsw-alias-markdown-code-block, var(--dsw-alias-bg-layer-1))',
      color: 'var(--dsw-alias-label-primary)', font: 'var(--dsw-font-markdown-code-block, 12px/1.6 var(--ds-font-family-code, monospace))',
      whiteSpace: 'pre-wrap', overflowWrap: 'anywhere',
    }

    function RejectionNotice({ code, children, host }) {
      if (!code?.startsWith('【Minecraft Guide】交付未通过：')) return children
      return h('details', { style: toolRow },
        h('summary', { style: { display: 'list-item', listStylePosition: 'inside', cursor: 'pointer', font: 'inherit', color: 'inherit' } },
          host.zh() ? '交付驳回' : 'Delivery rejected'),
        h('div', { style: toolPreview }, code))
    }

    // 同一个动作可能是预览、执行或部分完成。不同结果不能共用一个成功摘要。
    const actions = {
      list:['查看资产','List assets'], search:['查找资产','Search assets'], read:['读取资产','Read asset'],
      inspect:['查看资产详情','Inspect asset'], locate:['定位文件','Locate file'], dependencies:['查看依赖','View dependencies'],
      history:['查看历史','View history'], status:['查看工作单','View work orders'], plan:['核对提交计划','Review publication plan'],
      scan:['扫描资产','Scan assets'], create:['创建资产','Create asset'], checkout:['签出编辑','Check out asset'],
      renew:['续期','Renew checkout'], delegate:['委派编辑','Delegate editing'], native:['关联原生工程','Link native project'],
      track:['跟踪文件','Track files'], scratch:['登记文件','Register files'], commit:['发布资产','Publish assets'],
      release:['结束编辑','End editing'], recover:['恢复工作单','Recover work order'], cleanup:['回收资产','Clean up assets'],
      repair:['修复索引','Repair index'], archive:['归档资产','Archive asset'], restore:['恢复归档','Restore asset'],
      pin:['固定版本','Pin version'], link:['关联工作稿','Link draft'], unlink:['解除工作稿关联','Unlink draft'],
      rename:['重命名资产','Rename asset'],
    }
    const variants = {
      register:['登记已有资产','Register existing asset'], finish:['核销文件','Verify tracked files'],
      park:['已挂起，工作稿已保留','Draft parked and retained'], released:['已释放工作单','Released checkout'],
      unpin:['取消固定版本','Unpin version'], preview:['回收预览','Preview cleanup'], cleaned:['已回收资产','Cleaned up assets'],
      partial:['仅接入贴图，整单未核销','Textures only · verification pending'], noRecovery:['没有待恢复的发布事务','Nothing to recover'],
      recovered:['已恢复发布事务','Recovered publication'], choose:['请选择要读取的文件','Select a file to read'],
      disk:['读取磁盘现状','Read from disk'], historyRead:['读取历史版','Read archived version'], workRead:['读取未发布工作稿','Read unpublished draft'],
    }
    const kinds = { creation:['创作文件','creation'], evidence:['验收证据','evidence'], preview:['预览文件','preview'],
      test:['测试文件','test'], cache:['缓存文件','cache'] }
    const basename = value => typeof value === 'string' ? value.split(/[\\/]/).pop() : ''
    const readableName = (...values) => values.map(basename).find(v => v?.trim() &&
      !/^(?:[aw]-[\da-f]+|[\da-f]{8}(?:-[\da-f]{4}){3}-[\da-f]{12})$/i.test(v))

    // 历史 JSON 不直接回显，只投影公开字段。当前回执只读第一段，编辑凭证另存于第二段。
    function legacyText(v,action) {
      const lines = []
      if (action === 'native' && v.native) {
        lines.push(`已关联 · ${v.asset} · ${v.work}`, `原生工程：${v.native.tool} · ${v.native.project} · revision=${v.native.revision}`)
        if (Array.isArray(v.protectedNative) && v.protectedNative.length) lines.push(`受保护托管源：${v.protectedNative.join('、')}`)
        for (const [path,copy] of Object.entries(v.exportTargets ?? {})) if (typeof copy === 'string') lines.push(`可导出：${path} → ${copy}`)
      } else if (action === 'scratch') lines.push(['已登记',v.kind,v.path,v.work].filter(Boolean).join(' · '))
      else {
        const time = new Date(v.modified?.time * 1000)
        lines.push([v.name,v.id,Number.isInteger(v.version) && `v${v.version}`,v.status,v.work,
          Number.isFinite(+time) && time.toISOString()].filter(Boolean).join(' · '),v.path)
        for (const rows of [v.files,v.items]) if (Array.isArray(rows)) {
          for (const item of rows) lines.push([item?.name,item?.id,item?.path].filter(Boolean).join(' · '))
        }
      }
      return lines.filter(Boolean).join('\n')
    }

    function resultVariant(action,args,meta,text) {
      switch (action) {
        case 'create': if (args.register || meta.status === 'registered' || /^已登记 · /.test(text)) return 'register'; break
        case 'track': if (args.finish || /^已核销/.test(text)) return 'finish'; break
        case 'release': return args.park || meta.state === 'parked' || /^已挂起/.test(text) ? 'park' : 'released'
        case 'pin': if (args.keep === false || meta.keep === false || /^已取消固定|^keep：false/m.test(text)) return 'unpin'; break
        case 'cleanup': return args.apply || /^已回收/.test(text) ? 'cleaned' : 'preview'
        case 'commit': if (args.texturesOnly || meta.texturesOnly || /^仅贴图已接入|^texturesOnly：true/m.test(text)) return 'partial'; break
        case 'recover':
          if (/^没有待恢复|^recovered：false/m.test(text)) return 'noRecovery'
          if (/^已恢复发布事务|^recovered：true/m.test(text)) return 'recovered'
          break
        case 'read': {
          if (meta.selectPath || /^请选择文件：|^selectPath：true/m.test(text)) return 'choose'
          const view = meta.view || /^view：(\w+)/m.exec(text)?.[1]
          if (view === 'disk' || args.disk || text.includes(' · 磁盘现状 · ')) return 'disk'
          if (view === 'work' || args.work || text.includes(' · 工作稿（未发布） · ')) return 'workRead'
          if (view === 'history' || args.version != null || text.includes(' · 历史版 · ')) return 'historyRead'
          break
        }
      }
      return action
    }

    const receipts = new WeakMap()
    function receipt(block) {
      if (!receipts.has(block)) receipts.set(block,readReceipt(block))
      return receipts.get(block)
    }

    function readReceipt(block) {
      let text = block.content?.find(part => part.type === 'text')?.text || block.error?.reason || ''
      let meta = block.meta?.assetReceipt ?? {}
      let action = block.args?.text?.('action') || meta.action
      const failed = block.error?.code === 'interrupted' ? 'stopped' : block.isError || block.error ? 'failed' : ''
      if (/^\s*\{\s*(?:"|\})/.test(text)) {
        try {
          meta = JSON.parse(text)
          if (!action && meta.native?.project && meta.asset && meta.work) action = 'native'
          if (!action && meta.kind && meta.path && meta.work) action = 'scratch'
          text = legacyText(meta,action)
        } catch { if (!/^\{[^\n]*\} · [^\n]* · (?:基于 )?v\d+/.test(text)) return {failed,invalid:true} }
      }
      if (failed || !text) return {action,failed,text}
      const args = block.args?.value?.('args') ?? {}
      // 兼容添加展示元数据前的记录。只在回执头识别控制字段，读取的文件正文不参与分类。
      const header = text.split(/^── (?:正文|Base64)/m,1)[0]
      const field = key => new RegExp(`^${key}：(.+)$`,'m').exec(header)?.[1]
      const first = header.split('\n',1)[0]
      const scratch = /^已登记 · (\S+) · (.+) · (w-[^\s]+)$/m.exec(header)
      const native = /^已关联 · (\S+) · (\S+)\r?\n原生工程：(.+?) · (.+?) · revision=/m.exec(header)
      if (!action && native) action = 'native'
      if (!action && scratch) action = 'scratch'
      const marker = action === 'native' ? native : action === 'scratch' ? scratch : null
      const prefix = marker && header.slice(0,marker.index).trim()
      const warning = meta.warning || prefix || field('warning') || /^(?:主索引不可读|磁盘内容与本单记录不符|磁盘与登记版不同，读取|磁盘缺件，读取|发布事务尚未完成).*/.exec(header)?.[0]
      const notices = [warning,meta.cleanupWarning || field('cleanupWarning')].filter(v => v !== '无')
      if ((meta.interruptedPublication || field('interruptedPublication') === 'true') && !String(warning).includes('发布事务尚未完成')) notices.push('发布事务尚未完成')
      if (action === 'commit' && /^已发布 · /.test(first)) {
        notices.push(...header.split('\n').slice(1).filter(line => !/^(?:\S+ → v\d+$|受影响：|下一步：|仅贴图已接入)/.test(line)))
      }
      const notice = [...new Set(notices.filter(v => typeof v === 'string' && v))].join('\n')
      if (notice) {
        if (text.startsWith(notice+'\n')) text = text.slice(notice.length+1)
        else if (action !== 'read') text = text.split('\n').filter(line => !notices.includes(line) && !/^(?:warning|cleanupWarning)：|^interruptedPublication：true$/.test(line)).join('\n')
      }
      const work = meta.work || args.work || field('work') || marker?.[action === 'native' ? 2 : 3] || /(?:^| · )(w-[\w-]+)(?: · |$)/.exec(first)?.[1]
      const variant = resultVariant(action,args,meta,header)
      let name = readableName(meta.name,args.path,args.name,args.asset,args.query)
      let kind, tool
      if (action === 'scratch') {
        const raw = meta.kind || scratch?.[1] || field('kind') || args.kind
        kind = Object.keys(kinds).find(k => k === raw || kinds[k][0] === raw) || (raw === '证据' ? 'evidence' : raw === '预览' ? 'preview' : undefined)
        name = basename(meta.file || meta.path || scratch?.[2] || field('path') || args.path)
      } else if (action === 'native') {
        tool = native?.[3] || field('  tool') || args.native?.tool
        const project = native?.[4] || field('  project') || args.native?.project
        const board = tool === 'pixel_bench' && /[a-z]/i.test(project) && !/^(?:[a-z]+-)?[a-f\d]{8,}$/i.test(project) && project
        name = readableName(meta.name,basename(args.native?.source).replace(/\.(?:bbmodel|pixel\.json)$/i,''),args.asset,board)
      } else if (action === 'delegate') name = readableName(args.agent)
      else if (action === 'track') name = Array.isArray(args.paths) && args.paths.length === 1 ? basename(args.paths[0]) : ''
      else if (['inspect','locate','read','dependencies','rename','archive','restore','create','pin'].includes(action)) {
        const parts = first.split(' · ')
        const offset = /^(?:已登记|已创建|已固定|已取消固定|归档完成|恢复归档完成|重命名完成)$/.test(parts[0]) ? 1 : 0
        name = readableName(field('name'),meta.name,action === 'read' && args.path,!notice && parts.length>1 && parts[offset],name)
      }
      const total = meta.total ?? field('total') ?? /共 (\d+) 条/.exec(first)?.[1]
      const shown = /(?:^| · )(?:基于 )?v(\d+)(?: · |$)/.exec(first)?.[1]
      const version = action === 'pin' ? meta.pinnedVersion ?? field('pinnedVersion') ?? args.version ?? block.meta?.assetReceipt?.version ?? shown :
        meta.version ?? field('version') ?? shown
      const changed = variant === 'disk' && (meta.changed || field('changed') === 'true' || / · 与登记版不同$/m.test(header))
      const protectedFiles = meta.confirm || /^(?:需用户决定|待确认|动笔前需核对的托管源|受保护托管源|动笔前核对)：|^ *(?:protectedNative|protectedOverwrites|inPlaceEdits)：$/m.test(header)
      const attention = changed || protectedFiles || meta.needsRecovery || meta.unverified || /^持有者需先恢复|^存在临时联调引用|^(?:冲突|缺失|待核对外改) \d+ 项|^ *(?:needsRecovery|unverified|externalChange|overLimit)：true|^ *(?:conflicts|missing|external)：$|超过限额|尚无对应写入回执|正式件有外改|正式件缺失|磁盘缺件|磁盘与登记版不同|磁盘变化未归属本单/m.test(header)
      const group = Object.hasOwn(actions,action) && !notice && !attention && !['choose','partial'].includes(variant) &&
        (action !== 'native' || (tool && work)) && (action !== 'scratch' || (kind && name && work))
      const project = block.args?.text?.('project') || ''
      const published = Number.isInteger(meta.published) ? meta.published : meta.published && Object.keys(meta.published).length
      return {action,variant,group,work,name,text,kind,tool,notice,attention,changed,protectedFiles,total,version,published,project}
    }

    // 只沿当前会话的可见顺序看相邻项。顺序不变时，正在执行的节点仍可变成结果。
    const positions = new WeakMap()
    function receiptRun(chat, block, row) {
      if (!row.group || block.parentCallId || !chat?.order) return [row]
      let index = positions.get(chat.order)
      if (!index) {
        index = new Map()
        chat.order.forEach((key,i) => {
          const node = chat.nodes.get(key)
          if (node?.kind === 'tool-call') index.set(node.data.root.callId,i)
        })
        positions.set(chat.order,index)
      }
      const i = index.get(block.callId)
      const current = i == null ? null : chat.nodes.get(chat.order[i])
      const turn = current?.location?.turn?.turn
      if (turn == null || current.data.root !== block) return [row]
      const adjacent = j => {
        const node = chat.order[j] != null && chat.nodes.get(chat.order[j])
        if (node?.kind !== 'tool-call' || node.location?.turn?.turn !== turn) return
        const other = node.data.root
        if (other.kind !== 'tool-result' || other.name !== 'asset_manager') return
        const next = receipt(other)
        if (next.group && next.variant === row.variant && next.work === row.work && (row.work || next.project === row.project)) return next
      }
      if (adjacent(i-1)) return []
      const rows = [row]
      for (let j = i+1, next; (next = adjacent(j)); j++) rows.push(next)
      return rows
    }

    function summary(rows,zh) {
      const [row] = rows, n = rows.length, lang = zh ? 0 : 1
      const label = variants[row.variant]?.[lang] || actions[row.action]?.[lang] || (zh ? '项目资产' : 'Project assets')
      if (row.running) return [zh ? `正在处理 · ${label}` : `Working · ${label}`]
      if (row.failed) {
        const status = row.failed === 'stopped' ? (zh ? '已停止' : 'Stopped') : (zh ? '操作失败' : 'Failed')
        return [status,label,row.text?.split('\n',1)[0]]
      }
      if (row.invalid) return [zh ? '旧版回执不完整' : 'Incomplete legacy receipt']
      if (row.action === 'scratch' && row.kind) {
        if (n === 1) return [zh ? `已登记${kinds[row.kind][0]}` : `Registered ${kinds[row.kind][1]} file`,row.name]
        const counts = new Map()
        for (const {kind} of rows) counts.set(kind,(counts.get(kind) || 0)+1)
        const parts = Array.from(counts,([kind,count]) => `${count} ${zh ? '个' : ''}${kinds[kind][lang]}`)
        return [zh ? `已登记 ${n} 个文件` : `Registered ${n} files`,parts.join(zh ? '、' : ', ')]
      }
      if (row.action === 'native' && row.tool) {
        if (n > 1) return [zh ? `已完成 ${n} 次工程关联` : `Linked projects ${n} times`]
        const type = row.tool === 'blockbench' ? 'Blockbench' : row.tool === 'pixel_bench' ? (zh ? '像素画板' : 'Pixel Bench') : (zh ? '原生' : 'native')
        return [zh ? `已关联${type === 'Blockbench' ? ' Blockbench ' : type}工程` : `Linked ${type} project`,row.name]
      }
      if (n > 1) return [zh ? `${label} · ${n} 次` : `${label} ×${n}`]
      const info = [row.name || basename(row.project)]
      if (row.total != null) info.push(zh ? `${row.total} 条` : `${row.total} results`)
      if (row.version != null && row.variant !== 'disk') info.push(row.variant === 'workRead' ? `${zh ? '基于' : 'based on'} v${row.version}` : `v${row.version}`)
      if (row.published != null) info.push(zh ? `${row.published} 项` : `${row.published} items`)
      return [label,info.filter(Boolean).join(' · ')]
    }

    function glyph(action) {
      if (['native','link','unlink'].includes(action)) return 'M10 14l4-4 M8 12l-2 2a4 4 0 0 0 6 6l3-3a4 4 0 0 0 0-6 M16 12l2-2a4 4 0 0 0-6-6L9 7a4 4 0 0 0 0 6'
      if (['search','scan','inspect','locate'].includes(action)) return 'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6'
      if (['commit','checkout','archive','restore','release'].includes(action)) return 'M3 7l9-4 9 4v10l-9 4-9-4z M3 7l9 4 9-4 M12 11v10'
      return 'M5 3h10l4 4v14H5z M14 3v5h5 M8 12h8 M8 16h5'
    }
    const icon = (size,d) => h('svg', { width:size, height:size, viewBox:'0 0 24 24', fill:'none', stroke:'currentColor',
      strokeWidth:1.6, strokeLinecap:'round', strokeLinejoin:'round', 'aria-hidden':true, style:{flexShrink:0} }, h('path',{d}))

    function AssetReceipt({ block, phase, useDisclosure, useChat, host }) {
      const {expanded,toggle} = useDisclosure(), zh = host.zh()
      const row = phase === 'result' ? receipt(block) : {running:true,action:block.args?.text?.('action')}
      const rows = useChat ? useChat(chat => receiptRun(chat,block,row),
        (a,b) => a.length === b.length && a.every((item,i) => item === b[i])) : [row]
      if (!rows.length) return null
      const caption = summary(rows,zh).filter(Boolean).join(' · ')
      const style = {display:'flex', alignItems:'center', gap:6, maxWidth:'100%', minWidth:0, border:0, padding:0,
        background:'transparent', textAlign:'start', font:'inherit', color:'inherit'}
      const interactive = Boolean(row.text)
      // 只有能展开的回执才省略长摘要；纯状态行没有其他入口可读全文。
      const captionStyle = interactive ? {minWidth:0,whiteSpace:'nowrap',overflow:'hidden',textOverflow:'ellipsis'} : {minWidth:0,whiteSpace:'normal'}
      const control = interactive ? {type:'button','aria-expanded':expanded,onClick:toggle,style:{...style,cursor:'pointer'}} : {style}
      return h('div',{style:toolRow,role:row.failed ? 'alert' : row.running ? 'status' : undefined},
        h(interactive ? 'button' : 'div',control,
          icon(16,glyph(row.action)),
          h('span',{style:captionStyle},caption),
          interactive && icon(14,expanded ? 'M6 9l6 6 6-6' : 'M9 6l6 6-6 6')),
        (row.notice || row.attention) && h('div',{role:'alert',style:{whiteSpace:'pre-wrap',marginInlineStart:22,lineHeight:1.6}},
          row.notice || (row.changed ? (zh ? '磁盘内容与登记版不同' : 'Disk differs from the registered version') :
            row.protectedFiles ? (zh ? '受保护文件待核对' : 'Review protected files') : (zh ? '有待核对事项，请查看详情' : 'Review the details before continuing'))),
        expanded && interactive && h('div',{style:toolPreview},
          rows.map((item,i) => h('div',{key:i,style:{marginBlockStart:i ? 8 : 0}},
            item.project && h('div',null,`${zh ? '子工程：' : 'Project: '}${item.project}`),
            !item.kind && item.name && !item.text.includes(item.name) && h('div',null,item.name),
            zh && item.kind ? item.text.replace(/^(已登记 · |kind：)\S+/m,`$1${kinds[item.kind][0]}`) : item.text))))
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
        ctx.slots.inject('tool.call.toolview', () => ctx.slots.register({
          name: 'tool.call.toolview', key: 'asset_manager', id: `${bundle}/assets`, inject,
        }, AssetReceipt))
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
