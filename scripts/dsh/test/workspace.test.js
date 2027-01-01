import test from 'node:test'
import assert from 'node:assert/strict'
import fs from 'node:fs'
import { syncBuiltinESMExports } from 'node:module'
import { tmpdir } from 'node:os'
import { dirname, join, resolve, sep } from 'node:path'
import { pathToFileURL } from 'node:url'
import { workspace } from '../workspace.js'

const rules = JSON.parse(fs.readFileSync(new URL('../project-markers.json', import.meta.url)))

function fixture(t) {
  const root = fs.realpathSync(fs.mkdtempSync(join(tmpdir(), 'guide-workspace-')))
  const files = new Set(), dirs = new Set([root])
  function put(name, text = '') {
    const path = resolve(root, name)
    assert.ok(path.startsWith(root + sep))
    for (let dir = dirname(path); dir !== root; dir = dirname(dir)) dirs.add(dir)
    fs.mkdirSync(dirname(path), { recursive: true })
    files.add(path)
    fs.writeFileSync(path, text)
    return path
  }
  t.after(() => {
    t.mock.restoreAll(); syncBuiltinESMExports()
    for (const path of files) fs.unlinkSync(path)
    for (const dir of [...dirs].sort((a, b) => b.length - a.length)) fs.rmdirSync(dir)
  })
  put('.git', 'gitdir: elsewhere')
  return { root, put }
}

test('标记、语义和模型按需查询；每次请求各有独立的缓存', t => {
  const { root, put } = fixture(t)
  const calls = []
  for (const name of ['openSync', 'readSync', 'opendirSync', 'lstatSync']) {
    const original = fs[name]
    t.mock.method(fs, name, (...args) => { calls.push(name); return original(...args) })
  }
  syncBuiltinESMExports()
  const first = workspace(root)
  assert.deepEqual(calls, [])
  assert.equal(first.candidate, false)
  assert.ok(!calls.some(m => ['openSync', 'opendirSync', 'readSync'].includes(m)))
  put('build.gradle', "plugins { id 'fabric-loom' }")
  assert.equal(first.candidate, false)
  const second = workspace(root)
  assert.equal(second.candidate, true)
  assert.equal(second.minecraft, true)
  assert.equal(calls.filter(m => m === 'readSync').length, 1)
  assert.equal(calls.includes('opendirSync'), false)
  assert.equal(second.model, false)
  const count = calls.length
  assert.deepEqual({ ...second }, { candidate: true, minecraft: true, model: false })
  assert.equal(calls.length, count)
  put('build.gradle', "plugins { id 'java' }")
  put('weapon.BBMODEL')
  assert.deepEqual({ ...workspace(root) }, { candidate: true, minecraft: false, model: true })
})

test('仓库边界阻止上溯和跨库 include；只取配置前缀，不遍历子树', t => {
  const { root, put } = fixture(t)
  put('build.gradle', "plugins { id 'fabric-loom' }")
  put('inner/.git/HEAD')
  put('inner/settings.gradle', "include 'foreign', ':..:outside', 'nested'")
  put('inner/foreign/.git', 'gitdir: elsewhere')
  put('inner/foreign/build.gradle', "plugins { id 'fabric-loom' }")
  put('inner/nested/build.gradle', ' '.repeat(rules.limits.bytes) + "plugins { id 'fabric-loom' }")
  put('inner/ignored/build.gradle', "plugins { id 'fabric-loom' }")
  const opened = [], reads = []
  const { openSync, readSync } = fs
  t.mock.method(fs, 'openSync', (path, flags) => { opened.push(path); return openSync(path, flags) })
  t.mock.method(fs, 'readSync', (fd, buffer) => { reads.push(buffer.length); return readSync(fd, buffer) })
  for (const name of ['readFileSync', 'readdirSync', 'opendirSync']) t.mock.method(fs, name, () => assert.fail(name))
  syncBuiltinESMExports()
  assert.equal(workspace(join(root, 'inner')).minecraft, false)
  assert.deepEqual(opened, [join(root, 'inner/settings.gradle'), join(root, 'inner/nested/build.gradle')])
  assert.deepEqual(reads, [rules.limits.bytes, rules.limits.bytes])
})

test('模型查询最多取本层固定数量的条目，结束后关闭目录句柄', t => {
  const { root } = fixture(t)
  let count = 0, closed = false
  t.mock.method(fs, 'opendirSync', cwd => {
    assert.equal(cwd, root)
    return {
      readSync() { return { isFile: () => true, name: ++count > rules.limits.entries ? 'tail.bbmodel' : 'ordinary.txt' } },
      closeSync() { closed = true },
    }
  })
  syncBuiltinESMExports()
  assert.equal(workspace(root).model, false)
  assert.equal(count, rules.limits.entries)
  assert.equal(closed, true)
})

test('单独宿主跳过引文，用同一声明里的字段核实版本目录依赖', t => {
  const { root, put } = fixture(t)
  put('build.gradle', 'description = "mappings(loom.officialMojangMappings())"')
  assert.equal(workspace(root).minecraft, false)
  put('gradle/libs.versions.toml', '[libraries]\na={name="fabric-loader", group="example"}\nb={name="example", group="net.fabricmc"}')
  assert.equal(workspace(root).minecraft, false)
  put('gradle/libs.versions.toml', '[libraries]\na={name="fabric-loader", version.ref="loader", group="net.fabricmc"}')
  assert.equal(workspace(root).minecraft, true)
})

test('仅有 JS 与相对规则副本的宿主可独立识别，规则变更只影响该副本', async t => {
  const { root, put } = fixture(t)
  put('独立 宿主/package.json', '{"type":"module"}')
  const entry = put('独立 宿主/workspace.js', fs.readFileSync(new URL('../workspace.js', import.meta.url)))
  const copy = structuredClone(rules)
  copy.declarations.plugin.recognize.minecraft = 'example-only-plugin'
  put('独立 宿主/project-markers.json', JSON.stringify(copy))
  put('build.gradle', "plugins { id 'example-only-plugin' }")
  const local = await import(pathToFileURL(entry))
  assert.equal(local.workspace(root).minecraft, true)
  assert.equal(workspace(root).minecraft, false)
  for (const cwd of ['', undefined, join(root, 'missing'), join(root, 'build.gradle')]) {
    assert.deepEqual({ ...local.workspace(cwd) }, { candidate: false, minecraft: false, model: false })
  }
})
