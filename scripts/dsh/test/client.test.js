import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { runInNewContext } from 'node:vm'
import { assetMeta, renderAsset } from '../asset-view.js'
import { defaultResolution, resolutionContext, resolutionPolicy, styleContext } from '../styles.js'

const source = readFileSync(new URL('../client.js', import.meta.url), 'utf8')

async function mount(reply, form) {
  let init, index, registration
  const slots = new Map()
  const values = [], calls = []
  const react = {
    useSyncExternalStore: (_, snapshot) => snapshot(),
    createElement: (type, props, ...children) => ({ type, props, children }),
    useState(value) {
      const key = index++
      if (key >= values.length) values.push(value)
      return [values[key], next => { values[key] = next }]
    },
    useEffect(effect) { init ??= effect },
  }
  runInNewContext(source, { window: { __ModuleLoader__: { load(module) { registration = module } } } })
  registration.factory(() => react).apply({
    configForms: { get(name) { assert.equal(name, 'minecraft-modding-context'); return form } },
    slots: {
      inject(name, fn) { fn(); assert.ok(slots.has(name)) },
      register(options, fn) {
        slots.set(options.name, { options, fn })
      },
    },
    get() {},
    connection: { rpc: { async call(path, name, args) {
      assert.equal(path, '/minecraft-mcp')
      assert.equal(name, 'pairing_settings')
      calls.push(JSON.parse(JSON.stringify(args)))
      return reply(args)
    } } },
  })
  const detail = slots.get('plugins.bundle.config')
  assert.equal(detail.options.key, '@local/minecraft-modding-context')
  const nav = slots.get('sidebar.panellist'), main = slots.get('main')
  assert.equal(nav.options.label, 'Modding Guide')
  assert.equal(nav.options.id, main.options.key)
  const settings = main.fn(main.options.inject()).children[0].children[1]
  assert.equal(settings.type, detail.fn)
  assert.equal(settings.props.host, detail.options.inject().host)
  const child = settings.type(settings.props).children[form ? 0 : 1]
  const render = () => { index = 0; return child.type(child.props) }
  if (form) return { render, calls, asset: slots.get('tool.call.toolview'), rejection: slots.get('conversation.chat.markdown.fence'), resolution() {
    const node = render().children.find(c => c.type.name === 'ResolutionSettings')
    return node.type(node.props)
  } }
  assert.equal(render(), null)
  init()
  await new Promise(resolve => setImmediate(resolve))
  return { render, calls }
}

test('Asset row shows the public summary, including for old calls; details never echo editor keys', async () => {
  const { asset:{options,fn} } = await mount(null,{})
  assert.equal(options.key,'asset_manager')
  let expanded = false
  const props = { ...options.inject(), phase:'result', useDisclosure:()=>({expanded,toggle(){expanded=!expanded}}) }
  const block = { call:{argsRaw:'private-input'},content:[{type:'text',text:'已签出 · w-x\n源文件：'+'a'.repeat(400)},
    {type:'text',text:'token=private-output'}] }
  const closed = fn({...props,block})
  assert.equal(closed.children[0].props['aria-expanded'],false)
  assert.equal(closed.children[2],false)
  closed.children[0].props.onClick()
  const open = fn({...props,block})
  assert.equal(open.children[0].props['aria-expanded'],true)
  assert.equal(open.children[2].props.style.overflowWrap,'anywhere')
  assert.match(JSON.stringify(open.children[2]),/源文件：a{400}/)
  const legacy = fn({...props,block:{content:[{type:'text',text:JSON.stringify({name:'松木',version:0,
    status:'draft',files:[{path:'cedar.png'}],token:'private-legacy',resumeKey:'private-resume'})}]}})
  assert.match(JSON.stringify(legacy),/松木.*cedar.png/)
  assert.doesNotMatch(JSON.stringify([closed,open,legacy]),/private-|resumeKey|token=/)
  const running = fn({...props,phase:'preparing',block:{}})
  assertToolRow(running)
  assert.match(JSON.stringify(running.children[0]),/正在处理/)
  const failure = fn({...props,block:{isError:true,content:[{type:'text',text:'无此版本'}]}})
  assertToolRow(failure)
  const failed = failure.children[0]
  assert.equal(failed.children[1].children[0],'操作失败 · 项目资产 · 无此版本')
  const stopped = fn({...props,block:{isError:true,content:[],error:{code:'interrupted'}}}).children[0]
  assert.equal(stopped.type,'div')
  assert.equal(stopped.children[1].children[0],'已停止 · 项目资产')
  assert.equal(stopped.children[1].props.style.whiteSpace,'normal')
})

function association(id, { action='native', project, args={}, ...result } = {}) {
  const input = { action, project, args:{asset:`a-${id}`, token:'private-input', ...args} }
  const value = { asset:`a-${id}`, work:'w-123', native:{ tool:'pixel_bench', project:`p${id}`, revision:id },
    exportTargets:{ [`leaf${id}.png`]:`out/${id}.png` }, ...result }
  return { kind:'tool-result', name:'asset_manager', callId:`call${id}`, isError:false,
    args:{ text:key=>input[key], value:key=>input[key] }, call:{argsRaw:JSON.stringify(input)},
    content:[...renderAsset(input,value),{type:'text',text:'private-output'}] }
}

