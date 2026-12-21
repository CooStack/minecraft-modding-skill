# 自动化附属如何判断信号、任务和物品已经生效？

下列行号以缓存的默认分支 SHA 为准，标有「旧版」的行号取自 [清单](../manifest.json) 对应的 1.21.1 标签。源码路径相对各自仓库根目录。“文件相同”指所列实现逐行一致。附属方案是根据静态调用链提出的验证用例，兼容性需按目标模组和加载器组合实测。

## Create · 同频的两个接收器为什么读数不同？

[旧手册](../handbook/create.md) 提到了世界和距离限制。默认分支 `mc1.21.1/dev`，提交 `1526635fb69afb525577c13479fd3a4ca90032fb`。下列文件与 `mc1.21.1-6.0.10` 逐行一致。

**频率怎样判等。** 设置频率时，`Frequency.of` 对空栈返回空频率，对组件为空的栈按物品复用对象。即便创建了不同对象，`equals` 与 `hashCode` 仍只看物品身份和染色 RGB，缺色记为 `-1`。`getNetworkOf` 再用世界内的双频键找到成员集合。因此只改显示名无法分隔频道，同物品换染色却能改变频率。世界卸载会移除该世界的表，在未准备好的世界查表只拿到临时空表。

`src/main/java/com/simibubi/create/content/redstone/link/RedstoneLinkNetworkHandler.java:29-83`、`src/main/java/com/simibubi/create/content/redstone/link/RedstoneLinkNetworkHandler.java:141-147`

**谁决定这次覆盖范围。** 加入或移除后仍有成员时，`updateNetworkOf` 以触发变化的 actor 为中心清掉失效成员，取范围内最大发射强度，再把同一结果写给范围内的其他监听者。作为监听者的 `LinkBehaviour` 自己单独更新。`hasAnyLoadedPower` 却遍历所有已登记世界，只找同频正强度。附属测距仪可以分别显示全局有源和本机收到的强度。把同频发射器放在另一维度，即可检查界面是否错误地把全局命中显示为本地通电。

`src/main/java/com/simibubi/create/content/redstone/link/RedstoneLinkNetworkHandler.java:86-139`、`src/main/java/com/simibubi/create/content/redstone/link/RedstoneLinkNetworkHandler.java:149-160`

## AE2 · 节点空闲后怎样恢复工作？

[旧手册](../handbook/ae2.md) 关注总线与合成。默认分支 `main`，提交 `79b485a26e273c5c30a031ba847dc4ffe626b811`。以下两份源码与 `neoforge/v19.2.20` 逐行一致。

**工作间隔由回调结果调整。** `addNode` 对提供 `IGridTickable` 的节点读取 `TickingRequest`，初始休眠者不入队。世界结束时处理该世界的优先队列，服务器结束时处理空世界键的队列。队首到期才向 `tickingRequest` 传入距上次执行的 tick 数。`URGENT` 设为最短间隔，`FASTER` 和 `SLOWER` 调节间隔，跟踪器把值限定在请求范围内。`IDLE` 与 `SLEEP` 都取最大间隔，只有后者调用休眠逻辑并退出本轮重排。没有外部通知的轮询器若返回 `SLEEP`，即使之后有货也可能一直不再检查。

`src/main/java/appeng/me/service/TickManagerService.java:69-145`、`src/main/java/appeng/me/service/TickManagerService.java:149-180`、`src/main/java/appeng/me/service/TickManagerService.java:349-363`、`src/main/java/appeng/me/service/helpers/TickTracker.java:80-93`

**恢复与催办如何选择。** `wakeDevice` 将休眠跟踪器移到 awake 并重新排队，到期时间仍按 `lastTick + currentRate` 算。`alertDevice` 还会调用 `setTickOnNextTick` 再调整队列位置。两者都对正在执行的同一节点提前返回。附属输入总线可在库存变更通知中调用 alert，在当前回调里发现还有积压则直接返回 `URGENT`。测试时让总线刚进入最长间隔就投料，分别记录 wake 和 alert 后首个实际回调时间。

