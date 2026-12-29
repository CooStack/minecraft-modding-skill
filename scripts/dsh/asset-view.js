// Model content and command output share a compact view. The program result stays structured.
const actionNames = {
  list:'查看资产', search:'查找资产', read:'读取资产', inspect:'查看详情', locate:'定位文件',
  dependencies:'查看依赖', history:'查看历史', status:'查看工作单', plan:'核对提交', scan:'扫描资产',
  create:'创建资产', checkout:'签出编辑', renew:'续期', delegate:'委派编辑', native:'关联原生工程',
  track:'跟踪文件', scratch:'登记临时文件', commit:'发布资产', release:'结束编辑', recover:'恢复工作单',
  cleanup:'回收资产', repair:'修复索引', archive:'归档', restore:'恢复归档', pin:'固定版本',
  link:'关联工作稿', unlink:'解除关联', rename:'重命名',
}
const labels = {
  source:'源文件', native:'托管源', export:'导出', evidence:'证据', preview:'预览',
  draft:'草稿', registered:'已登记', published:'已发布', archived:'已归档',
  preparing:'准备中', editing:'编辑中', rework:'返修中', committed:'已提交', released:'已释放',
  parked:'已挂起', taken:'已保护接管', expired:'锁已过期', interrupted:'已中断',
  icon:'图标', model:'模型', texture:'贴图', project:'工程', animation:'动画', gui:'界面',
  vfx:'特效', sound:'声音', delivery:'交付物', reference:'参考', register:'登记', commit:'提交', repair:'修复',
}
const owners = { 'agent-commit':'AI 自制', 'agent-write':'AI 新建', 'legacy-delivery':'AI 旧作', protected:'受保护' }
const label = key => Object.hasOwn(labels, key) ? labels[key] : key
const compact = parts => parts.filter(v => v !== undefined && v !== null && v !== '' && v !== false).join(' · ')
const lines = rows => rows.flat(Infinity).filter(Boolean).join('\n')
function clock(t) {
  if (!Number.isFinite(t)) return ''
  const date = new Date(t * 1000), east = -date.getTimezoneOffset()
  if (!Number.isFinite(east)) return ''
  const pad = n => String(n).padStart(2,'0')
  const zone = `${east < 0 ? '-' : '+'}${pad(Math.floor(Math.abs(east)/60))}:${pad(Math.abs(east)%60)}`
  return `${new Date(date.getTime()+east*60000).toISOString().slice(0,-1).replace('T',' ')} ${zone}`
}
const updated = t => Number.isFinite(t) ? `更新 ${clock(t)}` : ''
const version = v => Number.isInteger(v) ? `v${v}` : ''
const pair = (name, list) => list?.length ? `${name}：${list.join('、')}` : ''
const native = n => n?.project && `原生工程：${n.tool} · ${n.project} · revision=${n.revision}`
const lock = g => compact([g.holder?.agent, label(g.state), g.work, g.expires > 0 && `到期 ${clock(g.expires)}`])
const heading = a => compact([a.name, label(a.type), version(a.version), label(a.status), a.id, a.resourceId, updated(a.updatedAt)])
const related = rows => rows?.map(a => compact([a.name, a.id, version(a.version), updated(a.updatedAt)]))
const secret = /^(?:token|resumeKey|writeKey|secret)$/i

// Full detail and human confirmations must not lose nested paths or digest values.
export function fields(value, indent = '') {
  if (value === null || typeof value !== 'object') return String(value ?? '无')
  const entries = Object.entries(value).filter(([key]) => !secret.test(key))
  if (!entries.length) return '无'
  return entries.map(([key, item]) => {
    const name = Array.isArray(value) ? `第 ${Number(key)+1} 项` : key
    return item && typeof item === 'object' && Object.keys(item).length
      ? `${indent}${name}：\n${fields(item,indent+'  ')}` : `${indent}${name}：${fields(item)}`
  }).join('\n')
}

function assetFiles(a, absolute = false) {
  return (a.files ?? []).map(f => compact([`${label(f.role)}：${absolute && f.location || f.path}`,
    f.sha256 === null && !f.externalChange && '待生成', owners[f.ownership],
    f.externalChange && (f.diskUpdatedAt === null ? '磁盘缺件' : '磁盘与登记版不同'), f.formalObject && '登记版有快照',
    f.externalChange && f.diskUpdatedAt != null && `磁盘 ${clock(f.diskUpdatedAt)}`]))
}

