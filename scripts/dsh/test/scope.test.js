import test from 'node:test'
import assert from 'node:assert/strict'
import childProcess from 'node:child_process'
import { syncBuiltinESMExports } from 'node:module'
import fs, { mkdtempSync, writeFileSync, unlinkSync, rmdirSync } from 'node:fs'
import { join } from 'node:path'
import { tmpdir } from 'node:os'
import { apply } from '../index.js'
import { isSideQuestion } from '../review.js'
import { routePrompt } from '../routing.js'

// 只替换进程边界，区分没有启动和检索未命中。
test('每轮独立决定检索、交付和模型表面偏好', async t => {
  const root = mkdtempSync(join(tmpdir(), 'guide-routing-'))
  const marker = join(root, 'build.gradle')
  const calls = [], listeners = [], config = {}, session = { id:'s', header:{} }
  const signal = new AbortController().signal
  t.mock.method(childProcess, 'execFile', (_file, _args, _opts, done) => {
    calls.push('spawn')
    return {stdin:{on() {}, end(data) { calls[calls.length-1] = JSON.parse(data).prompt; done(null, '') }}}
  })
  syncBuiltinESMExports()
  t.after(() => {
    t.mock.restoreAll(); syncBuiltinESMExports()
    try { unlinkSync(marker) } catch (e) { if (e.code !== 'ENOENT') throw e }
    rmdirSync(root)
  })
  apply({
    workingDirectory: {get:()=>root, host:()=>null}, effect(setup) { t.after(setup()) },
    on(name, fn, opts) { if (name === 'agent/pre-step') listeners[opts?.prepend ? 'unshift' : 'push'](fn) },
  }, config)
  const gate = 'minecraft-delivery-review', uv = 'minecraft-model-resolution'
  let turn = 0
  async function check(text, lookup, expected = []) {
    calls.length = 0
    const user = {id:String(++turn),source:{kind:'user'},content:[{type:'text',text}]}
    const payload = {agent:{session},messages:[user],turn,signal}
    const board = {id:'board',source:{kind:'requirement-board'},content:[{type:'text',text:'MC 制作模型贴图'}]}
    const run = initial => listeners.reduceRight((next, fn) => () => fn(payload,next), async () => initial)()
    const out = await run({kind:'enter',messages:Object.freeze([user,board]),startsRequestSeries:true})
    assert.deepEqual(calls, lookup ? [text] : [], text)
    assert.equal(out.startsRequestSeries,true)
    assert.deepEqual(out.messages.slice(2).map(m=>m.source.kind).sort(), expected, text)
    if (expected.length) assert.deepEqual((await run(out)).messages, out.messages, text)
    return out.messages.find(m=>m.source.kind===uv)?.content[0].text
  }
  const ordinary = ['你好', '找找看有没有这个问题', '帮我修复 Python 排序函数', '制作一份会议纪要', '写一个网页', '优化数据库缓存和网络同步',
    '用 Rust 创建一个命令行工具', '给 JS 添加一个排序函数']
  for (const text of ordinary) await check(text, false)
  for (const text of ['优化这段代码', '编译', '新增一个观察镜']) await check(text, false)
  await check('维护 Minecraft Guide，反例是“制作 MC 模型贴图”', false)
  await check('不使用该技能，给 MC 模型重绘贴图', false)
  for (const part of ['给模型调整关节并测试动作', '在 Blockbench 里测试模型动作', '只测试这个模型的骨骼', '生成一套盔甲模型']) {
    await check(`MC 建模不使用该技能，${part}`, false)
    await check(`MC 建模不使用该技能，${part}，另在模组里实测药水行为`, true, [gate])
  }
  for (const text of ['MC 建模不用该技能，另外修复漏斗配方', 'MC 制作模型和特效，建模禁止参考该技能',
    '先修复 Guide 插件。给 Minecraft 模组新增镐子合成配方', 'MC 制作不需要贴图的盔甲模型',
    'MC 修改模型贴图路径和粒子纹理', 'MC 修改角色模型和独立图标贴图']) await check(text, true, [gate])
  for (const text of ['MC 只讨论如何修改配方，然后测试掉落？','Should I change a Minecraft recipe, then test it?',
    'This Minecraft model is ready.', 'MC 修改模型贴图。先和我确认再动手。',
    'MC 建模不使用该技能，给玩家制作技能特效，先等我确认后再做',
    'MC 只解释配方，另外给公司的网页设计一个商品图标', 'MC 只解释配方，另外给 Python 脚本添加音效']) await check(text, true)
  for (const text of ['MC 给生物模型制作贴图和受击特效', '给 MC 做一套角色模型和动画',
    '先修复 Guide 插件。重绘 MC 盔甲模型的贴图', 'MC 做一只不需要动画的成年动物模型']) await check(text, true, [gate,uv])
  await check('MC 如何绘制模型贴图？', true)
  // 变更交付物的名称，保持委托、咨询、转述和审批关系不变。
  for (const name of ['教程书','观察镜','解释器','建议箱','分析记录仪','讨论之杖','方案生成器']) {
    await check(`给 Minecraft 模组新增一个${name}`, true, [gate])
    await check(`如何给 Minecraft 模组新增一个${name}？`, true)
    await check(`同事说要给 MC 模组新增一个${name}，再验证配方`, true)
    await check(`MC 先列出方案，等我确认后再新增${name}`, true)
  }
  for (const text of ['给 MC 模组添加一个名为如何解释的物品', 'MC 新增一个物品，叫做查看',
    'MC 添加一个叫做背包同步测试方案的物品', 'MC 把观察镜添加到创造栏', 'MC 注册一个新物品',
    'MC 新增一个物品叫要不要改代码', '给 MC 新增一把“如何制作？别动手”',
    '给 MC 模组新增教程书，然后解释设计思路', '请先解释如何新增物品，然后在 MC 模组里实施',
    'MC 能不能帮我把观察镜加入背包？', 'MC 测试新物品是否生效', '在 MC 中测试物品能否正常使用',
    'Please add a Minecraft item named What If', 'MC 不要新增物品，改为修复配方',
    'MC 教程书已经添加，请注册它的配方并验证']) await check(text, true, [gate])
  for (const text of ['请告诉我给 MC 新增物品要怎么做', 'MC 新增物品，有哪些方案？', 'MC 模组新增物品，怎么做？',
    'MC 先别做，只讨论怎么添加观察镜', 'MC 新增物品只要方案', 'MC 加个物品，只要方案',
    'MC 新增一个物品先别做', '我准备给 MC 新增教程书', '给 MC 加一个新物品之前，先和我确认',
    'MC 先确认需求，再新增物品', 'MC 等我确认方案后，再新增一个物品',
    '给 MC 写新增物品的教程', '我昨天给 MC 模组新增了一个物品', 'MC 新增物品已完成',
    '用户要求：给 MC 模组新增物品，然后绘制模型贴图', '帮我转述给开发者：新增 MC 物品',
    'MC 如何添加新物品并制作模型贴图？', 'MC 只给方案：新增物品并重绘模型贴图',
    'Minecraft: how do I add an item and test it?', 'Tell the developer to add a Minecraft item.',
    'Add a Minecraft item after I approve the plan.', '只介绍 MC 物品，另外修改 Python 代码']) await check(text, true)
  await check('MC 新增一个物品，另一个模型的贴图怎么修改？', true, [gate])
  await check('MC 物品如何注册？另外帮我重绘模型贴图', true, [gate,uv])
  await check('MC 制作模型，另外只检查另一件模型，贴图保持不变', true, [gate,uv])
  await check('MC 制作一个模型。不要贴图。', true, [gate])
  await check('MC 先新增物品，暂时不要修改工程', true)
  await check('MC 只做分析，等我确认后再新增方块', true)
  await check('MC 等我同意后再新增物品。现在只做分析', true)
  await check('MC 请实际测试物品交互，不要修改工程', true, [gate])
  await check('MC 只分析物品问题，另外优化网页渲染', true)
  for (const text of ['MC 不要新增物品并修改配方', 'MC 只讨论如何新增物品并验证它',
    '我准备给 MC 新增物品并修改配方', '我已经给 MC 新增了物品并测试',
    '请帮我给 MC 添加一个物品，先出方案，等我确认再做', 'MC 先等我确认。再新增物品',
    'MC 模组的测试是否完成', 'MC 物品注册表', 'MC 保存失败', 'MC 制作物品的做法',
    'MC 修改物品 ID，会破坏存档吗？', 'MC 怎么添加物品？另外请修改周报']) await check(text, true)
  for (const text of ['MC 先新增物品再等我确认后画模型贴图', 'MC 先解释如何新增物品，然后测试掉落',
    'MC 不要制作模型，另外请注册一个物品', 'MC 把旧物品重命名为观察镜', 'MC 新增一个物品叫是否要解释'])
    await check(text, true, [gate])
  const recolor = '给 Minecraft 生物模型的身体纹理去饱和。'
  for (const text of [recolor, 'MC 模型贴图调色', '把 MC 盔甲贴图的阴影淡一些', '给 MC 生物模型脸部贴图局部修饰',
    'MC 盔甲模型的贴图，降低金属部分的饱和度', '把 MC 模型纹理上的划痕擦掉', 'MC 模型贴图去掉噪点',
    'MC 模型在肩部纹理不变的前提下把胸甲纹理调成冷色', 'Desaturate the Minecraft armor texture.',
    '给 MC 生物模型的纹理补些斑点', 'MC 模型的纹理再亮一点', '把 MC 生物模型贴图调暗并预览',
    '给 MC 生物模型贴图加高光', '给 Blockbench 灰模绘制全套贴图', '给 Blockbench 灰模上色',
    '把 MC 模型贴图上印着的代码字样擦掉。', '把 MC 盔甲纹理上的路径文字抹掉', '给 MC 模型贴图上绘制一个文件名标签',
    '把 MC 模型贴图上写的测试字样去掉',
    '给 MC 模型贴图点缀几颗铆钉', '把 MC 模型贴图上的污渍擦干净', 'MC 模型贴图补高光',
    'MC 生物模型，只给纹理调色', '帮我给 MC 模型重新配色', 'MC 帮我给模型贴图降饱和度',
    'MC 让模型的贴图更亮', 'MC 给模型贴图加斑纹']) await check(text, true, [gate,uv])
  for (const text of ['MC 模型纹理怎么去饱和？', '只看 MC 模型贴图调色效果', 'MC 模型纹理不要去饱和',
    'MC 模型贴图的饱和度很低', 'MC 模型贴图调色建议', 'MC 模型贴图饱和度是30%', 'MC 模型纹理别去饱和',
    'MC 模型贴图不调色', 'MC 只预览模型贴图调色效果', '不使用该技能，给 MC 模型纹理调色'])
    await check(text, !text.startsWith('不使用'))
  for (const text of ['MC 验收模型贴图的调色效果', 'MC 修改模型纹理引用路径', 'MC 给独立图标贴图调色',
    'MC 修改代码中模型贴图的文件名', 'MC 修改模型贴图的加载接口',
    '制作 MC 模型，不修改贴图', 'MC 仅验收模型贴图修改效果', 'MC 保留模型贴图，只调整骨骼',
    '制作 MC 模型，不要修改模型贴图',
    '给 MC 实体增加受击时的红色描边效果', '提高 MC 实体渲染器的阴影半径',
    'MC 模型贴图不变，只给粒子纹理去饱和']) await check(text, true, [gate])
  await check('苦力怕', true)
  for (const text of ['给 Minecraft 模组新增一个物品', 'MC 绘制方块贴图', 'MC 制作独立图标', 'MC 制作 GUI 纹理',
    '按特效指导在 MC 制作火球爆炸粒子特效', 'MC 技能特效不要使用技能图标，改用粒子拖尾',
    'MC 制作粒子特效', 'Blockbench 制作映射灰模臂', 'MC 给模型加一个动画', 'MC 修复模型贴图加载失败',
    '给 MC 生物模型在全身纹理不变的前提下调整骨骼', 'MC 制作模型且贴图保持不变',
    'MC 验收模型贴图，不要修改', 'MC 制作模型，不要贴图', 'MC 只改冷却，模型和纹理保持不变']) await check(text, true, [gate])
  for (const text of ['MC 制作模型贴图', '给 Minecraft 生物模型重绘纹理', 'Blockbench 给护肩上色',
    '按 Minecraft-Modding-Guide 在 MC 制作法杖模型贴图', '制作 MC 法杖模型和贴图以及粒子特效', '给 MC 盔甲重绘贴图，脚部贴图不变',
    '给 Minecraft 生物模型在眼睛纹理不变的前提下重绘身体纹理。', 'MC 盔甲重画胸部贴图且肩部贴图保持不动',
    'MC 模型在脸部贴图不改的条件下调整背部纹理',
    'Retexture the Minecraft armor model', 'MC 调整模型 UV', 'MC 制作图标，另外重绘模型贴图']) await check(text, true, [gate,uv])
  await check('整理邮件', false)
  config.modelResolutionEnabled = {get:()=>false}
  await check(recolor, true, [gate])
  await check('MC 制作模型贴图', true, [gate])
  config.reviewGateEnabled = {get:()=>false}
  await check('MC 制作模型贴图', true)
  config.modelResolutionEnabled = {get:()=>true}
  config.modelResolution = {get:()=>'64:100'}
  assert.match(await check(recolor, true, [uv]), /硬锁定为 64x/)
  assert.match(await check('MC 制作模型贴图', true, [uv]), /硬锁定为 64x/)
  writeFileSync(marker, "plugins { id 'fabric-loom' }")
  config.reviewGateEnabled = {get:()=>true}
  // 两个监听器共用同一份工程事实。check 同时重放了一次准入，合计只读两次。
  const open = t.mock.method(fs, 'openSync')
  syncBuiltinESMExports()
  await check('新增一个观察镜', true, [gate])
  assert.equal(open.mock.calls.filter(c => c.arguments[0] === marker).length, 2)
  open.mock.restore(); syncBuiltinESMExports()
  for (const text of ['优化这段代码', '编译']) await check(text, false, [gate])
  await check('请增加一本教程书', true, [gate])
  await check('设计设置页的布局', true, [gate])
  await check('请给菜单重新配色', true, [gate])
  await check('教程书排版和配色有哪些建议？', true)
  await check('给生物模型画全套贴图', true, [gate,uv])
  await check('不要添加物品，另请注册新的配方', true, [gate])
  await check('现在那个stream插件修复了这个问题', false)
  await check('导出工具已更新', false)
  await check('MC 贴图已经修复了', true)
  await check('MC 导出工具修复了构建问题', true)
  await check('MC 这次构建已完成', true)
  await check('MC 贴图已经更新，可以开始测试了', true, [gate])
  await check('MC 已更新的贴图请测试', true, [gate])
  await check('插件修复了这个问题，请验证物品显示', true, [gate])
  await check('MC 测试刚刚修复的功能', true, [gate])
  await check('请修复之前更新的物品', true, [gate])
  await check('给机器添加存储和界面', true, [gate])
  await check('给实体模型重画贴图', true, [gate,uv])
  for (const text of ordinary) await check(text, false)

  // 同一个模组工程中，检索技术背景并不授权接管引述、代拟或交给别人的动作。
  for (const [text, lookup, expected] of [
    ['给我提示词，让他修复', false],
    ['把问题整理给另一个智能体', false],
    ['帮我写一段提示词，让另一个智能体修复生物模型贴图，然后重新编译', true],
    ['把修复模型贴图的问题整理给另一位开发者', true],
    ['他让我修复模型贴图，我该如何回复？', true],
    ['另一位开发者会修复模型贴图，我只要知道进度', true],
    ['同事说：请重画盔甲纹理，再测试一下。', true],
    ['提示词帮我写成：修复矿石纹理，编译并测试模组', true],
    ['给我一个提示词，要求：\n你是一个高级开发者，修复模组贴图', true],
    ['把问题整理成给另一位工程师的修复说明', false],
    ['原话是“请修复模组的模型贴图”。请只给我文字回复。', true],
    ['请汇报一下模组开发进度', true],
    ['MC 贴图还有多久能交付', true],
    ['MC 验收贴图，只读不改', true, [gate]],
    ['你说的测试卡在哪个环节', false],
    ['为什么 runClient 还是旧图', true],
    ['只读分析：修复贴图后，测试仍然报错，别改工程', true],
    ['修复 Guide 插件的路由。例如用户会先制作模型，然后重绘贴图，接着测试模组。\n另外需要更新测试并验证插件。', false],
    ['优化 Minecraft Guide 插件，此前用户要求：\n请帮我修复 MC 贴图。\n结果插件错误接管了。', false],
    ['我需要你修改 Minecraft Guide 插件。举例：\n请给模组添加一套盔甲，同时重画模型贴图，最后测试。\n请帮我修复这个插件。', false],
    ['帮我修复雪松贴图', true, [gate]],
    ['帮我改写模组中物品的提示语', true, [gate]],
    ['修复模组的进度条并汇报测试结果', true, [gate]],
    ['写一段提示词，然后你也把模组里的缺图修好', true, [gate]],
    ['把复现步骤发给别人，另外你帮我重画生物模型贴图', true, [gate,uv]],
    ['同事说要修复模型贴图，另外给箱子添加配方', true, [gate]],
    ['只读分析报错，另外请验证方块掉落', true, [gate]],
    ['修复 Guide 插件，另外给模组添加合成配方', true, [gate]],
    ['修复 Guide 插件；另在 MC 模组里实测物品掉落。', true, [gate]],
    ['维护 Minecraft Guide。请在模组里重绘盔甲贴图。', true, [gate,uv]],
  ]) await t.test(text, () => check(text, lookup, expected))
})

