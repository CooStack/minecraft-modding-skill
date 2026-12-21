# 玩法、状态与交付

## 不可拆分的交换何时成交
线索：交易 交换 付款 扣费 购买 确认 回滚 补偿 事务 trade transaction rollback
判断：当付款和交付必须同时成立时，把预览当报价，提交时在服务端重验归属和容量，再用覆盖双方的事务或可恢复的暂存完成交换。
依据：[Cobblemon](../community/handbook/cobblemon.md) 的 `TradeManager.kt:74,101` 在交换前重查双方队伍，单边取出失败会尝试还原另一边；[现代工业化](../community/mainline/modern-industrialization.md) 的 `SteamHeaterComponent:117–149` 关闭未提交的子事务撤回试插，根事务不自动保护外部变量。
边界：独立选项允许部分成功时应逐项反馈，不要强行全撤；补偿自身可能失败时保留可追查的待返还记录。
验证：让两人同时用不同材料认领最后一个研究名额；交换确认顺序，再撤掉一方材料。最多一笔成交，失败者既不扣料也不解锁，重试不能再次领奖。

## 部分接收后谁保管余量
线索：物流 传输 管道 过滤 漏斗 限额 余量 满仓 堵塞 堆叠 库存 存储 insert remainder inventory storage hopper
判断：把发现、筛选、尝试接收和实际到货分开计数，按原量减实收量保留来源余量，明确中途存货由谁接管。
依据：[Ender IO](../community/mainline/automation.md) 真空箱到达后才处理，插入余量针对过滤后的候选；[农夫乐事](../community/mainline/farmers-delight.md) 的 `CookingPotBlockEntity` 分开保存餐食与可提取输出；[原版物品栈](../atlas-guides/content.md) 的 `copyWithCount` 不扣原栈，`split` 才转移数量。
边界：按整组交付时，剩余容量装不下整组就拒绝本单。存在换算、损耗或副产物时按各自单位对账，不直接相减。
验证：把 16 点可分配经验转入限收 4 点、仅余 2 点空间的容器，应存入 2、保留 14；堵塞再放开，检查未入选的 12 点是否被吞或重复计入。

## 交互接管、结算与反馈分开判断
线索：交互 右键 失败 取消 提示 动作结果 成功 条件 奖励 interaction result success pass
判断：用交互返回值控制后续处理器能否继续；按玩法实际生效的结果决定奖励和扣费，并向玩家反馈成功或失败原因。
依据：[Enderscape](../community/mainline/realms.md) 的 `LodestoneTeleportationCheck` 失败处理可返回 `SUCCESS_SERVER`，须另查落点；[Occultism](../community/mainline/magic.md) 的 `BeaverFamiliarEntity:125–144` 在领取冷却期间仍接管点击，否则可能切换坐姿。
边界：根本不属于本功能的操作要放行；已识别但暂不可用时可拦截并说明缺项。若玩法明确按尝试计费，提示和账目必须与成功奖励分开。
验证：让玩家在缺少授权印章时对档案柜申请借阅。应提示缺项且不发书、不涨进度；换成不相关工具，原本的方块操作仍应生效。

## 读档后引用何时重新有效
线索：生命周期 持久化 保存 读档 卸载 区块卸载 目标失效 配方消失 UUID persistence lifecycle
判断：保存可重建的标识、进度和已付成本，载入后在正确世界重新解析；区分暂未加载、确认消失及已被同位置新对象替换。
依据：[突变怪物](../community/mainline/villagers-mutants.md) 的 `SkullSpirit:91–100,185–205` 保存目标 UUID 并在加载后寻找存活目标；[现代工业化](../community/mainline/modern-industrialization.md) 的 `CrafterComponent:516–542` 延迟按配方 ID 恢复，找不到配方时会清理进度，是否退料须另查库存变化。
边界：只在当前会话有效的光标和候选列表应重建。目标暂缺可等待重试，永久失效则按预定规则取消、返还或迁移，不无限占用资源。
验证：让信使携带包裹跨区块，先载入信使再载入收件人；另测地址相同但住户已换。前者应能续送，后者不得向新住户交付原收件人的私人物品。