`src/main/java/appeng/me/service/TickManagerService.java:183-253`、`src/main/java/appeng/me/service/TickManagerService.java:322-342`、`src/main/java/appeng/me/service/helpers/TickTracker.java:84-93`

## Mekanism · 维度稳定器的选区和耗能怎样同步？

[旧手册](../handbook/mekanism.md) 介绍采矿机与区块。默认分支 `26.3`，提交 `9801efb44db2adbdda8864ab90e449fa226656be`，旧版 `v1.21.1-10.7.19.85`。

**半径操作只改外圈。** `adjustChunkLoadingRadius` 遍历正半径的方形边界，中间列只访问两端。`setChunkLoadingAt` 拒绝改动中心，只有位值变化才增减 `chunksLoaded`。`getChunkSet` 把相对偏移加到机器区块坐标上。恢复存储数据时按 `x * MAX_LOAD_DIAMETER + z` 读取位值，换掉一个区块又加上另一个时，总数虽相同，仍要刷新区块票。附属选区预览可画出逐圈变化，测试先清内圈再启用外圈，内部空洞应保留。旧版同样按边界遍历并保护中心。

`src/main/java/mekanism/common/tile/machine/TileEntityDimensionalStabilizer.java:130-190`、`src/main/java/mekanism/common/tile/machine/TileEntityDimensionalStabilizer.java:250-265`，旧版 `src/main/java/mekanism/common/tile/machine/TileEntityDimensionalStabilizer.java:122-182`

**区块加载要同时检查选区、配置和供能。** 服务端更新先按标志刷新票并处理能量槽。在允许区块加载且 `canFunction()` 成立时，主线打开根事务，内部提取量达到整 tick 需求才提交并激活。加载器的 `canOperate` 还要检查配置和活动状态。旧版先用 `Action.SIMULATE` 验证足额，再 `EXECUTE` 扣能。附属控制台应分栏展示选区与活动状态，低于单 tick 需求时保留选区但提示停机。移植时按依赖版本选择扣能方式，避免重复扣款。

`src/main/java/mekanism/common/tile/machine/TileEntityDimensionalStabilizer.java:92-112`、`src/main/java/mekanism/common/tile/machine/TileEntityDimensionalStabilizer.java:331-338`，旧版 `src/main/java/mekanism/common/tile/machine/TileEntityDimensionalStabilizer.java:88-104`

## AnvilCraft · 计时压力板为什么离开后还有信号？

[旧手册](../handbook/anvilcraft.md) 之外的红石元件。默认分支 `releases/1.21/1.6`，提交 `664c3477fb12450da41bd2948b5a484cd5131b66`。下列两份源码与 `1.6.0` 逐行一致。

**占用时间可以累积和回落。** `getTicker` 只为服务端匹配的方块实体提供回调。每次 `tick` 查询该格包围盒内的 `LivingEntity`，只判断列表是否为空。有生物就增长一步，达到方块参数 `needTick × 15` 后停止。空格每次只减一步，最低为零。两只生物同时站立不会加速，掉落物单独留在板上也无法维持计时。

`src/main/java/dev/dubhe/anvilcraft/block/plate/TimeCountedPressurePlateBlock.java:52-65`、`src/main/java/dev/dubhe/anvilcraft/block/entity/plate/TimeCountedPressurePlateBlockEntity.java:53-65`

**存档进度怎样变成信号。** 方块实体保存并恢复 `tick` 和 `NeedTick`。取强度时做整数除法，分母为零时用 1，结果限制在 0 到 15。方块读不到实体则返回零，写状态时同时更新数值 `POWER` 与布尔 `POWERED`。计时回调本身只改变计数。附属停留门可按数值阈值控制开启，另读计数显示进度。若每档 10 tick，计数 29 与 30 分别得到 2 和 3，离开一步后又回到 2。重载后用这两个边界检查存档恢复与信号更新。

`src/main/java/dev/dubhe/anvilcraft/block/entity/plate/TimeCountedPressurePlateBlockEntity.java:35-51`、`src/main/java/dev/dubhe/anvilcraft/block/plate/TimeCountedPressurePlateBlock.java:36-49`