async function assetRows(blocks) {
  const { asset:{options,fn} } = await mount(null,{})
  const order = blocks.map((_,i)=>`key${i}`)
  const nodes = new Map(order.map((key,i)=>[key,{kind:'tool-call',location:{turn:{turn:1}},data:{root:blocks[i]}}]))
  const open = new Set()
  const render = (i, zh=true) => {
    const block = nodes.get(order[i]).data.root
    return fn({ ...options.inject(), host:{zh:()=>zh}, phase:block.phase ?? 'result', block,
      useDisclosure:()=>({expanded:open.has(i),toggle(){if (!open.delete(i)) open.add(i)}}), useChat:select=>select({order,nodes}) })
  }
  return {render, at:i=>nodes.get(order[i])}
}

test('Adjacent native receipts share one disclosure with public details in call order', async () => {
  const blocks = Array.from({length:8},(_,i)=>association(i))
  const {render} = await assetRows(blocks)
  const closed = render(0)
  const [button] = closed.children
  assert.equal(button.type,'button')
  assert.equal(button.props['aria-expanded'],false)
  assert.equal(button.children[0].type,'svg')
  assert.equal(button.children.at(-1).type,'svg')
  assert.match(JSON.stringify(closed),/已完成 8 次工程关联/)
  assert.doesNotMatch(JSON.stringify(closed),/a-0|w-123|展开|private-/)
  for (let i=1;i<8;i++) assert.equal(render(i),null)
  button.props.onClick()
  const open = render(0)
  assert.equal(open.children[0].props['aria-expanded'],true)
  assert.equal(open.props.style.overflowWrap,'anywhere')
  assert.deepEqual(Array.from(open.children[2].children[0],n=>n.children.at(-1)),blocks.map(b=>b.content[0].text))
  assert.doesNotMatch(JSON.stringify(open),/private-/)
  open.children[0].props.onClick()
  assert.equal(render(0).children[2],false)
})

test('The same work order groups consecutive successes across subprojects', async () => {
  const blocks = [association(1,{project:'client'}),association(2,{project:'shared'})]
  const {render} = await assetRows(blocks)
  const button = render(0).children[0]
  assert.match(JSON.stringify(button),/已完成 2 次工程关联/)
  assert.equal(render(1),null)
  button.props.onClick()
  assert.deepEqual(Array.from(render(0).children[2].children[0],n=>n.children.at(-1)),blocks.map(b=>b.content[0].text))
})

test('Visible boundaries, notices and unsettled tools split native runs; live result joins the run', async () => {
  const {render,at} = await assetRows([association(0),association(1),association(2)])
  const middle = at(1), original = middle.data.root
  const separate = () => {
    for (const i of [0,2]) assert.match(JSON.stringify(render(i)),/已关联像素画板工程/)
  }
  middle.location.turn.turn = 2
  separate()
  middle.location.turn.turn = 1
  middle.kind = 'assistant'
  separate()
  middle.kind = 'tool-call'
  for (const other of [association(1,{work:'w-other'}),
    {...original,name:'pixel_draw'}, {...original,kind:undefined,phase:'start'},
    {...original,isError:true}, {...original,error:{code:'interrupted'}},
    association(1,{action:'read'}), association(1,{warning:'请核对'}), association(1,{args:{detail:'full'},warning:'稍后核对'}),
    association(1,{interruptedPublication:true})]) {
    middle.data.root = other
    separate()
    if (other.name === 'asset_manager' && other.kind) assert.ok(render(1))
  }
  assert.match(JSON.stringify(render(1)),/发布事务尚未完成/)
  middle.data.root = original
  assert.match(JSON.stringify(render(0)),/已完成 3 次工程关联/)
  assert.equal(render(1),null)
})

test('Warnings stay visible exactly once even when details open', async () => {
  const {render} = await assetRows([association(1,{warning:'需核对'}),association(2,{warning:'需核对',args:{detail:'full'}})])
  for (const i of [0,1]) {
    const closed = render(i)
    assert.equal(closed.children[1].props.role,'alert')
    assert.equal(closed.children[1].children[0],'需核对')
    closed.children[0].props.onClick()
    assert.equal(JSON.stringify(render(i)).split('需核对').length,2)
  }
})