## 多人协作由谁结算一次
线索：多人 协作 竞争 救援 贡献 共享奖励 同刻 超时 离线 重入 multiplayer completion race
判断：按一次目标任务记录终局，按玩家分别记录贡献，服务端在唯一的状态转换处裁定完成、超时与取消的优先顺序。
依据：[PlayerRevive](../community/mainline/player-states.md) 的 `Bleeding:48–68` 同刻达标和耗尽时先复苏，`ReviveEventServer:89–125` 单独维护帮助关系；[Bending](../community/mainline/magic.md) 的 `Cooldown` 按用户与能力判等，可用于个人去重。共享结算须另按任务去重。
边界：个人成就可以按有效参与者分别授予。若任务允许重复，下一轮要有新身份，不能让上一轮迟到的回调完成新任务。
验证：双人同时修好一座桥，在最后一刻交换提交次序并让一人断线。桥只落成一次，参与记录按规则保留；开启第二轮，旧回调不得重复扣料或发奖。

## 接入时同步现状还是重播事件
线索：同步 迟加入 重连 联机 广播 跟踪 状态快照 丢事件 重复触发 不刷新 发包 payload sync snapshot tracking broadcast
判断：晚到者需要知道现在是什么状态时发送当前快照，必须逐次结算的变化由权威端单独记录，瞬时表现不从旧快照重新触发。
依据：[PolyFactory](../community/mainline/automation.md) 的 `pushDataUpdate` 可让即时接收者看到多次写入而普通接收者只见末值，`merge` 还可重投；[Neo Origins](../community/mainline/magic-powers.md) 登录时 `syncToPlayer` 下发当前能力集合，`ClientActivePowers` 用它整体替换旧集合。
边界：需要按顺序复盘的历史不能压成最终值，应保存序号和必要事件；纯本地装饰不必持久化。
验证：让演奏厅在同一刻换两次乐段，观众离场再返回。观众应获当前乐段与位置，不补播开场音；若票数随重连上涨，说明把状态重放当成了新消费。

## 倒计时结束是否允许执行
线索：计时 冷却 暂停 到期 续期 倒计时 断线 孵化 timer cooldown expiry
判断：先决定时间按世界进度还是有效工作刻流逝，再把到期与执行资格拆开，分别规定离线、暂停和重复触发的处理。
依据：[Minecraft Comes Alive Reborn](../community/mainline/villagers-mutants.md) 的 `VillagerEntityMCA:1653–1662` 在交易时暂停离开倒计时；[Bending](../community/mainline/magic.md) 的 `TemporalManager:77–83,109–112` 对已登记键不续期，毫秒转换与直接传刻的非正值行为不同。
边界：绝对截止的限时活动应比较约定时钟的截止点；只在受热时推进的工艺不能按离线时间补齐。到期阻塞时须明确是保留就绪还是作废。
验证：让温室作物在光照不足时暂停，成熟时堵住收集槽，重载后恢复光照并清空槽。暗处不得补长，成熟果实不应消失，也不能逐刻重复成熟。

## 空间候选如何变成可达目标
线索：寻路 传送 世界生成 范围 坐标 多目标 选址 最近 距离 候选 搜索 target placement distance
判断：先按世界和可用区域限制候选，再按真实资格、可达性和优先级选取，明确首选失效后是换目标、等待还是拒绝。
依据：[Roguelike Dungeons](../community/mainline/roguelikedungeons.md) 的 `DungeonPlacement:16–69` 取遍历首个村庄候选，若要求最近或失败后继续尝试，须另查距离排序和重试分支；[暮色森林](../community/mainline/forest-aether.md) 的 `TFPortalBlock:284–295` 先换算并裁剪位置，`TFTeleporter:53–85` 再找已有门或尝试新落点。
边界：玩家明确绑定的唯一目的地不可悄悄替换。需要稳定选择时，显式规定候选顺序和同优先级的取舍规则。
验证：让采集生物在墙后近果、可达远果和同坐标异维度果实间选择，调换创建顺序后再移走远果。应先取可达者，随后等待或改道，不得隔墙采收或跨世界误选。

