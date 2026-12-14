# 3.39 首轮自然语言检索实测

仅比较已安装副本 `scripts/mc_ideas.py` 的两个检索模式。不是有无 Skill 对照，不测作品质量。2026-12-14，运行前对照仓库核验主入口、代理配置、脚本和九份系统表。四条原话未用于 3.39 的检索调优。此次结果公开后转作开发回归题，不再计入独立泛化成绩。

每条原话依次执行 `python -B -X utf8 scripts/mc_ideas.py "<原话>" -v guide --limit 3 --json` 和相同参数的 `-v topics`，各一次。耗时由外层 perf_counter 计至子进程退出，含进程启动。字符数按解码后 stdout 计，不是 Token。顺序固定，样本过少，不能推断提速。原始题目与候选项目按下列顺序组成二元数组列表，`json.dumps(q,ensure_ascii=False)` 的 UTF-8 SHA-256 为 `1bf2d854ed3f2432ada56bf3daf0b6f75463a43af77dc5e8b0a7817f9b5e726b`。

| 原话 | 预设项目（任选一项） | guide：毫秒 / 字符 | topics：毫秒 / 字符 |
|---|---|---:|---:|
|想做个水闸，关上蓄水，打开后水顺着坡道往下流，别凭空多出水来|flowing-fluids|104 / 492|129 / 390|
|做一副相机，拍完的照片要保留在底片上，过一会儿还能洗出来|exposure|104 / 743|120 / 1120|
|地底的小镇用走廊把随机房间连起来，房间之间不能相互穿插|roguelikedungeons\|yungs-better-dungeons\|moogs-voyager-structures|102 / 733|118 / 2046|
|让两个人一起救倒地的队友，一个中途离开，另一个继续救|playerrevive|104 / 237|124 / 2310|

## 前三条的实际返回顺序

| 题目 | guide | topics |
|---|---|---|
|水闸|EnhancedVisuals 入水与洗掉污迹；Flowing Fluids 水量存储|Neo Origins 起源球和职业球|
|相机|Exposure 看照片与复制；Exposure 相机调参；PlayerRevive 界面与后处理|传送门与胶卷专题；Cobblemon 异色；Exposure 几何与动画|
|小镇|Roguelike Dungeons 房间种类；同模组楼层高度；Tech Reborn 自动合成|Roguelike Dungeons 走廊拼接；YUNG's 拼图连接；Roguelike Dungeons 地牢拼接|
|救援|Epic Fight 闪避与起身|温度转换；考古容器；工业交付|

按前三条是否出现预设项目，guide 为 3/4，topics 为 2/4。不能用项目命中代替机制命中。手工复核：guide 只为水量提供了部分依据，相机没有命中底片保存与冲洗，小镇没有命中连接和避交，救援没有命中协作者撤销。追加 `-m playerrevive` 仍为零。现有程序对词项要求完整子串且标题至少连续三字，忽略了经验正文里能帮助区分这些问题的条件。后续验证应分别统计资料命中、关键关系覆盖及误推荐，不能只增加原句别名。