function assetView({action,args}, a) {
  if (action === 'pin') return compact([a.keep === false ? '已取消固定' : '已固定',a.name,
    version(a.pinnedVersion ?? args?.version),a.id,`当前 v${a.version}`,updated(a.updatedAt)])
  const created = action === 'create'
  const prefix = created ? (args?.register || a.status === 'registered' ? '已登记' : '已创建') :
    ['rename','restore','archive'].includes(action) ? `${actionNames[action]}完成` : ''
  return lines([compact([prefix, a.name, label(a.type), version(a.version), prefix !== label(a.status) && label(a.status), updated(a.updatedAt)]),
    compact([`资产：${a.id}`, a.resourceId && `资源：${a.resourceId}`]),
    a.versionUpdatedAt !== a.updatedAt && clock(a.versionUpdatedAt) && `版本更新：${clock(a.versionUpdatedAt)}`,
    native(a.native), assetFiles(a,action === 'locate'),
    a.working?.map(g => `只读可用 · ${lock(g)}`),
    !created && a.sourceNotice, pair('依赖',related(a.dependencies)), pair('被引用',related(a.referencedBy)),
    action === 'inspect' && pair('别名',a.aliases), action === 'inspect' && pair('标签',a.tags),
    action === 'inspect' && a.acceptance?.status && `验收：${a.acceptance.scope === 'risk.texture' ? '仅纹理盲审通过' : a.acceptance.status === 'unverified' ? '未验收' : a.acceptance.status}`,
    created && (a.version === 0 ? '下一步：checkout 签出后制作。' : '查看用 read；修改才需 checkout。')])
}

function pageHint(input, value, command) {
  if (value.nextOffset == null) return ''
  const read = input.action === 'read'
  const extra = read ? { sha256:value.sha256 } : {}
  if (!command) return `${read ? '续读' : '下一页'}：沿用原参数，offset=${value.nextOffset}${read ? `，sha256=${value.sha256}` : ''}`
  const args = { ...input.args, project:input.project, offset:value.nextOffset, ...extra }
  return `${read ? '续读' : '下一页'}：/mc-assets ${input.action} ${JSON.stringify(args)}`
}

function readView(input, v, command) {
  const view = { work:'工作稿（未发布）', history:'历史版', disk:'磁盘现状', current:label(v.status) }[v.view]
  const title = compact([v.name, view, v.work ? `基于 v${v.version}` : version(v.version), v.id, v.work, label(v.state), updated(v.updatedAt)])
  const full = input.args?.detail === 'full'
  const {content, ...metadata} = v
  if (v.selectPath) return full ? lines([title,fields(metadata)]) : lines([title, !v.work && v.working?.map(g => `只读可用 · ${lock(g)}`),
    '请选择文件：再次 read 并指定 path。',
    v.files.map(f => compact([`${label(f.role)}：${f.path}`, f.updatedAt !== v.updatedAt && updated(f.updatedAt)]))])
  const binary = v.encoding === 'base64'
  const show = !binary || input.args?.encoding === 'base64'
  const where = v.location ?? v.path
  return lines([title, full ? fields(metadata) : compact([where && `${label(v.role)}：${where}`, `${v.size} B`, v.snapshot && '已校验快照',
      v.source === 'base' && '沿用基准', v.unverified && '尚无对应写入回执', v.view === 'disk' && v.changed && '与登记版不同']),
    !full && !v.work && v.working?.map(g => `只读可用 · ${lock(g)}`),
    show ? `── ${binary ? 'Base64' : '正文'}${v.offset || v.nextOffset != null ? ` · 偏移 ${v.offset}，本段 ${v.bytes} B` : ''} ──\n${content}` :
      '二进制内容已省略；需要字节时用 encoding=base64 分段读取。',
    show && pageHint(input,v,command)])
}

