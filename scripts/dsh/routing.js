import { readFileSync } from 'node:fs'
import { workspace } from './workspace.js'

const contract = JSON.parse(readFileSync(new URL('./task-contract.json', import.meta.url), 'utf8'))
const action = new RegExp(contract.action, 'gi')
const optOut = new RegExp(contract.optOut, 'i')
const mob = new RegExp(contract.mob, 'i')
const nextAction = `${contract.handoff}(?=${contract.prefix}(?:${contract.action}|${contract.targetStart}))`
const hardBreak = new RegExp(`(${contract.hardBreak})`, 'i')
const clauseBreak = new RegExp(`(${nextAction}|[，,]|另外|顺便|然后|接着|同时|(?:并|但|后)(?=预览|检查|告诉我|解释|看看|${contract.action})|(?<!不|勿|别|不要|禁止|无需|不用|不得)再(?=请|帮我|给|继续|直接|实际|等我|${contract.action}))`, 'i')

const minecraft = new RegExp(contract.minecraft, 'i')
const guide = /(?:minecraft(?:[- ]modding)?|modding|dsh|本|这个|该)[- ]*(?:guide|skill)\b|\bguide\s*(?:本身|插件|设置|配置|规则|门禁|工作区|路由)|(?:维护|升级|部署|调试|更新|修复|修改|优化|改进|讨论|审查)\s*guide\b|skill\.md|我的世界模组开发向导|技能文档|指导文档|(?:建模|模型|特效|动画|模组开发|MC\s*开发)\s*(?:指南|指导|参考|规范)|交付(?:接管|门禁|审查脚本)|自动(?:检索|召回|注入)|mc_(?:hook|review)\.py|(?:DSH|Blockbench\s*MCP).{0,12}(?:插件|配置|工具注册|工具列表)/i
const usingGuide = /(?:根据|按照?|参考|使用|遵循|用|\b(?:using|with|following)\b)\s*\$?(?:minecraft[- ]modding[- ]guide|guide|该技能|该\s*skill|(?:建模|模型|特效|动画|模组开发|MC\s*开发)指导)/gi
const surfaceEdit = /制作|做|创建|设计|建模|绘制|重[绘画]|(?<!动)画|上色|涂装|修改|更改|改|调整|替换|修复|优化|添加|新增|更新|\b(?:make|create|build|draw|paint|repaint|retexture|change|update|modify|fix)\b/i
const question = /怎么|怎样|如何|为何|什么|哪[些个里儿种一步]|请问|想(?:问|知道|了解)|是否|能否|能不能|可不可以|有没有|\b(?:why|how|what|where|should I|can I)\b/i
const inquiry = /解释|说明一下|介绍|讨论|分析|评估|比较|审视|只读|代码审查|审查代码|回答|告诉我|说[一说]|讲讲|查看|观察|看看|[只仅]看|咨询|列出|列举|罗列|列[几个一]|梳理|\b(?:explain|describe|discuss|suggest|recommend|compare|list)\b/i
const advice = /方案|建议|思路|对策|可行性|优缺点|利弊|优化方向|优化点|解决方法|测试计划|测试清单|\b(?:advice|ideas?|suggestions?|recommendations?|plan)\b/i
const directive = /^(?:(?:请你?|帮我|替我|麻烦你?|需要你|你来|先|再|直接|实际|只|仅|please\b|then\b)\s*)+/i
const model = /模型|建模|灰模|白模|骨骼|实体|生物|盔甲|披风|映射臂|blockbench|bbmodel|geckolib|\b(?:models?|mob|entity|armor)\b/i
const texture = /贴图|纹理|上色|涂装|\b(?:uvs?|textures?|retexture|paint)\b/i
const art = /动画|动作|造型|步态|滑步|脚滑|关键帧|翅膀|振翅|滑翔|眨眼|姿态|贴合|轮廓|灰模|投掷|脱手|开裂|摆动|惯性|重心|轴心|体型|花瓣|薄片|关节|握点|骨架|变体|\b(?:animation|gait|pose|rig|ik)\b/i
const otherTask = new RegExp(contract.otherTask, 'i')
const otherPlatform = new RegExp(contract.otherPlatform, 'i')
const foreignTarget = new RegExp(contract.foreignTarget, 'i')
const localSubject = new RegExp(contract.localSubject, 'i')
const localMechanism = new RegExp(contract.localMechanism, 'i')
const page = new RegExp(contract.page, 'i')
const pageStyle = new RegExp(contract.pageStyle, 'i')
const playerSlots = new RegExp(contract.playerSlots, 'i')
const technical = /deferredregister|mixin|runserver|forgegradle|neogradle|(?<![a-z])(?:forge|fabric|quilt)(?![a-z])/i
const blockbench = /blockbench|bbmodel|geckolib/i