## Ender IO · 真空箱怎样从吸引候选走到实际收货？

[旧手册](../handbook/enderio.md) 已区分真空设备子类。默认分支 `1.21.1`，提交 `ff72695a7ab226d301fe76db7bf47195f9c591ef`。下列两份源码与 `v8.2.14-beta` 逐行一致。

**扫描与移动有不同节奏。** 加载时若列表为空会先扫描。未受红石封锁时，服务端和客户端都调用 `attractEntities`，按世界时间加位置编码对 5 取模，命中时才清空并重建范围内的弱引用列表。其间逐个剔除已回收或移除的实体，`moveToPos` 返回真才调用 `handleEntity`。刚进入范围的物品可能要等下一次扫描。附属诊断面板可分开统计候选数、到达数和服务端实际库存变化，避免双端重复记账。

`enderio/src/main/java/com/enderio/enderio/content/machines/vacuum/VacuumMachineBlockEntity.java:62-80`、`enderio/src/main/java/com/enderio/enderio/content/machines/vacuum/VacuumMachineBlockEntity.java:92-122`、`enderio/src/main/java/com/enderio/enderio/content/machines/vacuum/VacuumMachineBlockEntity.java:146-152`

**过滤会再次决定数量。** 扫描谓词只看插入方向过滤结果是否非空。到达后逐槽复制实体当前栈，再让过滤器调整候选数量。空结果立即退出，实际插入返回空余量就丢弃实体，否则用余量计数改写实体再试下个槽。这里的余量针对过滤后的候选。若附属过滤器把 16 件裁成 4 件，而首槽能容纳全部 4 件，这条路径看不到把差额 12 件加回实体的步骤。接入限额过滤前应验证物品守恒，自己的接收器按原数量减去实际入库量结算。此处是条件推演，未确认内置过滤器可触发该场景。

`enderio/src/main/java/com/enderio/enderio/content/machines/vacuum/chest/VacuumChestBlockEntity.java:43-66`、`enderio/src/main/java/com/enderio/enderio/content/machines/vacuum/chest/VacuumChestBlockEntity.java:73-81`

## PolyFactory · 同频道连发两次，哪些接收器能看到两次？

[旧手册](../handbook/polyfactory.md) 的缓冲交换适用于 `0.4.2+1.21.1`。默认分支 `master`，提交 `c67c52b1bc634505aa025210df813bbf5f6511db`。

**主线增加即时投递。** `pushDataUpdate` 拒绝频道 `-1`，保存含来源、方向和 `dataId` 的最新值，再对 `instant()` 节点同步调用 `receiveData`。返回值统计该频道登记的接收器数；确认投递成功需查接收端处理结果。服务端 `onTick` 交换缓冲，只向非即时节点投递。若交换前依次写入 A、B，即时节点可收到两次，普通节点只收到 B。旧版写入签名没有 `dataId`，这条发送路径统一等到 tick 派发。附属计数器若需要兼容两版，可发送累计总值，让显示端覆盖读数，避免按收到的消息条数计算产量。

`src/main/java/eu/pb4/polyfactory/nodes/data/DataStorage.java:84-140`，旧版 `src/main/java/eu/pb4/polyfactory/nodes/data/DataStorage.java:109-155`

**重新接线也可能触发接收。** 图合并时 `merge` 先重建提供者和接收者索引，然后逐频道 `getData`。有待发值就优先使用，否则遍历提供者集合，取首个非空 `provideData` 结果。合并回调直接向该频道接收者投递，没有普通 tick 的即时节点排除条件。分图时原图重建索引，新图取得空的 `DataStorage`。附属执行器可在输入状态发生指定变化时才触发动作。用两段线路断开再接回、源值始终不变的场景验证不会重复扣料。多源需要稳定优先级时应分频道仲裁，集合遍历顺序无法表达优先级。

`src/main/java/eu/pb4/polyfactory/nodes/data/DataStorage.java:56-82`、`src/main/java/eu/pb4/polyfactory/nodes/data/DataStorage.java:159-174`、`src/main/java/eu/pb4/polyfactory/nodes/data/DataStorage.java:188-230`
