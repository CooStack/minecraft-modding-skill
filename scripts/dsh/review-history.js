import { homedir } from 'node:os'
import { basename, join } from 'node:path'

// Only derived identities and progress survive a step. Never retain prompts, answers or ledger contents.
const cursors = new WeakMap()
const uuid = /^[\da-f]{8}-[\da-f]{4}-4[\da-f]{3}-[89ab][\da-f]{3}-[\da-f]{12}$/i
const body = (msg, skip = 0) => msg.content.slice(skip).filter(b => b.type === 'text').map(b => b.text).join('\n').trim()
// Per-item verdicts (including a partial FAIL) remain the ledger's responsibility.
const unavailable = /^blocked\b|未加载|没(?:有)?加载|加载失败|无法(?:读取|加载|查看|看到|打开)(?:该|这张)?(?:图|画面)|(?:图像?|图片|画面)(?:不可见|未显示|打不开)|(?:unable to|could not|cannot|can't) (?:load|see|view|open|read) (?:the )?(?:image|picture)|image (?:not loaded|unavailable)/i

export const pauseRequest = /^(?:请|你|等下|现在|先|暂时|给我|我们|就|那|那就|麻烦|帮我|\s)*(?:暂停|停一下|停下|停止(?:工作|执行|操作|修改|测试|开发|补验)|别继续|不要继续|等等我|等我(?:说|确认|回来))/

export function waitingText(text) {
  return !text.trim() || /^(?:我|目前|现在|先|正在|还在|继续|需要|请|\s)*(?:等待|等)(?:其他|剩余|独立|所有|最后的|\s)*(?:子代理|子智能体|评委|审查员|测试端)(?:的)?(?:返回|回复|回信|结果|反馈|完成|结论|审查|\s)*[。.…！!]*$/u.test(text.trim())
}

function takeover(h, msg) {
  const { source } = msg
  // The Host can use its configured default instead of setting header.cwd.
  if (h.cwd === undefined && source.sessionId === h.id) h.cwd = source.cwd
  if (source.form !== 'recall' || !h.cwd) return
  let state = source.state
  if (state === undefined && source.sessionId === undefined && source.cwd === undefined) {
    // Older releases stored the cache path only in the original Host-authored init message.
    state = /^Minecraft Guide 本轮交付接管：[^\n]*? init --root "工程目录" --prompt "本轮需求" --state "([^"]+)"/.exec(body(msg))?.[1]
    if (!state) return // legacy correction, never a new anchor
  } else if (source.sessionId !== h.id || source.cwd !== h.cwd) return
  if (typeof state !== 'string' || !uuid.test(basename(state)) || state !== join(homedir(), '.cache', 'minecraft-guide', basename(state))) return
  // 旧版本可能把拟稿或维护插件当成制作。只按接管时的原委托重判，后来的纠偏消息不能自行开单。
  if (body(msg).startsWith('Minecraft Guide 本轮交付接管：') && h.requested === false) {
    (h.unrelated ??= new Set()).add(state)
  }
  if (h.unrelated?.has(state)) return
  if (state !== h.task?.state) h.task = state === h.prior?.state ? h.prior : {
    state, children: new Map(), stages: new Map(), waiting: new Set(), calls: new Map(), catalog: new Map(),
  }
  if (source.reminder) h.task.reminder = source.reminder
  h.prior = undefined
}

