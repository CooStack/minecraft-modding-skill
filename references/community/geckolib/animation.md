# 从对象到骨骼：播放、时间与同步

[版本和提交](index.md) · [类所在模块](modules.md) · [渲染端](rendering.md)

## 谁有一份播放历史

`GeoAnimatable` 是行为契约。不要在每次取缓存时新建缓存：管理器里有控制器和开始时间，失去它就像每帧第一次显示。区分 `InstancedAnimatableInstanceCache` 与 `SingletonAnimatableInstanceCache`：前者面向独立对象，后者要把同一注册对象的多个实例区分开来。4 的 `GeoBlockEntity:87–90` 在自己的缓存中用 0，`GeoEntity:74–77` 用实体 ID，`SingletonGeoAnimatable:103–106` 取传入的 instanceId；5 对照 `GeoBlockEntity:35`、`GeoEntity:34`、`SingletonGeoAnimatable:43`。所以不能把方块的 0 原样搬到共享物品上。替换原版实体时还要检查 `GeoReplacedEntity` 取的是哪个 relatedEntity。

4 `AnimatableManager:34–37,171–202`、5 `AnimatableManager:30–33,130–156`：构造管理器时回调对象的 `registerControllers`，由 registrar 构建控制器集合。给每条独立轨道唯一名字，明确哪些骨由它写。多个控制器共用一根骨时要追处理顺序、重置和叠加；不要把轨道数当成自动混合权重。简单播放可查 `StatelessAnimatable`，它仍要查 manager，并非没有实例状态。

## 4：队列与快照

1. `GeoEntityRenderer:276`、`GeoBlockRenderer:168`、`GeoItemRenderer:241–243` 等把 `AnimationState` 交给 `GeoModel.handleAnimations:195–224`。优先取 `DataTickets.TICK`，没有时用实体 tickCount 或当前时钟。实体及替换实体用 tick 加 partialTick，其他对象按首次时间作差。非首次、帧时间相同且上次渲染实例相同才早退；暂停且未选择继续时不更新 manager 时间。这不是每个逻辑 tick 必执行的回调。
2. `AnimationProcessor:78–90` 调用每个 `AnimationController.process:462`。状态处理器 `handleAnimationState:434` 决定是否继续，`AnimationState.setAndContinue:136` 同时选择片段。`setAnimation:361–384` 对空序列停止；仅需重载或序列不等时重建队列。成功时重置计时并进入 TRANSITIONING，无法建队列则停止。重复交同一个单次序列不保证重播；需要新的播放边沿时才查 `forceAnimationReset:298` 或触发入口，不能每帧重置。
3. `buildAnimationQueue:37` 把 RawAnimation 的各段解析到模型资源；`processCurrentAnimation:572`、`adjustTick:747`、`getAnimationPointAtTick:762` 定位采样点。`saveSnapshotsForAnimation:725` 保存过渡起点；处理器 `updateBoneSnapshots:249` 与骨骼注册 `275–301` 决定哪些骨有初始值。最后才调用模型的 `setCustomAnimations`，所以查头部朝向被覆盖时也要看这个后置钩子。

## 5：时间线与渲染状态

`GeoRendererInternals.fillRenderState:115–128` → `AnimationProcessor.extractControllerStates:47` → `AnimationController.extractControllerState:420`、`checkControllerState:439–472`。这里先用上次速度推进，增量为校验后的年龄差除以 20 再乘速度；PAUSE 或 partialTick 等于 1 时增量为 0，更新时间基准另有条件。不要把 4 的动画 tick 数直接当成这里的秒数，也不要把 STOP 当作 PAUSE。

处理器调用状态测试前检查触发状态。新片段走 `initializeNewAnimation:479`，已有片段走 `progressExistingAnimation:519`；`AnimationTimeline.create:207` 组织片段和过渡，`getStageIndex:41` 与 `createAnimationPoint:109` 定位舞台和采样点。`lastAnimationEndTime:29` 与 `totalTime:36` 是不同查询，片段播完不一定表示过渡已经结束。`AnimationProcessor:77,119–165,196–245` 将状态转成骨快照，分别求缩放、旋转、位移、过渡及恢复值；角度跳变先查 `wrapRotation`。5 的 `additiveAnimations:248` 是控制器选项，不是所有动画天然相加。

**音效、粒子、自定义指令**：4 `AnimationController:128–150,812`；5 `:187–205,591`。处理器需和资源中的标记类型匹配。5 `AnimationTimeline.triggerKeyframeMarkersBetween:128` 的调用见控制器 `509,538,545,557`，按跨越区间处理而非只比当前帧是否等于关键帧。排查跳帧、回环和反向时记录前后时间与段号。不要由渲染标记发放物品、结算伤害或推进机器生产。

## Molang 的两个阶段

加载期把字符串编成表达式，采样期才有对象与时间。4 `MathParser:158,183,244,321,505,522,592,644` 分别看 JSON 入口、Molang 编译、拆词、符号处理、赋值、运算、三元和函数。5 `MathParser:95–110,145–158,477–610,649` 可选去重；共用表达式结构不表示不同实体要共用求值结果。注册自定义函数要早于引用它的资源编译，先确认当前版本实际支持的函数名、参数数和运算符；不要假设实现了整个 Bedrock 语言。

4 `MolangQueries:153,171–178,204–305` 展开缩写、更新与清理 actor，按方块、实体、生物、物品提供默认查询。5 `MolangQueries:153,172–213,248–353` 则区分变量函数、数值与 actor 变量构建，`GeoRendererInternals:124–126` 在控制器状态提取之前设置查询。某表达式总为零时，按“是否编译 → 别名是否指向已注册变量 → 当前对象是否提供该查询 → 本帧数据是否已写入”排查，尤其不能假定物品有生物运动属性。

## 数据与触发不是同一协议

4 `GeoEntity:47,69,96` → `GeckoLibNetworking:82–116,123–157,165–192` 分别对应可序列化数据、触发、停止。客户端本地路径按 ID 取 manager，服务端路径要交给网络服务；实体、方块实体和单例的寻址不相同。单例收包可追 `SingletonAnimTriggerPacket:38`。控制器 `triggerableAnim:217` 注册的是触发别名，并不要求等于 JSON 内部键；manager `123,136` 有按名称定位与搜索两条路，重名时优先显式指定控制器。`receiveTriggeredAnimations:230` 会影响常规处理器能否参与触发期间的决策。

5 `GeoEntity:29,57` → `GeckoLibNetworking:80–110` → `AnimatableManager:76–108` → `AnimationController:259,272,305,350`。此接口列出三类目标的触发和停止，不能假定 4 的 `syncEntityAnimData` 仍在同一位置。`setAnimatableData:59` 是本地管理器写操作，不能据此证明自动广播。对晚加入、离开追踪范围后返回、重新加载区块等情况，先由游戏同步持久业务状态，再决定是否需要补播；一次性消息不能替代存档。若一端无动画，依次核对加载器包注册、接收对象存在性、单例注册与实例 ID、控制器别名及资源键。