function draftFiles(rows, writing = false) {
  return (rows ?? []).filter(f => f.selected !== false || f.base !== f.current || f.unverified).map(f => {
    const where = writing && !f.snapshot && f.copy || f.path
    const conflict = f.base !== f.current && (f.role !== 'native' || f.selected === false)
    return compact([`${label(f.role)}：${where}`, f.selected === false && '未选中', f.snapshot && '保全快照',
      f.selected !== false && f.changed && (f.sha256 ? '已改' : '缺件'),
      conflict && (f.current ? '正式件有外改' : '正式件缺失'), f.unverified && '磁盘变化未归属本单', updated(f.updatedAt)])
  })
}

function collection(input, v, command) {
  const items = v.items ?? []
  const rows = items.map(item => {
    if (input.action === 'status') return lines([compact([item.title,item.work,updated(item.updatedAt)]),
      item.groups.map(g => [compact([g.holder?.agent,label(g.state),g.dirty && '未提交', g.reason]),
        pair('受保护托管源',g.protectedNative),pair('待确认',g.protectedOverwrites),draftFiles(g.files,true)])])
    if (input.action === 'history') return compact([version(item.version), label(item.action), item.by?.agent,
      updated(item.updatedAt ?? item.time), item.keep ? '已固定' : item.pruned && '仅留摘要', item.summary])
    return lines([heading(item),item.working?.map(g => `只读可用 · ${lock(g)}`),assetFiles(item)])
  })
  const empty = !rows.length && ['list','search'].includes(input.action) ? '，可用 scan 查未登记文件' : ''
  const subject = v.name ?? input.args?.query ?? input.args?.asset ?? input.args?.work
  return lines([compact([actionNames[input.action],subject,v.id,`共 ${v.total ?? rows.length} 条${empty}`]), rows, pageHint(input,v,command)])
}

function planView(v) {
  return lines([compact(['提交计划',v.work, updated(v.updatedAt)]), v.groups?.map(lock),
    v.needsRecovery && '持有者需先恢复未就绪的工作稿。', draftFiles(v.files),
    pair('动笔前核对',v.inPlaceEdits), pair('需用户决定',v.protectedOverwrites),
    v.links?.length && '存在临时联调引用，发布前需解除并复验。', `plan=${v.plan}`])
}

function operation(input, v) {
  const { action, args } = input
  if (['checkout','recover'].includes(action) && v.token) return lines([compact([action === 'recover' ? '已恢复' : '已签出',lock(v)]),
    pair('基准',Object.entries(v.base ?? {}).map(([id,n]) => `${id} v${n}`)),
    pair('动笔前需核对的托管源',v.protectedNative),draftFiles(v.files,true),
    v.priorDrafts?.map(old => pair(`保留旧稿 ${old.asset}`,old.files)),v.scratch && `临时目录：${v.scratch}`])
  switch (action) {
    case 'recover': return v.recovered ? compact(['已恢复发布事务',v.work,v.committed ? '已提交' : '未提交']) : '没有待恢复的发布事务。'
    case 'native': return lines([compact(['已关联',v.asset,v.work]),native(v.native),pair('受保护托管源',v.protectedNative),
      Object.entries(v.exportTargets ?? {}).map(([path,copy]) => `可导出：${path} → ${copy}`)])
    case 'commit': return lines([compact(['已发布',v.work,updated(v.updatedAt)]),
      Object.entries(v.published).map(([id,n]) => `${id} → v${n}`),pair('受影响',v.affected),v.cleanupWarning,
      v.texturesOnly ? '仅贴图已接入，整单未核销。使用普通构建验证受影响入口，再用原台账 gate 终验。' : '下一步：用原台账执行普通 gate 终验。'])
    case 'release': return compact([v.state === 'parked' ? '已挂起，工作稿已保留' : '已释放',v.work])
    case 'renew': return compact(['已续期',lock(v)])
    case 'delegate': return compact([`已委派给 ${v.grant.agent}`,v.work,v.grant.assets.join('、')])
    case 'link': return compact(['已关联工作稿',v.work,v.link.work,v.link.asset])
    case 'unlink': return compact(['已解除关联',v.work,args.asset])
    case 'scratch': return compact(['已登记',label(v.kind),v.path,v.work])
    case 'track': return lines([compact([args?.finish ? '已核销' : '已跟踪',v.work]),pair('文件',v.verified ?? Object.keys(v.tracks ?? {})),pair('资产',v.accepted)])
    case 'scan': case 'repair': {
      const names = { added:'未登记', changed:'外改', moves:'移动', missing:'缺失', conflicts:'冲突', files:'发现',
        registered:'已登记', updated:'已更新', skipped:'跳过', external:'待核对外改' }
      const entries = Object.entries(names).filter(([key]) => v[key]?.length)
      return lines([entries.length ? entries.map(([key,name]) => [`${name} ${v[key].length} 项`,v[key].map(row =>
        typeof row === 'string' ? row : compact([row.path,row.to && `→ ${row.to}`,row.asset,row.reason,row.candidates?.join('、'),updated(row.updatedAt)]))]) : '没有待处理的差异。',v.plan && `plan=${v.plan}`])
    }
    case 'cleanup': return lines([compact([v.plan ? '回收预览' : '已回收', `${v.bytes} B`, v.usage && `总占用 ${v.usage.total} B`,v.usage?.overLimit && '超过限额']),
      v.versions?.map(row => `${row.name} · ${row.asset} · v${row.version}`),
      v.files?.map(row => row.path),v.history?.map(row => row.path),v.removed,v.plan && `plan=${v.plan}`])
    default: return fields(v)
  }
}