function tool(task, event) {
  const {type,seq,data} = event
  if (type === 'tool/call') {
    if (!['subagent','subagent_fork','send_message'].includes(data.name)) return
    let args
    try { args = JSON.parse(data.arguments) } catch { return }
    const send = data.name === 'send_message'
    if (send && (typeof args?.message !== 'string' || !args.message.trim())) return
    task.calls.set(seq, {id:data.callId, step:data.step, tool:data.name, name:send ? args.agent : args?.name})
  } else if (type === 'subagent/catalog') {
    if (data.version === 3 && data.childId && data.name) task.catalog.set(data.name,{seq,id:data.childId,mode:data.mode})
  } else if (type === 'tool/result' && event.surfaceOp === 'append') {
    const ref = event.sourceEventSeqs?.[0], call = task.calls.get(ref)
    if (!call) return
    task.calls.delete(ref)
    const {message,meta} = data
    if (data.error || message.isError || message.role !== 'tool' || message.source.kind !== 'tool' ||
        message.toolCallId !== call.id || message.source.callId !== call.id || data.step !== call.step) return
    if (call.tool === 'send_message') {
      const child = task.catalog.get(call.name)
      if (!child || task.children.get(child.id) !== call.name || body(message) !== `message delivered to agent ${call.name}`) return
      task.waiting.add(child.id)
      const stage = task.stages.get(call.name)
      if (stage === 'follow') task.stages.set(call.name,'compare')
      if (stage === 'blind') task.stages.set(call.name,'blocked') // first reading was not sealed
      return
    }
    const child = task.catalog.get(meta?.name)
    if (!child || child.seq <= ref || meta.kind !== 'activation' || (call.name && call.name !== meta.name)) return
    task.children.set(child.id,meta.name)
    task.waiting.add(child.id)
    if (call.tool === 'subagent' && call.name && child.mode === 'continuable' && !['lead','main','self'].includes(call.name))
      task.stages.set(call.name,'blind')
  }
}

function sender(msg) {
  const {kind,form,senderSessionId} = msg.source
  if (msg.role === 'user' && ((kind === 'agent-message' && form === 'relay') || (kind === 'subagent-settled' && form === 'notice'))) return senderSessionId
}

function reply(h, msg) {
  const id = sender(msg)
  if (!id || id === h.id) return
  const notice = msg.source.kind === 'subagent-settled'
  if (!h.task && !h.human && h.prior?.wake && h.prior.waiting.has(id)) h.task = h.prior
  const task = h.task
  if (!task?.waiting.has(id)) return
  // The manager omits closing text after a direct relay. Its late notice is not the comparison answer.
  if (notice && msg.content[1]?.text?.startsWith('It sent you a message just before finishing')) return
  const answer = body(msg, notice ? 2 : 1)
  if (!notice && /^(?:收到|好的?|明白|了解|马上|现在|开始|正在|这就|我|先|去|检查|核实|处理|对照|审查|看图|稍等|请|一下|了|[，,。.！!…\s])+$/u.test(answer)) return
  task.waiting.delete(id)
  const name = task.children.get(id), stage = task.stages.get(name)
  if (stage !== 'blind' && stage !== 'compare') return
  const missing = unavailable.test(answer)
  const partial = missing && /(?:\bPASS\b|通过)/i.test(answer)
  const valid = answer && (!missing || partial) && (!notice || (msg.source.stopReason === 'completed' && msg.content[1]?.text === 'Its closing message:'))
  if (partial) (task.partial ??= new Set()).add(name)
  task.stages.set(name, !valid ? 'blocked' : stage === 'blind' ? 'follow' : task.partial?.has(name) ? 'partial' : 'done')
}

function fold(h, event, sideQuestion, requested) {
  const {type,data,surfaceOp} = event
  if (type === 'workspace-root/change') {
    const cwd = data.host ? null : data.cwd
    if (cwd !== h.cwd) h.task = h.prior = undefined
    h.cwd = cwd
  } else if (type === 'turn/start') {
    h.prior = h.task
    h.task = undefined
    h.turn = data.turn
    h.requested = undefined
    h.ended = h.human = h.pause = h.rejected = h.aside = false
    h.waiting = true
  } else if (h.turn === undefined || h.ended) return
  else if (type === 'step/start') h.requested = undefined
  else if (type === 'turn/end') {
    h.ended = true
    if (h.aside && !h.task && h.prior?.resumable) h.task = h.prior
    if (h.task) {
      h.task.calls.clear()
      h.task.resumable = h.pause || h.aside || h.rejected || data.reason.kind === 'interrupted' || data.reason.reason?.kind === 'user'
      h.task.wake = h.waiting && !h.pause && data.reason.kind === 'completed'
    }
  } else if (type === 'user/message' && surfaceOp === 'append' && data.role === 'user') {
    if (data.source.kind === 'minecraft-delivery-review') takeover(h,data)
    else if (data.source.kind === 'user') {
      h.human = true
      // 同一准入批次可有多条用户消息。后置限制（如“不要改代码”）不取消前面的委托。
      h.requested = h.requested || requested(body(data))
      h.pause = pauseRequest.test(body(data))
      h.aside = !h.requested && sideQuestion(body(data))
    } else reply(h,data)
  } else if (h.task && (data.turn === h.turn || type === 'subagent/catalog')) {
    if (type === 'assistant/message' && surfaceOp === 'append') {
      const answer = body(data.message)
      h.waiting = waitingText(answer)
      h.rejected = /^(?:没有新的验收进展|验收已结束|\d+ 项未通过)/.test(answer) &&
        answer.endsWith(`[查看本轮审查记录](<${join(h.task.state,'review.json').replaceAll('\\','/')}>)`)
    } else if (type !== 'subagent/catalog' || data.childId !== h.id) tool(h.task,event)
  }
}