test('Single native rows keep long names, full and historical receipts without disclosing private fields', async () => {
  const title = '雪松'.repeat(150)
  const legacy = {...association(3),content:[{type:'text',text:JSON.stringify({name:'松树',work:'w-123',asset:'a-3',
    native:{tool:'blockbench',project:'project-id',revision:'3',token:'private-legacy'},resumeKey:'private-resume'})}]}
  const {render} = await assetRows([association(1,{args:{asset:title}}),association(2,{args:{detail:'full'},work:'w-2'}),legacy])
  const button = render(0).children[0]
  assert.equal(button.children[1].children[0],`已关联像素画板工程 · ${title}`)
  assert.equal(button.children[1].props.style.textOverflow,'ellipsis')
  assert.match(JSON.stringify(render(1,false)),/Linked Pixel Bench project/)
  assert.match(JSON.stringify(render(2)),/Blockbench.*松树/)
  render(1).children[0].props.onClick()
  assert.match(JSON.stringify(render(1)),/out\/2.png/)
  assert.doesNotMatch(JSON.stringify(render(2)),/project-id/)
  render(2).children[0].props.onClick()
  assert.match(JSON.stringify(render(2)),/a-3.*project-id/)
  assert.doesNotMatch(JSON.stringify(render(2)),/private-/)
})

test('Prefer a readable board or source name without falling back to opaque IDs', async () => {
  const uuid = '07bdc713-baa9-4f14-a345-236593decdef'
  const bb = {tool:'blockbench',project:uuid,revision:'1'}
  const {render} = await assetRows([
    association(1,{native:{tool:'pixel_bench',project:'ink_gem',revision:7}}),
    association(2,{work:'w-2',native:bb}),
    association(3,{native:bb,args:{native:{...bb,source:'models/风铃.bbmodel'}}}),
    association(4,{work:'w-2',native:{tool:'pixel_bench',project:'p-abcd1234',revision:8}}),
  ])
  assert.match(JSON.stringify(render(0)),/ink_gem/)
  assert.match(JSON.stringify(render(1)),/Blockbench/)
  assert.match(JSON.stringify(render(2)),/风铃/)
  for (const i of [0,1,2,3]) assert.doesNotMatch(JSON.stringify(render(i)),/07bdc713|p-abcd1234|a-\d|w-\d|private-/)
})

test('Other operations have the same disclosure but do not become native calls based on their body', async () => {
  const {render} = await assetRows(['checkout','read','link'].map((action,i)=>{
    const block = association(i)
    return {...block,args:{text:key=>key === 'action' ? action : undefined},content:[{type:'text',text:`原摘要\n${block.content[0].text}`}]}
  }))
  for (const [i,title] of ['签出编辑','读取资产','关联工作稿'].entries()) {
    const button = render(i).children[0]
    assert.equal(button.children[1].children[0],title)
    assert.doesNotMatch(JSON.stringify(button),/展开|已关联像素画板工程/)
    button.props.onClick()
    assert.match(JSON.stringify(render(i)),/原摘要.*原生工程/)
  }
})

function result(id,action,value,args={},historical=false) {
  const input = {action,args:{token:'private-input',...args}}
  return {kind:'tool-result',name:'asset_manager',callId:String(id),isError:false,
    args:{text:k=>input[k],value:k=>input[k]},content:renderAsset(input,value),
    meta:historical ? undefined : assetMeta(input,value)}
}

function assertToolPreview({props:{style}}) {
  assert.match(style.font, /^var\(--dsw-font-markdown-code-block[,)]/)
  assert.match(style.background, /^var\(--dsw-alias-markdown-code-block[,)]/)
  assert.equal(style.color, 'var(--dsw-alias-label-primary)')
  assert.equal(style.whiteSpace, 'pre-wrap')
  assert.equal(style.overflowWrap, 'anywhere')
}

function assertToolRow({props:{style}}) {
  assert.equal(style.fontSize,'var(--dsh-content-font-size-secondary, 13px)')
  assert.match(style.lineHeight,/--dsh-content-font-delta-secondary/)
  assert.equal(style.fontWeight,400)
  assert.equal(style.color,'var(--dsw-alias-label-secondary)')
  assert.equal(style.overflowWrap,'anywhere')
}

test('Persistent notices share the tool row type scale before and after opening details', async () => {
  const warning = `请检查文件：${'long-path/'.repeat(36)}leaf.png`
  const status = {items:[{title:'风铃',groups:[{files:[{role:'export',path:'leaf.png',unverified:true}]}]}]}
  for (const historical of [false,true]) {
    const {render} = await assetRows([
      result(0,'status',status,{},historical),
      result(1,'plan',{work:'w-123',protectedOverwrites:['leaf.png']},{},historical),
      result(2,'read',{id:'a-123',name:'风铃',version:1,view:'disk',changed:true,size:4,content:'leaf'},{disk:true},historical),
      result(3,'commit',{work:'w-123',published:{},cleanupWarning:warning},{},historical),
      result(4,'status',{items:[],interruptedPublication:true},{},historical),
    ])
    for (const [i,expected] of ['有待核对事项，请查看详情','受保护文件待核对','磁盘内容与登记版不同',warning,'发布事务尚未完成'].entries()) {
      for (const expanded of [false,true]) {
        const row = render(i)
        assertToolRow(row)
        const [button,alert,detail] = row.children
        assert.equal(button.props['aria-expanded'],expanded)
        assert.equal(button.props.style.font,'inherit')
        assert.equal(button.props.style.color,'inherit')
        assert.equal(alert?.props?.role,'alert',`${historical ? '历史' : '当前'}回执：${expected}`)
        assert.ok(alert.children[0].includes(expected))
        assert.equal(alert.props.style.fontSize ?? row.props.style.fontSize,row.props.style.fontSize)
        assert.equal(alert.props.style.fontWeight ?? row.props.style.fontWeight,row.props.style.fontWeight)
        assert.equal(alert.props.style.whiteSpace,'pre-wrap')
        if (expanded) assertToolPreview(detail)
        button.props.onClick()
      }
    }
    assert.equal(render(0,false).children[1].children[0],'Review the details before continuing')
  }
})

