import test from 'node:test'
import assert from 'node:assert/strict'
import { registerGate, delivery, inspectGate } from '../review.js'
import { reviewEvents } from './history-fixture.js'
import { apply } from '../index.js'
import { mkdtempSync, mkdirSync, readdirSync, readFileSync, renameSync, rmSync, writeFileSync } from 'node:fs'
import { join, sep } from 'node:path'
import { tmpdir } from 'node:os'
import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { fileURLToPath } from 'node:url'

const chunks = [
  {type:'block-start', index:0, blockType:'text'},
  {type:'text-delta', index:0, text:'已通过'},
  {type:'block-end', index:0, block:{type:'text',text:'已通过'}},
  {type:'usage',usage:{outputTokens:7}},
  {type:'finish',reason:{kind:'stop'},replayState:{response:'已通过'}},
]
function fixture(verify, register = registerGate) {
  const listeners = {}, steers = [], writes = []
  const agent = {id:'a',session:{id:'a',header:{},append(type, {todos}) {
    assert.equal(type, 'todo/write')
    assert.equal(new Set(todos.map(t=>t.content)).size, todos.length)
    assert.ok(todos.filter(t=>t.status==='in_progress').length <= 1)
    writes.push(todos)
  }},steer:m=>steers.push(m)}
  const payload = {agent, turn:1, signal:new AbortController().signal}
  const ctx = {workingDirectory:{host:()=>null,get:()=>process.cwd()},systemPrompt:{section:s=>ctx.policy=s},on(name,fn,options){
    const inner = listeners[name]
    listeners[name] = options?.prepend ? (payload,next)=>fn(payload,()=>inner(payload,next)) : fn
  }}
  ctx.effect = setup => { listeners.dispose = setup() }
  ctx.get = key => {
    assert.equal(key, 'sessionProjections')
    return {getProjections(session, keys) {
      assert.equal(session,agent.session); assert.deepEqual(keys,['todos'])
      return {values:{todos:writes.at(-1) ?? null}}
    }}
  }
  const config = {}
  const task = register(ctx,config,verify)
  const start = (text='MC 制作一个火球术') => {
    const messages = [{id:'q',source:{kind:'user'},content:[{type:'text',text}]}]
    return listeners['agent/pre-step']({...payload,messages},async()=>({kind:'enter',messages}))
  }
  const run = (stream=chunks,extra={})=>Array.fromAsync(listeners['llm/stream']({sessionId:'a',toolHistory:undefined,...extra},async function*(){yield* stream}))
  return {start,run,ctx,config,steers,writes,payload,stop:()=>listeners['agent/turn-stopping'](payload),listeners,task:()=>task('a')}
}

const reply = text => [{type:'text-delta',index:0,text},{type:'finish',reason:{kind:'stop'},replayState:{response:text}}]

const maintenance = `请直接修复 Minecraft Modding Guide 的交付接管误触发和重复验收问题，并补自动化回归测试。
7. 已有真实失败必须保留，并在返修后对受影响项按原条件复审。
8. 检查工作区并发变化的归属。不要静默忽略共享构建文件。
9. 已有 directTexture、reuse、texturesOnly:true，先验证实际行为。已盲审的 AI 贴图按授权先提交正式资源，再跑普通构建和必要实机验收。
至少覆盖“帮我修复雪松贴图”。只用隔离夹具和模拟宿主事件。`

test('多段插件验收清单不能把后文示例串到“并在”后；实际模组任务仍接管',()=>{
  assert.equal(delivery(maintenance,process.cwd()),false)
  assert.equal(delivery('修复 Minecraft Modding Guide。\n1. 补回归测试，并在测试中验证贴图复用。',process.cwd()),false)
  assert.equal(delivery('请修复 Minecraft Modding Guide，并在模组里修复贴图',process.cwd()),true)
})

test('升级时重判旧接管的原委托，不复活文字与插件维护误单；保留真实 MC 单',async()=>{
  for(const [prompt,n] of [[maintenance,0],['给我提示词，让他修复',0],['修复 MC 缺图',1]]) {
    const prior=fixture(),marker=(await prior.start()).messages.at(-1)
    const session=prior.payload.agent.session, state=marker.source.state
    const h=reviewEvents(session,process.cwd(),{...marker,source:{kind:'minecraft-delivery-review',form:'recall'}})
    const message=text=>({role:'user',source:{kind:'user'},content:[{type:'text',text}]})
    h.events.splice(1,0,{type:'step/start',data:{turn:1,step:1}},{type:'user/message',surfaceOp:'append',data:message(prompt)})
    if(n) h.events.splice(3,0,{type:'user/message',surfaceOp:'append',data:message('不要改代码')})
    h.events.push({type:'user/message',surfaceOp:'append',data:message('完成后直接部署')},
      {type:'user/message',surfaceOp:'append',data:{...marker,content:[{type:'text',text:'交付检查未通过，继续原任务。'}]}})
    h.events.forEach((e,i)=>e.seq=i)
    let calls=0
    const cold=fixture(async task=>{calls++;assert.equal(task.state,state);return 'missing'})
    cold.payload.agent.session=session;cold.ctx.get=()=>undefined
    await cold.start('');const out=await cold.run();cold.stop()
    assert.equal(calls,n,prompt);assert.equal(cold.steers.length,n)
    if (!n) assert.deepEqual(out,chunks)
  }
})

test('真实 MC 工作区按当前委托决定是否核验，非交付保留完整原答',async t=>{
  const root=mkdtempSync(join(tmpdir(),'guide-intent-'))
  const build=join(root,'build.gradle')
  writeFileSync(build,"plugins { id 'fabric-loom' }")
  t.after(()=>{ rmSync(build); rmSync(root,{recursive:true}) })
  for (const [prompt, n] of [['给我提示词，让他修复',0],['把问题整理给另一个智能体',0],['为什么 runClient 还是旧图',0],
    ['只读分析 Guide 为什么拦截“修改贴图”',0],['帮我修复雪松贴图',1],['写一段提示词，然后你也把模组里的缺图修好',1]]) {
    let calls=0
    const f=fixture(async()=>{calls++;return 'missing'})
    f.ctx.workingDirectory.get=()=>root
    const input=reply('请按这个方案修复。')
    await f.start(prompt)
    const out=await f.run(input);f.stop()
    assert.equal(calls,n,prompt);assert.equal(f.steers.length,n,prompt)
    if (!n) {assert.deepEqual(out,input);assert.equal(f.task(),undefined)}
    else assert.doesNotMatch(JSON.stringify(out),/按这个方案/)
  }
})

