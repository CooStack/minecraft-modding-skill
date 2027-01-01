// 维护者离线构建。只从明确指定的可信画板工程加载测量代码；归档只读作数据。
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync, existsSync } from 'node:fs'
import { createRequire } from 'node:module'
import { join, resolve } from 'node:path'
import { DatabaseSync } from 'node:sqlite'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { deflateSync } from 'node:zlib'

const [bench, artifacts, assets, target, cache] = process.argv.slice(2)
assert(target, '用法：node palettes.mjs 可信画板源码 原版归档目录 原版资源目录 新数据库 [社区缓存]')
assert(!existsSync(target), '输出必须是新文件，核验后再替换旧库')
const root = fileURLToPath(new URL('../../', import.meta.url))
const src = pathToFileURL(resolve(bench, 'src') + '/')
const { unzipSync } = createRequire(new URL('../package.json', src))('fflate')
const { measure, describeMeasure } = await import(new URL('materials/measure.js', src))
const { representative } = await import(new URL('materials/ramp.js', src))
const { resolveTint, tintHistogram } = await import(new URL('materials/tint.js', src))
const { animation, frameImage } = await import(new URL('minecraft/pixels.js', src))
const { decode } = await import(new URL('png.js', src))
const digest = (bytes, algorithm = 'sha256') => createHash(algorithm).update(bytes).digest('hex')
function checked(path, hash, algorithm) {
  const bytes = readFileSync(path)
  assert.equal(digest(bytes, algorithm), hash, `摘要不符：${path}`)
  return bytes
}
const json = bytes => JSON.parse(Buffer.from(bytes).toString('utf8').replace(/^\uFEFF/, ''))
const read = path => json(readFileSync(path))
const packed = value => deflateSync(JSON.stringify(value), {level: 4})
const normalize = s => s.normalize('NFKC').toLowerCase().replace(/[\s·_-]+/gu, '')
const vanilla = checked(new URL('materials/vanilla.jsonl', src), 'af5a29c35b3397731814876641f47f333bbaef80e7dc5f8dd459447038072f22')
const [first, ...lines] = vanilla.toString('utf8').trimEnd().split('\n')
const header = JSON.parse(first)
assert.equal(header.schema, 1)
const db = new DatabaseSync(target)
db.exec(`pragma user_version=1; begin;
  create table sources(sid integer primary key, mod text, title text, versions text, provenance text);
  create table samples(number integer primary key, summary text, body blob);
  create table skipped(sid integer, path text, reason text);
  create table cards(id text primary key, sid integer, resource text, pack text, category text,
    name text, words text, path text, number integer, tags text) without rowid;`)
const addSource = db.prepare('insert into sources(mod,title,versions,provenance) values(?,?,?,?)')
const addSample = db.prepare('insert into samples(summary,body) values(?,?)')
const skipped = db.prepare('insert into skipped values(?,?,?)')
const addCard = db.prepare('insert into cards values(?,?,?,?,?,?,?,?,?,?)')
const seen = new Map(), names = new Map(), issues = new Map()

function source(mod, title, versions, provenance) {
  const sid = addSource.run(mod, title, versions.join(' '), JSON.stringify(provenance)).lastInsertRowid
  return {sid, mod, title, revision: provenance.commit ?? provenance.clientSha1}
}

// 代表色、邻域、动画和乘色沿用画板同一套算法。只保存统计，不保留像素或位置。
function report(sample, total) {
  const {histogram, texture} = sample
  const ramp = representative(histogram)
  let colors, visible = 0, partial = 0
  if (texture && histogram.length <= 262144) {
    const stats = describeMeasure(sample, total)
    colors = stats.colors.map(c => [parseInt(c.color.slice(1), 16), c.count, c.role])
  } else {
    colors = histogram.map(([v,n]) => [v,n,null]).sort((a,b) => b[1]-a[1] || a[0]-b[0])
  }
  for (const [c,n] of colors) {
    visible += n
    if ((c & 255) !== 255) partial += n
  }
  assert(visible <= total && Number.isSafeInteger(total))
  return {ramp, unique: colors.length, visible, clear: total-visible, partial, texture, colors}
}

function store(width, height, wrap, {sample, animation: anim, cells}, tint, warning) {
  const area = width * height, ticks = anim?.frames.reduce((n,f) => n+f.time, 0) ?? 1
  function build(filter) {
    const paint = (s, time) => report(filter ? {...s, histogram:tintHistogram(s.histogram, filter)} : s, area*time)
    return {sample: paint(sample,ticks), cells: cells && Object.fromEntries(Object.entries(cells).map(([k,v]) => [k,paint(v,1)]))}
  }
  const raw = build(), variants = {}
  for (const filter of new Set(Object.values(tint?.colors ?? {}))) variants[filter] = build(filter)
  const {colors,...stats} = raw.sample
  const summary = {width,height,wrap,frames:anim?.frames.length ?? 1, animated:!!anim,ticks,
    ...stats, dominant:colors[0] ?? null, accent:colors.find(c => c[2] === 'reflection') ?? null,
    tint:tint?.kind, condition:tint?.condition, warning}
  return addSample.run(JSON.stringify(summary), packed({raw, variants, tint, animation:anim})).lastInsertRowid
}