test('Expanded work orders use file preview typography without truncating long output paths', async () => {
  const path = `temp/${'long-folder/'.repeat(32)}风铃.png`
  const status = result(0,'status',{items:[{title:'风铃',work:'w-123',groups:[{
    state:'parked',dirty:true,files:[{role:'export',path:'out.png',copy:path}],
  }]}]})
  const {render} = await assetRows([status])
  const [button,,closed] = render(0).children
  assert.equal(closed,false)
  assert.equal(button.props.style.background,'transparent')
  button.props.onClick()
  const detail = render(0).children[2]
  assertToolPreview(detail)
  assert.ok(detail.children[0][0].children.at(-1).includes(`\n导出：${path}`))
})

test('Asset headers give the full space between icons to one shrinkable line, with or without detail', async () => {
  const name = 'pine_'.repeat(80)
  const {render} = await assetRows([
    result(0,'checkout',{work:'w-123',token:'private-editor'},{asset:'a-12'}),
    result(1,'search',{items:[]},{query:name}),
  ])
  for (const [i,zh,expected] of [[0,true,'签出编辑'],[0,false,'Check out asset'],[1,true,`查找资产 · ${name} · 0 条`]]) {
    const button = render(i,zh).children[0]
    const [icon,caption,arrow] = button.children
    assert.equal(caption.children[0],expected)
    assert.equal(caption.props.style.maxWidth,undefined)
    assert.equal(caption.props.style.minWidth,0)
    assert.equal(caption.props.style.whiteSpace,'nowrap')
    assert.equal(caption.props.style.overflow,'hidden')
    assert.equal(caption.props.style.textOverflow,'ellipsis')
    assert.equal(icon.props.style.flexShrink,0)
    assert.equal(arrow.props.style.flexShrink,0)
    button.props.onClick()
    assert.equal(render(i,zh).children[0].children[1].children[0],expected)
    assert.equal(render(i,zh).children[2].props.style.whiteSpace,'pre-wrap')
    render(i,zh).children[0].props.onClick()
  }
})

test('Five mixed registrations: one summary, localized counts, full paths only on demand, old and new events', async () => {
  const files = ['carrot.pixel.json','magnetite.pixel.json','magnetite.png','carrot.png','motor.png']
  const blocks = files.map((file,i)=>result(i,'scratch',{work:'w-123',kind:i<2?'creation':'evidence',
    path:`temp\\w-123\\scratch\\review 3\\${file}`},{},i<3))
  const {render} = await assetRows(blocks)
  const button = render(0).children[0]
  assert.equal(button.children[1].children[0],'已登记 5 个文件 · 2 个创作文件、3 个验收证据')
  assert.doesNotMatch(JSON.stringify(render(0)),/creation|review|w-123|carrot|展开/)
  for (let i=1;i<5;i++) assert.equal(render(i),null)
  button.props.onClick()
  const details = render(0).children[2].children[0]
  assert.equal(details.length,files.length)
  for (const [i,file] of files.entries()) {
    const text = details[i].children.at(-1)
    assert.ok(text.includes(`review 3\\${file} · w-123`))
    assert.ok(text.includes(i<2?'创作文件':'验收证据'))
  }
  render(0).children[0].props.onClick()
  assert.equal(render(0).children[2],false)
})

test('All registration kinds, long filenames, legacy JSON, and work-order boundaries', async () => {
  const blocks = ['cache','test','preview','creation','evidence'].map((kind,i)=>result(i,'scratch',
    {work:`w-${i}`,kind,path:`scratch/${'松'.repeat(180)}${i}.png`},{detail:'full'},i%2===0))
  blocks[3].content = [{type:'text',text:JSON.stringify({work:'w-3',path:`folder/${'松'.repeat(180)}3.png`,kind:'creation',token:'private-editor'})}]
  const {render} = await assetRows(blocks)
  for (const [i,label] of ['缓存文件','测试文件','预览文件','创作文件','验收证据'].entries()) {
    const button = render(i).children[0]
    assert.equal(button.children[1].children[0],`已登记${label} · ${'松'.repeat(180)}${i}.png`)
    assert.equal(button.children[1].props.style.textOverflow,'ellipsis')
    assert.match(JSON.stringify(button),/松{180}/)
    assert.doesNotMatch(JSON.stringify(button),/scratch|w-\d|folder|private-/)
    button.props.onClick()
    assert.doesNotMatch(JSON.stringify(render(i)),/private-/)
  }
})

