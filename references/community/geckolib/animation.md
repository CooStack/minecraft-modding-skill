# 从对象到骨骼：播放、时间与同步

[版本和提交](index.md) · [类所在模块](modules.md) · [渲染端](rendering.md)

## 谁有一份播放历史

`GeoAnimatable` 是行为契约。复用同一缓存，保留管理器中的控制器和开始时间；每次新建会丢失播放历史。区分 `InstancedAnimatableInstanceCache` 与 `SingletonAnimatableInstanceCache`：前者面向独立对象，后者要把同一注册对象的多个实例区分开来。4 的 `GeoBlockEntity:87–90` 在自己的缓存中用 0，`GeoEntity:74–77` 用实体 ID，`SingletonGeoAnimatable:103–106` 取传入的 instanceId；5 对照 `GeoBlockEntity:35`、`GeoEntity:34`、`SingletonGeoAnimatable:43`。共享物品要按实例分配 ID，统一传 0 会混用播放历史。替换原版实体时还要检查 `GeoReplacedEntity` 取的是哪个 relatedEntity。

4 `AnimatableManager:34–37,171–202`、5 `AnimatableManager:30–33,130–156`：构造管理器时回调对象的 `registerControllers`，由 registrar 构建控制器集合。给每条独立轨道唯一名字，明确哪些骨由它写。多个控制器共用一根骨时，按处理顺序、重置和叠加选项核对最终姿势。简单播放可查 `StatelessAnimatable`，它仍从 manager 读取实例状态。

## 4：队列与快照

1. `GeoEntityRenderer:276`、`GeoBlockRenderer:168`、`GeoItemRenderer:241–243` 等把 `AnimationState` 交给 `GeoModel.handleAnimations:195–224`。优先取 `DataTickets.TICK`，没有时用实体 tickCount 或当前时钟。实体及替换实体用 tick 加 partialTick，其他对象按首次时间作差。非首次、帧时间相同且上次渲染实例相同才早退；暂停且未选择继续时不更新 manager 时间。调用时机由渲染路径决定。
2. `AnimationProcessor:78–90` 调用每个 `AnimationController.process:462`。状态处理器 `handleAnimationState:434` 决定是否继续，`AnimationState.setAndContinue:136` 同时选择片段。`setAnimation:361–384` 对空序列停止；仅在需要重载或序列变化时重建队列。成功时重置计时并进入 TRANSITIONING，无法建队列则停止。要重播同一个单次序列，在新的触发时刻使用 `forceAnimationReset:298` 或相应的触发入口，禁止每帧重置。
3. `buildAnimationQueue:37` 把 RawAnimation 的各段解析到模型资源；`processCurrentAnimation:572`、`adjustTick:747`、`getAnimationPointAtTick:762` 定位采样点。`saveSnapshotsForAnimation:725` 保存过渡起点；处理器 `updateBoneSnapshots:249` 与骨骼注册 `275–301` 决定哪些骨有初始值。最后才调用模型的 `setCustomAnimations`，所以查头部朝向被覆盖时也要看这个后置钩子。

## 5：时间线与渲染状态

`GeoRendererInternals.fillRenderState:115–128` → `AnimationProcessor.extractControllerStates:47` → `AnimationController.extractControllerState:420`、`checkControllerState:439–472`。这里先用上次速度推进，增量为校验后的年龄差除以 20 再乘速度；PAUSE 或 partialTick 等于 1 时增量为 0，更新时间基准另有条件。从 4 迁移时将动画 tick 换算为秒，分别处理 STOP 和 PAUSE。

处理器调用状态测试前检查触发状态。新片段走 `initializeNewAnimation:479`，已有片段走 `progressExistingAnimation:519`；`AnimationTimeline.create:207` 组织片段和过渡，`getStageIndex:41` 与 `createAnimationPoint:109` 定位舞台和采样点。`lastAnimationEndTime:29` 查最后一个片段的结束时间，`totalTime:36` 查含过渡的总时长。`AnimationProcessor:77,119–165,196–245` 将状态转成骨快照，分别求缩放、旋转、位移、过渡及恢复值；角度跳变先查 `wrapRotation`。5 中按控制器的 `additiveAnimations:248` 选项判断是否叠加。

**音效、粒子、自定义指令**：4 `AnimationController:128–150,812`；5 `:187–205,591`。处理器需和资源中的标记类型匹配。5 `AnimationTimeline.triggerKeyframeMarkersBetween:128` 的调用见控制器 `509,538,545,557`，处理前后采样时间之间跨过的标记。排查跳帧、回环和反向时记录前后时间与段号。不要由渲染标记发放物品、结算伤害或推进机器生产。

## Molang 的两个阶段

加载期把字符串编成表达式，采样期才有对象与时间。4 `MathParser:158,183,244,321,505,522,592,644` 分别看 JSON 入口、Molang 编译、拆词、符号处理、赋值、运算、三元和函数。5 `MathParser:95–110,145–158,477–610,649` 可选去重；共用表达式结构时仍按实体分别求值。注册自定义函数要早于引用它的资源编译，先确认当前版本实际支持的函数名、参数个数和运算符，尤其是从 Bedrock 移植的表达式。

4 `MolangQueries:153,171–178,204–305` 展开缩写、更新与清理 actor，按方块、实体、生物、物品提供默认查询。5 `MolangQueries:153,172–213,248–353` 则区分变量函数、数值与 actor 变量构建，`GeoRendererInternals:124–126` 在控制器状态提取之前设置查询。某表达式总为零时，按“是否编译 → 别名是否指向已注册变量 → 当前对象是否提供该查询 → 本帧数据是否已写入”排查，物品使用生物运动查询时尤其要查数据来源。

## 数据同步与动画触发各走哪条路径

4 `GeoEntity:47,69,96` → `GeckoLibNetworking:82–116,123–157,165–192` 分别对应可序列化数据、触发、停止。客户端本地路径按 ID 取 manager，服务端路径要交给网络服务；实体、方块实体和单例的寻址不相同。单例收包可追 `SingletonAnimTriggerPacket:38`。控制器 `triggerableAnim:217` 注册的是触发别名，可与 JSON 内部键不同；manager `123,136` 有按名称定位与搜索两条路，重名时优先显式指定控制器。`receiveTriggeredAnimations:230` 会影响常规处理器能否参与触发期间的决策。

5 `GeoEntity:29,57` → `GeckoLibNetworking:80–110` → `AnimatableManager:76–108` → `AnimationController:259,272,305,350`。此接口列出三类目标的触发和停止。从 4 的 `syncEntityAnimData` 迁移时，另查目标版本的数据同步入口。`setAnimatableData:59` 写入本地管理器，跨端更新还要追踪发包和接收路径。对晚加入、离开追踪范围后返回、重新加载区块等情况，先由游戏同步持久业务状态，再决定是否需要补播；跨存档恢复所需的数据须另行保存。若一端无动画，依次核对加载器包注册、接收对象存在性、单例注册与实例 ID、控制器别名及资源键。
