import { readFileSync } from 'node:fs'
import { dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { Config, styleContext } from './skills/minecraft-modding-guide/scripts/dsh/styles.js'
import { registerGate } from './skills/minecraft-modding-guide/scripts/dsh/review.js'
import { registerAssets } from './skills/minecraft-modding-guide/scripts/dsh/assets.js'
import { registerPalettes } from './skills/minecraft-modding-guide/scripts/dsh/palettes.js'

export { Config }

export const inject = ['skills', 'workingDirectory', 'tools']

export function apply(ctx, config = {}) {
  registerPalettes(ctx)
  registerAssets(ctx, registerGate(ctx, config))
  const path = fileURLToPath(new URL('./skills/minecraft-modding-guide/SKILL.md', import.meta.url))
  const skill = readFileSync(path, 'utf8').replaceAll('\r\n', '\n')
  const header = /^---\nname: (minecraft-modding-guide)\ndescription: (.+)\n---\n/.exec(skill)
  if (!header) throw new Error('Invalid Minecraft-Modding-Guide metadata')
  const body = skill.slice(header[0].length).trim()
  const register = () => ctx.skills.register({
    name: header[1], description: header[2], content: [body, styleContext(config)].filter(Boolean).join('\n\n'),
    source: 'runtime', path, resourceBase: { kind: 'directory', path: dirname(path) },
  })
  let unregister = register()
  ctx.on('loader/volatile-update', () => {
    unregister()
    unregister = register()
  })
}