test('Asset actions use a common glyph, accessible disclosure, and public details even on single-line results', async () => {
  const item = {name:'雨林',version:2,id:'a-12',files:[],status:'draft'}
  const work = 'w-cafe'
  const cases = {
    list:{items:[],total:0},search:{items:[item]},inspect:item,locate:item,read:{...item,path:'leaf',size:4,content:'leaf'},
    status:{items:[]},history:{items:[]},dependencies:item,scan:{},plan:{work,plan:'abc'},cleanup:{plan:'abc',bytes:5},
    create:item,checkout:{work,token:'private-editor',resumeKey:'private-resume'},renew:{work},delegate:{work,grant:{agent:'artist',assets:['a-12']}},
    native:{work,asset:'a-12',native:{tool:'pixel_bench',project:'rain',revision:3}},track:{work,tracks:{'a.png':{}}},
    scratch:{work,kind:'test',path:'temp/rain.json'},commit:{work,published:{'a-12':2}},release:{work,state:'released'},recover:{recovered:false},
    repair:{},archive:item,restore:item,pin:item,link:{work,link:{work:'w-next',asset:'a-12'}},unlink:{work},rename:item,
  }
  const blocks = Object.entries(cases).map(([action,value],i)=>result(i,action,value,{asset:'a-12'}))
  const {render} = await assetRows(blocks)
  for (const [i,action] of Object.keys(cases).entries()) {
    const row = render(i)
    assertToolRow(row)
    const button = row.children[0]
    assert.equal(button.type,'button',action)
    assert.equal(button.props['aria-expanded'],false,action)
    assert.equal(button.children[0].type,'svg',action)
    assert.equal(button.children.at(-1).type,'svg',action)
    assert.doesNotMatch(JSON.stringify(button),/项目资产|w-cafe|a-12|展开|private-|undefined/,action)
    assert.doesNotMatch(JSON.stringify(render(i,false).children[0]),/Project assets|展开|private-/,action)
    button.props.onClick()
    assert.equal(render(i).children[0].props['aria-expanded'],true,action)
    assertToolPreview(render(i).children[2])
    assert.doesNotMatch(JSON.stringify([render(i),blocks[i].meta]),/private-|resumeKey|token=/,action)
    if (action !== 'scratch') assert.equal(render(i).children[2].children[0][0].children.at(-1),blocks[i].content[0].text,action)
  }
})

test('Repeated reads merge; errors, waiting for input, partial publication and opposite operations stay visible', async () => {
  const read = (i,extra={})=>result(i,'read',{name:`树${i}`,version:0,content:'已登记 · creation · 文件 · w-aaa\n需用户决定：只是正文',size:40,...extra})
  const work = 'w-123'
  const blocks = [read(0),read(1),read(2,{warning:'请先核实'}),read(3,{selectPath:true,files:[]}),read(4),
    result(5,'track',{work,tracks:{}}),result(6,'track',{work,verified:[]},{finish:true}),
    result(7,'cleanup',{plan:'abc',bytes:0}),result(8,'cleanup',{removed:[],bytes:0},{apply:true}),
    result(9,'commit',{work,published:{},texturesOnly:true}),result(10,'commit',{work,published:{},cleanupWarning:'回收失败'}),
    result(11,'plan',{work,plan:'xyz',protectedOverwrites:['original.png']}),
    {...read(12),isError:true,content:[{type:'text',text:'无此版本'}]}, {...read(13),error:{code:'interrupted'},content:[]},
    {...read(14),phase:'start',kind:undefined},read(15)]
  const {render} = await assetRows(blocks)
  assert.equal(render(1),null)
  for (const [i,title] of ['读取资产 · 2 次',null,'请先核实','请选择要读取的文件','树4','跟踪文件','核销文件','回收预览','已回收资产','仅接入贴图','回收失败','待核对','无此版本','已停止','正在处理','树15'].entries()) {
    if (title) assert.ok(JSON.stringify(render(i)).includes(title),title)
  }
  assert.doesNotMatch(JSON.stringify(render(0)),/creation|需用户决定/)
  render(0).children[0].props.onClick()
  assert.match(JSON.stringify(render(0)),/只是正文/)
})

