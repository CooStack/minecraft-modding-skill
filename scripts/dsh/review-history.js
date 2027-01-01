import { lstatSync } from 'node:fs'
import { homedir } from 'node:os'
import { basename, join } from 'node:path'

// 旧任务首次成功核查后迁移。宿主仅探测存在性，内容、归属与校验均交给 Python。
export function hasLedger(state) {
  const file = name => lstatSync(join(state, name), {throwIfNoEntry:false})
  return (file('review.sqlite') ?? file('review.json'))?.isFile() === true
}

// Only derived identities and progress survive a step. Never retain prompts, answers or ledger contents.
const cursors = new WeakMap()
const uuid = /^[\da-f]{8}-[\da-f]{4}-4[\da-f]{3}-[89ab][\da-f]{3}-[\da-f]{12}$/i
const body = (msg, skip = 0) => msg.content.slice(skip).filter(b => b.type === 'text').map(b => b.text).join('\n').trim()

// 中继没有“进度/终答”字段。只排除明确的回执、未完成语气和首轮孤立判词；
// 自由描述不要求术语、编号或分数。缺图说明和其他件的原答可以在同一条消息里。
const unavailable = /未加载|没(?:有)?加载|加载失败|无法(?:读取|加载|查看|看到|打开)(?:该|这张)?(?:图|画面)|(?:图像?|图片|画面)(?:不可见|未显示|打不开)|(?:unable to|could not|cannot|can't) (?:load|see|view|open|read) (?:the )?(?:image|picture)|image (?:not loaded|unavailable)|no images? available/i
const blocked = /^(?:[^\s:：]+[\s:：]+)?blocked\b/i
const acknowledgement = /^(?:好的?|明白了?|了解了?|ok(?:ay)?|got it)$|^(?:我(?:们)?)?(?:已经?)?收到(?!的)|收到了?$/iu
const inProgress = /^(?:(?:我(?:们)?)?(?:目前|现在)?(?:正在|还在|仍在|马上|这就|请?稍[后候等]|准备|开始|继续|等我)|(?:我(?:们)?)?(?:先|在)(?:看(?![见到])|.+(?:一下|一遍)$)|(?:i|we)(?:'ll| will)\b|(?:i'm|i am|we're|we are) (?:still )?\w+ing\b)/iu
const unfinished = /[未没][^未没]*(?:完(?:成)?|结束)呢?$|^not .+ yet$/iu
const verdictOnly = /^(?:[^\s:：]+[\s:：]+)?(?:pass|fail|不?通过)$/iu
const missingReason = /^(?:[^\s:：]+[\s:：]+)?(?:因此|所以|暂时)?(?:无法|不能|没法|请|cannot\b|can't\b|unable\b)/i

function replyEvidence(text, stage) {
  const clauses = text.split(/[。！？，；,;!?…\n]+|\.(?:\s|$)/u).map(s => s.trim()).filter(Boolean)
  const available = clauses.filter(s => !unavailable.test(s) && !blocked.test(s))
  const missing = available.length !== clauses.length
  // 末句明确尚在处理时，前面的收件或阶段汇报不能提前封存。
  const last = available.findLast(s => !acknowledgement.test(s) && !(stage === 'blind' && verdictOnly.test(s)) &&
    !(missing && missingReason.test(s)))
  return {missing, answered:Boolean(last) && !inProgress.test(last) && !unfinished.test(last)}
}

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
    state, children: new Map(), stages: new Map(), waiting: new Map(), readings: new Map(), calls: new Map(), catalog: new Map(),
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
    const name = send ? args.agent : args?.name
    const childId = send ? task.catalog.get(name)?.id : undefined
    if (send && (!childId || task.children.get(childId) !== name)) return
    // 首读须在发起跟进前封存；工具结果只证明本次送达。
    const sealed = task.stages.get(name) === 'follow' && task.readings.has(childId)
    task.calls.set(seq, {id:data.callId, step:data.step, tool:data.name, name, childId, sealed})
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
      if (child?.id !== call.childId || task.children.get(child.id) !== call.name || body(message) !== `message delivered to agent ${call.name}`) return
      task.waiting.set(child.id,'sent')
      const stage = task.stages.get(call.name)
      if (stage === 'follow' || stage === 'blind') task.stages.set(call.name,call.sealed ? 'compare' : 'blocked')
      return
    }
    const child = task.catalog.get(meta?.name)
    if (!child || child.seq <= ref || meta.kind !== 'activation' || (call.name && call.name !== meta.name)) return
    task.children.set(child.id,meta.name)
    task.waiting.set(child.id,'sent')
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
  // 省略通知对应先前中继。新阶段没收到过中继时，迟到通知不能结清这次等待。
  if (notice && msg.content[1]?.text?.startsWith('It sent you a message just before finishing') && task.waiting.get(id) !== 'progress') return
  const name = task.children.get(id), stage = task.stages.get(name)
  const first = task.readings.get(id)
  if (msg.id && msg.id === first?.messageId) return
  const answer = notice && (msg.source.stopReason !== 'completed' || msg.content[1]?.text !== 'Its closing message:')
    ? '' : body(msg, notice ? 2 : 1)
  const {missing, answered} = replyEvidence(answer,stage)
  // 中途报进度仍待回；已结束却没有原答时不能再把等待当作放行理由。
  if (!notice && answer && !missing && !answered) {
    task.waiting.set(id,'progress')
    return
  }
  task.waiting.delete(id)
  if (stage !== 'blind' && stage !== 'compare') return
  if (!answered || (stage === 'compare' && !first)) task.stages.set(name,'blocked')
  else if (stage === 'blind') {
    task.readings.set(id,{messageId:msg.id,missing})
    task.stages.set(name,'follow')
  } else {
    // done 仅表示两次回信齐全。缺图时只允许台账核准的逐件原答复用。
    task.stages.set(name,first.missing || missing ? 'partial' : 'done')
  }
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
      // 仅待授权时宿主不展示路径。这里只恢复先前已核实的任务，不能以这段文字代替授权或 gate。
      h.rejected = /^(?:没有新的验收进展|验收已结束|\d+ 项未通过)/.test(answer) &&
        answer.endsWith(`[查看本轮审查记录](<${join(h.task.state,'review.json').replaceAll('\\','/')}>)`) ||
        /^\d+ 项验收待授权。授权后回复「继续补验」。$/u.test(answer) ||
        /^(?:\d+ 件待提交。)?\d+ 项待授权。受保护或来源未确认的原件.*待核对。仅在决定修改这些原件时使用 \/mc-assets authorize .+，确认后回复「继续补验」。$/u.test(answer)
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
  const stages = new Map(task.stages), waiting = new Map(task.waiting)
  const view = {id:h.id,task:{...task,stages,waiting,readings:new Map(task.readings)}}
  for (const message of admitted) reply(view,message)
  return {state:task.state,stages,waiting:new Set(waiting.keys()),children:new Map(task.children),reminder:task.reminder,paused:h.pause,aside:h.aside,
    reviewers:new Map([...stages].map(([name,stage]) => [name,stage === 'done']))}
}