export function readable(input, value, command = false) {
  const { action, args } = input
  const notice = [value.warning, value.interruptedPublication && '发布事务尚未完成，勿将切换中的文件当成已发布版本。']
  if (action === 'read') return lines([notice, readView(input,value,command)])
  if (args?.detail === 'full') return lines([fields(value),pageHint(input,value,command)])
  let body
  if (Array.isArray(value.items)) body = collection(input,value,command)
  else if (action === 'plan') body = planView(value)
  else if (action === 'dependencies') body = lines([heading(value),pair('依赖',related(value.dependencies)) || '无依赖',
    pair('被引用',related(value.referencedBy)) || '未被其他资产引用'])
  else if (value.id && Array.isArray(value.files)) body = assetView(input,value)
  else body = operation(input,value)
  return lines([notice,body])
}

export function renderAsset(input, value) {
  const blocks = [{ type:'text', text:readable(input,value) }]
  if (['checkout','recover'].includes(input.action) && value.token) {
    blocks.push({ type:'text', text:`仅持锁者保存，勿转述：\ntoken=${value.token}\nresumeKey=${value.resumeKey}` })
  }
  return blocks
}

// Persist only presentation facts. In particular, never forward the editor's
// credentials, read contents, raw arguments or the full structured result.
export function assetMeta({action}, v) {
  const receipt = { action }
  for (const key of ['name','work','kind','state','status','view','warning','cleanupWarning']) {
    if (typeof v[key] === 'string' && v[key]) receipt[key] = v[key]
  }
  for (const key of ['interruptedPublication','needsRecovery','selectPath','texturesOnly','unverified','changed']) {
    if (v[key] === true) receipt[key] = true
  }
  if (Array.isArray(v.items)) receipt.total = v.total ?? v.items.length
  const shownVersion = action === 'pin' ? v.pinnedVersion : v.version
  if (Number.isInteger(shownVersion)) receipt.version = shownVersion
  if (action === 'scratch' && typeof v.path === 'string') receipt.file = v.path.split(/[\\/]/).pop()
  if (action === 'commit' && v.published) receipt.published = Object.keys(v.published).length
  const protectedFiles = row => row.protectedOverwrites?.length || row.protectedNative?.length || row.inPlaceEdits?.length
  const needsCheck = row => protectedFiles(row) || row.groups?.some(protectedFiles)
  if (needsCheck(v) || v.items?.some(needsCheck)) receipt.confirm = true
  return { assetReceipt:receipt }
}

export function assetCall({action,args,project}) {
  const target = args?.asset ?? args?.name ?? args?.query ?? args?.work
  const content = compact([project, args?.path, args?.work !== target && args?.work, version(args?.version)])
  return { card:'generic', title:compact([actionNames[action] ?? '项目资产',target]),
    content:content ? [{ type:'text', text:content }] : [] }
}

export function assetResult(input, result) {
  if (result.isError) return
  return { card:'generic', title:actionNames[input.action], content:result.content.slice(0,1) }
}