test('Pinned revision differs from the latest revision, in current and historical displays', async () => {
  const value = {name:'{雪松}',id:'a-ac',files:[],version:5,pinnedVersion:2,keep:true}
  for (const historical of [false,true]) for (const detail of ['compact','full']) {
    const pin = result(0,'pin',value,{detail},historical)
    const {render} = await assetRows([pin,result(1,'inspect',value,{},historical)])
    assert.match(JSON.stringify(render(0)),/雪松.*v2/)
    assert.equal(render(0).children[0].children[1].children[0],'固定版本 · {雪松} · v2')
    for (const i of [0,1]) {
      const button = render(i).children[0]
      assert.match(JSON.stringify(button),/\{雪松\}/)
      button.props.onClick()
      assert.match(JSON.stringify(render(i).children[2]),/雪松/)
    }
  }
  const old = result(0,'pin',value)
  old.meta = undefined
  old.content[0].text = JSON.stringify({...value,token:'private-editor'})
  const {render} = await assetRows([old])
  assert.match(JSON.stringify(render(0)),/雪松.*v2/)
})

test('Full protected files are visible outside the disclosure and interrupt runs', async () => {
  for (const historical of [false,true]) {
    const cases = [['native',{work:'w-ab',asset:'a-1',native:{tool:'pixel_bench',project:'board'},protectedNative:['source.png']}],
      ['status',{items:[{groups:[{protectedOverwrites:['source.png']}]}]}]]
    for (const [action,value] of cases) {
      const blocks = [0,1].map(i=>result(i,action,value,{detail:'full'},historical))
      if (!historical) assert.equal(blocks[0].meta.assetReceipt.confirm,true)
      const {render} = await assetRows(blocks)
      for (const i of [0,1]) {
        assert.match(JSON.stringify(render(i)),/受保护文件待核对/)
        render(i).children[0].props.onClick()
        assert.match(JSON.stringify(render(i)),/source.png/)
      }
    }
  }
})

test('Reads distinguish disk, draft and history; changed disk data never claims to be the current revision', async () => {
  for (const historical of [false,true]) for (const detail of ['compact','full']) {
    const blocks = ['current','disk','disk','work','history'].map((view,i)=>result(i,'read',{
      view,version:5,name:'{雪松}',id:'a-ac',changed:i===2,content:'与登记版不同',size:18,status:'published',
      ...(view==='work'?{work:'w-1'}:{})},{detail},historical))
    const {render} = await assetRows(blocks)
    for (const [i,title] of ['读取资产','读取磁盘现状','读取磁盘现状','读取未发布工作稿','读取历史版'].entries()) {
      assert.ok(JSON.stringify(render(i)).includes(title),title)
      assert.match(JSON.stringify(render(i)),/\{雪松\}/)
      assert.equal(render(i).children[1]?.props?.role,i===2?'alert':undefined)
    }
    assert.match(JSON.stringify(render(2)),/磁盘内容与登记版不同/)
    assert.equal(render(2).children[0].children[1].children[0],'读取磁盘现状 · {雪松}')
  }
})

test('Queries without a work order retain project scope and show their source', async () => {
  const blocks = ['client','shared','shared'].map((project,i)=>{
    const b = result(i,'list',{items:[]})
    b.args.text = key=>({action:'list',project})[key]
    return b
  })
  const {render} = await assetRows(blocks)
  assert.match(JSON.stringify(render(0)),/client/)
  assert.match(JSON.stringify(render(1)),/查看资产 · 2 次/)
  assert.equal(render(2),null)
  render(1).children[0].props.onClick()
  assert.equal(JSON.stringify(render(1)).split('子工程：shared').length,3)
})

test('Presentation metadata is a small allowlist, separate from read contents and editor keys', () => {
  const v = {work:'w-11',name:'风铃',version:0,token:'private-editor',resumeKey:'private-key',content:'private-content',
    files:[{path:'private-file'}],native:{receipt:{secret:'private-extra'}}}
  assert.deepEqual(assetMeta({action:'read',args:{token:'private-input'}},v),{assetReceipt:{action:'read',name:'风铃',work:'w-11',version:0}})
})

test('Guide rejections start collapsed and show the original report as wrapping plain text', async () => {
  const { rejection: { options, fn } } = await mount(null, {})
  assert.equal(options.key, 'minecraft-guide-rejection')
  const code = '【Minecraft Guide】交付未通过：未结 1 项。\n审查记录：\n<img> ' + 'a'.repeat(500) + '\n台账：ledger'
  const props = { ...options.inject(), code, children: 'ordinary code block' }
  for (const streaming of [true, false]) {
    const notice = fn({ ...props, streaming })
    assert.equal(notice.type, 'details')
    assertToolRow(notice)
    assert.ok(!notice.props.open)
    const [summary, body] = notice.children
    assert.equal(summary.type, 'summary')
    assert.equal(summary.props.style.font,'inherit')
    assert.equal(summary.children[0], '交付驳回')
    assert.equal(body.children[0], code)
    assertToolPreview(body)
  }
  assert.equal(fn({ ...props, code: '普通示例：交付未通过' }), props.children)
})