function subject(text) {
  const creature = mob.test(text)
  const explicit = minecraft.test(text) || creature
  const geometry = model.test(text) || creature
  const surface = texture.test(text)
  const asset = geometry || surface || art.test(text)
  const ui = page.test(text) || playerSlots.test(text)
  const local = ui || localSubject.test(text) || localMechanism.test(text)
  return {explicit, geometry, surface, asset, local, ui, technical:technical.test(text), bb:blockbench.test(text),
    unrelated:otherPlatform.test(text) || !explicit && (foreignTarget.test(text) || otherTask.test(text) && !localSubject.test(text) && !surface)}
}

// 引文可以给检索提供主题，但其中的命令、禁用与示例不能授权接管。
const quotation = new RegExp(contract.quotation, 'gm')
const example = new RegExp(contract.example, 'gi')
function commissions(text) {
  // 维护 Guide 时只选另行委托的游戏工作，避免把后面的验收清单一并认领。
  return text.split(separate)
    .flatMap(part => part.replace(example, '…')
      .split(/同时|还要|以及|(?=并在)|[。；;，,]|\n\s*\n/))
    .map(part => part.trim().split(/\n/, 1)[0])
    .filter(task => !guide.test(task) && !/^(?:并|另)?在(?:隔离|模拟|自动化|单元|回归|集成|插件|路由)*(?:测试|用例|夹具|示例|文档)(?:中|里|内)/.test(task))
    .join('。')
}

const preservedSurface = /(?:贴图|纹理)\s*(?:保持)?不(?:变|动|改(?:动)?)|(?:不改(?:动)?|不动|不修改)\s*[^，。；,;\n]{0,12}?(?:贴图|纹理)(?=(?:的)?(?:前提|条件|情况)下)/g

// “把暗部柔和一点”等结果式委托不一定含有“改”。变更线索只在表面对象上生效。
const appearance = /配色|饱和|明度|亮度|色调|色相|色彩|颜色|对比度|透明度|高光|阴影|描边|色阶|[红橙黄绿青蓝紫黑白灰金银冷暖]色|\b(?:colou?rs?|hue|saturation|brightness|contrast|opacity)\b/i
const colorEdit = /[调校润染换褪补填着]色|重新配色|[去降增]饱和|提亮|压暗|\b(?:desaturate|recolou?r|tint|lighten|darken|brighten)\b/i
const finish = /加深|减淡|修饰|修补|细化|锐化|柔化|降噪|翻新|做旧|\b(?:retouch|sharpen|shade)\b/i
const change = /降低|提高|增加|减少|增强|减弱|[加补画涂添][上点些几一]|[抹擦去删][去掉除]|消除|移除|清除|淡化|调[亮暗高低整成至]|[调升降换设变][到成至为]|\b(?:adjust|reduce|increase|decrease|remove|add|soften|enhance|boost)\b/i
const resultForm = /[\u4e00-\u9fff](?:一点|一些|些许|一层|一圈|一遍|一下|几处|几颗|几道)|(?:变|弄|处理)得|(?:让|把|将).+更|[更再][亮暗深浅冷暖]/
const reviewOnly = /验收|检查|验证|测试|预览|展示|查看|审查|\b(?:review|inspect|preview|show|check|verify)\b/i
const indirect = /路径|加载|引用|注册|代码|接口|注释|文档|切换|文件名|重命名|\b(?:path|reference|loading|code|rename|filename)\b/i
const runtimeEffect = /渲染器|着色器|运行时|受击|命中时|特效|粒子|描边效果|\b(?:shader|renderer|runtime|vfx|particles?)\b/i
const otherSurface = /图标|平铺|界面|粒子|特效|\b(?:gui|hud|icon|vfx|particles?)\b/i

