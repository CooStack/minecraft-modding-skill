// 可选离线集成测试：用 DSH 自带的 Node 运行，参数为可信的画板、Blockbench 插件源码目录。
import assert from 'node:assert/strict'
import { createRequire } from 'node:module'
import { join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import * as guide from '../scripts/dsh/index.js'

const [bench, bb, bundle] = process.argv.slice(2)
const require = createRequire(join(process.env.DSH_INSTALL_DIR, 'package.json'))
const pkg = name => require('@deepseek-ai/'+name)
const from = (base,file) => import(pathToFileURL(resolve(base,file)))
const {skill} = await from(bench,'src/host/guide.js')
const {definitions} = await from(bench,'src/host/tools.js')
const {materials} = await from(bench,'src/materials/library.js')
const {initialTools} = await from(bb,'core/agent.js')
const {bindAgentTools} = await from(bb,'dsh-plugin/index.js')
const ctx = new (pkg('cordis').Context)()
ctx.provide('systemPrompt',{tools(){}})
ctx.provide('workingDirectory',{get:()=>process.cwd(),ensure:()=>process.cwd(),host:()=>undefined})
ctx.provide('agents',{})
ctx.provide('attachments',{})
ctx.provide('sandboxPolicy',{resolve:({session})=>({sessionId:session.id,mode:'read-only',workspaceRoot:process.cwd()})})
const stack = [pkg('dsh-tools').ToolsService,pkg('dsh-skill').SkillRegistry,
  pkg('dsh-tool-registry-native'),pkg('dsh-tool-skill')].map(p=>ctx.plugin(p))
await new Promise(setImmediate)
if (bundle) {
  const board = ctx.plugin(await from(bundle,'index.js'),{roots:[]})
  await board
  stack.push(board)
} else {
  ctx.skills.register(skill)
  ctx.tools.register(definitions(null,args=>({ok:true,...materials(args)}))[0])
}
const agent = {id:'local',session:{id:'local',header:{},surface:{nodes:[]},seq:0}}
const signal = new AbortController().signal
// 真实工具注册、参数与回执转换；只替换编辑器传输层，不创建工程。
bindAgentTools(ctx,{tools:()=>initialTools().filter(t=>['bb_catalog','bb_call'].includes(t.name)),
  call:async (name,args)=>{assert.notEqual(args.name,'palette');return {content:[{type:'text',text:name}]}}},null,agent)
const invoke = async (name,args) => {
  const result = await ctx.tools.execute({agent,signal,calls:[{type:'tool-call',id:'call',name,arguments:JSON.stringify(args)}]})
  const value = result.results[0].result
  assert.equal(value.isError,false,JSON.stringify(value.error))
  return {value:value.value,text:value.content[0].text,notes:result.additionalContexts.map(m=>m.content[0].text)}
}
const enter = async text => {
  const messages = [{id:'test',role:'user',source:{kind:'user'},content:[{type:'text',text}]}]
  const result = await ctx.waterfall('agent/pre-step',{agent,signal,messages,turn:1},async()=>({kind:'enter',messages}))
  return result.messages.filter(m=>m.source.kind==='minecraft-palette').map(m=>m.content[0].text)
}
const load = () => invoke('skill',{name:skill.name})
const colors = () => invoke('pixel_bench',{action:'materials',queries:['机械动力 黄铜锭','番茄','铜锭']})
const boardQuery = input => invoke('pixel_bench',{action:'palette',args:input})
const modelQuery = input => invoke('bb_call',{name:'palette',args:input,raw:true})
if (bundle) {
  assert.equal((await boardQuery({query:'铜锭'})).value.code,'PALETTE_UNAVAILABLE')
  await assert.rejects(modelQuery({query:'铜锭'}),/Minecraft Guide/)
}
const before = await colors(), original = await load()
assert.deepEqual(before.value.results.map(r=>r.total).slice(0,2),[0,0])
assert.deepEqual(original.notes,[])
const fiber = ctx.plugin(guide,{reviewGateEnabled:false})
await new Promise(setImmediate)
const service = ctx.get('minecraftPalettes')
assert.equal(service.schema,1)
const brass = (await service.read({query:'机械动力 黄铜锭',limit:1})).items[0]
assert.equal(brass.resource,'create:item/brass_ingot')
await enter('MC 画机械动力黄铜锭和番茄')
const painting = await load()
assert.deepEqual(painting.value,original.value)
assert.ok(painting.notes[0]?.includes(brass.dominant.color),JSON.stringify(painting.notes))
assert.match(painting.notes[0],/farmersdelight:item\/tomato/)
const after = await colors()
assert.deepEqual(after.value,before.value)
assert.match(after.notes[0],/create:item\/brass_ingot/)
assert.doesNotMatch(after.notes[0],/minecraft:item\/copper_ingot/)
assert.match((await invoke('mc_palette',{id:brass.id})).value, /#995a3dff/)
if (bundle) {
  assert.match((await invoke('bb_catalog',{name:'palette'})).text,/bb_call/)
  assert.match((await invoke('bb_catalog',{names:['palette','uv']})).value.at(-1).text,/bb_call/)
  const animated={id:'ea81a532a4ddd92fc40ed393'}
  assert.match((await boardQuery(animated)).text,/32 帧按时长加权合计[\s\S]*加权频次/)
  assert.match((await invoke('bb_call',{name:'palette',args:animated})).text,/32 帧按时长加权合计/)
  assert.match((await invoke('bb_call',{name:'palette',args:{id:brass.id}})).text,/#995a3dff/)
  for (const args of [{query:'黄铜锭',mod:'create',version:'1.21.1',limit:1},{id:brass.id,limit:4},
    {queries:['番茄','白桦木板'],limit:1},{id:'3149402e2019a38df1378efe',biome:'swamp',frame:0},
    {query:'aether:entity/mobs/slider/slider_awake_glow',pack:'classic_base',limit:1},
    {query:'missing:example/texture'},{status:true}]) {
    const page=await boardQuery(args), json=JSON.parse((await modelQuery(args)).text)
    assert.deepEqual(page.value,{...json,ok:true})
    assert.deepEqual(json,await service.read(args,signal,agent))
    if (args.mod) assert.match(page.text,/#995a3dff/)
    console.log('shared:',JSON.stringify(args),json.item?.dominant?.color??json.items?.[0]?.id??json.total??json.results.length)
  }
  await enter('MC 只准参考原版，画一块玻璃')
  assert.equal((await boardQuery({id:brass.id})).value.ok,false)
  await assert.rejects(modelQuery({id:brass.id}),/未找到色卡/)
}
assert.match((await enter('/ai-pixel-bench MC 画橡木木板'))[0],/minecraft:block\/oak_planks/)
await enter('Blockbench 给模型绘制玻璃贴图')
assert.match((await invoke('bb_catalog',{name:'surface'})).notes[0],/minecraft:block\/glass/)
await enter('MC 画机械动力黄铜锭，禁止参考')
assert.deepEqual((await load()).notes,[])
assert.deepEqual((await colors()).notes,[])
if (bundle) {
  assert.equal((await boardQuery({query:'黄铜锭'})).value.ok,false)
  await assert.rejects(modelQuery({query:'黄铜锭'}),/未启用本地色卡/)
}
await fiber.dispose()
assert.equal(ctx.get('minecraftPalettes'),undefined)
assert.equal(ctx.tools.get('mc_palette'),undefined)
if (bundle) {
  assert.equal((await boardQuery({query:'玻璃'})).value.code,'PALETTE_UNAVAILABLE')
  assert.deepEqual((await colors()).value,before.value)
}
for (const entry of stack.reverse()) await entry.dispose()
console.log('DSH native + skill / slash + Pixel Bench + BB catalog transport fixture + service + unload: OK')