test('style selections reach the host independently of Minecraft MCP', async () => {
  const value = { pixelStyle: '自动', modelStyle: '自动', codeStyle: '自动' }
  const form = {
    getSnapshot: () => ({ status: 'ready', writable: true, value }),
    async set(key, next) { value[key] = next; return true },
  }
  const { render, calls } = await mount(null, form)
  for (const [i, key] of Object.keys(value).entries()) {
    const select = render().children.filter(c => c.type === 'label')[i].children[1]
    for (const option of select.children) {
      const next = option.props.value
      await select.props.onChange({ target: { value: next } })
      assert.equal(value[key], next)
      const context = styleContext({ [key]: { get: () => value[key] } })
      assert.equal(next === '自动' ? !context : context.includes(`=${next}`), true)
    }
  }
  form.set = async () => false
  await render().children[1].children[1].props.onChange({ target: { value: '自动' } })
  assert.equal(render().children.at(-1).props.role, 'alert')
  assert.deepEqual(calls, [])
})

test('workspace picks are stable, weighted and independent of input order', () => {
  assert.equal(defaultResolution, '16:80,32:10,64:7.5,128:2.5')
  assert.match(resolutionContext(undefined), /本工作区首选 16x/)
  const counts = { 16: 0, 32: 0, 64: 0, 128: 0 }
  for (let i = 0; i < 10000; ++i) {
    const text = resolutionContext(undefined, `project-${i}`)
    counts[/本工作区首选 (\d+)x/.exec(text)[1]]++
  }
  for (const {x, percent} of resolutionPolicy().nodes) assert.ok(Math.abs(counts[x] / 100 - percent) < 1)
  const custom = resolutionContext('48:45,24:55', 'same')
  assert.equal(custom, resolutionContext('24:55,48:45', 'same'))
  assert.match(custom, /本工作区首选 (24|48)x.*中间值.*优先精确节点/)
  for (const bad of ['','16:0,32:100','15:100','129:100','32:10,32:90','24:100,48:100','16:99.999','32:99','16:100,32:bogus']) {
    assert.equal(resolutionPolicy(bad), null)
    assert.match(resolutionContext(bad, 'test'), /配置无效/)
  }
})

test('edit, validate, lock and reset UV preferences through the shared config form', async () => {
  const value = { modelStyle: '精细方块' }
  let writable = true, accept = true
  const form = {
    getSnapshot: () => ({ status: 'ready', writable, value }),
    async set(key, next) { if (accept) value[key] = next; return true },
  }
  const { resolution, calls } = await mount(null, form)
  const field = (i, col) => resolution().children[2 + i].children[col].children[0].props
  const change = (i, col, value) => field(i, col).onChange({ target: { value } })
  const action = i => resolution().children.at(-2).children[i].props
  const message = () => resolution().children.at(-1).children[0]
  assert.equal([0,1,2,3].map(i => `${field(i,0).value}:${field(i,1).value}`).join(','), defaultResolution)
  change(2,1,'7.500')
  assert.match(message(), /两位小数/)
  assert.equal(action(1).disabled, false)
  action(1).onClick()
  assert.equal(field(2,1).value, '7.5')
  action(0).onClick()
  assert.equal(field(4,0).autoFocus, true)
  change(4,0,'32'); change(4,1,'15')
  assert.equal(field(4,0)['aria-invalid'], true)
  assert.match(message(), /重复/)
  change(4,0,'24')
  assert.match(message(), /115%/)
  assert.ok(action(2).disabled)
  change(0,1,'65')
  accept = false
  await action(2).onClick()
  assert.match(message(), /未能保存/)
  assert.equal(field(4,0).value,'24')
  accept = true
  const pending = action(2).onClick()
  assert.ok(field(0,0).disabled)
  await pending
  assert.equal(value.modelResolution, '16:65,24:15,32:10,64:7.5,128:2.5')
  change(0,1,'100'); change(1,1,'100')
  assert.ok(action(2).disabled)
  change(1,1,'15')
  await action(2).onClick()
  assert.match(message(), /仅使用 16x/)
  assert.equal(resolution().children[2].children[3].children[0], '独占')
  assert.equal(resolution().children[3].children[3].children[0], '暂停')
  assert.deepEqual(resolutionPolicy(value.modelResolution).nodes, [{ x:16, percent:100 }])
  const locked = resolutionContext(value.modelResolution, 'test')
  assert.match(locked, /硬锁定为 16x.*--expect-x 16/)
  assert.doesNotMatch(locked, /24x|32x|128x|中间值/)
  resolution().children[3].children[2].props.onClick()
  assert.equal(field(1,0).value, '32')
  action(1).onClick()
  await action(2).onClick()
  assert.equal(value.modelResolution, defaultResolution)
  assert.equal(value.modelStyle, '精细方块')
  writable = false
  assert.ok(field(0,0).disabled && action(0).disabled && action(2).disabled)
  assert.deepEqual(calls, [])
})