test('开发中插问、报告进度、暂停与显式恢复沿用同一账；待交付时换措辞仍核实',async()=>{
  const calls=[]
  const f=fixture(async task=>{calls.push(task.state);return 'missing'})
  await f.start();const state=f.task().state
  for(const text of ['裁剪报错是哪个插件？','先汇报进度','说一下为什么卡住了','暂停一下，等我说继续']) {
    await f.start(text)
    const input=reply('正在排查采集插件。')
    assert.deepEqual(await f.run(input),input,text);f.stop()
    assert.equal(calls.length,0);assert.equal(f.steers.length,0)
  }
  f.payload.turn++
  await f.start('现在怎么样了？');assert.deepEqual(await f.run(reply('仍在等待')),reply('仍在等待'));f.stop()
  assert.equal(calls.length,0);assert.equal(f.steers.length,0)
  f.payload.turn++
  assert.ok((await f.start('继续')).messages.at(-1).content[0].text.includes(state))
  for (const text of ['可以拿去用了','这里是最终结果','等评委回来再说']) {
    assert.notDeepEqual(await f.run(reply(text)),reply(text));f.stop();f.stop()
  }
  assert.deepEqual(calls,[state,state,state]);assert.equal(f.steers.length,1)
})

test('只对真实的子代理等待让行，完成声明和无证据口头等待不能跳过 gate',async()=>{
  const calls=[]
  const f=fixture(async task=>{calls.push(task.state);return 'missing'})
  const marker=(await f.start()).messages.at(-1),state=f.task().state
  const events=reviewEvents(f.payload.agent.session,process.cwd(),marker)
  events.spawn();await f.start('')
  const input=reply('正在等待子代理返回。')
  assert.deepEqual(await f.run(input),input);f.stop()
  assert.equal(f.steers.length,0);assert.equal(calls.length,0)
  const claim=reply('正在等待子代理返回。所有内容均可直接使用。')
  assert.notDeepEqual(await f.run(claim),claim);f.stop()
  assert.deepEqual(calls,[state]);assert.equal(f.steers.length,1)
  events.answer('观察结果');await f.start('')
  assert.notDeepEqual(await f.run(input),input);f.stop()
  assert.deepEqual(calls,[state,state]);assert.equal(f.steers.length,1)
})

test('热重载后的 pre-step 只恢复真实同任务两次回信，待对照时不替换评委',async()=>{
  const f=fixture(),marker=(await f.start()).messages.at(-1)
  const h=reviewEvents(f.payload.agent.session,process.cwd(),marker)
  h.spawn();h.answer('匿名首读');h.follow()
  const states=[]
  const fresh=fixture(async task=>{
    states.push(task.state)
    return task.reviewers.get('reader') ? '' : [{id:'risk.texture',title:'对照',status:'STALE',missingReview:[{name:'reader',stage:task.stages.get('reader')}]}]
  })
  fresh.payload.agent.session=f.payload.agent.session
  fresh.ctx.get=()=>undefined
  await fresh.start('');assert.notDeepEqual(await fresh.run(),chunks);fresh.stop()
  assert.match(fresh.steers[0].content[0].text,/等对照回信/)
  assert.doesNotMatch(fresh.steers[0].content[0].text,/换人|重开/)
  h.answer('对照完成');await fresh.start('');assert.deepEqual(await fresh.run(),chunks);fresh.stop()
  assert.deepEqual(states,[f.task().state,f.task().state]);assert.equal(fresh.steers.length,1)
})

test('接管提示已履行过一次，热重载不再为同一阻塞追加提醒',async()=>{
  let gates=0
  const verify=async()=>{gates++;return [{id:'core.verify',title:'核对',status:'PENDING'}]}
  const f=fixture(verify), marker=(await f.start()).messages.at(-1)
  await f.run();f.stop();assert.equal(f.steers.length,1)
  const h=reviewEvents(f.payload.agent.session,process.cwd(),marker)
  h.events.push({type:'user/message',seq:h.events.length,data:f.steers[0],surfaceOp:'append'})
  const cold=fixture(verify);cold.payload.agent.session=f.payload.agent.session;cold.ctx.get=()=>undefined
  await cold.start('');const result=await cold.run();cold.stop()
  assert.equal(gates,2);assert.equal(cold.steers.length,0);assert.match(JSON.stringify(result),/停止自动续跑/)
})

test('同轮插问只放行当次解释，返回开发步骤后恢复核验',async()=>{
  let calls=0
  const f=fixture(async()=>{calls++;return 'missing'})
  await f.start();const state=f.task().state
  await f.start('为什么 runClient 还是旧图？')
  assert.deepEqual(await f.run(reply('普通构建只读正式资源。')),reply('普通构建只读正式资源。'));f.stop()
  assert.equal(calls,0);assert.equal(f.steers.length,0)
  await f.start('继续修复模组贴图')
  assert.equal(f.task().state,state);assert.notDeepEqual(await f.run(),chunks);f.stop()
  assert.equal(calls,1);assert.equal(f.steers.length,1)
})

test('用户暂停后普通确认不恢复，带工作对象的明确继续仍使用原任务',async()=>{
  let calls=0
  const f=fixture(async()=>{calls++;return 'missing'})
  await f.start();const state=f.task().state
  await f.start('先暂停');await f.start('好的')
  const input=reply('等你确认后再继续。')
  assert.deepEqual(await f.run(input),input);f.stop();assert.equal(calls,0);assert.equal(f.steers.length,0)
  f.payload.turn++;await f.start('继续修复 MC 模组里的缺图')
  assert.equal(f.task().state,state);assert.notDeepEqual(await f.run(),chunks);f.stop()
  assert.equal(calls,1);assert.equal(f.steers.length,1)
})

test('中断后插问再继续，重放同一工作区旧账的已完成委派',async()=>{
  let gates=0
  const f=fixture(async()=>{gates++; return 'missing'})
  const marker=(await f.start()).messages.at(-1)
  const h=reviewEvents(f.payload.agent.session,process.cwd(),marker)
  h.spawn();h.answer('首读为石块');h.follow();h.answer('同样本明度一致')
  await f.start('');assert.equal(f.task().reviewers.get('reader'),true)
  const emit=(type,data)=>h.events.push({seq:h.events.length,type,data,surfaceOp:'append'})
  emit('turn/end',{turn:1,reason:{kind:'interrupted'}});emit('turn/start',{turn:2});f.payload.turn=2
  const question=(await f.start('为什么卡住？')).messages[0]
  emit('user/message',{...question,role:'user'})
  assert.deepEqual(await f.run(reply('正在确认原因')),reply('正在确认原因'));f.stop()
  emit('turn/end',{turn:2,reason:{kind:'completed'}});emit('turn/start',{turn:3});f.payload.turn=3
  const resumed=await f.start('继续')
  for(const msg of resumed.messages) emit('user/message',{...msg,role:'user'})
  await f.start('');assert.equal(f.task().state,marker.source.state)
  assert.equal(f.task().reviewers.get('reader'),true);assert.equal(gates,0);assert.equal(f.steers.length,0)
})