## 加工中断后能否沿用旧进度
线索：机器 加工 加工进度 停机 停工 换料 工位 自动化 machine machines furnace
判断：分开判断本轮能否推进、旧进度是否仍属于当前输入、产出能否提交。恢复时重验配方和输出容量，再一次性结算。
依据：[粉碎机](../community/mainline/energized-power.md)断电、堵塞和换料走不同分支；[方块实体](../atlas-guides/world.md)把结算、标脏和通知分开。
边界：按工艺契约决定保留还是清零。进度以服务端的加工记录为准，外观和动画据此更新。
验证：在临近完成时分别中断、换料、堵住输出，再恢复并重载，核对消耗、进度和产出次数。

## 能量容量与吞吐额度分开算
线索：能量 供电 电量 充电 断电 有电 没电 能源 储能 限流 fe energy
判断：先确定额度属于端口、设备还是整网，明确结算周期。容量限制余额，速率限制周期内实际收发总量。共享额度不能由每个调用者各领一份。
依据：[Energized Power](../community/mainline/energized-power.md)分别限制储量、收电和加工消耗；[自动化接口](../community/mainline/automation.md)区分传输尝试和实际接收。
边界：单向、双向和有损传输分别定义扣减与返还，模拟查询不应消耗额度。
验证：对比单端和多端并发、目标接近满载、跨周期重试，核对两端余额与累计实收。

## 界面展示和实际操作由谁确认
线索：菜单 界面 面板 进度条 槽位 快速移动 gui menu screen slot quickmovestack abstractcontainermenu
判断：先追显示值的来源和接收者，再核对操作请求与服务端结果。有槽位时另查两端顺序、索引区间和实收量。
依据：[内容指南](../atlas-guides/content.md)区分菜单槽和容器编号；[系统指南](../atlas-guides/system.md)将请求、执行资格与结果通知拆开。
边界：纯排版无需服务端往返。
验证：多人同时观察、重连；转移时试满仓和部分接收，核对总数。

## 区分方块定义、放置状态与位置数据
线索：方块 方块实体 放置 朝向 方块状态 邻居更新 block blockstate blockentity blockitem
判断：共享定义不存单个位置的值。离散状态查放置、旋转和更新；库存或进度另查位置实例。
依据：[世界指南](../atlas-guides/world.md)拆分放置属性与位置实例；[Energized Power](../community/mainline/energized-power.md)按机器朝向解析端口，由工位持有进度。
边界：标脏后，若观察者需要新状态，还须触发相应的更新通知。
验证：并排放两份，只改一份，重进再查朝向、邻居响应与数据。