// 技术名词或图标也能是画在贴图里的内容。只在判断副本中屏蔽图面名词，保留动作与外层对象。
const depictedTerm = `(?:${indirect.source}|${otherSurface.source}|${reviewOnly.source})`
const depicted = new RegExp(`${depictedTerm}(?=字样|文字|字符|标记|标签|图案|符号|标识|水印|徽记)|(?<=(?:印|写|画|刻|绣|喷|绘制)(?:着|上)?的)${depictedTerm}`, 'gi')

function surfaceChange(intent, topic) {
  if (!texture.test(topic) && !model.test(topic) && !mob.test(topic)) return false
  if (reviewOnly.test(intent) || /已经|已完成|效果(?:很|太|不|有点)|保持原|保留原/.test(intent)) return false
  if (colorEdit.test(intent) || (texture.test(topic) && finish.test(intent))) return true
  if (!texture.test(intent) && !appearance.test(intent)) return texture.test(topic) && /^(?:再|更)/.test(intent) && resultForm.test(intent)
  // 明确的处置句用目标和谓语识别，例如“把贴图上的污渍擦干净”。
  const instruction = /(?:把|将|给|让|为).+?(?:贴图|纹理)[^\s，。；]{2,}$/.test(intent)
  return change.test(intent) || resultForm.test(intent) || /(?:贴图|纹理)(?:上)?[加补画涂擦添]/.test(intent) ||
    (instruction && !indirect.test(intent) && !/是否|有没有|原因|建议|方案|教程|状态|保持|不变|原样|只读|分辨率$/.test(intent))
}

const objectBreak = new RegExp(contract.objectBreak, 'i')

function modelSurface(intent, context, edit, topic) {
  if ((!edit && !surfaceEdit.test(intent)) || reviewOnly.test(intent)) return false
  // 并列宾语共享动作，先查各个贴图究竟归谁。特效、图标不能遮掉同时委托的模型表面。
  const objects = intent.split(objectBreak)
  if (objects.length > 1 && objects.some(part => !otherSurface.test(part) && !indirect.test(part) &&
      (texture.test(part) && (context || model.test(topic) || mob.test(topic)) ||
       /(?:做|制作|设计|创建|绘制|make|create|build).*?(?:模型|\bmodel\b)\s*$/i.test(part) && !/灰模|白模|纯几何|仅几何/.test(part)))) return true
  if (/灰模|白模|纯几何|仅几何/.test(intent) && !texture.test(intent) && !edit) return false
  if (runtimeEffect.test(intent) && !texture.test(intent)) return false
  if (otherSurface.test(intent) && !/模型(?:的|和|及|与|、)?(?:贴图|纹理)|model textures?/i.test(intent)) return false
  if (indirect.test(intent)) return false
  if (texture.test(intent) || edit || appearance.test(intent)) return context || model.test(topic) || mob.test(topic)
  // 完整建模通常包含表面；单独改动画、轴心或模型切换逻辑不包含。
  return /建模|(?:制作|做|创建|设计|绘制|\b(?:make|create|build)\b).*?(?:模型|\bmodel\b)/i.test(intent) && !/动画|动作|逻辑|代码|接口|按键|切换|测试|验收|验证|检查|映射臂/.test(intent)
}

