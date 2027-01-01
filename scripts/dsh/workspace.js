import { closeSync, constants, lstatSync, openSync, opendirSync, readFileSync, readSync, realpathSync } from 'node:fs'
import { dirname, join, relative, sep } from 'node:path'

// 规则随宿主一起发布。只读这个固定资源；工程配置仅取有界前缀，不执行构建。
const rules = JSON.parse(readFileSync(new URL('./project-markers.json', import.meta.url), 'utf8'))
const { limits, settings, resources, metadata, boundary } = rules
const build = Object.entries(rules.build)
const maven = build.find(([, format]) => format === 'maven')[0]
const comments = new RegExp(rules.comments, 'g')
const includes = new RegExp(rules.include, 'gm')
const moduleName = new RegExp(rules.module, 'g')
const mavenModules = new RegExp(rules.mavenModules, 'g')
const mavenModule = new RegExp(rules.mavenModule, 'g')
const section = new RegExp(rules.catalogSection, 'gm')
const field = new RegExp(rules.field, 'gi')
const expand = syntax => syntax.replace(/\{([a-z]+)\}/g, (_, name) => expand(rules.tokens[name]))
const declarations = Object.values(rules.declarations).flatMap(({ syntax, recognize }) => {
  const evidence = new RegExp(`^(?:${Object.values(recognize).join('|').replaceAll('{version}', rules.version)})$`, 'i')
  return syntax.map(([formats, syntax, fields]) => {
    // 有声明时连同实参一起消费，其余字面量整段略过，避免把里面的文本当代码。
    return { formats, pattern: new RegExp(expand(syntax + '|{literal}'), 'gim'), fields, evidence }
  })
})

function recognized(text, format) {
  if (format === 'catalog') {
    const parts = text.split(section)
    for (let i = 1; i < parts.length; i += 2) {
      if (recognized(parts[i + 1], `catalog.${parts[i].trim()}`)) return true
    }
    return false
  }
  for (const { formats, pattern, fields, evidence } of declarations) {
    if (!formats.includes(format)) continue
    for (const match of text.matchAll(pattern)) {
      if (!match[1]) continue
      if (fields) {
        const attrs = new Map(Array.from(match[1].matchAll(field), m => [m[1], m[2]]))
        if (evidence.test(fields.map(key => attrs.get(key)).join(':'))) return true
      } else if (evidence.test(match.slice(1, 3).join(':'))) return true
    }
  }
  return false
}

function read(path) {
  if (!path) return ''
  let fd
  try {
    fd = openSync(path, constants.O_RDONLY | constants.O_NOFOLLOW | constants.O_NONBLOCK)
    const buffer = Buffer.allocUnsafe(limits.bytes)
    return buffer.toString('utf8', 0, readSync(fd, buffer)).replace(/^\uFEFF/, '')
      .replace(comments, (_, quoted) => quoted ?? ' ')
  } catch { return '' }
  finally { if (fd !== undefined) closeSync(fd) }
}

function modules(text, pom) {
  const paths = new Set()
  for (const [source, groups, names, separator] of [[text, includes, moduleName, ':'], [pom, mavenModules, mavenModule, '/']]) {
    for (const group of source.matchAll(groups)) {
      for (const [, name] of (group[1] ?? group[2]).matchAll(names)) {
        const parts = name.trim().split(separator)
        if (parts.length <= limits.depth && parts.every(p => p && !/[. ]$/.test(p) && p.toLowerCase() !== boundary)) {
          paths.add(parts.join('/'))
        }
      }
    }
  }
  return [...paths].sort()
}

function modelWorkspace(cwd) {
  if (!cwd) return false
  let dir
  try {
    dir = opendirSync(cwd)
    for (let i = 0; i < limits.entries; i++) {
      const item = dir.readSync()
      if (!item) break
      if (item.isFile() && item.name.toLowerCase().endsWith(rules.modelSuffix)) return true
    }
  } catch { return false }
  finally { dir?.closeSync() }
  return false
}

// 每次请求独立查证。粗筛只查标记，交付才读配置，模型只看 cwd 的普通文件。
export function workspace(cwd) {
  const stats = new Map()
  function stat(path) {
    if (!stats.has(path)) {
      try { stats.set(path, lstatSync(path, { throwIfNoEntry: false })) }
      catch { stats.set(path, null) }
    }
    return stats.get(path)
  }
  function start() {
    if (typeof cwd !== 'string' || !cwd) return ''
    try {
      const path = realpathSync(cwd)
      return stat(path)?.isDirectory() ? path : ''
    } catch { return '' }
  }
  const boundaryAt = path => stat(join(path, boundary)) !== undefined
  const hasSettings = path => settings.some(name => stat(join(path, name))?.isFile())

  // 逐级校验目录，不能沿 include、资源或版本目录里的链接进入别的仓库。
  function directory(base, name, module = false) {
    for (const part of name.split('/')) {
      base = join(base, part)
      if (!stat(base)?.isDirectory() || boundaryAt(base) || (module && hasSettings(base))) return ''
    }
    return base
  }
  function file(base, name) {
    const slash = name.lastIndexOf('/')
    if (slash >= 0) base = directory(base, name.slice(0, slash))
    const path = base && join(base, name.slice(slash + 1))
    return path && stat(path)?.isFile() ? path : ''
  }
  function* parents(dir) {
    for (let i = 0; dir && i < limits.depth; i++, dir = dirname(dir)) {
      yield dir
      if (boundaryAt(dir) || dirname(dir) === dir) break
    }
  }
  function nearest() {
    for (const dir of parents(root())) {
      if (hasSettings(dir) || build.some(([name]) => file(dir, name)) || resources.some(name => directory(dir, name))) return dir
    }
    return ''
  }
  const poms = new Map()
  function pom(dir) {
    if (!poms.has(dir)) poms.set(dir, read(file(dir, maven)))
    return poms.get(dir)
  }
  function inspect(dir) {
    if (!dir) return false
    for (const [name, format] of build) {
      const text = name === maven ? pom(dir) : read(file(dir, name))
      if (text && recognized(text, format)) return true
    }
    for (const folder of resources) {
      const base = directory(dir, folder)
      if (base && Object.keys(metadata).some(name => file(base, name))) return true
    }
    return false
  }
  function verify(closest) {
    for (const dir of parents(closest)) {
      const gradle = hasSettings(dir)
      if (!gradle && !file(dir, maven)) continue
      const text = settings.map(name => read(file(dir, name))).join('\n')
      const paths = modules(text, pom(dir))
      if (dir === closest && !gradle && !paths.length) continue
      // 内层独立构建不能借用外层身份。大工程优先保留当前子模块，再查其余声明。
      const child = relative(dir, closest).split(sep).join('/')
      if (child && !paths.some(path => path === child || (gradle && path.startsWith(child + '/')))) break
      if (recognized(text, 'gradle') || inspect(dir)) return true
      const selected = child ? [child, ...paths.filter(p => p !== child)] : paths
      return selected.slice(0, limits.modules).some(path => inspect(directory(dir, path, true)))
    }
    return inspect(closest)
  }

  let path, project, minecraft, model
  const root = () => path ??= start()
  const candidate = () => project ??= nearest()
  return {
    get candidate() { return Boolean(candidate()) },
    get minecraft() { return minecraft ??= verify(candidate()) },
    get model() { return model ??= modelWorkspace(root()) },
  }
}
