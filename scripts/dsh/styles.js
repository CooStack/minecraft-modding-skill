import { createRequire } from 'node:module'
import { createHash } from 'node:crypto'
import { resolve } from 'node:path'

const styles = {
  pixelStyle: ['像素画画风', '原版校准', '偏像素', '偏写实', '卡通色块', '复古限色'],
  modelStyle: ['建模风格', '原版方块', '精细方块', '结构写实', '夸张造型'],
  codeStyle: ['代码风格', '跟随项目', '简洁直写', '数据驱动', '模块分层'],
}

// 本地链接的插件从运行中的 DSH 加载同一份 Schema，独立 Node 检查无需宿主。
const host = createRequire(resolve(process.argv[1] || 'index.js'))
let schema
try {
  schema = host(host.resolve('@deepseek-ai/schemastery', { paths: [process.env.DSH_INSTALL_DIR, process.resourcesPath, process.argv[1]].filter(Boolean) }))
} catch (error) {
  if (error.code !== 'MODULE_NOT_FOUND' || process.versions.electron) throw error
}
export const defaultResolution = '16:80,32:10,64:7.5,128:2.5'
export const Config = schema ? schema.object({
  ...Object.fromEntries(Object.entries(styles).map(([key, [label, ...options]]) =>
    [key, schema.union(['自动', ...options]).default('自动').description(label).volatile()])),
  modelResolutionEnabled: schema.boolean().default(true).description('启用建模 UV 分辨率偏向').volatile(),
  reviewGateEnabled: schema.boolean().default(true).description('启用交付审查门禁；关闭后不拦截回复，审查脚本按需使用').volatile(),
  modelResolution: schema.string().default(defaultResolution).description('每 16 模型单位的纹素数:百分比，多档用英文逗号分隔，如 16:80,32:20').volatile(),
}) : undefined

// 百分比按基点计，避免小数累计误差。锁定时保留其他节点供解锁后继续调整。
export function resolutionPolicy(value = defaultResolution) {
  if (typeof value !== 'string') return null
  const nodes = []
  for (const token of value.split(',')) {
    if (!/^\d{2,3}:\d{1,3}(?:\.\d{1,2})?$/.test(token)) return null
    const [x, percent] = token.split(':').map(Number)
    if (x < 16 || x > 128 || percent <= 0 || percent > 100 || nodes.some(n => n.x === x)) return null
    nodes.push({ x, percent })
  }
  const locks = nodes.filter(n => n.percent === 100)
  if (locks.length === 1) return { nodes: locks, lock: locks[0].x }
  if (nodes.reduce((sum, n) => sum + Math.round(n.percent * 100), 0) !== 10000) return null
  return { nodes: nodes.sort((a, b) => a.x - b.x) }
}

export function resolutionContext(value, workspace = '') {
  const policy = resolutionPolicy(value)
  const scope = '仅在使用 Minecraft-Modding-Guide 制作或修改模型贴图时（不含独立图标、GUI、纯特效或纯映射灰模臂），每16模型单位的 UV 纹素密度'
  if (!policy) return scope + '配置无效。请用户按 16:80,32:20 格式修正后继续：密度为 16–128 的整数且不重复，比例为正、最多两位小数，合计 100% 或单档锁定 100%。'
  const { nodes, lock } = policy
  if (lock) return scope + `硬锁定为 ${lock}x（100%），所有贴图各启用面 U/V 均只能是 ${lock}x，不能换档或局部变更。冲突先停下请用户解除锁定。交付前逐面复核，静态单图方盒从技能根执行 python -X utf8 scripts/model_density.py 模型 --expect-x ${lock}，不符或缺证不得交付。`
  // 同一工作区跨会话复用同一分位，不对每张贴图、每个部件或每个步骤重抽。
  let ticket = createHash('sha256').update(workspace).digest().readUInt32BE() / 2 ** 32 * 10000
  const preferred = workspace ? nodes.find(n => (ticket -= Math.round(n.percent * 100)) < 0)
    : nodes.reduce((best, n) => n.percent > best.percent ? n : best)
  const weights = nodes.map(n => `${n.x}x ${n.percent}%`).join('、')
  return scope + `首选分布：${weights}。本工作区首选 ${preferred.x}x；已有系列优先保持一致。可按实际需求在 16x–128x 间选中间值，相近时优先精确节点。按各面 UV 跨度和模型边长换算密度。`
}

export function registerResolution(ctx, config) {
  ctx.systemPrompt.section({
    name: 'minecraft-model-resolution', order: 500,
    text: ({ session }) => config.modelResolutionEnabled?.get() === false
      ? 'Minecraft-Modding-Guide 的模型 UV 分辨率偏向已关闭。忽略本偏好的默认分布、已存节点和此前的锁定，按当前任务与项目要求选择密度。'
      : resolutionContext(config.modelResolution?.get(), session?.header.cwd ?? ''),
  })
}

export function styleContext(config) {
  const selected = []
  for (const [key, [label, ...options]] of Object.entries(styles)) {
    const value = config[key]?.get()
    if (options.includes(value)) selected.push(`${label}=${value}`)
  }
  return selected.length ? `DSH 风格偏好（仅适用部分，当前要求优先，见 references/styles.md）：${selected.join('，')}` : ''
}