test('图像未载入与待依赖保留阻塞，不自动要求改稿或重复换评委', async()=>{
  for(const textureBlock of ['image','dependency']) {
    const f=fixture(async()=>[{id:'risk.texture',title:'盲审',status:'BLOCKED',textureBlock}])
    await f.start();const out=await f.run();f.stop();await f.run();f.stop()
    assert.match(JSON.stringify(out),textureBlock==='image'?/加载|图片/:/依赖/)
    assert.doesNotMatch(JSON.stringify(f.steers),/新评委|换人/);assert.ok(f.steers.length<=1)
  }
})

test('missing ledger withholds replay without claiming a permission denial', async()=>{
  const f=fixture()
  assert.equal((await f.start()).messages.length,2)
  const out=await f.run()
  assert.doesNotMatch(JSON.stringify(out),/已通过/)
  assert.match(out.find(c=>c.type==='text-delta').text,/正在补验.*未找到/)
  assert.deepEqual(out.find(c=>c.type==='usage'),chunks[3])
  f.stop();assert.equal(f.steers.length,1)
  assert.match(f.writes[0][0].content,/未找到/)
  for (let i=2; i<=6; i++) {
    assert.match(JSON.stringify(await f.run()),/停止自动续跑/)
    f.stop(); f.stop(); assert.equal(f.steers.length,1)
  }
  assert.equal(f.writes.length,2)
  assert.equal(f.writes.at(-1)[0].status,'pending')
  assert.match(f.steers.at(-1).content[0].text,/缺账时/)
  assert.doesNotMatch(f.steers.at(-1).content[0].text,/launch:true/)
})

