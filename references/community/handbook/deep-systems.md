# 大型模组的跨子系统边界（Minecraft 1.21.1）

本文按固定提交做静态追踪。发行版与提交取自 `references/community/manifest.json`；`.sqlite` 用于定位，行为与行号以对应 `.zip` 中的源文件为准。引文采用 `仓库相对归档路径!归档内成员#L起-L止`，成员路径包含归档本身的根目录。下文的复核项是静态分支对照，不表示已运行模组，也不构成对其他版本或第三方实现的 API 承诺。

## Create：为什么区块卸载不等同于从动力网络拆掉方块？

**版本**：NeoForge `6.0.10+mc1.21.1`，提交 `ac0c444d9828da3453ae8cc65338e8de063286fb`。

`SmartBlockEntity.onChunkUnloaded` 设置卸载标记，随后 `setRemoved` 仍调用 `invalidate` 来卸载行为，但有标记时跳过 `remove`。动力方块的 `remove` 才会在服务端把自己移出动力网并断开动力传播。验证上游动力源时亦有两种分支：源坐标未加载则暂不判断；坐标已加载却没有动力方块实体、或源的速度为零，则清除源并断开。区块不可用不能当作源已被拆除。

整层世界卸载还会移除该世界的内存网络表。读回方块 NBT 后，同一网络中首个初始化的方块用保存的容量、应力和成员数建立暂计值；`addSilently` 用方块自身已保存的贡献值扣减暂计（有下限），把当前计算的贡献注册为已加载成员。计算总量时，网络会清除不再是该坐标当前对象的旧引用，并把暂计值与已加载贡献相加。这是冷恢复的记账方式，不是每次卸载一个区块就把那个区块的成员重新写入暂计栏。

**复核**：分别沿 `onChunkUnloaded → setRemoved` 与未标记时的 `setRemoved → remove` 追踪；再对照冷加载同一网络的第一个、第二个方块，检查总量中的暂计和现值是否分开计算。

- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/foundation/blockEntity/SmartBlockEntity.java#L128-L151`
- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/base/KineticBlockEntity.java#L86-L94`、`#L127-L144`、`#L199-L233`、`#L244-L270`
- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/foundation/events/CommonEvents.java#L192-L207`
- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/TorquePropagator.java#L14-L39`
- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/KineticNetwork.java#L27-L56`、`#L133-L178`

## Create：为什么移动构件的客户端只看到部分库存，还不能用增量包替换整表？

**版本**：NeoForge `6.0.10+mc1.21.1`，提交 `ac0c444d9828da3453ae8cc65338e8de063286fb`。

生成包与世界存档共用入口，却显式传入不同的序列化模式。生成包优先把方块实体的 `updateTag` 写成 `Data`；没有该标签但有旧方块 NBT 时才用原数据并标 `Legacy`。存档则把原 NBT 和 `UpdateTag` 分开。挂载库存是另一层数据：存档会尝试编码所有挂载物品和流体库存，生成包仅尝试编码实现 `SyncedMountedStorage` 的库存。首次读入客户端后会调用这些库存的 `afterSync`。

追踪实体的客户端随后只收到脏库存的增量；服务端发出一批后设置 8 tick 冷却。客户端只有找到对应构件实体才消费包；它重建包装对象时先放回已有库存，再按构件本地位置覆盖包中条目，随后仅向此次收到的实例调用 `afterSync`。缺席条目不是删除指令，也不是服务端库存为空的证据。

**复核**：分别检查仅可服务端使用的库存、可同步但未变脏的库存，以及同一帧只有一个库存变脏的构件；三个路径对应存档、初始包和增量包的不同可见范围。

- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/contraptions/AbstractContraptionEntity.java#L603-L633`
- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/contraptions/Contraption.java#L902-L940`
- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/contraptions/MountedStorageManager.java#L190-L250`、`#L292-L308`、`#L310-L343`
- `research/community-cache/ac0c444d9828da3453ae8cc65338e8de063286fb.zip!ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/contraptions/MountedStorageSyncPacket.java#L32-L39`

## Mekanism：传输管为什么会在方块实体仍存在时退出网络？

**版本**：NeoForge `10.7.19.85`，提交 `a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80`。

除方块实体的 `onChunkUnloaded` / `setRemoved` 外，注册表也监听区块票据跨过 `ChunkMap.MAX_VIEW_DISTANCE` 的变化，只追踪含已登记传输器的区块。票据序列可在处理前抵消。区块变为不可达时，仍存在的方块实体先尝试取回自己的网络资源份额，再按 `stillPresent=true` 离网（继续保留跟踪）；真正 `setRemoved` 则按 `false` 离网并撤销跟踪。传输器的有效性同时要求实体未被移除且加载标记为真，不能仅用实体仍可查到判定它在网络内。

服务端在 tick 末先处理可达性，再处理无效传输器、分配孤立传输器、提交新拓扑。旧网络失效时，先排除无效成员，再让仍有效的成员取回份额并标为孤立；提交阶段只接纳有效成员，更新接收端缓存，并对网络归属发生变化的成员请求更新。拓扑提交和普通网络 `onUpdate` 不在同一个 `runsNormally()` 条件内。

