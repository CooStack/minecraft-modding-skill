import assert from 'node:assert/strict'
import test from 'node:test'
import { registerPalettes } from '../palettes.js'

function fixture(t) {
  const hooks = {}, f = {agent:{id:'a',session:{id:'a'}},controller:new AbortController()}
  const signal = f.controller.signal
  registerPalettes({
    get:name=>name==='subagents'?{rootOf:()=>f.root}:undefined,
    tools:{register(tool){ f.tool = tool; return () => {} },get:()=>f.hidden ? undefined : f.tool},
    workingDirectory:{get:()=>undefined,host:()=>f.remote},
    provide(name,api){assert.equal(name,'minecraftPalettes'); f.api=api},
    effect(setup){t.after(setup())}, on(name,fn){hooks[name]=fn},
  })
  f.step = (text,agent=f.agent,extra=[],kind='user') => {
    const messages=[{id:'m',source:typeof kind==='string'?{kind}:kind,content:[{type:'text',text}]}]
    return hooks['agent/pre-step']({messages,agent,signal},async()=>({kind:'enter',messages:[...messages,...extra]}))
  }
  f.after = async (name,args,value,opts={}) => {
    const decision=opts.decision??{kind:'accept'}
    const result=await hooks['tools/post-execute']({agent:f.agent,signal,name,arguments:args,...opts.exec},
      {isError:!!opts.error,value},async()=>decision)
    if (!result.additionalContexts) assert.equal(result,decision)
    return result.additionalContexts?.find(m=>m.source.kind==='minecraft-palette')?.content[0].text
  }
  f.skill = opts=>f.after('skill',{name:'ai-pixel-bench'},{name:'ai-pixel-bench'},opts)
  f.materials = (args={},value={total:0},opts)=>f.after('pixel_bench',{action:'materials',...args},{ok:true,...value},opts)
  f.read = input=>f.tool.execute(input,{agent:f.agent,signal})
  return f
}

test('结构化服务和智能体简报指向同一张卡，错误与取消可见',async t=>{
  const f=fixture(t)
  assert.equal(f.api.schema,1)
  const page=await f.api.read({query:'机械动力 黄铜锭',version:'1.21.1'})
  assert.equal(page.items[0].dominant.color,'#995a3dff')
  const text=await f.read({id:page.items[0].id})
  assert.ok(text.includes(page.items[0].resource) && text.includes(page.items[0].dominant.color))
  await assert.rejects(f.api.read({id:'不存在'}),/未找到色卡/)
  await assert.rejects(f.api.read({query:'铜'},AbortSignal.abort()),{name:'AbortError'})
})