## 物品定义与每一叠的状态
线索：物品 物品组件 使用次数 耐久 物品栈 组件 item itemstack datacomponenttype
判断：共享物品定义只放共同规则。每叠变化的次数、模式或内容由该叠携带，先规定分拆、合并和复制时哪些值必须保留。
依据：[内容指南](../atlas-guides/content.md)区分默认组件和栈差量；[加工联动](../community/integrations.md#加工前后的物品数据)单独处理输入组件的继承。
边界：若状态属于玩家或世界，不能仅挂在手中物品；纯外观制作不需要新增数据。
验证：用两叠同类物品交替操作，检查互不串值，再核对分拆、转移和读档后的实际值。

## 配方预览不得提前结算
线索：配方 合成表 合成 无序配方 原料 余物 recipe recipes recipeserializer crafting
判断：用当前输入匹配，生成独立预览。只有真实取走或工序完成时才复核输入与容量，扣料并处理容器余物。
依据：[原版配方](../atlas-guides/content.md)区分匹配、组装和结果槽；[机器配方](../community/mainline/energized-power.md)在工位完成时重验。
边界：不同工序可约定预扣，但必须定义撤销；不能同时套用两条扣料路径。
验证：重复预览、换料、连续取出和背包满时，对账所有输入、输出及余物。

## 标签筛选成员，使用处检查运行条件
线索：标签 物品标签 方块标签 标签键 tag tags tagkey
判断：先看读取者查哪个注册表的哪组成员。可扩展集合交给对应标签，个体状态、组件和实时条件仍在使用处判断。
依据：[内容指南](../atlas-guides/content.md)区分注册表键与持有者；[Toil and Trouble](../community/handbook/toil-and-trouble.md)用方块标签识别热源但不检查点燃属性。
边界：同名方块与物品分属两张注册表，分别查成员资格；固定唯一身份不必改成开放集合。
验证：通过数据包加入新成员并重载，分别试成员、非成员和同一成员的不同状态。

## 状态效果的覆盖与恢复
线索：状态效果 药水 药效 增益 减益 效果等级 状态效应 mobeffect mobeffectinstance potion buff debuff
判断：分开追踪施加资格、每个目标的持续时间和等级、同类覆盖以及移除后的恢复。先区分没施加、被覆盖与仅显示未刷新。
依据：[实体指南](../atlas-guides/entity.md)说明效果实例和隐藏链；[Embers and Icicles](../community/handbook/embers-and-icicles.md)区分冻结条件和表现。
边界：查目标的状态实例确认效果，再核对粒子、着色和命中特效；自定义叠加机制另按其契约计算。
验证：交换长弱和短强效果的施加顺序，分别自然到期和主动移除，对照实际属性和界面。

## 生物选择目标与执行寻路分开
线索：生物 寻路 导航 仇恨 躲避 跟随 跟着 宠物 生物行为 goal pathfinding brain navigation mob
判断：先核对谁能被选中、动作是否有调度权，再看路线是否存在、何时需要重算。被打断时只释放本任务占用的控制和临时状态。
依据：[原版实体](../atlas-guides/entity.md)区分任务争用、资格判断与导航；[村民和突变生物](../community/mainline/villagers-mutants.md)提供实体身份和状态变化的对照。
边界：按持久标识在当前世界查找可用实例；跟随对象和攻击目标分别按各自的资格条件选择。
验证：改变目标位置、可达性与任务优先级，再让目标离开和回来，核对停走、重试和恢复。

## 跨区块操作恢复时重验对象身份
线索：区块 区块边界 区块卸载 区块加载 chunk chunks
判断：区分位置是否有效、所在区块是否已加载、目标是否仍是原实例。暂停跨界操作时保留可重验的信息，恢复后再解析引用。
依据：[世界指南](../atlas-guides/world.md)区分安全读取与加载；[自动化网络](../community/mainline/energized-power.md)按邻居变化刷新局部连接。
边界：区块暂时不可用时延后核实对象是否仍存在，不应为了查询无条件加载周边区块。
验证：让两端交错卸载和恢复，在离开期间替换一端，再查旧连接和在途数据。

## 战利品抽取与实际交付分开
线索：掉落 战利品 掉落表 战利品表 抽取概率 宝箱奖励 loot loottable lootmodifier
判断：先核对目标表和触发上下文，区分追加独立池与改变原池权重，再查条件、抽取次数和容器可用空间。
依据：[内容指南](../atlas-guides/content.md)区分生成结果和填充容器；[冰屋奖励](../community/handbook/embers-and-icicles.md)把附加唱片池与结构替换分开。
边界：每次抽取按本池有效候选的相对权重选择。已有填充流程不要再独立抽一次。
验证：先用必出和不出两端确认触发，再比较空箱、满箱和非目标表，分别记录抽中与实际收到。

## 命令的可见性与执行权限
线索：命令 指令 命令权限 命令树 command commands brigadier dispatcher
判断：分开查询和修改分支。按执行来源检查各分支权限，在执行点重验参数、目标和当前状态，再返回真实结果。
依据：[系统指南](../atlas-guides/system.md)区分根节点与子命令权限；[PlayerRevive](../community/handbook/playerrevive.md)分别检查管理权限与目标状态。
边界：即使隐藏了命令建议，直接输入时仍须校验权限。控制台等非玩家来源可能没有玩家实例。
验证：用有权和无权来源分别试查询与修改，拒绝后回读原状态，成功后再核对通知范围。