**复核**：分开比对票据跨阈值、真正区块卸载、方块移除与重新可达四条路径，记录 `loaded`、跟踪表、取份额时点和新网络提交时点；资源份额的具体拆分算法仍由各传输器实现决定。

- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/tile/transmitter/TileEntityTransmitter.java#L151-L213`
- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/content/network/transmitter/Transmitter.java#L238-L240`
- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/lib/transmitter/TransmitterNetworkRegistry.java#L86-L106`、`#L122-L180`、`#L204-L243`
- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/lib/transmitter/DynamicNetwork.java#L50-L77`、`#L116-L142`

## Mekanism：多方块拆组后库存归谁，重组为什么换 UUID？

**版本**：NeoForge `10.7.19.85`，提交 `a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80`。

结构失效会解除内部方块关联、通知结构方块，并清空活动 `MultiblockData` 的 `inventoryID`；这不等于删除管理器中的持久缓存。管理器用世界保存数据按 UUID 序列化缓存，活动多方块标脏且缓存存在时才同步内容并标记待保存。重组先做 `precheck`、形状、`validate` 与 `postcheck`；成功支路每次申请新 UUID，有旧缓存时先合并并替换旧 ID，再把缓存应用到新结构。重新使用旧 UUID 会让仍指向旧结构的引用误指向新库存，这是此处主动换 ID 的理由。

缓存合并也不是无损合并或原子回滚。该路径显式将被拒物品掉在附近玩家处，否则掉在触发方块中心；在全局辐射启用且拒收化学品总放射性大于零时，向结构中心施加辐射。合并器也收集拒收流体，但这段形成流程未处理该列表，不能从物品掉落分支推断流体的补偿行为。

**复核**：对照形状/后置校验失败、单旧缓存重组、多旧缓存且内容冲突三个分支，分别核查是否进入 `replaceCaches`、旧 ID 是否过期、哪些拒收内容有显式处理。不要把结构字段变空等同于存档已清除。

- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/lib/multiblock/Structure.java#L215-L225`
- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/lib/multiblock/MultiblockData.java#L252-L268`
- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/lib/multiblock/MultiblockManager.java#L113-L134`、`#L197-L229`
- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/lib/multiblock/FormationProtocol.java#L54-L152`
- `research/community-cache/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80.zip!a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/lib/multiblock/MultiblockCache.java#L85-L101`

## AE2：提交取料失败、样板未投出和已执行作业取消，分别退什么？

**版本**：NeoForge `19.2.20`，提交 `ef54477d756dca07800904777b3b4b1f400f4bcb`。

提交时，CPU 逐项实际提取计划材料，成功后才创建作业和链接。中途短取时，它尝试把本次分支当下 CPU 库存里的量重新插回 ME 网络，但不核对实际插回数量，随后清空 CPU 库存并返回缺料结果；这是尽力补偿，而非无损事务。执行期间，另一条路径先从 CPU 库存拿出样板投入，只有供应器 `pushPattern` 成功后才实际扣能并登记期待产物及容器返还物；未投出的投入则回到 CPU 库存，而非立即回到网络。

取消已执行的作业时，CPU 清掉等待表、发出状态通知、解除当前作业，再只把还在 CPU 内的物料推回网络。此处按实际插入量扣减，拒收余量留在 CPU；无作业且集群活跃时 tick 重试，菜单可以同步 `cantStoreItems`。这段取消逻辑没有向已经取得投入的供应器发撤回请求。

**复核**：对三个边界分别沿短取、`pushPattern=false`、作业中取消并部分拒收的分支，比较退料目标、是否校验接收量、以及是否存在事后重试；不要把 CPU 留存的物料和供应器已接收的物料合在一起算。

- `research/community-cache/ef54477d756dca07800904777b3b4b1f400f4bcb.zip!ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/crafting/execution/CraftingCpuHelper.java#L49-L73`、`#L137-L160`
- `research/community-cache/ef54477d756dca07800904777b3b4b1f400f4bcb.zip!ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/crafting/execution/CraftingCpuLogic.java#L85-L149`、`#L197-L256`、`#L331-L399`
- `research/community-cache/ef54477d756dca07800904777b3b4b1f400f4bcb.zip!ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/menu/me/crafting/CraftingCPUMenu.java#L68-L71`、`#L125-L156`

## AE2：请求节点暂离时，CPU 作业链接何时重接或取消？

**版本**：NeoForge `19.2.20`，提交 `ef54477d756dca07800904777b3b4b1f400f4bcb`。

CPU 集群可从核心的 `previousState` 恢复库存和作业；若读出的作业没有有效最终产物，则走失败结束，而不是按原计划继续。请求节点重新加入网格时提供 `getRequestedJobs()`，合成服务重新扫描 CPU 集群时也重新登记各 CPU 的最后链接。服务按 crafting UUID 把请求端与 CPU 端归到同一个 `CraftingLinkNexus`；独立作业明确被排除在这套配对之外。