test('读取技能时直接取得候选；目录不重复发卡，建模仍提供相邻面提示',async t=>{
  const f=fixture(t)
  await f.step('MC 做黄铜包边和樱花木柄的工具')
  const text=await f.skill()
  assert.match(text,/create:item\/brass_ingot/)
  assert.match(text,/minecraft:block\/cherry_planks/)
  assert.match(text,/按部件/)
  assert.match(text,/pixel_bench\(\{action:"palette",id\}/)
  assert.equal(await f.after('pixel_bench',{action:'catalog',topic:'surface'},{ok:true}),undefined)
  assert.match(await f.after('bb_catalog',{names:['uv','surface']},[]),/代表面和邻面/)
  await f.step('Blockbench 制作玻璃模型贴图')
  assert.equal(await f.after('bb_catalog',{name:'constraint'},[]),undefined)
  assert.match(await f.after('bb_catalog',{name:'paint_face'},[]),/minecraft:block\/glass/)
  await f.step('MC 氧化铜块图标')
  assert.match(await f.after('pixel_bench',{action:'catalog',topic:'workflow'},{ok:true}),/oxidized_copper/)
})

test('画板多件查询只补空结果，保留已命中、筛选、翻页和失败',async t=>{
  const f=fixture(t)
  await f.step('MC 画几个图标')
  const queries=['番茄','铜锭','机械动力 黄铜锭']
  const text=await f.materials({args:{queries}},{results:[{total:0},{total:3},{total:0}]})
  assert.match(text,/farmersdelight:item\/tomato/)
  assert.match(text,/create:item\/brass_ingot/)
  assert.doesNotMatch(text,/copper_ingot/)
  for(const extra of [{category:'block'},{compare:true},{page:1},{textPage:1},{offset:2},{references:false},{id:'foo'}]) {
    assert.equal(await f.materials({query:'番茄',...extra}),undefined)
  }
  assert.equal(await f.materials({query:'番茄'},{total:1}),undefined)
  assert.equal(await f.materials({query:'番茄'},{ok:false,total:0}),undefined)
  await f.step('MC 26.4 画配件')
  assert.doesNotMatch(await f.materials({query:'机械动力 黄铜锭'}),/#995a3dff/)
  await f.step('新任务：MC 画番茄，改为 1.5 倍大小')
  assert.match(await f.materials({query:'番茄'}),/farmersdelight:item\/tomato/)
})

test('委派用宿主的直属 relay 消息，继承主任务的来源限制',async t=>{
  const f=fixture(t), agent={id:'b',session:{id:'b',header:{origin:'subagent',parentSession:'a'}}}
  f.root=f.agent
  const relay={kind:'agent-message',form:'relay',senderSessionId:'a'}
  await f.step('画机械动力的黄铜锭',agent,[],{...relay,senderSessionId:'other'})
  assert.equal(await f.skill({exec:{agent}}),undefined)
  await f.step('画机械动力的黄铜锭',agent,[],relay)
  assert.match(await f.skill({exec:{agent}}),/create:item\/brass_ingot/)
  await f.step('本任务禁止参考')
  await f.step('画 MC 的橡木木板',agent,[],relay)
  assert.equal(await f.skill({exec:{agent}}),undefined)
})

test('封闭作画和指定底稿同时约束两种目录、技能直达、手查与社区补查',async t=>{
  const f=fixture(t)
  for (const restriction of ['一切参考图都禁止查看','不要看任何贴图','不允许使用原版素材','禁止查阅任何原版或社区色卡',
    '原版和社区色卡一律不许查','只能使用附件里的配色','只按给定文字','only use the attached palette']) {
    const decision=await f.step(`新任务：MC 画玻璃模型贴图，${restriction}`,f.agent,[{source:{kind:'skill-invocation',name:'ai-pixel-bench'}}])
    assert.equal(decision.messages.length,2,restriction)
    assert.equal(await f.after('bb_catalog',{name:'uv'},[]),undefined,restriction)
    assert.equal(await f.after('pixel_bench',{action:'catalog',topic:'lighting'},{ok:true}),undefined,restriction)
    assert.equal(await f.materials({query:'番茄'}),undefined,restriction)
    assert.throws(()=>f.read({query:'玻璃'}),/未启用/,restriction)
    await assert.rejects(f.api.read({query:'番茄'},undefined,f.agent),/未启用/,restriction)
  }
  await f.step('新任务：MC 画玻璃和黄铜锭，不许查任何模组色卡')
  const text=await f.after('bb_catalog',{name:'surface'},[])
  assert.match(text,/minecraft:block\/glass/)
  assert.doesNotMatch(text,/create:item\/brass_ingot/)
  assert.throws(()=>f.read({query:'番茄',source:'community'}),/限定原版/)
  await f.step('新任务：MC 画黄铜锭，可以参考模组色卡')
  assert.match(await f.skill(),/create:item\/brass_ingot/)
})

test('禁参、续做及原版限制适用于自动路径和直接查询',async t=>{
  const f=fixture(t)
  for (const restriction of ['不许参考','禁止参考','禁用色库','仅用我提供的图','不使用该技能','不要参考其他作品','no external references','不能参考任何素材','禁止使用任何外部资料']) {
    await f.step(`MC 用玻璃画贴图，${restriction}`)
    assert.equal(await f.skill(),undefined,restriction)
    assert.equal(await f.materials({query:'番茄'}),undefined)
    assert.throws(()=>f.read({query:'番茄'}),/未启用/)
    await assert.rejects(f.api.read({query:'番茄'},undefined,f.agent),/未启用/)
  }
  await f.step('MC 画番茄，禁止参考')
  await f.step('番茄再红一点')
  assert.equal(await f.materials({query:'番茄'}),undefined)
  await f.step('把番茄改成金属质感')
  await assert.rejects(f.api.read({query:'番茄'},undefined,f.agent),/未启用/)
  await f.step('继续修改，现在允许参考')
  assert.ok((await f.api.read({query:'番茄'},undefined,f.agent)).total)
  await f.step('MC 只可以参考我给你的图片')
  await assert.rejects(f.api.read({query:'番茄'},undefined,f.agent),/未启用/)
  await f.step('MC 只参考原版，不参考社区模组')
  assert.ok((await f.api.read({query:'玻璃',source:'vanilla'},undefined,f.agent)).total)
  await assert.rejects(f.api.read({query:'番茄',source:'community'},undefined,f.agent),/限定原版/)
  await f.step('整项任务禁止参考')
  await f.step('继续用玻璃画 MC 贴图')
  assert.equal(await f.skill(),undefined)
  await f.step('新任务：MC 只准参考原版，画黄铜锭和白桦木板')
  const text=await f.skill()
  assert.match(text,/birch_planks/)
  assert.doesNotMatch(text,/brass_ingot|copper_ingot/)
  assert.equal(await f.materials({query:'番茄'}),undefined)
  assert.throws(()=>f.read({status:true}),/限定原版/)
  await assert.rejects(f.read({id:'f303c61260db1266c77409dc'}),/未找到色卡/)
  assert.match(await f.read({query:'玻璃',limit:1}),/minecraft:block\/glass/)
})

test('子代理与主代理各读本轮；拒绝、被替换或不相关的回执不引入色卡',async t=>{
  const f=fixture(t),agent={id:'child',session:{id:'child',header:{origin:'subagent'}}}
  await f.step('MC 画番茄，禁参')
  await f.step('MC 画红石粉',agent)
  assert.match(await f.skill({exec:{agent}}),/minecraft:item\/redstone/)
  assert.equal(await f.skill(),undefined)
  await f.step('MC 画番茄',f.agent,[],'tool')
  assert.equal(await f.skill(),undefined)
  for(const text of ['画普通蔬菜插画，番茄','MC 只做灰模','非 MC 项目画玻璃']) {
    await f.step(text)
    assert.equal(await f.skill(),undefined)
  }
  await f.step('MC 画番茄')
  for (const opts of [{error:true},{exec:{host:{id:'remote'}}},{decision:{kind:'block'}},
    {decision:{kind:'accept',content:[]}},{decision:{kind:'accept',value:null}}]) assert.equal(await f.skill(opts),undefined)
  f.hidden=true; assert.equal(await f.skill(),undefined); f.hidden=false
  f.remote=true; assert.equal(await f.skill(),undefined); f.remote=false
  assert.equal(await f.after('skill',{name:'other'},{name:'other'}),undefined)
  assert.equal(await f.after('pixel_bench',{action:'catalog',topic:'frames'},{ok:true}),undefined)
  f.controller.abort()
  assert.equal(await f.skill(),undefined)
})
