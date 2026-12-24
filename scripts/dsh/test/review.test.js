import test from 'node:test'
import assert from 'node:assert/strict'
import { registerGate, delivery } from '../review.js'
import { mkdtempSync, mkdirSync } from 'node:fs'
import { join } from 'node:path'
import { tmpdir } from 'node:os'
import { execFileSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'

const chunks = [
  {type:'block-start', index:0, blockType:'text'},
  {type:'text-delta', index:0, text:'已通过'},
  {type:'block-end', index:0, block:{type:'text',text:'已通过'}},
  {type:'usage',usage:{outputTokens:7}},
  {type:'finish',reason:{kind:'stop'},replayState:{response:'已通过'}},
]
function fixture(verify) {
  const listeners = {}, steers = []
  const agent = {session:{id:'a',header:{}},steer:m=>steers.push(m)}
  const payload = {agent, turn:1, signal:new AbortController().signal}
  const ctx = {workingDirectory:{host:()=>null,get:()=>process.cwd()},systemPrompt:{section:s=>ctx.policy=s},on:(name,fn)=>listeners[name]=fn}
  const config = {}
  registerGate(ctx,config,verify)
  const start = (text='MC 制作一个火球术') => {
    const messages = [{id:'q',source:{kind:'user'},content:[{type:'text',text}]}]
    return listeners['agent/pre-step']({...payload,messages},async()=>({kind:'enter',messages}))
  }
  const run = (stream=chunks,extra={})=>Array.fromAsync(listeners['llm/stream']({sessionId:'a',toolHistory:undefined,...extra},async function*(){yield* stream}))
  return {start,run,ctx,config,steers,payload,stop:()=>listeners['agent/turn-stopping'](payload),listeners}
}

test('missing ledger blocks final including replay; only one corrective step', async()=>{
  const f=fixture()
  assert.equal((await f.start()).messages.length,2)
  const out=await f.run()
  assert.doesNotMatch(JSON.stringify(out),/已通过/)
  assert.match(out.find(c=>c.type==='text-delta').text,/未找到/)
  assert.deepEqual(out.find(c=>c.type==='usage'),chunks[3])
  f.stop();assert.equal(f.steers.length,1)
  assert.match(JSON.stringify(await f.run()),/交付未通过/)
  f.stop();assert.equal(f.steers.length,1)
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
  assert.match(f.ctx.policy.text(),/自行选择/)
  assert.equal((await f.start()).messages.length,1)
  assert.deepEqual(await f.run(),chunks);assert.equal(n,1)
})

test('questions, related plugin work, subagents, and a new unrelated turn are out of scope',async()=>{
  const f=fixture(async()=>assert.fail())
  assert.equal(delivery('验收 Minecraft 模组，不要改代码',process.cwd()),true)
  assert.equal(delivery('Minecraft 模组测试需要哪些工具？',process.cwd()),false)
  for(const p of ['MC 如何制作着色器','帮我修改 Guide 插件配置','写一个网页','MC 只改注释']) assert.equal(delivery(p,process.cwd()),false)
  f.payload.agent.session.header.origin='subagent';assert.equal((await f.start()).messages.length,1)
  f.payload.agent.session.header.origin='user';await f.start('Blockbench 制作一个模型')
  f.payload.turn++;await f.start('今天天气怎样');assert.deepEqual(await f.run(),chunks)
})

test('actual CLI detects a late shader and withholds the final delta',async()=>{
  const f=fixture()
  const root=mkdtempSync(join(tmpdir(),'guide-'))
  const project=join(root,'project');mkdirSync(project)
  f.ctx.workingDirectory.get=()=>project
  const state=join(root,'ledger')
  const stateFromPrompt=(await f.start()).messages.at(-1).content[0].text.match(/--state "([^"]+)"/)[1]
  assert.ok(stateFromPrompt.includes('minecraft-guide'))
  const cli=fileURLToPath(new URL('../../mc_review.py',import.meta.url))
  const py=process.env.MC_DSH_PYTHON || (process.platform==='win32'?'python':'python3')
  execFileSync(py,['-B','-X','utf8',cli,'init','--root',project,'--state',state,'--prompt','MC 制作一个火球术'])
  const {writeFileSync}=await import('node:fs');writeFileSync(join(project,'fx.fsh'),'void main(){}')
  const { inspectGate }=await import('../review.js')
  const latest=JSON.parse(execFileSync(py,['-B','-X','utf8',cli,'status','--state',state]))
  assert.ok(latest.checks['shader.cloud_front'])
  execFileSync(py,['-B','-X','utf8',cli,'record','--state',state],{input:JSON.stringify({revision:latest.revision,results:[{id:'shader.cloud_front',status:'BLOCKED',note:'需要进入有云维度'}]})})
  const result=await inspectGate({cwd:project,state})
  assert.match(result,/需要进入有云维度/)
  assert.match(result,/未结/)
  assert.match(await inspectGate({cwd:process.cwd(),state}),/无法核实/)
})