const draft = /(?:写|拟|起草|给我|生成|整理|润色|提供|输出|来)[^，。；,;\n]*(?:提示词|话术|需求描述|交接[稿单]|反馈文案|转述|prompt\b)|提示词(?:帮我)?(?:写|改写|整理|[：:])|(?:整理|总结|归纳|转述|转交|转达|发)成?给(?:他|她|别人|其他|另|同事|开发者)|(?:只|仅)(?:要|需|用|给我)?(?:文字|文本|回复|答复)|\b(?:draft|write) (?:a |the )?prompt\b/i
const reported = /(?:让|叫|交给|请|要求)(?:他|她|别人|其他人|同事|(?:另|其他|别的)[^，,。；;\n]{0,5}(?:智能体|代理|开发者|人|agent))|(?:他|她|别人|同事|对方|开发者|用户|智能体|agent)(?:们)?\s*(?:说|让|要求|负责|会|正在|要我|要去|来做|去做)|(?:原话|引用|转述)[：:]|(?:让|叫|要求)我(?!们)|\b(?:(?:tell|ask|instruct) (?:the |another )?\w+ to|(?:said|asked|told) (?:me |us )?to)\b/i
const readOnly = /只读|(?:只|仅)(?:需|要)?(?:分析|解释|讨论|说明|看[看下]?|观察|审查|回答|给出建议)/
const status = /到哪|卡在?哪|(?:完|修好|完成)了?(?:吗|没|[？?])|(?:还[有要需剩]|用了)多久|^(?:请|先|只|给我|简短|当前|目前|现在|交付|开发|测试|的|\s)*(?:(?:汇报|报告|说下|说一下|同步)[^，,。；;\n]*)?(?:进度|进展|阻塞|卡点)(?:呢|如何|怎样|怎么样|是什么|[？?。])?$/

const resumeRequest = /^(?:已授权[，,\s]*)?(?:请|现在|你|可以|接着|直接|\s)*继续(?:补验|复验|续审|验收|原任务|之前的任务|开发|工作|执行|修改|修复|测试)?(?:吧|了)?[。！!]?$/u
const restriction = new RegExp(contract.restriction.replace('{action}', () => contract.action), 'i')
const approval = /(?:等|待|先|经过?|由)(?:和|向|跟)?(?:我|用户|本人)?(?:确认|同意|批准|授权)|(?:确认|同意|批准|授权)(?:通过|完|之?后)?(?:再|才|$)|(?:等我|先问我)|\b(?:after|until|pending) (?:my |user |I )?(?:confirmation|approval|approve|confirm)\b/i
const planned = /打算|计划|准备|考虑|正在|想要?|将要|拟于|为了|以便|方便|例如|比如|假如|如果|\b(?:I|we) (?:plan|intend|am going|are going) to\b/i
const assign = /请你|帮我|替我|需要你|麻烦你?|让你|你来|你能|能否请你|可以请你|\b(?:can|could|would) you\b/i
const prior = /(?:已(?:经)?|刚刚?|早就|之前|上次|昨天|此前|曾经)\s*$/
const done = /^\s*(?:了|完毕|(?:已(?:经)?)?完成|好了|过了)|已(?:经)?(?:完成|结束|通过|成功|失败|解决)(?:了|啦)?$/
const noun = /^(?:失败|报错|效率|速度|时间|耗时|成本|流程|结果|问题|环境|卡顿|太|很|者|中(?!文)|阶段|时候|的|表|状态|日志|错误|异常|ID\b)/i
const verify = /^(?:验收|验证|测试|实测|verify|test)$/i
const creation = /^(?:新增|添加|增加|加[个一入上]|制作|创建|做|create|make|add)$/i
const information = /(?:怎么|怎样|如何)(?:做|操作|实现|处理|添加|新增|写|用|改|解决)|(?:需要|要|有|是|用|到|意)(?:什么|哪些|哪[里个])|(?:需要|可以|必须|应该|该)(?:吗|么|不|否)/
const output = /(?:方案|计划|建议|教程|思路|做法|方法|优缺点|利弊|可行性|步骤|流程|清单|说明文档|原因|攻略)(?:就好|即可|就行|吧|呢)?[?？.]?$/
const executePlan = /^(?:实现|实施|执行|落地|验收|验证|实测|把.+(?:实现|落地)|(?:修改|修复).+方案中|implement\b|test\b)/i
const newActor = new RegExp(contract.newActor)
const informationOnly = /^(?:(?:现在|当前|本轮|这次|请|先|你|我需要你|暂时)\s*)*(?:只|仅)(?:做|需|要|进行)?(?:代码审查|只读|预览|观察|分析|评估|讨论|解释)(?:$|[：:]|一下)/
const separate = new RegExp(contract.separate, 'i')
const coordinated = new RegExp(contract.coordinated, 'i')
const named = new RegExp(contract.named, 'gi')
const modelScope = new RegExp(contract.modelScope, 'i')
const modelWork = new RegExp(contract.modelWork, 'i')
const independentWork = new RegExp(contract.nonModelObject, 'i')
const attributeExclusion = new RegExp(contract.attributeExclusion, 'gi')
const scopeBreak = new RegExp(`(${contract.scopeBreak})`, 'i')