test('UV switch defaults on, saves separately and preserves locked nodes and drafts', async () => {
  const value = { modelResolution: '24:100,48:5', modelStyle: '精细方块' }
  let writable = true, accept = true
  const form = {
    getSnapshot: () => ({ status: 'ready', writable, value }),
    async set(key, next) {
      assert.equal(key, 'modelResolutionEnabled')
      if (accept) value[key] = next
      return accept
    },
  }
  const { resolution } = await mount(null, form)
  const toggle = view => view().children[0].children[0].children[1].children[0].props
  assert.equal(toggle(resolution).checked, true)
  assert.match(resolution().children.at(-1).children[0], /仅使用 24x/)
  resolution().children[2].children[0].children[0].props.onChange({ target: { value: '36' } })
  const pending = toggle(resolution).onChange()
  assert.ok(toggle(resolution).disabled)
  await pending
  assert.equal(toggle(resolution)['aria-checked'], false)
  assert.equal(resolution().children.length, 2)
  assert.match(resolution().children[1].children[0], /不应用/)
  assert.match(resolution().children[1].children[1], /不会保存草稿/)
  assert.deepEqual(value, { modelResolution: '24:100,48:5', modelStyle: '精细方块', modelResolutionEnabled: false })
  const reopened = (await mount(null, form)).resolution
  assert.equal(toggle(reopened).checked, false)
  accept = false
  await toggle(resolution).onChange()
  assert.equal(toggle(resolution).checked, false)
  assert.equal(resolution().children[0].children.at(-1).props.role, 'alert')
  accept = true
  await toggle(resolution).onChange()
  assert.match(resolution().children.at(-1).children[0], /未保存.*36x/)
  assert.match(reopened().children.at(-1).children[0], /仅使用 24x/)
  writable = false
  assert.ok(toggle(resolution).disabled)
})

test('delivery gate defaults on and confirms volatile profile changes through both settings entries', async () => {
  const value = { modelResolutionEnabled: false, codeStyle: '模块分层' }
  let writable = true
  const writes = []
  const form = {
    getSnapshot: () => ({ status: 'ready', writable, value }),
    async set(key, next) { writes.push([key, next]); value[key] = next; return true },
  }
  const { render, calls } = await mount(null, form)
  const header = view => {
    const node = view().children.find(c => c.type.name === 'ReviewGateSettings')
    const group = node.type(node.props)
    assert.match(group.children[1].children[0], /关闭后不拦截.*按需/)
    return group.children[0]
  }
  const toggle = (view = render) => header(view).children[0].children[1].children[0].props
  assert.equal(toggle().checked, true)
  assert.equal(toggle()['aria-label'], '交付审查门禁')
  const pending = toggle().onChange()
  assert.equal(toggle().disabled, true)
  await pending
  assert.equal(toggle()['aria-checked'], false)
  const reopened = (await mount(null, form)).render
  assert.equal(toggle(reopened).checked, false)
  const save = form.set
  for (const failure of [async () => true, async () => false, async () => { throw new Error('rejected') }]) {
    form.set = failure
    await toggle().onChange()
    assert.equal(toggle().checked, false)
    assert.equal(header(render).children.at(-1).props.role, 'alert')
  }
  form.set = save
  await toggle().onChange()
  assert.equal(toggle(reopened).checked, true)
  writable = false
  assert.equal(toggle().disabled, true)
  await toggle().onChange()
  assert.deepEqual(writes, [['reviewGateEnabled', false], ['reviewGateEnabled', true]])
  assert.deepEqual(value, { modelResolutionEnabled: false, codeStyle: '模块分层', reviewGateEnabled: true })
  assert.deepEqual(calls, [])
})

test('missing, denied or outdated MCP does not expose a memory field', async () => {
  for (const reply of [() => { throw new Error('absent') }, () => ({ ok: false }), () => ({ ok: true, value: {} })]) {
    assert.equal((await mount(reply)).render(), null)
  }
})

test('only explicit save writes a bounded integer and verifies the response', async () => {
  const { render, calls } = await mount(({ guiMemoryTokens = 20000 }) => ({ ok: true, value: { guiMemoryTokens } }))
  const controls = () => render().children[2].children
  assert.equal(controls()[0].props.value, '20000')
  const submit = () => render().props.onSubmit({ preventDefault() {} })
  for (const value of ['511', '20001', '512.5', '']) {
    controls()[0].props.onChange({ target: { value } })
    await submit()
    assert.equal(controls()[1].props.disabled, true)
  }
  controls()[0].props.onChange({ target: { value: '512' } })
  assert.deepEqual(calls, [{}])
  const pending = submit()
  assert.equal(controls()[0].props.disabled, true)
  await pending
  assert.deepEqual(calls, [{}, { guiMemoryTokens: 512 }])
  assert.equal(controls()[2].children[0], '已保存')
})

test('a rejected or stale save preserves the draft', async () => {
  const { render } = await mount(() => ({ ok: true, value: { guiMemoryTokens: 20000 } }))
  render().children[2].children[0].props.onChange({ target: { value: '1024' } })
  await render().props.onSubmit({ preventDefault() {} })
  const [input, button, message] = render().children[2].children
  assert.equal(input.props.value, '1024')
  assert.equal(button.props.disabled, false)
  assert.equal(message.props.role, 'alert')
})