function card(s, path, resource, pack, name, terms, number, tags = {}, category = resource.split(':')[1].split('/')[0]) {
  const id = digest(JSON.stringify([s.mod,s.revision,path,resource,pack])).slice(0,24)
  const words = [...new Set([resource,name,...terms].filter(Boolean).map(normalize))].join(' ')
  addCard.run(id, s.sid, resource, pack, category, name, words, path, number, JSON.stringify(tags))
}

function original() {
  const {version,clientSha1,indexSha1,tints} = header
  const s = source('minecraft','原版',[version],{clientSha1,indexSha1,statistics:digest(vanilla)})
  for (const line of lines) {
    const [m,data] = JSON.parse(line)
    const {resource,pack,path,name,family,material,part,mixed,kind} = m
    const terms = [m.english,m.materialName,m.partName,m.familyName,material,part,family,m.variant,...m.keywords]
    if (pack === 'default') names.set(resource,{name,terms})
    const binding = tints.bindings[resource]
    let tint
    if (binding) {
      const colors = {}
      for (const key of ['fixed','item',...tints.biomes.map(b => b.id)]) {
        const option = resolveTint(tints,resource,key)
        if (option.color) colors[key] = option.color
      }
      tint = {kind:binding.kind,condition:binding.condition,colors}
    }
    const number = store(m.width,m.height,m.wrap,data,tint)
    // 画板把未分类 other 也标记为 mixed；此时不能据此判断实际材质数量。
    card(s,path,resource,pack,name,terms,number,{family,material,part,mixed:family==='other'?undefined:mixed,kind},m.category)
  }
}

function measurePng(png, meta, tile) {
  const key = digest(png) + ':' + (meta ? digest(meta) : '') + ':' + tile
  if (seen.has(key)) return seen.get(key)
  // 部分编辑器在 IEND 后追加数据。按块长度定位，图像本身仍由解码器校验 CRC。
  const bytes = Buffer.from(png.buffer,png.byteOffset,png.byteLength)
  for (let pos=8; pos+12<=bytes.length;) {
    const end = pos+12+bytes.readUInt32BE(pos)
    if (bytes.toString('ascii',pos+4,pos+8)==='IEND') { png=bytes.subarray(0,end); break }
    pos = end
  }
  const image = decode(png)
  const wrap = tile && image.pixels.every(p => p & 255)
  let anim, warning, sample, cells
  if (meta) {
    try { anim = animation(image, json(meta).animation) }
    catch { warning = '动画声明无效，仅统计整张源图' }
  }
  if (anim) {
    const frames = new Map()
    for (const [n,f] of anim.frames.entries()) {
      if (!frames.has(f.index)) frames.set(f.index,{...frameImage(image,anim,n), time:0})
      frames.get(f.index).time += f.time
    }
    cells = Object.fromEntries([...frames].map(([k,im]) => [k,measure([{...im,time:1}],{wrap})]))
    sample = measure([...frames.values()],{wrap})
  } else {
    try { sample = measure([image],{wrap}) }
    catch (e) { if (!['SIZE','LIMIT'].includes(e.code)) throw e }
  }
  if (!sample) {
    // 超出画板空间测量范围的图仍精确统计 RGBA，不切片制造伪接缝。
    const freq = new Map()
    for (const v of image.pixels) if (v & 255) freq.set(v,(freq.get(v) ?? 0)+1)
    sample = {histogram:[...freq].sort((a,b) => a[0]-b[0]), texture:null}
  }
  const number = store(anim?.width ?? image.width,anim?.height ?? image.height,wrap,
    {sample,animation:anim,cells},null,warning)
  seen.set(key,number)
  return number
}