function remainingWork(text) {
  const parts = text.split(scopeBreak)
  if (parts.some(part => optOut.test(part) && !modelScope.test(part))) return ''
  // 只移去退出范围内的对象。连接词、问句和审批条件保留到判断执行权限时。
  return parts.map((part, i) => {
    if (i % 2) return part
    if (optOut.test(part)) return ''
    if (!modelWork.test(part)) return independentWork.test(part) || page.test(part) || localSubject.test(part) ||
      localMechanism.test(part) || approval.test(part) || readOnly.test(part) || question.test(part) || draft.test(part) || reported.test(part) ? part : ''
    const verb = predicate(part).verb
    return part.split(objectBreak).filter(o => independentWork.test(o) || !modelWork.test(o) && subject(o).local)
      .map(o => verb && !predicate(o).verb ? verb + o : o).join('和')
  }).join('')
}

const noTexture = /(?:不要|不用|不需要|无需|不含|不带|不|别|禁止|without|no)\s*(?:制作|修改|绘制|重绘|改动|改|动|画|做)?(?:模型的?|原有的?|现有的?)?(?:贴图|纹理|上色|textures?)/i

// 先找到谓语，再判定说话人和所求输出。“请测试已修复的功能”的谓语在前，
// “已修复的功能请测试”则跳过已发生的修饰语，不能靠整句是否出现“修复”判断。
function predicate(text) {
  for (const match of text.matchAll(action)) {
    const verb = match[0], before = text.slice(0, match.index), after = text.slice(match.index + verb.length)
    if (/^[a-z]+$/i.test(verb) && /^(?:is|are|was|were|has|have|will|seems?|looks?)\b/i.test(after.trimStart())) continue
    if (noun.test(after.trimStart()) && !assign.test(before) && !surfaceEdit.test(verb)) continue
    const completed = prior.test(before) || done.test(after) && !/(?:请|开始|继续|帮我|替我)\s*$/.test(before) ||
      /(?:刚|曾|已|之前|上次|昨天)/.test(before) && /了$/.test(after)
    if (completed && /请|帮我|替我|需要你|麻烦|开始|继续/.test(after)) continue
    return {before, after, verb, completed}
  }
  return {before:text, after:'', verb:''}
}

function role(text, {before, after, verb, completed}, edit) {
  const body = text.replace(/^(?:minecraft|mc\b|我的世界|模组|blockbench)\s*[:：]?\s*/i, '')
  const command = body.replace(directive, '')
  const delegated = assign.test(before) || verify.test(verb) && !/的\s*$/.test(before)
  // 动作后的宾语可含咨询词；只有明确索取文字、疑问补语或问题句式改变动作的角色。
  if (status.test(body) || informationOnly.test(body)) return 'ask'
  const lead = before.replace(/(?:能不能|能否|可不可以|是否可以)(?=请?你|帮我|替我)/, '')
  const actor = lead.replace(/(?:把|将|给(?!我)|为(?!什么))[^：:]*$/, '')
  if (question.test(lead) || inquiry.test(actor) || information.test(after)) return 'ask'
  if (!delegated && /是否|能否|能不能|可不可以|[吗么？?]$/.test(text)) return 'ask'
  if (output.test(command) || advice.test(actor)) {
    if (!executePlan.test(command) || !directive.test(body) && /^(?:实现|验收|验证|实测)方案$/.test(command)) return 'plan'
  }
  if (!assign.test(before) && planned.test(before)) return 'plan'
  if (completed || /^(?:不了|不成)$/.test(after) || /(?:失败|报错)$/.test(after) && !surfaceEdit.test(verb)) return 'background'
  if (!verb && !edit) return readOnly.test(body) || advice.test(body) ? 'ask' : 'context'
  if (!assign.test(before) && /受到|导致|由于|因为|依赖|已经|影响|提到|原版的?$/.test(before)) return 'background'
  return 'work'
}