test('only newly resolved checks continue on the same ledger, preserving other native tasks', async () => {
  const checks = ['extra.artwork', 'ingame.run', 'risk.visual'].map((id,i)=>({id,status:'BLOCKED',title:['核对材质','运行场景','观察画面'][i],note:'等待测试世界\n```text\n'+'证据路径'.repeat(250)}))
  let issue = checks
  const f = fixture(async () => issue)
  const state = (await f.start('Minecraft 验收水面着色器')).messages.at(-1).content[0].text.match(/--state "([^"]+)"/)[1]
  const prior = {content:'完成实现',status:'completed'}
  f.writes.push([prior])
  {
    const out = await f.run()
    const text = out.find(c => c.type === 'text-delta').text
    assert.match(text, /核对材质.*待处理 3 项/)
    assert.equal(out.find(c => c.type === 'block-end').block.text, text)
    f.stop()
    assert.ok(f.steers[0].content[0].text.includes(state))
    assert.equal(f.writes.at(-1).length,4)
    assert.deepEqual(f.writes.at(-1).slice(1).map(t=>t.status), ['in_progress','pending','pending'])
    assert.match(f.steers[0].content[0].text,/launch:false.*request_mod.*launch:true.*prepareId/)
  }
  const other = {content:'保存录像',status:'in_progress'}
  f.writes.push([prior,other])
  issue = checks.slice(1).map(r=>({...r,status:'STALE'}))
  await f.run(); f.stop()
  assert.deepEqual(f.writes.at(-1).map(t=>t.status), ['completed','in_progress','completed','pending','pending'])
  assert.equal(f.steers.length,2)
  issue = '无法核实台账'
  await f.run(); f.stop()
  assert.equal(f.steers.length,2)
  assert.equal(f.writes.at(-1).length,6)
  issue = ''
  assert.deepEqual(await f.run(),chunks); f.stop()
  assert.deepEqual(f.writes.at(-1).slice(0,2), [prior,other])
  assert.ok(f.writes.at(-1).slice(2).every(t=>t.status==='completed'))
  assert.doesNotMatch(JSON.stringify([f.writes,f.steers]), /证据路径|```/)
})

test('only a direct continuation in the same workspace resumes a permission block', async () => {
  for (const next of ['继续补验', '继续', '换目录', '只读分析']) {
    let issue = [{id:'ingame.run',status:'BLOCKED',title:'运行场景',permission:'进入隔离测试世界',note:'技术日志与路径'}]
    const f = fixture(async()=>issue)
    const state = (await f.start()).messages.at(-1).content[0].text.match(/--state "([^"]+)"/)[1]
    const result = await f.run(); f.stop()
    assert.equal(result.find(c=>c.type==='text-delta').text, '1 项验收待授权。授权后回复「继续补验」。')
    assert.equal(f.writes.at(-1)[0].status,'pending')
    assert.match(f.writes.at(-1)[0].content,/待授权：进入隔离测试世界/)
    assert.equal(f.steers.length,0)
    f.payload.turn++
    f.writes.length=0 // The host clears the native projection on turn/start.
    if (next==='换目录') f.ctx.workingDirectory.get=()=>join(process.cwd(),'another')
    const {messages}=await f.start(next==='换目录'?'继续补验':next)
    if (next==='换目录' || next==='只读分析') {
      assert.equal(messages.length,1)
      assert.deepEqual(await f.run(),chunks)
      continue
    }
    assert.ok(messages.at(-1).content[0].text.includes(state))
    issue=''
    assert.deepEqual(await f.run(),chunks); f.stop()
    assert.equal(f.writes.at(-1)[0].status,'completed')
    assert.equal(f.steers.length,0)
  }
})

test('no task projection, abort, disposal and disabling do not leak or revive gate work', async () => {
  for (const action of ['noTodos','abort','dispose','off']) {
    const f=fixture()
    await f.start(); await f.run()
    if (action==='noTodos') f.ctx.get=()=>undefined
    if (action==='abort') f.payload.signal=AbortSignal.abort()
    if (action==='dispose') f.listeners['agent/disposed'](f.payload)
    if (action==='off') { f.config.reviewGateEnabled=false; f.listeners['loader/volatile-update']() }
    f.stop()
    assert.equal(f.writes.length,0)
    assert.equal(f.steers.length, action==='noTodos'?1:0)
  }
})

test('reopening the same check, status churn and notes cannot keep the loop alive', async () => {
  const base = {id:'core.verify', status:'STALE', title:'核对回归'}
  const other = {id:'risk.result', status:'PENDING', title:'核对结果'}
  let issue = [base,other]
  const f = fixture(async()=>issue)
  await f.start()
  for (let i=0;i<5;i++) {
    issue = i%2 ? [other] : [{...base,note:`第 ${i} 次`},other]
    const result = await f.run(); f.stop()
    if (i>=2) assert.match(JSON.stringify(result),/停止自动续跑/)
  }
  assert.equal(f.steers.length,2)
  assert.equal(f.writes.at(-1)[0].status,'pending')
})

test('an unchanged correction stops even with successful tools, timestamps, and reordered rows', async()=>{
  let issue=['core.verify','risk.visual'].map(id=>({id,title:'复核',status:'PENDING'}))
  const f=fixture(async()=>issue)
  const state=(await f.start()).messages.at(-1).content[0].text.match(/--state "([^"]+)"/)[1]
  await f.run(); f.stop()
  f.listeners['tools/result']?.({agent:{id:'a'},name:'pwsh',arguments:{command:'status'}},{isError:false})
  issue=issue.reverse().map(row=>({...row,status:'BLOCKED',note:'变更说明',time:'later'}))
  const out=await f.run();f.stop();f.stop()
  assert.match(JSON.stringify(out),/停止自动续跑/)
  assert.doesNotMatch(JSON.stringify(out),/已通过|待授权|变更说明/)
  assert.equal(f.steers.length,1)
  f.payload.turn++
  assert.ok((await f.start('继续补验')).messages.at(-1).content[0].text.includes(state))
  issue='';assert.deepEqual(await f.run(),chunks);f.stop()
  assert.equal(f.steers.length,1)
})

test('a rotating diagnostic or path is not progress, but recovering a missing ledger reveals its checks',async()=>{
  let issue='读取失败'
  const f=fixture(async()=>issue);await f.start();await f.run();f.stop()
  issue=[{id:'scope:one',title:'待核实',status:'BLOCKED'},{id:'core.verify',title:'核对',status:'PENDING'}]
  await f.run();f.stop();assert.equal(f.steers.length,2)
  issue[0]={...issue[0],id:'scope:two'}
  const result=await f.run();f.stop();assert.equal(f.steers.length,2)
  assert.match(JSON.stringify(result),/停止自动续跑/)
})

test('real progress is not subject to a fixed retry cap', async()=>{
  const rows=Array.from({length:9},(_,i)=>({id:`extra.task${i}`,title:`项目${i}`,status:'PENDING'}))
  const f=fixture(async()=>rows.length ? rows.slice() : '')
  await f.start()
  while(rows.length){await f.run();f.stop();rows.pop()}
  assert.equal(f.steers.length,9)
  assert.deepEqual(await f.run(),chunks);f.stop();assert.equal(f.steers.length,9)
})

test('a completed negative verdict ends steering, with no false pass or permission claim', async()=>{
  const failed={id:'risk.texture',status:'FAIL',title:'盲审',note:'不可回显'}
  for(const issue of [[failed],[failed,{id:'extra.b',title:'操作',status:'BLOCKED',permission:'进入世界'}]]){
    const f=fixture(async()=>issue);await f.start();const out=await f.run();f.stop()
    assert.equal(f.steers.length,0);assert.match(JSON.stringify(out),/1 项未通过/)
    assert.doesNotMatch(JSON.stringify(out),/已通过|不可回显|剩余|正在继续/)
    assert.equal(f.writes.at(-1)[0].status,'completed');assert.match(f.writes.at(-1)[0].content,/未通过/)
    if (issue.length===1) assert.doesNotMatch(JSON.stringify(out),/授权/)
    else assert.equal(f.writes.at(-1)[1].status,'pending')
  }
})

test('failure feedback is self-contained without task projection and separates mixed permission states',async()=>{
  const failed={id:'risk.texture',status:'FAIL',title:'独立盲审；内部提示',permission:'修改原件'}
  const f=fixture(async()=>[failed]);f.ctx.get=()=>undefined
  await f.start();const result=await f.run();f.stop()
  assert.equal(f.steers.length,0)
  const text=result.find(c=>c.type==='text-delta').text
  assert.match(text,/1 项未通过：独立盲审.*1 项验收待授权/)
  assert.doesNotMatch(text,/内部提示|正在补验|已通过/)
})

test('failed blind verdict is not a request for a new reviewer when other work remains',async()=>{
  const f=fixture(async()=>[{id:'risk.texture',status:'FAIL',title:'盲审'}, {id:'core.verify',status:'PENDING',title:'核对回归'}])
  await f.start();const out=await f.run();f.stop()
  assert.match(out.find(c=>c.type==='text-delta').text,/核对回归.*待处理 1 项/)
  assert.doesNotMatch(f.steers[0].content[0].text,/新评委|send_message/)
  const halted=await f.run();f.stop()
  assert.equal(f.steers.length,1);assert.match(halted.find(c=>c.type==='text-delta').text,/未通过.*停止自动续跑.*继续补验/)
  assert.doesNotMatch(JSON.stringify(halted),/核对回归/)
})

test('tools, non-loop calls, other sessions, disabled and accepted replies pass unchanged',async()=>{
  let n=0
  const f=fixture(async()=>{n++;return ''})
  await f.start()
  const tools=[...chunks.slice(0,3),{type:'block-start',blockType:'tool-call',index:1},{type:'finish',reason:{kind:'tool-calls'}}]
  assert.deepEqual(await f.run(tools),tools)
  for(const opts of [{purpose:'summary'},{sessionId:'b'}]) assert.deepEqual(await f.run(chunks,opts),chunks)
  assert.equal(n,0)
  assert.deepEqual(await f.run(),chunks);assert.equal(n,1)
  f.config.reviewGateEnabled={get:()=>false}; f.listeners['loader/volatile-update']()
  assert.equal(f.ctx.policy, undefined)
  assert.equal((await f.start()).messages.length,1)
  assert.deepEqual(await f.run(),chunks);assert.equal(n,1)
})

test('questions, related plugin work, subagents, and a new unrelated turn are out of scope',async()=>{
  const f=fixture(async()=>assert.fail())
  assert.equal(delivery('验收 Minecraft 模组，不要改代码',process.cwd()),true)
  assert.equal(delivery('Minecraft 模组测试需要哪些工具？',process.cwd()),false)
  for(const p of ['MC 如何制作着色器','帮我修改 Guide 插件配置','写一个网页','MC 只看不改']) assert.equal(delivery(p,process.cwd()),false)
  f.payload.agent.session.header.origin='subagent';assert.equal((await f.start()).messages.length,1)
  f.payload.agent.session.header.origin='user';await f.start('Blockbench 制作一个模型')
  f.payload.turn++;await f.start('今天天气怎样');assert.deepEqual(await f.run(),chunks)
  f.payload.signal=AbortSignal.abort();assert.equal((await f.start()).messages.length,1)
})

test('distinguishes actual work from questions, observation and Guide maintenance', async () => {
  for (const prompt of [
    'MC 只改注释', 'MC 只翻译盾牌提示', 'MC 只改名', '仅重命名 Minecraft 模组 API，行为不变',
    'MC 修复机器并看看效果', 'MC 只解释机制，修复重载崩溃', 'MC 修改模型，说明一下如何验收', 'MC 做一个新手 guide 手册',
    'MC 请测试背包，看看能否保持数量', 'MC 先查看源码，修改冷却',
    'MC 修复测试失败',
    'Minecraft 只改注册 ID，保留旧世界存档', 'MC 将存档字段重命名并迁移旧值',
    'MC 只解释贴图原理，另外修复机器重复扣料', '解释 MC 测试原理，然后实施存档迁移',
    'MC 先解释如何配置再帮我修改冷却', 'Minecraft 仅改注释，顺便验证新合成配方',
    '按 Minecraft-Modding-Guide 给模组做法杖', '维护 MC 技能文档，另外修改生物模型的夹角',
    '修复 Minecraft 注册问题，同时审查建模指导', '更新 minecraft-modding-guide，同时在模组里制作魔法特效',
    '建模不参考该 Skill，另给 MC 模组添加配方', 'Rename the Minecraft save field and migrate old saves',
    '用 GameTest 验证服务端方块掉落', '在我的世界里建座石桥',
  ]) assert.equal((await fixture().start(prompt)).messages.length, 2, prompt)
  for (const prompt of [
    'MC 只解释怎样改名', 'Minecraft 注册 ID 可以直接修改吗？', 'How do I rename a Minecraft item?',
    'Minecraft 测试失败，为什么？', '请问 Minecraft 如何开发，修改游戏版本要注意些什么？',
    'MC 只看测试结果，别改动', '我想了解 MC 模组构建流程',
    '仅观察 Minecraft 的渲染结果', 'MC 先别做，讨论开发方案', 'MC 不要再修改任何内容',
    '请勿使用 minecraft-modding-guide，给模组做个法杖', '用 Blockbench 做模型，建模禁止参考该 Skill',
    '优化 Minecraft-Modding-Guide 的自动测试规则', '请审查 MC 开发参考和特效指导，找出误导性描述',
    '修复 Minecraft 建模指导的自动推荐，反例是“制作一把武器模型”',
    '修改 Minecraft modding skill 的上下文注入', '修复 DSH 的 Blockbench MCP 工具注册',
    '维护 Minecraft Guide。用例：给剑改名，新增一个方块，修改存档 ID。',
    '改进 Minecraft Modding Guide 的测试规范。\n例如，修改物品名称不该强制实机测试。\n完成后更新技能版本，重建索引并运行验证，并同步部署到实际使用的工作区。',
  ]) assert.equal((await fixture().start(prompt)).messages.length, 1, prompt)
})

const advice = `审视这个项目，你觉得为了提高 Minecraft 游戏内测试，为了提高着色器的效果，方便测试
减少因为场景不足而让用户要求返工的次数，提高测试效率、速度，减少测试时间，消耗token
有没有什么好的优化方案，给我简短列表，如果没有则不管，不过我先提我遇到的几个问题
1. 着色器在 OpenGL 场景和游戏实际接入的场景不符，受到原版渲染和光影影响
2. 智能体调用 Minecraft MCP 太慢了，从确认需求到进入世界需要 3-6 分钟
3. token 消耗太高，很快触发压缩`

test('advice passes the plugin intact without ledger verification or a corrective turn', async t => {
  const f = fixture(undefined, apply)
  t.after(() => f.listeners.dispose())
  const {messages} = await f.start(advice)
  assert.ok(!messages.some(m => m.source.kind === 'minecraft-delivery-review'))
  assert.deepEqual(await f.run(), chunks)
  f.stop()
  assert.deepEqual(f.steers, [])
})

test('distinguishes the requested output from its subject and independent commissions', async () => {
  for (const prompt of [
    'MC 只需要建议：优化渲染，减少测试时间', '给我列几个 Minecraft 模组性能优化方案',
    'MC 帮我设计一个背包同步测试方案，不用实际测试', 'Minecraft 渲染卡顿，测试太慢，给个排查思路',
    '读一下模组源码，评估迁移存档的风险，列出修改建议', 'MC 怎么优化，能减少测试时间？',
    'Minecraft 只列方案，目标是：\n1. 修复丢包\n2. 优化联机延迟',
    'MC 比较一下“迁移存档，修改字段”和“保留旧值”两种做法',
    'MC 如何优化渲染，同时减少测试时间', 'MC 先出修改方案，等我确认后再实现',
    'MC 读一下源码，列出测试步骤', 'MC 优化渲染，给我几个方案',
    'MC 给我列一个测试计划：\n测试背包\n测试装备', 'MC 为了优化内存，给点建议',
    'MC 只读审查这次修改，不改代码，列出问题', 'MC 只做代码审查，不要改代码',
    'MC 先列出方案，等我同意再修改', 'MC 只观察，请勿修改任何内容',
    '用 Blockbench 做一把剑，建模禁止参考该技能',
    'Suggest ways to test a Minecraft mod and optimize rendering.',
  ]) assert.equal((await fixture().start(prompt)).messages.length, 1, prompt)
  for (const prompt of [
    'MC 先列出优化方案，再实现第一个', 'MC 给我个测试方案，然后按方案执行测试',
    'MC 重绘物品图标', 'MC 画张方块贴图', 'Retexture this Minecraft item',
    'MC 先修复背包同步，再给优化建议', 'MC 帮我验收背包同步，列出改进建议',
    '按上面的方案优化 Minecraft 渲染', 'MC 分析原因并修复存档', 'MC 列出建议，修改冷却',
    'Minecraft 给出方案并实施', 'Suggest a plan for Minecraft, then implement it.',
    'MC 请实现这个方案', 'MC 给我一个优化建议并验证效果', 'MC 请实际测试，列出建议',
    'MC 先给方案，然后在模组中修改冷却', 'MC 列出建议再优化渲染',
    'MC 验证背包同步是否正常', 'MC 实测换手是否导致崩溃', 'MC 分析原因后修复',
    'MC 帮我修复掉线问题并告诉我原因', 'MC 给出优化方案并直接实现', 'MC 先给方案，然后优化渲染',
    'Minecraft 创建一把法杖，遵循特效指导', 'MC 不用该技能建模，给道具添加模型切换按键',
    'MC 优化渲染，解释原理', 'MC 给我建议，另外优化渲染', 'MC 列举测试计划：测试背包。修改冷却',
  ]) assert.equal((await fixture().start(prompt)).messages.length, 2, prompt)
})

// 使用插件真实的两层 pre-step、固定 --state 与 Python gate，在独立临时工作区运行。
async function workspace(t, prompt, initial = {}) {
  const root = mkdtempSync(join(tmpdir(), 'guide-dsh-'))
  const project = join(root, '测试工程')
  mkdirSync(project)
  writeFileSync(join(project, 'build.gradle'), "plugins { id 'fabric-loom' }")
  for (const [name, content] of Object.entries(initial)) writeFileSync(join(project, name), content)
  const f = fixture(undefined, apply)
  f.ctx.workingDirectory.get = () => project
  const before = { HOME:process.env.HOME, USERPROFILE:process.env.USERPROFILE, MC_HOOK_CACHE:process.env.MC_HOOK_CACHE }
  t.after(() => {
    f.listeners.dispose()
    for (const [k,v] of Object.entries(before)) if (v === undefined) delete process.env[k]; else process.env[k] = v
    const paths = readdirSync(root, {recursive:true}).map(p => join(root, p))
    assert.ok(paths.every(p => p.startsWith(root + sep)))
    rmSync(root, {recursive:true})
  })
  process.env.HOME = process.env.USERPROFILE = root
  process.env.MC_HOOK_CACHE = 'off'
  const {messages} = await f.start(prompt)
  assert.equal(messages.filter(m => m.source.kind === 'minecraft-delivery-review').length, 1)
  const hint = messages.find(m => m.source.kind === 'minecraft-delivery-review').content[0].text
  const state = hint.match(/--state "([^"]+)"/)[1]
  assert.ok(state.startsWith(join(root, '.cache', 'minecraft-guide') + sep))
  const cli = fileURLToPath(new URL('../../mc_review.py', import.meta.url))
  const py = process.env.MC_DSH_PYTHON || (process.platform === 'win32' ? 'python' : 'python3')
  const run = (action, args=[], input) => JSON.parse(execFileSync(py, ['-E','-s','-B','-X','utf8',cli,action,'--state',state,...args], {input}))
  run('init', ['--root',project,'--prompt',prompt])
  return {f, project, hint, state, run, marker:messages.find(m=>m.source.kind==='minecraft-delivery-review')}
}

test('同一工作区按任务分库，缺少可读摘要仍能从数据库恢复', async t => {
  const {f, state, project} = await workspace(t, 'MC 验收背包')
  const summary = join(state, 'review.json')
  assert.equal(JSON.parse(readFileSync(summary)).database, 'review.sqlite')
  assert.equal(readFileSync(join(state, 'review.sqlite')).subarray(0,15).toString(), 'SQLite format 3')
  renameSync(summary, join(state, 'fixture-summary.json'))
  const pending = await inspectGate({state, cwd:project}, f.payload.signal)
  assert.equal(pending[0].id, 'core.verify')
  assert.equal(JSON.parse(readFileSync(summary)).checks['core.verify'].status, 'PENDING')
  f.payload.turn++
  const resumed = await f.start('继续补验')
  assert.equal(resumed.messages.at(-1).source.state, state)
  f.payload.turn++
  const fresh = await f.start('MC 制作一把新剑')
  assert.ok(fresh.messages.at(-1).source.state)
  assert.notEqual(fresh.messages.at(-1).source.state, state)
})

test('a verified A completion advances A+B to B+C even when discovery grows the list',async t=>{
  const {f,state,run}=await workspace(t,'Minecraft 验收物品栏图标')
  run('sync',['--add','a=核对主体','--add','b=核对边界'])
  const proof=join(state,'observations.log')
  writeFileSync(proof,'核对图标在原格内的位置与边缘')
  const pass=id=>run('record',[],JSON.stringify({revision:run('status').revision,
    results:[{id,status:'PASS',note:'已实测',evidence:['observations.log']}]}))
  pass('core.verify')
  await f.run();f.stop();assert.equal(f.steers.length,1)
  run('sync',['--add','c=检查新增遮挡'])
  pass('extra.a')
  await f.run();f.stop();assert.equal(f.steers.length,2)
  assert.ok(f.writes.at(-1).some(r=>r.status==='completed' && r.content.includes('extra.a')))
  run('sync',['--add','d=检查开口','--add','e=检查对称'])
  pass('extra.b')
  await f.run();f.stop();assert.equal(f.steers.length,3)
  const stop=await f.run();f.stop();assert.equal(f.steers.length,3)
  assert.match(JSON.stringify(stop),/停止自动续跑/)
})

test('silently dropping a check from the real report does not prove completion',async()=>{
  const pending={status:'PENDING',title:'复验'}
  let ids=['a','b']
  const f=fixture(async(_,signal,checked)=>{
    checked(Object.fromEntries(ids.map(id=>[id,pending])))
    return ids.map(id=>({id,...pending}))
  })
  await f.start();await f.run();f.stop();ids=['b','c']
  const out=await f.run();f.stop();assert.equal(f.steers.length,1)
  assert.match(JSON.stringify(out),/停止自动续跑/)
})

test('discovery without progress stops, verified permission blocks still resume', async t => {
  const {f,state,run} = await workspace(t,'MC 验收多人交易功能')
  const {revision} = run('sync',['--category','ingame'])
  const record = (...results) => run('record', [], JSON.stringify({revision,results}))
  writeFileSync(join(state,'prepare.json'),JSON.stringify({operation:'test_prepare',launch:false,
    receipt:{status:'blocked',phase:'discover',nextAction:'request_mod'}}))
  const blocked = {id:'ingame.run',status:'BLOCKED',note:'discover: 等待授权，技术日志',evidence:['prepare.json']}
  record(blocked)
  for (let i=0; i<6; i++) {
    const result = await f.run(); f.stop()
    assert.doesNotMatch(JSON.stringify(result),/已通过|暂停|授权|discover|技术日志/)
    assert.equal(f.steers.length,1)
  }
  writeFileSync(join(state,'denied.json'),JSON.stringify({state_after:{status:'server_denied',
    permissions:{status:'denied',serverAuthorized:false}}}))
  const permissionBlock={permission:'交易测试服务端操作',noAlternative:'必须验证服务器同步，模拟端不覆盖',evidence:'denied.json'}
  record({...blocked,permissionBlock,evidence:['denied.json']})
  await f.run(); f.stop()
  assert.equal(f.steers.length,1)
  assert.ok(f.writes.at(-1).some(t=>t.status==='pending' && t.content.includes('交易测试服务端操作')))
  writeFileSync(join(state,'steps.log'),'fixture: prepared transaction + sync assertions')
  record({id:'ingame.prepare',status:'PASS',mode:'inline',note:'核对入口',evidence:['steps.log']},
    {id:'core.verify',status:'PASS',note:'核对范围',evidence:['steps.log']})
  const paused = await f.run(); f.stop()
  assert.match(JSON.stringify(paused),/1 项验收待授权/)
  assert.doesNotMatch(JSON.stringify(paused),/discover|技术日志|json|已通过/)
  assert.equal(f.steers.length,1)
  f.payload.turn++; f.writes.length=0
  const resumed=await f.start('继续补验')
  assert.ok(resumed.messages.some(m=>m.content[0].text.includes(state)))
  writeFileSync(join(state,'denied.json'),JSON.stringify({status:'ready'}))
  await f.run(); f.stop()
  assert.equal(f.steers.length,1)
  assert.ok(f.writes.at(-1).some(t=>t.status==='pending' && t.content.includes('复验')))
  writeFileSync(join(state,'run.log'),'fixture: two server transactions observed')
  record({id:'ingame.run',status:'PASS',runId:'after-grant',note:'确认交易同步',evidence:['run.log']})
  assert.deepEqual(await f.run(),chunks); f.stop()
  assert.ok(f.writes.at(-1).every(t=>t.status==='completed'))
})

test('an inspection-only failure keeps FAIL and never asks to launch a game or repair without authority', async t => {
  const {f,state,run} = await workspace(t,'MC 验收资源包，禁止修改')
  const {revision} = run('status')
  const failed = {id:'core.verify',status:'FAIL',note:'译文缺失，诊断日志不进入任务名'}
  run('record',[],JSON.stringify({revision,results:[failed]}))
  const verdict = await f.run(); f.stop()
  assert.match(JSON.stringify(verdict),/验收已结束，1 项未通过/)
  assert.match(verdict.find(c=>c.type==='text-delta').text,/查看本轮审查记录.*review\.json/)
  assert.doesNotMatch(JSON.stringify(verdict),/诊断日志|已通过/)
  assert.equal(f.steers.length,0)
  const permissionBlock = {permission:'修改资源包',noAlternative:'只读验收已完成，修正缺失译文需要写入',evidence:'scope.json'}
  writeFileSync(join(state,'scope.json'),JSON.stringify({permission:permissionBlock.permission,granted:false,source:'fixture: user',scope:'禁止修改'}))
  run('record',[],JSON.stringify({revision,results:[{...failed,permissionBlock,evidence:['scope.json']}]}))
  const output=await f.run(); f.stop()
  assert.equal(run('status').checks['core.verify'].status,'FAIL')
  assert.equal(f.steers.length,0)
  assert.match(f.writes.at(-1)[0].content,/未通过，待授权：修改资源包/)
  assert.doesNotMatch(JSON.stringify([output,f.writes]),/诊断日志|已通过|scope.json/)
})

test('light review accepts one record, then invalidates it after a change', async t => {
  const {f, project, hint, state, run} = await workspace(t, '只翻译武器名称')
  assert.match(hint, /轻量.*core\.verify.*一次 record/)
  assert.match(hint, /候选.*--category/)
  const lang = join(project, 'assets', 'demo', 'lang')
  mkdirSync(lang, {recursive:true})
  const file = join(lang, 'zh_cn.json')
  writeFileSync(file, '{"item.demo.axe":"铜斧"}')
  const latest = run('status')
  assert.deepEqual(Object.keys(latest.checks), ['core.verify'])
  assert.deepEqual(JSON.parse(readFileSync(file, 'utf8')), {'item.demo.axe':'铜斧'})
  run('record', ['--revision', latest.revision, '--note', '已解析语言文件，译文和键名符合预期', '--evidence', file])
  assert.deepEqual(await f.run(), chunks)
  // 临时目录可能位于当前工作区内。用已知的父目录和同级工程验证归属边界。
  const parent = join(project, '..'), sibling = join(parent, '另一工程')
  mkdirSync(sibling)
  assert.equal(await inspectGate({cwd:parent,state}), '')
  assert.match(await inspectGate({cwd:sibling,state}), /无法核实.*工作区/)
  writeFileSync(file, '{"item.demo.axe":"铁斧"}')
  await f.run(); f.stop()
  assert.match(f.writes.at(-1)[0].content, /复验.*core.verify/)
  assert.equal(f.writes.at(-1)[0].status, 'in_progress')
  const status = run('status')
  run('record', ['--revision',status.revision,'--note','复查键名与新译文，核对引用完整','--evidence',file])
  assert.deepEqual(await f.run(),chunks); f.stop()
  assert.equal(f.writes.at(-1)[0].status, 'completed')
  assert.equal(f.steers.length,1)
})

test('texture signoff requires a real fresh named delegation and follow-up in this task', async t => {
  const {f, project, state, run, marker} = await workspace(t, 'MC 绘制方块纹理')
  const pixels = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII=', 'base64')
  const view = join(project,'tile.png')
  writeFileSync(view, pixels)
  const finding = {verdict:'PASS', reason:'fixture: matches sample'}
  const item = {asset:'tile.png', sha256:createHash('sha256').update(pixels).digest('hex'), view,
    blind:'fixture surface', reference:'fixture swatch', identity:finding, material:finding, style:finding}
  writeFileSync(join(state,'receipt.json'),JSON.stringify({method:'subagent',reviewer:'reader',items:[item]}))
  const {revision} = run('status')
  const results = ['core.verify','risk.visual','risk.texture'].map(id=>({id,status:'PASS',note:'fixture review',
    expected:'tile', observed:'tile', evidence:[view,'receipt.json'],authors:['lead'],textureReview:'receipt.json'}))
  assert.equal(run('record',[],JSON.stringify({revision,results})).complete,true)
  const h=reviewEvents(f.payload.agent.session,project,marker)
  await f.start('')
  assert.doesNotMatch(JSON.stringify(await f.run()), /已通过/); f.stop()
  assert.match(f.steers.at(-1).content[0].text,/risk.texture/)
  h.spawn();h.answer('匿名首读');h.follow();await f.start('')
  assert.doesNotMatch(JSON.stringify(await f.run()), /已通过/); f.stop()
  h.answer('画风对照');await f.start('')
  assert.deepEqual(await f.run(),chunks); f.stop()
  writeFileSync(join(project,'item.png'),pixels)
  writeFileSync(join(state,'next.json'),JSON.stringify({method:'subagent',reviewer:'second',
    items:[{...item,reuse:'reader'},{...item,asset:'item.png'}]}))
  const next = results.map(row=>({...row,textureReview:'next.json',evidence:[view,'next.json']}))
  assert.equal(run('record',[],JSON.stringify({revision:run('status').revision,results:next})).complete,true)
  const reviewers = new Map([['second',true]])
  assert.equal((await inspectGate({state,cwd:project,reviewers}))[0].status,'STALE')
  reviewers.set('reader',true)
  assert.equal(await inspectGate({state,cwd:project,reviewers}),'')
})

async function missingPair(t) {
  const w=await workspace(t,'MC 验收附件')
  const names=['a.txt','b.txt','c.txt']
  for (const name of names) writeFileSync(join(w.project,name),'本次夹具')
  w.run('sync',names.flatMap(name=>['--file',name]))
  const remove=name=>{
    const file=join(w.project,name)
    assert.ok(names.includes(name) && file.startsWith(w.project+sep) && readFileSync(file,'utf8')==='本次夹具')
    rmSync(file)
  }
  remove('a.txt');remove('b.txt')
  return {...w,remove}
}

test('restoring A while C becomes missing advances B+C only once, with a real manifest', async t=>{
  const {f,project,run,remove}=await missingPair(t)
  const a='a.txt', b='b.txt', c='c.txt'
  const initial=run('status')
  assert.deepEqual(initial.missing,[a,b]);assert.equal(initial.manifest[a],null)
  await f.run();f.stop();assert.equal(f.steers.length,1)
  const file=join(project,a)
  writeFileSync(file,'附件内容')
  remove(c)
  const next=run('status')
  assert.deepEqual(next.missing,[b,c]);assert.equal(next.manifest[a],createHash('sha256').update('附件内容').digest('hex'))
  assert.deepEqual(Object.entries(next.checks).map(([id,r])=>[id,r.status]),Object.entries(initial.checks).map(([id,r])=>[id,r.status]))
  await f.run();f.stop();assert.equal(f.steers.length,2)
  assert.ok(f.writes.at(-1).some(x=>x.status==='completed' && x.content.includes(a)))
  assert.ok(file.startsWith(project+sep) && readFileSync(file,'utf8')==='附件内容')
  rmSync(file)
  await f.run();f.stop();assert.equal(f.steers.length,2)
  writeFileSync(file,'再次补齐')
  const out=await f.run();f.stop();assert.equal(f.steers.length,2)
  assert.match(JSON.stringify(out),/停止自动续跑/)
})

test('replacing a missing file path without restoring its original does not restart work',async t=>{
  const {f,run,remove}=await missingPair(t)
  await f.run();f.stop()
  run('sync',['--replace-file','a.txt','c.txt','更换跟踪路径'])
  remove('c.txt')
  const next=run('status')
  assert.deepEqual(next.missing,['b.txt','c.txt']);assert.equal(next.manifest['a.txt'],undefined)
  const out=await f.run();f.stop();assert.equal(f.steers.length,1)
  assert.match(JSON.stringify(out),/停止自动续跑/)
  assert.ok(!f.writes.at(-1).some(x=>x.status==='completed' && x.content.includes('a.txt')))
})

test('missing artifacts become distinct native tasks without replacing same-name work', async t => {
  const {f, project, run} = await workspace(t, 'MC 验收资源包')
  const original = {content:'补齐产物 · day/pack.png', status:'completed'}
  f.writes.push([original])
  const paths=['day/pack.png','night/pack.png']
  for (const p of paths) {
    mkdirSync(join(project,p.split('/')[0]))
    writeFileSync(join(project,p),'fixture')
  }
  run('sync', paths.flatMap(p=>['--file',p]))
  for (const p of paths) {
    const target=join(project,p)
    assert.ok(target.startsWith(project+sep) && readFileSync(target,'utf8')==='fixture')
    rmSync(target)
  }
  await f.run(); f.stop()
  const tasks=f.writes.at(-1).filter(t=>t.content.includes('pack.png'))
  assert.equal(tasks.length,3)
  assert.deepEqual(tasks[0],original)
  assert.deepEqual(tasks.slice(1).map(t=>t.content),['补齐产物 · day/pack.png #2','补齐产物 · night/pack.png'])
  assert.ok(tasks.slice(1).every(t=>t.status!=='completed'))
})

test('a rename that changes a save contract is not cleared by a light record alone', async t => {
  const source = 'class Clock { void save(CompoundTag tag) { tag.putInt("age", ticks); } }'
  const {f, project, run} = await workspace(t, '只改名，别启动客户端', {'Clock.java':source})
  const file = join(project, 'Clock.java')
  writeFileSync(file, source.replace('"age"', '"ageTicks"'))
  const report = run('status')
  assert.ok(report.checks['risk.compat'])
  assert.ok(!report.checks['ingame.run'])
  run('record', ['--revision', report.revision, '--note', '差异定位：旧存档键 age 改成 ageTicks', '--evidence', file])
  const out = JSON.stringify(await f.run())
  f.stop()
  assert.match(f.writes.at(-1)[0].content, /补验.*risk.compat/)
  assert.doesNotMatch(out, /已通过/)
})

test('real shader changes raise a risk but only explicit scope adds the full checklist', async t => {
  const {f, project, run} = await workspace(t, 'MC 制作一个火球术')
  writeFileSync(join(project, 'fx.fsh'), 'void main(){}')
  const status = run('status')
  assert.ok(status.candidates.shader)
  assert.ok(status.checks['risk.visual'])
  assert.ok(!status.checks['shader.cloud_front'])
  const latest = run('sync', ['--category','shader'])
  assert.ok(latest.checks['shader.cloud_front'])
  run('record', [], JSON.stringify({revision:latest.revision,results:[{id:'shader.cloud_front',status:'BLOCKED',note:'需要进入有云维度'}]}))
  const out = JSON.stringify(await f.run())
  assert.doesNotMatch(out, /已通过/)
  assert.doesNotMatch(out, /需要进入有云维度|审查记录|minecraft-guide-rejection/)
  f.stop()
  assert.equal(f.writes.at(-1).length, Object.keys(latest.checks).length)
  assert.ok(f.writes.at(-1).some(t=>t.content.includes('shader.cloud_front') && t.status==='pending'))
  for (let n=0; n<3; n++) {
    const result=await f.run(); f.stop()
    assert.doesNotMatch(JSON.stringify(result), /需要进入有云维度|查看审查台账|已暂停/)
  }
  assert.equal(f.steers.length,1)
})
