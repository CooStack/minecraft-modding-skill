// Only Host events provide delegation evidence. No disk ledger or name-only shortcut.
export function reviewEvents(session, cwd, marker) {
  const events = []
  session.header.cwd = cwd
  session.inheritedEventCount = 0
  Object.defineProperty(session, 'seq', {get:()=>events.length, configurable:true})
  session.readEvents = async (a,b)=>events.slice(a,b)
  const append = (type,data,extra) => events.push({type,data,seq:events.length,...extra})
  const text = text => ({type:'text',text})
  const receive = data => append('user/message',data,{surfaceOp:'append'})
  append('turn/start',{turn:1});receive(marker)
  function call(name, args, content, meta) {
    const seq=events.length, callId=`call-${seq}`
    append('tool/call',{turn:1,step:seq,callId,name,arguments:JSON.stringify(args)})
    if (meta) append('subagent/catalog',{version:3,mode:'continuable',name:meta.name,childId:'child',label:'核验',childCreatedAt:1})
    append('tool/result',{turn:1,step:seq,meta,message:{source:{kind:'tool',callId},toolCallId:callId,role:'tool',content:[text(content)]}},
      {surfaceOp:'append',sourceEventSeqs:[seq]})
  }
  return {
    events,
    spawn:()=>call('subagent',{name:'reader'},'started subagent reader',{kind:'activation',name:'reader'}),
    follow:()=>call('send_message',{agent:'reader',message:'请对照画风'},'message delivered to agent reader'),
    answer:answer=>receive({role:'user',source:{kind:'agent-message',form:'relay',senderSessionId:'child'},
      content:[text('Agent reader sent a message: '),text(answer)]}),
  }
}
