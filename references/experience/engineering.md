# 工程决策：扩展、适配、性能与验证

## 在仍能改变结果的位置扩展
线索：扩展 附属 事件 回调 取消 拦截 注入 优先级 event hook cancel Mixin
判断：按要改变的结果倒查最后一个可干预点，先找数据或公开回调；必须动内部流程时只接管实际需要的那一步。
依据：[Exposure 联动](../community/integrations.md#加工前后的物品数据)的 `FillingBySpoutMixin` 处理已抽出的产物列表，回填输入组件后恢复新工序进度；[Flowing Fluids](../community/mainline/rules-fluids.md) 在启用且目标流体允许时从 `FlowingFluid.tick` 入口取消原版更新，自行承担下流与侧流分配。
边界：要阻止原消耗，须在扣除前拦截；只有接管完整结算才考虑取消原路径。单纯展示或记录用完成通知，避免重算或重复派发。
验证：换成任务奖励，分别测试拒领和仅加署名。拒领后若次数已扣，说明拦截过晚；署名后若奖励翻倍，检查是否保留了两条发奖路径。

## 可选联动先查谁会加载谁
线索：可选依赖 兼容 联动 缺失 反射 类加载 独立服务端 optional integration linkage ClassNotFoundException NoClassDefFoundError
判断：从实际入口追到首次解析外部类型的位置，分别核对宿主是否安装、接口是否匹配、当前逻辑侧和实例是否就绪，再选择直接适配或隔离加载。
依据：[Epic Fight](../community/integrations.md#区分动画库的直接调用与反射) 在 1.21.1 快照的 12 处导入可定位到 GeckoLib 类型，但双方默认分支未命中这些类型；[Neo Origins](../community/geckolib/neo-origins.md) 的 `GeckoLibCompat` 尝试不同包名，客户端还须从玩家找到实际播放动作的替身。
边界：索引未命中时回查目标版本的依赖和声明，确认 API 是否改名、迁移或删除。必需依赖应显式声明并报告版本冲突，禁止用反射吞掉异常。
验证：给料理模组接可选食谱浏览器，分别验证无浏览器、有兼容版本、界面未创建和专服场景；缺界面就不能加工，说明表现依赖越界。

## 迁移时对照执行顺序与副作用
线索：升级 降级 移植 映射 迁移 迁至 迁到 mapping port migration downgrade upgrade
判断：锁定获准的目标版本，按输入来源、执行顺序、状态归属和副作用对照新旧实现，再确定需要重写的调用或注入点。
依据：[原版 API 对照](../version-compatibility.md#api-lookup)指出 `LivingEntityRenderer#render` 迁往 26.4 要分开查状态提取与提交；[Carpet 液体规则](../community/mainline/rules-fluids.md)从 1.21.1 的实例 `canHoldFluid` 内 `blocksMotion()` 改到 26.4 的静态 `canHoldAnyFluid` 内 `is(TagKey)`，开关条件却未变。
边界：纯映射差异若已核实行为不变，沿用原语义；不要为单版本迁移引入多版本层。改动注入时触发目标分支检查是否命中；涉及存档兼容时加载旧存档副本核对数据。
验证：迁移昼夜触发的饰品，在相同旧数据副本上比较触发前、切换刻和下一刻；双发、晚一刻或关闭后仍生效都要回查执行点。

## 控制空闲开销之前先找唤醒来源
线索：性能 卡顿 轮询 调度 休眠 唤醒 延迟 热点 负载 tick TPS MSPT scheduler polling
判断：先测空闲成本和可接受的响应延迟；有可靠变化通知才停止轮询，否则保留有上限的退避并限制每轮工作量。
依据：[AE2 调度](../community/mainline/automation.md)的 `TickManagerService` 将 `IDLE` 留在队列，`SLEEP` 移出重排，`wakeDevice` 与 `alertDevice` 的到期时间不同；[Energized Power 电缆](../community/mainline/energized-power.md)由 `CableBlockEntity` 首次服务端更新和 `CableBlock` 邻居更新刷新局部连接，不持久化邻接对象。
边界：库存或天气可能在没有邻居事件时变化，须另查通知来源或保留轮询。连续物理模拟还要计入休眠期间经过的时间。
验证：换成群落授粉，在同样规模和预热下对比空闲、突发开花和重载后的服务端每刻耗时及首次响应；均值下降但整片漏唤醒或峰值集中的方案不通过。

## 缓存必须能解释命中和失效
线索：缓存 脏标记 缓存失效 旧值 内存 泄漏 cache invalidation listener
判断：先列出哪些输入能改变结果，再确定键、有效期、失效通知与解除监听的位置；无法覆盖失效来源时改为短期复用或按需重算。
依据：[Integrated Dynamics](../community/mainline/logic-miner.md) 的 `LazyExpression` 首次求值成功后挂输入监听，失效时删结果并解绑；[Cobblemon](../community/mainline/cobblemon.md) 的 `VaryingRenderableResolver` 用姿势与模型标识组合缓存，单换纹理不会产生新的姿势模型。
边界：键少了会串值，键多了会重复构造。同名资源可在重载时被替换，重载后须核对缓存对象是否仍有效；廉价的一次性计算无需缓存。
验证：换成地形着色，保持坐标不变切换维度，再同名重载调色表；对照无缓存值和监听数量。旧色残留、跨世界串值或重载后监听累增都指向生命周期错误。

## 从交付包倒查资源生成与打包
线索：构建 资源生成 源集 空目录 生成器 打包 数据生成 源码包 运行包 发行包 双包 同源构建 Gradle datagen provider jar assets
判断：从最终包应含的资源倒查任务、入口、侧别、生成器、输出目录和资源源集，定位首个缺失环节。交付包从同一完整快照重建，逐文件核对。
依据：[Fabric 接线](../frameworks/datagen.md#四条接线)由 `fabric-datagen` 入口创建 pack 并添加 provider；[NeoForge 接线](../frameworks/datagen.md#四条接线)在 1.21.1 用 `GatherDataEvent` 选择产物，26.4 已分客户端和服务端事件；[Vampirism 原件](../community/mainline/resource-diagnostics.md)的 `pack.mcmeta` 在构建替换前仍含变量。
边界：手写资源无需强加生成器，同路径只保留一个权威来源。用系统 `gradle tasks --all` 确认实际任务，未经授权不运行会启动客户端的生成任务。
验证：换成音乐唱片，核对生成目录、资源处理输出和包内事件定义及声音文件；若开发环境可用而包内缺失，先查源集，不先重写播放逻辑。

## 区分解码损坏与运行时选择错误
线索：资源加载 资源包 黑紫 紫黑 缺图 动画不播 语言文件 翻译 本地化 简体中文 错误日志 PNG CRC resolver localization
判断：先确认运行时选中的实际文件、资源包优先级和读取者，再分开检查文件完整性、解析约束、绑定条件与最终显示。
依据：[Spectrum 纹理诊断](../community/mainline/resource-diagnostics.md)中 `slate_noxshroom_type_1_e.png` 跳过损坏的 iCCP 块后可恢复像素，颜色和游戏加载仍待核验；[Cobblemon](../community/mainline/cobblemon.md) 的模型文件后缀与 GeckoLib 相似，实际由 `PokemonRenderer` 通过 `VaryingModelRepository` 选择姿势与模型。
边界：宽松解析只用于隔离副本诊断，禁止覆盖原件。文件未被选中时先查引用；已选中时用目标程序的读取路径验证解码结果。
验证：换成粒子图集，分别提供可解码但未引用的图和被引用的损坏图；若二者诊断完全相同，说明没有区分绑定失败与解码失败。

## 用跨阶段读回验证真正生效
线索：验证 测试 回归 状态丢失 同步 存档 重启 读档 调试 夹具 读空 测试助手 persistence sync regression GameTest
判断：先核对触发前提和测量工具。沿写入、当前实例读取、观察者接收、重新创建后读取分段取证，依据状态的约定寿命判断哪一步最先偏离。跨刻复查区块和实际追踪对象。
依据：[Carpet](../community/mainline/rules-fluids.md) 的普通设置只改当前值，`setDefault` 另写配置且写入失败只记日志；[Theurgy 蒸馏器](../community/mainline/magic.md)的 `DistillerBlockEntity` 更新包读写 `isProcessing`，热量、储物和加工对象各自存档，恢复进度查加工对象。
边界：临时表现按约定寿命决定是否持久化。用单元测试核对计算，用隔离服务端核对状态变化；涉及真实网络、客户端画面或重启恢复时，分别检查接收结果、实际画面或重启后的读值。无权限时保留待验项。
验证：换成多人探索记录，首次解锁后检查本人、晚加入者和隔离存档重开结果；永久标记丢失或一次性庆祝反复播放，都说明快照与瞬时事件混淆。

## 模组测试端的准备与核验
线索：测试端 离屏客户端 客户端验收 客户端实测 启动客户端 客户端测试 实机验收 request_mod readytorun autoinstallrunclient minecraftmcpbackground
判断：先读启动客户端流程，优先复用同项目已载入本次改动的实例；未指定、确认离线且未在启动才预览。未就绪时在授权内恢复并复检，就绪后按计划只启动一次，新开优先离屏。
依据：[启动测试端](../agent-client.md#启动测试端)、[启动客户端](../minecraft-mcp-recovery.md#启动客户端)。
边界：仅咨询不启动。首次受管安装授权不含升级、维护外部服务或接管真人。
验证：握手后核对实际模组版本和权限；离屏要确认后台运行且窗口不可见。走真实触发路径，核对预期行为并留证。

## 动画播完后谁持有最终姿态
线索：动画控制器 最后一帧 播完 保持姿态 循环播放 动画重播 过渡结束 geckolib animationcontroller
判断：区分片段结束、过渡结束和业务状态退出。需要持续姿态时确认实例播放历史、片段保持方式和下一段对同一骨骼的写入。
依据：[GeckoLib 播放链](../community/geckolib/animation.md)区分实例缓存、队列和时间线；[Theurgy](../community/geckolib/theurgy.md#从加工状态到下一段动画)按实际状态交接片段。
边界：瞬时事件不应每帧重置；不同库版本的时间单位、保持和停止语义要分别核实。
验证：对照末帧、下一帧和等待后的姿态，再次进入和中途退出时分别检查重播与复位。

## 分离几何遮挡与透明混合
线索：渲染顺序 半透明 深度测试 深度写入 透明排序 渲染层 混合顺序 深度缓冲
判断：沿绘制顺序核对目标缓冲、深度比较与写入、混合方式。先隔离同一几何在不透明和半透明路径上的差异，再改排序或材质。
依据：[原版渲染](../atlas-guides/render.md)区分批次和提交职责；[世界锚定与观察者反馈](../vfx-review.md#世界锚定与观察者反馈)要求改变相机和遮挡分别验证。
边界：穿透提示和世界几何分别按各自的遮挡要求设置深度行为。禁止为修复局部错误全局关闭深度测试。
验证：从两侧改变观察距离并交替放入不透明与透明遮挡物，区分位置偏移、错误遮挡和颜色叠加。

## 配置的作用范围和生效时机
线索：配置 配置文件 配置同步 世界配置 热更新 config configuration toml
判断：先确定谁拥有值、作用于哪些世界或用户、何时重新读取。把默认值、磁盘值和本次运行值分开；影响玩法的规则由权威端确认。
依据：[Carpet](../community/mainline/rules-fluids.md)区分当次变更与写入默认值；[Combat Roll](../community/handbook/combat-roll.md)区分服务端同步与本地设置。
边界：个人显示偏好不应写入共享世界。若只在启动时读入配置，改动须等对应程序重新启动后才生效。
验证：改变配置后分别重连、重开世界、换世界，对照文件值、运行值和实际行为。

## 服务端裁定与客户端表现的分界
线索：服务端 服务器 客户端 专服 单机 多人 联机 server client dedicated multiplayer
判断：沿输入、资格检查、状态提交和展示找每一步的执行端。服务端收到请求后重验资格并结算；客户端展示已广播的结果，不重复结算。
依据：[网络指南](../atlas-guides/system.md)要求执行前重验；[渲染与声音](../atlas-guides/render.md)区分服务端广播和本地播放。
边界：纯表现无需制造网络往返；专服类加载错误先查公共入口引用，不靠运行时分支掩盖依赖。
验证：对照发起者、另一个观察者与服务端实际状态，分别试成功、拒绝和重新加入。

## 公共逻辑与平台入口分工
线索：架构 职责 重构 多加载器 公共逻辑 模块划分 跨加载器 architecture refactor architectury
判断：先追实际调用者、状态寿命和平台差异。让公共层表达相同的规则，把注册时机、侧别与依赖差异留在需要它们的边界。
依据：[项目范围](../agent-development.md#project-nature-and-architecture-scope-gate)按责任决定隔离；[数据生成](../frameworks/datagen.md#四条接线)展示同一目标的入口差异。
边界：没有真实差异时不为假想扩展增加中间层；共享签名不得依赖旧平台类型。
验证：分别从每个受支持的入口运行同一组行为检查，再确认缺少另一平台依赖时仍可加载。

## 按注册表和键定位条目来源
线索：注册 注册表 注册事件 注册名 重复注册 原版方块 原版物品 原版对象 创造栏 旧键迁移 registry register deferredregister deferredholder registries
判断：核对注册表、命名空间和路径。所需即原版对象时直接引用，不重复注册或默认加进模组栏。沿声明、事件和实际填充追到每个写入者，查重复提供或挂接。
依据：[内容指南](../atlas-guides/content.md)区分键、持有者和注册值；[创造栏接入](../agent-development.md#mandatory-creative-inventory-inclusion)要求追到实际填充位置。
边界：不同表可用同名键。同纹异形保留造型；明确独立共存的内容按新增处理。除非用户明确排除，新增物品和方块都须接入模组对应创造栏的填充回调。
验证：检查实际运行侧和目标表中的条目，按相同入口重新启动验证只注册一次；涉及展示时另查创造栏。

## 容器界面中的玩家物品栏
线索：玩家背包 玩家物品栏 物品栏 快捷栏 热栏 playerinventory hotbar 玩家的背包 背包区 背包槽 玩家库存
判断：容器 UI 中玩家区必须保留原版。优先把当前资源包解析的对应原版背景与功能区组合，不能只复用槽内物品。确实无法稳妥组合才说明原因，按原版样式还原受阻部分。
依据：[容器界面](../agent-art.md#容器界面)按槽位归属划分；[原版绘制路径](../atlas-guides/render.md)区分箱子下段与个人背包的资源来源。
边界：仅限实际玩家库存区域，不限制配方预览或机器主题。仿制默认外观时要另查背景能否随资源包切换。
验证：对照原版空槽、快捷栏和悬停命中，切换确实替换目标背景的包，核对实际绑定的资源与换包前后的画面。
