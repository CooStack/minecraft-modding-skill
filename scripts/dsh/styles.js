import { createRequire } from 'node:module'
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
export const Config = schema ? schema.object(Object.fromEntries(Object.entries(styles).map(([key, [label, ...options]]) =>
  [key, schema.union(['自动', ...options]).default('自动').description(label).volatile()]))) : undefined

export function styleContext(config) {
  const selected = []
  for (const [key, [label, ...options]] of Object.entries(styles)) {
    const value = config[key]?.get()
    if (options.includes(value)) selected.push(`${label}=${value}`)
  }
  return selected.length ? `DSH 风格偏好（仅适用部分，当前要求优先，见 references/styles.md）：${selected.join('，')}` : ''
}