// 连接词表达句法关系。“如何新增并测试”共用问法；“先分析，再实际测试”另行授权。
function clause(part, link, hint, scope, previous) {
  const own = subject(part)
  if (own.explicit) scope.explicit = true
  const positive = part.replace(preservedSurface, '…').replace(attributeExclusion, '…').split(restriction, 1)[0].trim()
  const intent = own.surface ? positive.replace(depicted, '…') : positive
  const topic = hint + intent
  const edit = surfaceChange(intent, topic)
  const styleWork = own.ui && pageStyle.test(intent) && (colorEdit.test(intent) || change.test(intent) || resultForm.test(intent))
  const predicateFact = predicate(intent)
  const {before, completed} = predicateFact
  const inherited = previous?.scope === scope && coordinated.test(link) && !newActor.test(part) && previous.governs
  const negative = restriction.test(part)
  const hold = approval.test(part) || /(?:先别|暂不|不要)(?:做|实施|执行|动手)$/.test(part)
  if (hold) scope.deferred = true
  if (part.search(preservedSurface) >= 0 || noTexture.test(part)) scope.preserved = true
  let kind = !intent ? 'restriction' : role(intent, predicateFact, edit || styleWork)
  if (scope.relayed) kind = 'relay'
  else if (kind === 'work') {
    if (scope.deferred || /(?:之前|以前|前先)$/.test(intent)) kind = 'plan'
    else if (scope.outline) kind = 'ask'
    else if (inherited) kind = inherited
  }
  // 后置问法或限定说明上一短句是主题。显式并列任务和实际验收不受后面的建议请求影响。
  if (previous?.scope === scope && previous.kind === 'work' && /^[，,]$/.test(link)) {
    const textOnly = /^(?:先别做|暂不实施|先等我|(?:暂时?|先)?(?:别|不要|不许|禁止)(?:动手|实施|执行|修改工程|改动工程|更改工程|写代码))/.test(part) || /^(?:[只仅](?:要|给|需)|先(?:出|给|列))/.test(part) && output.test(part)
    const asksHow = /^(?:怎么做|怎么实现|如何实现|有(?:什么|哪些)|会.*[吗？?])/.test(part)
    const asksPlan = /^(?:(?:MC|minecraft)\s*)?优化/i.test(previous.intent) && output.test(part)
    if (textOnly && !verify.test(previous.verb) || !assign.test(previous.intent) && (asksHow || asksPlan)) previous.kind = 'ask'
  }
  if (/只读(?:分析|审查|排查|查看|检查|研究|讨论|评估|说明|解释)/.test(part) ||
      /[：:]/.test(part) && (kind === 'ask' || kind === 'plan' || previous?.kind === 'plan')) scope.outline = true
  const sharedRole = planned.test(before) || question.test(before) || readOnly.test(before) || /\b(?:suggest|recommend|explain)\b/i.test(before)
  const governs = inherited || (negative ? 'restriction' : completed ? 'background' : sharedRole ? kind : null)
  return {own, kind, topic, intent, edit, scope, governs, verb:predicateFact.verb}
}

function clauses(text, maintenance) {
  const facts = []
  let relayed = false, outline = false
  const groups = text.split(hardBreak)
  for (let i = 0; i < groups.length; i += 2) {
    const sentence = groups[i].trim()
    if (!sentence) continue
    // 独立成句的省略式限制仍作用于前一交付物。另有明确对象或独立委托时重新划界。
    if (facts.length && !sentence.replace(noTexture, '').trim()) facts.at(-1).scope.preserved = true
    if (!/^\n+$/.test(groups[i-1])) outline = false
    const parts = sentence.split(clauseBreak)
    let scope = {outline, deferred:facts.at(-1)?.scope.deferred && /^(?:再|才|然后)/.test(sentence)}
    const asks = question.test(sentence) && /[?？]$/.test(sentence)
    let hint = ''
    for (let j = 0; j < parts.length; j += 2) {
      const part = parts[j].trim(), link = parts[j-1] ?? ''
      if (!part) continue
      if (separate.test(link)) { scope = {}; relayed = false; hint = '' }
      if (newActor.test(part) || /再帮我/.test(link)) { scope.outline = false; relayed = false }
      if (draft.test(part) || reported.test(part)) relayed = true
      scope.relayed = relayed
      // 无新宾语的后置审批约束紧邻委托；另起的审批事项不收回已经明确委托的工作。
      if (approval.test(part) && /(?:再|才)(?:动手|实施|执行|开始|做)$/.test(part)) {
        const subjectScope = !j && facts.length ? facts.at(-1).scope : scope
        subjectScope.wait = true
      }
      const fact = clause(part, link, hint, scope, facts.at(-1))
      if (asks && fact.kind === 'work' && facts.at(-1)?.scope === scope && facts.at(-1)?.kind === 'ask' &&
          !newActor.test(part) && !assign.test(part)) fact.kind = 'ask'
      const {kind, own} = fact
      if (maintenance && !(own.explicit || own.local || own.asset)) continue
      facts.push(fact)
      // 只允许相邻的主题省略，不把上一项的模型、贴图或执行人套给另一项。
      hint = kind === 'context' && (own.surface || own.geometry) && !reviewOnly.test(part) && !/保留|保持|不|否/.test(part) ? part + ' ' : ''
    }
    outline = scope.outline
  }
  for (const fact of facts) if (fact.kind === 'work' && fact.scope.wait) fact.kind = 'plan'
  return facts
}