const texture = /(?:^|\/)assets\/([a-z0-9_.-]+)\/textures\/([a-z0-9_./-]+)\.png$/
const language = /(?:^|\/)assets\/([a-z0-9_.-]+)\/lang\/(zh_cn|en_us)\.json$/
// 模块和生成源集可以直接提供主资源；资源根下的附加包按所在目录区分，不能覆盖主包。
function packOf(path) {
  const root = path.slice(0,path.indexOf('assets/'))
  const layer = root.match(/(?:^|\/)resources\/(.+)\/$/)?.[1] ?? root.match(/(?:^|\/)([^/]*resourcepack)\/$/)?.[1]
  return layer?.replace(/^(?:resourcepacks|packs)\//,'') ?? 'default'
}
function scan(s, archive, prefix = '', scope = '', zh) {
  const files = unzipSync(archive,{filter:entry => {
    if (!entry.name.startsWith(prefix+scope)) return false
    const path = entry.name.slice(prefix.length)
    if (!(texture.test(path.replace(/\.mcmeta$/,'')) || language.test(path))) return false
    assert(!path.split('/').includes('..') && entry.originalSize <= 32*1024*1024, path)
    return true
  }})
  const lang = new Map()
  if (zh) lang.set('default:minecraft:zh_cn',zh)
  for (const [path,bytes] of Object.entries(files)) {
    const m = path.match(language)
    if (!m) continue
    try { lang.set(`${packOf(path.slice(prefix.length))}:${m[1]}:${m[2]}`,json(bytes)) }
    catch { issues.set('语言文件解析失败',(issues.get('语言文件解析失败') ?? 0)+1) }
  }
  for (const key of Object.keys(files).sort()) {
    const path = key.slice(prefix.length), m = path.match(texture)
    if (!m) continue
    const [,ns,name] = m, resource = `${ns}:${name}`, [category,...parts] = name.split('/')
    const pack = packOf(path), translation = `${category}.${ns}.${parts.join('.')}`
    const labels = ['zh_cn','en_us'].map(locale => lang.get(`${pack}:${ns}:${locale}`)?.[translation] ??
      lang.get(`default:${ns}:${locale}`)?.[translation])
      .filter(t => typeof t === 'string' && t.length <= 96 && !/[\x00-\x1f<>]/.test(t))
    const alias = s.mod === 'minecraft' && names.get(resource)
    let number
    try { number = measurePng(files[key], files[key+'.mcmeta'], category === 'block' && !name.includes('/entity/')) }
    catch (e) {
      if (s.mod === 'minecraft' || !['PNG','SIZE','LIMIT','REF_FRAME'].includes(e.code)) throw e
      skipped.run(s.sid,path,e.code)
      issues.set(e.code,(issues.get(e.code) ?? 0)+1)
      continue
    }
    card(s,path,resource,pack,labels[0] ?? alias?.name ?? name.split('/').at(-1),
      [...labels,...(alias?.terms ?? [])],number)
  }
}

function client(version) {
  const manifest = read(join(artifacts,`minecraft_${version}_version_manifest.json`))
  assert.equal(manifest.id,version)
  const clientSha1 = manifest.downloads.client.sha1, index = manifest.assetIndex
  const jar = checked(join(artifacts,`minecraft_${version}_client.jar`),clientSha1,'sha1')
  const entry = json(checked(join(assets,'indexes',index.id+'.json'),index.sha1,'sha1')).objects['minecraft/lang/zh_cn.json']
  const zh = json(checked(join(assets,'objects',entry.hash.slice(0,2),entry.hash),entry.hash,'sha1'))
  scan(source('minecraft','原版',[version],{clientSha1,indexSha1:index.sha1}),jar,'','',zh)
}

function community() {
  const groups = new Map()
  for (const file of ['manifest','snapshots']) {
    for (const r of read(join(root,`references/community/${file}.json`))) {
      if ('warning' in r || r.status === '冲突') continue
      assert.match(r.sha,/^[a-f0-9]{40}$/)
      const key = JSON.stringify([r.id,r.sha,r.scope])
      if (!groups.has(key)) groups.set(key,[])
      groups.get(key).push(r)
    }
  }
  for (const rows of groups.values()) {
    const [r] = rows
    assert(rows.every(t => r.sha256 === t.sha256))
    const zip = checked(join(cache ?? join(root,'research/community-cache'),r.sha+'.zip'),r.sha256)
    const s = source(r.id,r.name,rows.map(t => t.mc),{repo:r.repo,commit:r.sha,sha256:r.sha256,
      refs:rows.map(({mc,ref,status}) => ({mc,ref,status}))})
    const prefix = zip.subarray(30,30+zip.readUInt16LE(26)).toString('utf8').split('/')[0]+'/'
    assert(prefix !== '/' && !prefix.includes('..'))
    scan(s,zip,prefix,r.scope)
  }
}

try {
  original()
  for (const version of ['1.21.1','26.4']) client(version)
  community()
  db.exec(`create index by_resource on cards(resource); create index by_source on cards(sid);
    create index by_category on cards(category); commit; vacuum;`)
  assert.equal(db.prepare('pragma integrity_check').get().integrity_check,'ok')
  console.log(db.prepare('select count(*) cards, count(distinct mod) projects, count(distinct number) samples from cards join sources using(sid)').get(),issues)
} finally { db.close() }