// Walk back by pages only until the opening turn or a turn with no link to a previous task.
// Legacy markers depend on the original workspace, so also locate its change event or header.
async function coldStart(session, end, turn, cwd, sideQuestion) {
  const pages = []
  let linked = false, opened = false, legacy = false
  while (end > session.inheritedEventCount) {
    const start = Math.max(session.inheritedEventCount, end - 256)
    const page = await session.readEvents(start,end)
    if (page.length !== end - start) throw Error('Incomplete session range')
    pages.push(page)
    end = start
    for (let i = page.length - 1; i >= 0; --i) {
      const {type,data,surfaceOp} = page[i]
      if (type === 'user/message' && surfaceOp === 'append') {
        if (data.source.kind === 'minecraft-delivery-review') {
          linked = true
          if (body(data).startsWith('Minecraft Guide 本轮交付接管：')) {
            opened = true
            legacy = !data.source.state
          }
        } else if (sender(data) || data.source.kind === 'user' && sideQuestion(body(data))) linked = true
      } else if (type === 'workspace-root/change' && opened) legacy = false
      else if (type === 'turn/start') {
        if (!legacy && (opened || (!linked && data.turn !== turn))) {
          const h = {id:session.id, cwd:end === session.inheritedEventCount ? session.header.cwd : cwd, next:end}
          return {h,pages}
        }
        linked = false
      }
    }
  }
  return {h:{id:session.id,cwd:session.header.cwd,next:end},pages}
}

// pre-step precedes the accepted user/message append. Preview only attributed replies, never cache a proposal.
export async function recoverReview(session, turn, cwd, resume = false, admitted = [], sideQuestion = () => false, requested = () => true) {
  if (!session?.readEvents || !session.id || session.header.origin === 'subagent' || !cwd) return
  let h = cursors.get(session)
  const end = session.seq
  try {
    if (h?.next !== end) {
      let pages
      if (!h) ({h,pages} = await coldStart(session,end,turn,cwd,sideQuestion))
      else pages = [await session.readEvents(h.next,end)]
      for (const page of pages.reverse()) for (const event of page) {
        if (event.seq !== h.next++) throw Error('Incomplete session range')
        fold(h,event,sideQuestion,requested)
      }
      if (h.next !== end) throw Error('Incomplete session range')
      cursors.set(session,h)
    }
  } catch {
    cursors.delete(session)
    return
  }
  if (h.turn !== turn || h.ended || h.cwd !== cwd) return
  const human = admitted.some(m => m.source.kind === 'user')
  const wake = !human && h.prior?.wake && admitted.some(m => h.prior.waiting.has(sender(m)))
  const task = h.task ?? (!h.human && ((resume && h.prior?.resumable) || wake) ? h.prior : undefined)
  if (!task) return
  const stages = new Map(task.stages), waiting = new Set(task.waiting)
  const view = {id:h.id,task:{...task,stages,waiting,partial:new Set(task.partial)}}
  for (const message of admitted) reply(view,message)
  return {state:task.state,stages,waiting,reminder:task.reminder,paused:h.pause,aside:h.aside,
    reviewers:new Map([...stages].map(([name,stage]) => [name,stage === 'done']))}
}