/** 一次准入只提取一组语句事实。重放需要的是当时有无执行委托，不重新探测工程。 */
export function routePrompt(prompt, project) {
  const quotes = []
  const bare = prompt.replace(quotation, value => { quotes.push(value); return '…' })
    .replace(named, value => value.startsWith('命名为') ? '命名为…' : '…')
  const excluded = optOut.test(bare)
  const text = (excluded ? remainingWork(bare) : bare).replace(usingGuide, '').replace(/(?:按照?|根据|采用|照着?|依照)[^，。；,;\n]{0,24}?(?:方案|建议|思路)|\b(?:according to|following) (?:the )?plan\b/gi, '直接')
  const maintenance = guide.test(text)
  const scoped = maintenance ? commissions(text) : text
  const facts = clauses(scoped, maintenance)
  const topics = facts.map(f => f.own)
  if (!maintenance && !excluded && quotes.length) topics.push(subject(quotes.join(' ')))
  const work = facts.filter(f => f.kind === 'work' && !f.own.unrelated)
  const requested = work.length > 0
  const explicit = facts.some(f => f.own.explicit) || (maintenance || excluded) && minecraft.test(bare)
  // 同一语段可省略领域；独立任务须有自己的游戏主题或由当前工程核实。
  const selected = work.filter(f => f.scope.explicit || explicit && (f.own.asset || f.own.local) ||
    project?.minecraft || model.test(f.topic) && project?.model)
  // 明确制作可沿用已核实的工程身份；泛化的“编译”“优化代码”不额外启动检索。
  const delegated = selected.length > 0
  const lookup = topics.some(s => !s.unrelated && (s.explicit || s.technical ||
    (s.asset || s.local) && (explicit || project?.candidate) || s.asset && project?.model)) ||
    selected.some(f => creation.test(f.verb))
  const resolution = !excluded && selected.some(f => (!f.scope.preserved || texture.test(f.topic)) &&
    modelSurface(f.intent, f.own.bb || !explicit && f.own.asset && project?.model, f.edit, f.topic))
  const resume = resumeRequest.test(prompt) || /^(?:请|现在|你|接着|直接|\s)*继续(?:修复|修改|开发|测试|验收|补验|复验)/.test(prompt) && !/[?？]$/.test(prompt)
  const continuing = /(?:^|[，,。；;\n])\s*(?:请|你|先|再|接着|然后|现在|直接)*继续(?!解释|说明|分析|讨论|回答)/.test(scoped)
  const sideQuestion = !requested && !continuing && facts.some(f => ['ask','plan','relay'].includes(f.kind))
  return {lookup, requested, delegated, sideQuestion, resolution, resume}
}

export const analyzePrompt = (prompt, cwd) => routePrompt(prompt, cwd && workspace(cwd))
export const shouldLookup = (prompt, cwd) => analyzePrompt(prompt, cwd).lookup
export const delivery = (prompt, cwd) => analyzePrompt(prompt, cwd).delegated
export const isSideQuestion = prompt => analyzePrompt(prompt).sideQuestion