请求者节点移除会解绑请求端并把失联计数归零，不马上取消。服务器 tick 末检查时，缺任何一端计数加 1；两端都在但 CPU 不属于该服务或请求者不在同一网格，计数加 60；两端都有效则归零。只有计数 `>60` 才取消并通知尚在的请求者。服务在检查链接后再 tick 当前 CPU，CPU 本身要活跃才处理链接取消。这不是统一的固定重连宽限时间，也不能用菜单是否还在判断 CPU 库存已经退回。

**复核**：分别沿缺一端、两端在不同网、重接同一网三条分支比较计数；把「链接已取消」与「CPU 已执行取消和回库」当成两个观测点。

- `research/community-cache/ef54477d756dca07800904777b3b4b1f400f4bcb.zip!ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/me/cluster/implementations/CraftingCPUCluster.java#L252-L285`
- `research/community-cache/ef54477d756dca07800904777b3b4b1f400f4bcb.zip!ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/crafting/execution/CraftingCpuLogic.java#L133-L149`、`#L429-L447`
- `research/community-cache/ef54477d756dca07800904777b3b4b1f400f4bcb.zip!ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/me/service/CraftingService.java#L141-L155`、`#L218-L237`、`#L256-L302`
- `research/community-cache/ef54477d756dca07800904777b3b4b1f400f4bcb.zip!ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/crafting/CraftingLinkNexus.java#L44-L83`、`#L128-L135`

## Cobblemon：开战预事件取消了什么，玩家登出又会走哪条路？

**版本**：Fabric `1.8.4F` / NeoForge `1.8.4NF` 共用源码，提交 `b79dbcca802e10fb7eda89c568a874f7891a2d28`。

默认可抢占的 `startBattle` 先构造战斗对象再派发 `BATTLE_STARTED_PRE`；取消时返回带原因的失败结果，不执行注册到 `battleMap`、把 `battleId` 绑到参战实体、启动 Showdown 和派发 `BATTLE_STARTED_POST` 的成功分支。`canPreempt=false` 则直接启动并提前返回，绕开这里的 pre/post 两个事件。这个入口也不负责验证传入的阵容或格式。

登出不是撤销开战：注销 PC 链接后先找出该玩家参与的战斗并 `stop()`，发 `>forcetie` 后直接执行本地 `end()`，不等待 Showdown 回执。结束时先做战后操作、派发 `BATTLE_ENDED`、发客户端结束包，再运行注册表收尾并结束 Showdown 服务中的战斗；之后登出流程才交给存储工厂。文件后端会为此 UUID 的脏存储调用 `save`，再移除缓存；这个调用顺序不保证磁盘写入已经完成，也不代表其他存储工厂采用同样策略。

**复核**：对比预事件取消、主动禁用抢占、参战玩家登出三个入口；分别检查是否进入 Showdown、是否派发事件以及存储清理何时执行。

- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/battles/BattleRegistry.kt#L37-L40`、`#L162-L181`、`#L190-L225`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/api/reactive/EventObservables.kt#L29-L47`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/api/battles/model/PokemonBattle.kt#L263-L272`、`#L337-L357`、`#L530-L533`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/Cobblemon.kt#L255-L262`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/api/storage/PokemonStoreManager.kt#L106-L110`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/api/storage/factory/FileBackedPokemonStoreFactory.kt#L129-L132`

## Cobblemon：捕捉结果已经通知战斗，是否等于宝可梦已进队伍或 PC？

**版本**：Fabric `1.8.4F` / NeoForge `1.8.4NF` 共用源码，提交 `b79dbcca802e10fb7eda89c568a874f7891a2d28`。

投球命中事件取消时，该分支将 `captureFuture` 完成为 `false` 并把球掉出。正常捕捉成功分支则在延迟任务里重新检查目标仍野生、仍活着且 future 未完成，然后丢弃世界实体并调用 `captureFuture.complete(true)`。战斗挂接在 future 上，能据此标记目标离场、向 Showdown 写 `>capture`、向客户端发捕捉结束包，并解除战斗的捕捉动作；它没有拿到存储插入结果。

世界实体被丢弃且 future 已完成之后，才设捕获球、执行球效果、调用 `party.add`。队伍放不下会尝试溢出到 PC；PC 不存在或拒收时，`PlayerPartyStore.add` 返回 `false`，且不发 `POKEMON_GAINED`。捕捉调用点没有检查这个返回值，仍会走后续 `POKEMON_CAPTURED` 派发（若无异常）；此分支没有恢复实体或撤销 future 的代码。对联动插件而言，「战斗捕捉成功」「完成捕获流程」「进入队伍或 PC」不是同一个确认点。

**复核**：以队伍/PC 成功接收、队伍与 PC 均拒收、命中事件取消为三个边界，分别追踪实体生命周期、future、战斗通知与获得事件，不用客户端动画推断持久化完成。

- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/entity/pokeball/EmptyPokeBallEntity.kt#L263-L276`、`#L333-L375`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/battles/BattleCaptureAction.kt#L34-L54`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/api/battles/model/PokemonBattle.kt#L359-L362`
- `research/community-cache/b79dbcca802e10fb7eda89c568a874f7891a2d28.zip!cobblemon-b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/api/storage/party/PlayerPartyStore.kt#L57-L91`