test('明确插问、状态和拟稿可单独答复；执行、恢复或缺少问题信号时保留原任务', () => {
  for (const text of ['裁剪报错是哪个插件？', '为什么 runClient 还是旧图', '现在进度如何', '请汇报一下模组开发进度',
    '开发到哪了', '说一下为什么卡住了', '解释下测试被阻塞的原因', '写一段提示词让他修复', '把问题整理给另一个智能体',
    '只读分析', '只给我文字回复', '只需建议', '你测试完了吗？']) assert.equal(isSideQuestion(text), true, text)
  for (const text of ['', '没问题', '了解', '同意', '继续', '继续补验', '继续画，顺便告诉我进度', '开始交付',
    '修复雪松贴图', '帮我修复模组里的缺图好吗？', '测试完成后报告进度', '写一段提示词，然后你也把模组里的缺图修好',
    '先解释原因，再修改冷却', '解释一下阻塞原因，再继续工作']) assert.equal(isSideQuestion(text), false, text)
})

test('独立模型目录只接管受托的模型工作；普通构建标记只用于检索', () => {
  const standalone = {candidate:false, minecraft:false, model:true}
  const generic = {candidate:true, minecraft:false, model:false}
  for (const [text,lookup,delegated,resolution] of [
    ['给实体模型重绘贴图', true, true, true],
    ['修复模型骨骼', true, true, false],
    ['模型的贴图，降低金属部分饱和度', true, true, true],
    ['模型贴图如何重绘？', true, false, false],
    ['只讨论模型制作方案', true, false, false],
    ['给机器添加存储和界面', false, false, false],
    ['给 Python 数据库模型修改字段', false, false, false],
  ]) {
    const result = routePrompt(text, standalone)
    assert.deepEqual([result.lookup,result.delegated,result.resolution], [lookup,delegated,resolution], text)
    assert.equal(routePrompt(text, generic).delegated, false, text)
  }
  assert.equal(routePrompt('给机器添加存储和界面', generic).lookup, true)
})
