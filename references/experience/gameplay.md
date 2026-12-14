# 玩法、状态与交付

## 不可拆分的交换何时成交
线索：交易 交换 付款 扣费 购买 确认 回滚 补偿 事务 trade transaction rollback
判断：当付款和交付必须同时成立时，把预览当报价，提交时在服务端重验归属和容量，再用覆盖双方的事务或可恢复的暂存完成交换。
依据：[Cobblemon](../community/handbook/cobblemon.md) 的 `TradeManager.kt:74,101` 在交换前重查双方队伍，单边取出失败会尝试还原另一边；[现代工业化](../community/mainline/modern-industrialization.md) 的 `SteamHeaterComponent:117–149` 关闭未提交的子事务撤回试插，根事务不自动保护外部变量。
边界：独立选项允许部分成功时应逐项反馈，不要强行全撤；补偿自身可能失败时保留可追查的待返还记录。
验证：让两人同时用不同材料认领最后一个研究名额；交换确认顺序，再撤掉一方材料。最多一笔成交，失败者既不扣料也不解锁，重试不能再次领奖。

## 部分接收后谁保管余量
线索：物流 传输 管道 过滤 漏斗 限额 余量 满仓 堵塞 堆叠 insert remainder inventory
判断：把发现、筛选、尝试接收和实际到货分开计数，按原量减实收量保留来源余量，明确中途存货由谁接管。
依据：[Ender IO](../community/mainline/automation.md) 真空箱到达后才处理，插入余量针对过滤后的候选；[农夫乐事](../community/mainline/farmers-delight.md) 的 `CookingPotBlockEntity` 分开保存餐食与可提取输出；[原版物品栈](../atlas-guides/content.md) 的 `copyWithCount` 不扣原栈，`split` 才转移数量。
边界：按整组交付时，部分容量只表示本次不能接单。存在换算、损耗或副产物时按各自单位对账，不直接相减。
验证：把 16 点可分配经验转入限收 4 点、仅余 2 点空间的容器，应存入 2、保留 14；堵塞再放开，检查未入选的 12 点是否被吞或重复计入。

## 交互被接管不等于目标达成
线索：交互 右键 失败 取消 提示 动作结果 成功 条件 奖励 interaction result success pass
判断：分别决定后续处理器能否继续、玩法是否真正生效、应给玩家什么反馈，奖励和扣费依赖真实结果而非笼统的成功返回值。
依据：[Enderscape](../community/mainline/realms.md) 的 `LodestoneTeleportationCheck` 失败处理可返回 `SUCCESS_SERVER`，须另查落点；[Occultism](../community/mainline/magic.md) 的 `BeaverFamiliarEntity:125–144` 在领取冷却期间仍接管点击，否则可能切换坐姿。
边界：根本不属于本功能的操作要放行；已识别但暂不可用时可拦截并说明缺项。若玩法明确按尝试计费，提示和账目必须与成功奖励分开。
验证：让玩家在缺少授权印章时对档案柜申请借阅。应提示缺项且不发书、不涨进度；换成不相关工具，原本的方块操作仍应生效。

## 读档后引用何时重新有效
线索：生命周期 持久化 保存 读档 重载 卸载 维度 目标失效 配方消失 UUID reload persistence lifecycle
判断：保存可重建的标识、进度和已付成本，载入后在正确世界重新解析；区分暂未加载、确认消失及已被同位置新对象替换。
依据：[突变怪物](../community/mainline/villagers-mutants.md) 的 `SkullSpirit:91–100,185–205` 保存目标 UUID 并在加载后寻找存活目标；[现代工业化](../community/mainline/modern-industrialization.md) 的 `CrafterComponent:516–542` 延迟按配方 ID 恢复，找不到配方时会清理进度，不能假设已退料。
边界：只在当前会话有效的光标和候选列表应重建。目标暂缺可等待重试，永久失效则按预定规则取消、返还或迁移，不无限占用资源。
验证：让信使携带包裹跨区块，先载入信使再载入收件人；另测地址相同但住户已换。前者应能续送，后者不能把私人物品交给新住户。

