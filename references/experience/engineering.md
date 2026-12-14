# 工程决策：扩展、适配、性能与验证

## 在仍能改变结果的位置扩展
线索：扩展 附属 事件 回调 取消 拦截 注入 优先级 event hook cancel Mixin
判断：按要改变的结果倒查最后一个可干预点，先找数据或公开回调；必须动内部流程时只接管实际需要的那一步。
依据：[Exposure 联动](../community/integrations.md#加工前后的物品数据)的 `FillingBySpoutMixin` 处理已抽出的产物列表，回填输入组件后恢复新工序进度；[Flowing Fluids](../community/mainline/rules-fluids.md) 在启用且目标流体允许时从 `FlowingFluid.tick` 入口取消原版更新，自行承担下流与侧流分配。
边界：改写结果不等于阻止原消耗。只有接管完整结算才考虑取消原路径；单纯展示或记录用完成通知，避免重算或重复派发。
验证：换成任务奖励，分别测试拒领和仅加署名。拒领后若次数已扣，说明拦截过晚；署名后若奖励翻倍，检查是否保留了两条发奖路径。

## 可选联动先查谁会加载谁
线索：可选依赖 兼容 联动 缺失 反射 类加载 独立服务端 optional integration linkage ClassNotFoundException NoClassDefFoundError
判断：从实际入口追到首次解析外部类型的位置，分别核对宿主是否安装、接口是否匹配、当前逻辑侧和实例是否就绪，再选择直接适配或隔离加载。
依据：[Epic Fight](../community/integrations.md#区分动画库的直接调用与反射) 在 1.21.1 快照的 12 处导入可定位到 GeckoLib 类型，但双方默认分支未命中这些类型；[Neo Origins](../community/geckolib/neo-origins.md) 的 `GeckoLibCompat` 尝试不同包名，客户端还须从玩家找到实际播放动作的替身。
边界：索引未命中不证明 API 已删除。必需依赖应显式声明并报告版本冲突，不要用吞异常的反射把必需功能变成静默失效。
验证：给料理模组接可选食谱浏览器，分别验证无浏览器、有兼容版本、界面未创建和专服场景；缺界面就不能加工，说明表现依赖越界。

## 迁移时复原行为而非替换名字
线索：升级 降级 移植 映射 迁移 签名 渲染 静态 回调 mapping port migration descriptor Mixin
判断：锁定获准的目标版本，按输入来源、执行顺序、状态归属和副作用对照新旧实现，再确定需要重写的调用或注入点。
依据：[原版 API 对照](../version-compatibility.md#api-lookup)指出 `LivingEntityRenderer#render` 迁往 26.4 要分开查状态提取与提交；[Carpet 液体规则](../community/mainline/rules-fluids.md)从 1.21.1 的实例 `canHoldFluid` 内 `blocksMotion()` 改到 26.4 的静态 `canHoldAnyFluid` 内 `is(TagKey)`，开关条件却未变。
边界：纯映射差异若已核实行为不变，沿用原语义；不要为单版本迁移引入多版本层。编译成功不证明注入命中或旧存档可读。
验证：迁移昼夜触发的饰品，在相同旧数据副本上比较触发前、切换刻和下一刻；双发、晚一刻或关闭后仍生效都要回查执行点。

## 控制空闲开销之前先找唤醒来源
线索：性能 卡顿 轮询 调度 休眠 唤醒 延迟 热点 负载 tick TPS MSPT scheduler polling
判断：先测空闲成本和可接受的响应延迟；有可靠变化通知才停止轮询，否则保留有上限的退避并限制每轮工作量。
依据：[AE2 调度](../community/mainline/automation.md)的 `TickManagerService` 将 `IDLE` 留在队列，`SLEEP` 移出重排，`wakeDevice` 与 `alertDevice` 的到期时间不同；[Energized Power 电缆](../community/mainline/energized-power.md)由 `CableBlockEntity` 首次服务端更新和 `CableBlock` 邻居更新刷新局部连接，不持久化邻接对象。
边界：外部条件可能无通知地变化，邻居事件不代表库存或天气变化；连续物理模拟也不能直接跳过经过的时间。
验证：换成群落授粉，在同样规模和预热下对比空闲、突发开花和重载后的服务端每刻耗时及首次响应；均值下降但整片漏唤醒或峰值集中的方案不通过。

## 缓存必须能解释命中和失效
线索：性能 缓存 脏标记 重载 旧值 资源包 配方 内存 泄漏 cache invalidation reload listener
判断：先列出哪些输入能改变结果，再确定键、有效期、失效通知与解除监听的位置；无法覆盖失效来源时改为短期复用或按需重算。
依据：[Integrated Dynamics](../community/mainline/logic-miner.md) 的 `LazyExpression` 首次求值成功后挂输入监听，失效时删结果并解绑；[Cobblemon](../community/mainline/cobblemon.md) 的 `VaryingRenderableResolver` 用姿势与模型标识组合缓存，单换纹理不会产生新的姿势模型。
边界：键少了会串值，键多了会重复构造。资源标识不变但内容可被替换，不能仅凭 ID 相等假设对象仍有效；廉价的一次性计算无需缓存。
验证：换成地形着色，保持坐标不变切换维度，再同名重载调色表；对照无缓存值和监听数量。旧色残留、跨世界串值或重载后监听累增都指向生命周期错误。

## 生成成功不等于交付包可用
线索：构建 资源生成 源集 空目录 丢失 配方 模型 打包 Gradle datagen provider jar assets data
判断：从最终包应包含的资源标识倒查任务、入口、侧别、生成器、输出目录和资源源集，定位第一个缺失环节再修。
依据：[Fabric 接线](../frameworks/datagen.md#四条接线)由 `fabric-datagen` 入口创建 pack 并添加 provider；[NeoForge 接线](../frameworks/datagen.md#四条接线)在 1.21.1 用 `GatherDataEvent` 选择产物，26.4 已分客户端和服务端事件；[Vampirism 原件](../community/mainline/resource-diagnostics.md)的 `pack.mcmeta` 在构建替换前仍含变量。
边界：手写资源无需强加生成器，同路径只保留一个权威来源。用系统 `gradle tasks --all` 确认实际任务，未经授权不运行会启动客户端的生成任务。
验证：换成音乐唱片，核对生成目录、资源处理输出和包内事件定义及声音文件；若开发环境可用而包内缺失，先查源集，不先重写播放逻辑。

## 区分解码损坏与运行时选择错误
线索：调试 资源加载 黑紫 缺图 动画不播 格式 解析 贴图 错误日志 PNG CRC JSON resolver
判断：先确认运行时选中的实际文件、资源包优先级和读取者，再分开检查文件完整性、解析约束、绑定条件与最终显示。
依据：[Spectrum 纹理诊断](../community/mainline/resource-diagnostics.md)中 `slate_noxshroom_type_1_e.png` 跳过损坏的 iCCP 块后可恢复像素，不保证颜色或游戏加载；[Cobblemon](../community/mainline/cobblemon.md) 的 `PokemonRenderer` 通过 `VaryingModelRepository` 选择姿势与模型，文件后缀像 GeckoLib 却不是同一条播放链。
边界：宽松解析只用于隔离副本诊断，不能覆盖原件或当成目标程序接受的证明。若文件根本未被选中，先查引用而非反复转码。
验证：换成粒子图集，分别提供可解码但未引用的图和被引用的损坏图；若二者诊断完全相同，说明没有区分绑定失败与解码失败。

## 用跨阶段读回验证真正生效
线索：验证 测试 回归 状态丢失 同步 存档 重启 读档 调试 persistence sync regression GameTest
判断：沿写入、当前实例读取、观察者接收、重新创建后读取分段取证，依据状态的约定寿命判断哪一步最先偏离。
依据：[Carpet](../community/mainline/rules-fluids.md) 的普通设置只改当前值，`setDefault` 另写配置且写入失败只记日志；[Theurgy 蒸馏器](../community/mainline/magic.md)的 `DistillerBlockEntity` 更新包读写 `isProcessing`，存档另交给热量、储物和加工对象，动画缓存不是进度存档。
边界：临时表现不应一律持久化。单元测试只证明计算，隔离服务端测试也不自动证明真实网络、客户端画面或重启恢复；无权限时保留待验项。
验证：换成多人探索记录，首次解锁后检查本人、晚加入者和隔离存档重开结果；永久标记丢失或一次性庆祝反复播放，都说明快照与瞬时事件混淆。
