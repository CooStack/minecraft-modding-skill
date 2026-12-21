# 主线补读：动画由谁切换，玩法状态由谁保存？

[旧版 GeckoLib 案例](../geckolib/cases.md)中的三个项目走了不同的路：Occultism 的矩阵一直循环，Theurgy 的蒸馏器根据加工状态切换，Epic Fight 则在特定条件下接管别人的绘制。判断接入方式时，先找注册点和状态写入者，再看资源名。

以下按本地 `heads.json` 固定的上游默认分支快照分析，发行包需核对对应版本。七份 ZIP 的 SHA-256、同名 SQLite 的 `meta` 与清单相符。各节 Java 路径相对所列源码根，构建文件相对仓库根；行号从 1 起算。扩展均为设计建议，未做客户端实测。

## Occultism：矩阵旋转与使魔动作来自哪里？

[version/26.1.2 · 42904fa1c474627000a944907f327b6074f7b784](https://github.com/klikli-dev/occultism/tree/42904fa1c474627000a944907f327b6074f7b784) · [手册](../handbook/occultism.md) · `src/main/java/com/klikli_dev/occultism/`

**矩阵有两套运动。** `gradle.properties:11,29` 与 `build.gradle:202` 声明 `com.geckolib:geckolib-neoforge-26.1.2:5.5.1`，关闭传递依赖。`handlers/ClientSetupEventHandler.java:235` 注册 `client/render/blockentity/StorageControllerGeoRenderer.java:39-69`。该类继承 GeoBlockRenderer，先调用父类调整姿势，再上移 1.25，按系统毫秒数除以 16 后对 360 取余绕 Y 轴转动，使用 `entityTranslucent`。手工遍历骨骼见旧版渲染器。

`common/blockentity/StorageControllerBlockEntity.java:99,256-259,665-684,708-713` 持有实例缓存，零过渡控制器始终循环 `animation.dimensional_matrix.new`；存储内容另经组件读写，谓词不按库存切换。`client/model/tile/DimensionalMatrixModel.java:31-44` 返回模型和动画标识 `dimensional_matrix`，对应 `src/main/resources/assets/occultism/` 下的 `geckolib/models/dimensional_matrix.geo.json`、`geckolib/animations/dimensional_matrix.animation.json` 和 `textures/block/dimensional_matrix.png`。即使骨骼动画停住，整体仍可能旋转。

**海狸的交互失败也会消耗操作。** `common/entity/familiar/BeaverFamiliarEntity.java:63,125-144,185-234` 中主人潜行空手交互，须有铁匠升级且游戏时间严格大于上次领取时间加 20 才给零食；未升级或冷却中也返回成功，避免转入坐下逻辑。伐木另要求未坐下、能力开启、目标仍是原木。扫描集合达到 15 时若队列还有待处理位置，就清目标并整批放弃，已扫描的原木也不砍。

`handlers/ClientSetupEventHandler.java:126,157` 和 `client/render/entity/BeaverFamiliarRenderer.java:12-32` 绑定原版模型层、提取坐姿和水中状态；`client/model/entity/BeaverFamiliarModel.java:113-159` 只在未坐下且入水时展开四肢，最后的庆祝分支还能覆盖身体、头和尾部。这里没有沿用矩阵控制器。

**扩展**：新增“树过大”反馈时，由伐木目标报告放弃原因，表现层只短暂显示提示。分别测队列刚好清空、仍有剩余和冷却领取，避免把失败误作坐姿切换。

## Theurgy：蒸馏器断热后为什么可能看不到停机片段？

[version/26.1.2 · 6bf4116779ddcb4cf32c2e2429cbefec44626e99](https://github.com/klikli-dev/theurgy/tree/6bf4116779ddcb4cf32c2e2429cbefec44626e99) · [手册](../handbook/theurgy.md) · `src/main/java/com/klikli_dev/theurgy/`

**加工由服务端推进。** `content/apparatus/distiller/DistillerBlockEntity.java:41-99,117-148` 将受热和输入槽非空分别传入加工行为。`content/behaviour/crafting/CraftingBehaviour.java:72-77,117-136,204-215` 有输入才查配方，能加工且热量合格才启动、递增并尝试完成，否则停止。更新包读写 `isProcessing`，缺键默认假；存档另外委托热接收器、储物和加工对象。加工进度由加工对象保存，动画缓存由动画行为提供。

**动画只消费状态变化。** `gradle.properties:11-12,35`、`build.gradle:141` 取的是主版本，依赖为 `com.geckolib:geckolib-neoforge-26.1:5.5`，关闭传递依赖。`Theurgy.java:271` 注册蒸馏器。以下相对 `content/apparatus/distiller/`：`render/DistillerRenderer.java:12-14` 构造 `render/DistillerModel.java:14-27`，标识 `block/distiller` 对应 `src/main/resources/assets/theurgy/` 下的 `geckolib/models/block/distiller.geo.json`、`geckolib/animations/block/distiller.animation.json` 和 `textures/block/distiller.png`。

`DistillerBlockEntity.java:142-148` 给蒸馏器注册的控制器过渡参数为 0；旧版煅烧炉用 10。`DistillerAnimationBehaviour.java:14-46` 在控制器未过渡时，启动播 `start` 再循环 `on`，停机播 `stop` 再循环 `off`；两次状态一致且骨骼未在播放时才补对应循环。即使过渡检查挡住一次变化，末尾仍更新上次状态，代码没有排队重播该变化。排查零过渡配置时，记录状态变化当次回调的过渡标志和实际选段。

**扩展**：新增缺热提示时同步停止原因，不从 `off` 猜是断热还是缺料。验证快速断热复热、空槽和中途加入时，分别观察加工进度与循环姿势。

## Epic Fight：接管外部绘制与切换自身动作是两条路径

[1.21.1 · 48910370c04c2844249b6da845d2ee8d36c8848f](https://github.com/Yesssssman/epicfightmod/tree/48910370c04c2844249b6da845d2ee8d36c8848f) · [手册](../handbook/epic-fight.md) · `src/main/java/yesman/epicfight/`

**默认分支与 1.21.1 清单指向同一提交。** `gradle/libs.versions.toml:28,63`、`build.gradle.kts:95` 仅以 `compileOnly` 引入 `software.bernie.geckolib:geckolib-neoforge-1.21.1:4.8.3`。`compat/geckolib/GeckolibCompat.java:21-29,40-76,82-97` 在客户端注册模型转换器、护甲纹理和实体事件。Pre 遇到无世界直接返回；活体有对应渲染器、补丁存在且 `overrideRender()` 为真才取消原绘制并交给自身骨架。局部帧为 0 或 1 的本地玩家另有 GUI 朝向暂存与恢复。Post 只遍历符合显示条件的实体指示器。

**动作由 Epic Fight 客户端动画器切换。** `network/server/SPChangeLivingMotion.java:17-54` 将动作、动画引用按相同顺序配对，空动画不入表，单参数构造默认不改默认集。`network/EpicFightClientBoundPayloadHandler.java:104-121` 找到对应活体补丁才重置生活动作、关闭各层并重置普通和复合动作，然后按下标安装映射；只有 `setChangesAsDefault` 为真才把当前映射定为默认。跨存档恢复另查服务端存取逻辑。

**扩展**：由于接收端会先关闭各层，临时姿态应准备完整目标映射及恢复映射。把“有渲染器但不接管”和“接管且隐藏界面”分开验证，避免误判为资源缺失。

## Malum：仪式火花遇到分流器和解织器后会怎样？

[1.21.1 · 1b42436afa375ef073bcf828d3f740854f53d7bb](https://github.com/SammySemicolon/Malum-Mod/tree/1b42436afa375ef073bcf828d3f740854f53d7bb) · [手册](../handbook/malum.md) · `src/main/java/com/sammy/malum/common/`

**分流生成新波。** `block/curiosities/totem/spreader/RiteSpreaderBlockEntity.java:23-36` 的服务端 `travel` 取方块朝向，在当前位置按原效果新建波形实体，继承灵魂类型并复制属性，再调用速度 `modify(2)`、距离 `setTier(0)`。代价为 `floor(16 / potency)`。这里没有直接丢弃原火花，也没有把原实体全部字段复制给新波。

**解织直接终止。** `block/curiosities/totem/unweaver/RiteUnweaverBlockEntity.java:24-29` 先丢弃火花，再播放声音并在上方按灵魂类型着色。`entity/activator/rite/BlockRiteEffectActivator.java:29-45,75-115` 将发光灵魂类型放在同步数据中，另将效果、属性、位置、方向和计数器等写入存档。追踪火花是否继续推进时，检查原实体及其计数器。

**扩展**：设计折返节点时明确要改变原方向还是新建波；用不同效力检查代价取整，区块重载后再查行进计数，防止重复派生。

## Spectrum：能穿过梦门，为什么睡眠缩放仍然无效？

[1.21.1-neoforge · 2122827f27ced60788365e9c43ed9acef39e0f88](https://github.com/DaFuqs/Spectrum/tree/2122827f27ced60788365e9c43ed9acef39e0f88) · [手册](../handbook/spectrum.md) · `src/main/java/de/dafuqs/spectrum/`

**通行只排除哨兵值。** `blocks/structure/DreamGateBlock.java:33-52` 对创造玩家直接返回空碰撞，绕开后面的进度授予；其他活体只要睡眠抗性查询不为 `-1` 也可通过，服务端玩家另获进度条件。没有合适实体上下文则返回整块碰撞。惩罚方法 `:56-67` 排除瞬间建造者，仅服务端在查询为 `-1` 且世界时间为 5 的倍数时施加 2 点伤害并发粒子；减声模式只把通知声限制到 10 的倍数。

**缩放另有上限。** `mob_effect/SleepMobEffect.java:25-40,57-91` 先排除无魂类型并要求催眠标签。弱睡眠类型系数为 1/3，抗性类型为 2，后续近免疫分支为 10。缩放拒绝 `-1` 或大于 1 的值，其余返回 `2 × (1 - 抗性)²`。所以抗性为 2 且有相应效果的活体可以过门，却拿不到缩放。`:95-109` 还区分嗜睡、镇静与其他效果的解除来源。

**扩展**：做需要深睡才能进入的第二道门时，显式选择抗性阈值，别复用第一道门的非负判定。分别测创造玩家、抗性为 2 的活体和无魂实体。

## Bending：重复冷却为何不续期，零时长为何不立即结束？

[master · 3bff037cfadfa79abec410cdb94beb13f9ae0d15](https://github.com/PrimordialMoros/Bending/tree/3bff037cfadfa79abec410cdb94beb13f9ae0d15) · [手册](../handbook/bending.md) · `api/src/main/java/me/moros/bending/api/temporal/`

**登记按人和能力去重。** `Cooldown.java:29-47,63-84` 用用户 UUID 和能力描述判等，不含回调和时长。双参数工厂只生成查询键；带回调和毫秒数的重载才排期。`TemporalManager.java:77-83,109-112` 对已存在的键或负 tick 直接返回；但经过毫秒转换时，结果非正反而取上限，正值也封顶。本冷却管理器上限为 2400 tick：传零毫秒会取 2400 tick，直接传负 tick 则跳过登记。

**撤销与批量清空不同。** `Cooldown.java:50-60` 首次撤销先标记，再移除、执行可选回调；同一对象重复撤销返回假。`TemporalManager.java:89-106` 移除会取消任务，批量清空则用 `revertOnClear` 关闭时间轮后清表，冷却管理器构造时传假。批量清理后的回调次数需单独核对。

**扩展**：需要续期时先取出登记实例，明确是否应触发旧回调再重新排期。用同一玩家同一能力连发、零毫秒、不同玩家和批量清空四种情况检查通知次数。

## Vampirism：解除伪装为何没有清掉全部仇恨？

[dev · 0630c5f447ed8605f2d99ce4327ef18bd3939e96](https://github.com/TeamLapen/Vampirism/tree/0630c5f447ed8605f2d99ce4327ef18bd3939e96) · [手册](../handbook/vampirism.md) · `projects/vampirism/src/main/java/de/teamlapen/vampirism/common/world/entity/player/vampire/`

**外显阵营和真实阵营分开。** `actions/DisguiseAction.java:27-53,81-83` 在服务端激活、客户端激活及服务端重新激活时设置中立伪装，时长与冷却各取配置乘 20。`properties/VampireDisguise.java:34-55,84-95` 保留真实阵营，外显阵营为空才回退；设置为本阵营不算伪装。同步属性加载后重算标志，属性变更刷新显示名。

**结束时只清理特定目标。** `properties/VampireDisguise.java:23-26,39-44,61-75` 用不存档的服务端 UUID 集合记录伪装期间主动攻击过的实体。解除时传空阵营，不会提前清掉这份记录。`actions/DisguiseAction.java:20,57-77` 先解除，再对具体 VampirePlayer 在服务端检查玩家包围盒向外扩 64 的范围：只处理正以该玩家为目标且未被记录的生物，其中阵营实体还须与玩家同阵营。处理后才清记录。下一轮仍可重新选敌。

**扩展**：增加伪装结束提示时，分别统计被保留和被清除的目标，并观察下一轮选敌。用同阵营、异阵营、主动攻击过及范围外的目标验证，并把重登后临时集合不持久化列入测试。