## 多人协作由谁结算一次
线索：多人 协作 竞争 救援 贡献 共享奖励 同刻 超时 离线 重入 multiplayer completion race
判断：按一次目标任务记录终局，按玩家分别记录贡献，服务端在唯一的状态转换处裁定完成、超时与取消的优先顺序。
依据：[PlayerRevive](../community/mainline/player-states.md) 的 `Bleeding:48–68` 同刻达标和耗尽时先复苏，`ReviveEventServer:89–125` 单独维护帮助关系；[Bending](../community/mainline/magic.md) 的 `Cooldown` 按用户与能力判等，说明个人去重键不能替代共享任务键。
边界：个人成就可以按有效参与者分别授予。若任务允许重复，下一轮要有新身份，不能让上一轮迟到的回调完成新任务。
验证：双人同时修好一座桥，在最后一刻交换提交次序并让一人断线。桥只落成一次，参与记录按规则保留；开启第二轮，旧回调不得重复扣料或发奖。

## 接入时同步现状还是重播事件
线索：同步 迟加入 重连 联机 广播 跟踪 状态快照 丢事件 重复触发 sync snapshot tracking event
判断：晚到者需要知道现在是什么状态时发送当前快照，必须逐次结算的变化由权威端单独记录，瞬时表现不从旧快照重新触发。
依据：[PolyFactory](../community/mainline/automation.md) 的 `pushDataUpdate` 可让即时接收者看到多次写入而普通接收者只见末值，`merge` 还可重投；[Neo Origins](../community/mainline/magic-powers.md) 登录时 `syncToPlayer` 下发当前能力集合，`ClientActivePowers` 整体替换而非逐项累加。
边界：需要按顺序复盘的历史不能压成最终值，应保存序号和必要事件；纯本地装饰不必持久化。
验证：让演奏厅在同一刻换两次乐段，观众离场再返回。观众应获当前乐段与位置，不补播开场音；若票数随重连上涨，说明把状态重放当成了新消费。

## 倒计时结束是否允许执行
线索：计时 冷却 暂停 进度 到期 续期 倒计时 断线 孵化 timer cooldown tick expiry
判断：先决定时间按世界进度还是有效工作刻流逝，再把到期与执行资格拆开，分别规定离线、暂停和重复触发的处理。
依据：[Minecraft Comes Alive Reborn](../community/mainline/villagers-mutants.md) 的 `VillagerEntityMCA:1653–1662` 在交易时暂停离开倒计时；[Bending](../community/mainline/magic.md) 的 `TemporalManager:77–83,109–112` 对已登记键不续期，毫秒转换与直接传刻的非正值行为不同。
边界：绝对截止的限时活动应比较约定时钟的截止点；只在受热时推进的工艺不能按离线时间补齐。到期阻塞时须明确是保留就绪还是作废。
验证：让温室作物在光照不足时暂停，成熟时堵住收集槽，重载后恢复光照并清空槽。暗处不得补长，成熟果实不应消失，也不能逐刻重复成熟。

## 空间候选如何变成可达目标
线索：寻路 传送 世界生成 范围 坐标 多目标 选址 最近 距离 朝向 候选 搜索 target placement distance
判断：先按世界和可用区域限制候选，再按真实资格、可达性和优先级选取，明确首选失效后是换目标、等待还是拒绝。
依据：[Roguelike Dungeons](../community/mainline/roguelikedungeons.md) 的 `DungeonPlacement:16–69` 取遍历首个村庄候选，并不保证最近或继续尝试；[暮色森林](../community/mainline/forest-aether.md) 的 `TFPortalBlock:284–295` 先换算并裁剪位置，`TFTeleporter:53–85` 再找已有门或尝试新落点。
边界：玩家明确绑定的唯一目的地不可悄悄替换。若规则要求稳定的顺序选择，就用明确顺序而非集合碰巧返回的第一项。
验证：让采集生物在墙后近果、可达远果和同坐标异维度果实间选择，调换创建顺序后再移走远果。应先取可达者，随后等待或改道，不得隔墙采收或跨世界误选。
