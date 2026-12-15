import { readFileSync } from 'node:fs'
import { dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

export const inject = ['skills']

export function apply(ctx) {
  const path = fileURLToPath(new URL('./skills/minecraft-modding-guide/SKILL.md', import.meta.url))
  const skill = readFileSync(path, 'utf8').replaceAll('\r\n', '\n')
  const header = /^---\nname: (minecraft-modding-guide)\ndescription: (.+)\n---\n/.exec(skill)
  if (!header) throw new Error('Invalid Minecraft-Modding-Guide metadata')
  ctx.skills.register({
    name: header[1], description: header[2], content: skill.slice(header[0].length).trim(),
    source: 'runtime', path, resourceBase: { kind: 'directory', path: dirname(path) },
  })
}
