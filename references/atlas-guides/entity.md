# 实体开发：从生成到行为、同步与重生

适用 [1.21.1 Atlas](../minecraft-1.21.1/atlas/index.md) 与 [26.4 Atlas](../minecraft-26.4/atlas/index.md)。下文 `类名:旧行号 / 新行号` 指两版源码 ZIP 内的 Java 行号，顺序固定为 **1.21.1 / 26.4**。两包 SHA-256 均与各自 Atlas 的 `meta` 一致。旧版按 Atlas 使用的 NeoForm `patch_133cfee1…` 定位；旧知识库清单中的 `patch_7acf0511…` 来自另一份补丁包。新版为反编译结果；覆写、注入前用项目映射核对实际描述符。注册时机由项目加载器决定。

## 先选职责

| 要做什么 | 从哪里开始 | 不要混淆 |
|---|---|---|
| 有位置、碰撞、生命周期的对象 | `Entity`；需要生命、属性或效果时看 `LivingEntity` | `EntityType` 定义类型并创建实例，位置等运行状态由实例持有 |
| 自主行动的生物 | `Mob` 的选择器、导航和控制器；普通寻路生物可从 `PathfinderMob` 找范例 | 目标选择、求路、执行移动是三件事 |
| 跟随、停留、回家 | 已有 Goal 的实体用 `Goal`；已有 Brain 的实体先找 `WALK_TARGET` 消费者 | 两套调度都写同一导航会互相覆盖 |
| 客户端显示姿态、重进仍保留模式 | `SynchedEntityData` 加独立存档钩子 | 同步给观察者、读写存档、重生时复制到新实例分别处理 |
| 玩家权限和个人状态 | `ServerPlayer`、`Abilities`、`restoreFrom` | 客户端显示、服务器权限、重生继承分开设计 |
| 临时数值、持续状态 | 纯数值选 `AttributeInstance`；有时长、等级和刷新规则选 `MobEffectInstance` | 同一加成不要同时手动挂修饰符又由效果施加 |

## 1. 创建一只带初始配置的生物

先决定谁负责加入世界。以下三个入口**只选一条**，都要处理创建失败。生产逻辑放在服务端；客户端只接收跟踪结果。

| 入口 | 已完成的工作 | 调用方还要做什么 |
|---|---|---|
| `EntityType.spawn(ServerLevel, BlockPos, 原因)` | 调用带位置的创建逻辑，成功后调用 `addFreshEntityWithPassengers` | 不再加入世界，不重复 `finalizeSpawn`；需要配置时选带回调重载 |
| 带服务端、配置回调、位置、原因及两个布尔参数的 `create` | 计算位置及朝向，若是 `Mob` 则 `finalizeSpawn`，再执行配置回调 | 核对位置、碰撞及业务条件，决定是否加入；回调不能改变已经执行的初始化分支 |
| 基础 `create` | 创建实例，不走上述定位和入世流程 | 自行定位；按生成语义决定是否初始化，最后加入。加载存档不要再随机初始化 |

1.21.1 的基础入口是 `create(Level)`，位置重载使用 `MobSpawnType` 和 `Consumer<T>`；26.4 的基础入口有 `create(Level, EntitySpawnReason)`、`create(Level, EntitySpawnRequest)`，位置重载使用 `EntitySpawnReason`，配置在 `postSpawnConfig.apply` 执行。不要机械替换枚举后照搬旧重载。查 `EntityType:922 / 160`、`937 / 183`、`1060 / 306`。

**能手动生成，却从不自然出现**：沿 `NaturalSpawner` 逐层验证，不要只改 `finalizeSpawn`。

1. 确认当前群系或结构的候选列表含该类型，分类、群组数量、生成上限、玩家距离允许进入候选阶段。进入抽选时，按候选列表中的相对权重选择类型。
2. 检查 `SpawnPlacements.isSpawnPositionOk` 的放置条件，再查 `SpawnPlacements.checkSpawnRules` 的类型谓词；还要有容纳实体尺寸的空间。此时还没进入实例初始化。
3. 实例定位后仍有 `mob.checkSpawnRules` 与 `mob.checkSpawnObstruction`。前者是生物自身条件，后者查空间阻挡。区块生成分支与日常自然刷新原因分别是 `CHUNK_GENERATION` 和 `NATURAL`，别只放行一个。
4. 同组个体之间传递 `finalizeSpawn` 返回的 `SpawnGroupData`，之后才加入世界。覆写时保留父类需要的初始化和组数据，群组状态限本组使用，禁止存入类型单例。

定位：`NaturalSpawner:249 / 259`（类型规则）、`275 / 283`（实例检查）、`195 / 203`（群组）、`397 / 404`（区块生成）。

## 2. 做一个会跟随、能被打断的 Goal

`Mob.serverAiStep` 是 `final`。完整调度轮先运行 `targetSelector`，再运行 `goalSelector`，随后 `navigation.tick()`、`customServerAiStep`、移动、视线和跳跃控制器。另一些轮只对两个选择器调用 `tickRunningGoals(false)`，跳过新任务选择。自定义钩子在旧版无参，新版接收 `ServerLevel`。查 `Mob:730 / 729`、`775 / 772`。

1. 在 `registerGoals` 接入。选敌才需要 `targetSelector`；跟随主人直接解析主人，不要为借用导航把主人写成攻击目标。`goalSelector.addGoal` 的优先级数值越小越优先；占用 `Goal.Flag.MOVE`，确实控制视线时才加 `LOOK`。
2. `canUse` 检查目标仍有效、同世界、未停留且超过启动距离。只缓存本次候选；不要在资格检查时扣资源或修改全局模式。`start` 才提交路线。
3. `canContinueToUse` 用更小的停止距离，避免临界位置反复启停。比较 `distanceToSqr` 时阈值也要平方。`tick` 更新视线，只在目标明显移动、路线失效或重试到期时重新求路。
4. `stop` 清除本任务缓存、撤销临时设置并停止自己占用的导航。不要清掉新目标或其他任务拥有的状态。若需要每游戏刻推进，核对 `requiresUpdateEveryTick`；Goal 回调间隔可能跨越多个游戏刻，精确超时可用游戏时间差。

**排错顺序**：`GoalSelector` 先停止标志被禁用或不再满足继续条件的任务，再检查候选的每个标志是否都能替换当前持有者，最后才测试 `canUse`。候选要抢占已有任务的标志，须有更高优先级，且旧任务允许中断。若 `canUse` 根本没进，先查冲突和调度轮，不要放宽距离。见 `GoalSelector:66 / 58`、`WrappedGoal.canBeReplacedBy`。

## 3. 给 Brain 生物添加短期意图

例：发现兴趣点后走过去，过期后不再追。先找具体生物推进 `Brain.tick` 以及选择活动的地方，确认该活动包含相应行为。`Brain` 一轮先清理过期记忆，再运行传感器、启动尚未运行的行为、推进运行中的行为。刚写入的记忆可能在同轮被消费；另一个传感器也可能覆盖它。见 `Brain:403 / 392`。

- **感知**：传感器负责筛选候选并写记忆。先确认 `MemoryModuleType` 已在该脑中登记；已登记但没有值与没有登记不同。`setMemoryWithExpiry` 适合短期意图，`eraseMemory` 明确撤销。26.4 `Brain:190` 的写入先找 `MemorySlot`，缺槽不写入，空集合会清空槽，不能用空列表表示“值存在”。
- **决策**：检查当前活动及行为要求的 `VALUE_PRESENT`、`VALUE_ABSENT`、`REGISTERED`。将目的地、速度倍率和允许接近距离组成 `WalkTarget`，写入 `MemoryModuleType.WALK_TARGET`。只有记忆没有行为时不会移动。
- **执行**：`MoveToTargetSink` 从记忆读出目标，生成路径，调用导航并维护 `PATH` 和 `CANT_REACH_WALK_TARGET_SINCE`。后者记录无法到达的起始时间，可与当前游戏时间比较。查 `MoveToTargetSink:124 / 121`。若意图一写就消失，查是否已满足接近距离、计算失败或行为停止；不要每刻强塞记忆来掩盖原因。

## 4. 分辨没路、半路和已经到达

| 观测 | 含义与处理 |
|---|---|
| `getNavigation().createPath(...)` 返回空 | 本次无路线。检查导航介质、当前能否更新路径、目标点与可站立空间；延时重试或换候选 |
| 路径非空但 `Path.canReach()` 为假 | 可能只是逼近目标的部分路线。必须抵达才交互的任务应拒绝或换点；允许逼近的任务可走完再判距离 |
| `moveTo(path, speedModifier)` 为真 | 导航已接受路线，控制器使用 `speedModifier` 作为速度倍率。是否抵达要看实际位置与目标的距离 |
| `isDone()` 为真 | 路径为空或节点已走完；被 `stop()` 清掉也成立。另判实体与目标距离、目标有效性及业务所需视线 |
| 路径存在但位置不变 | 查看 `isStuck()`；即使为假，也要检查下一节点、碰撞箱、门和落差、移动属性、控制器是否被另一任务改写 |

`PathNavigation` 负责跟随节点并向 `MoveControl.setWantedPosition` 发指令；需要绕障时先求路，再让控制器逐段移动。两版均有坐标加 `reachRange` 重载；26.4 另有 `moveTo(Entity, int, double)`，速度倍率传给末尾的 `double`。查 `PathNavigation:157 / 175`、`221 / 243`、`320 / 359`。移动目标需要重新评估，不应在每刻无条件重建路径。

## 5. 同步一个“停留模式”，同时让它能存档

1. 在自有实体类上用 `SynchedEntityData.defineId` 配合匹配的 `EntityDataSerializer` 定义共享 `EntityDataAccessor`。不要往别人的实体类插槽。两端必须按相同顺序、类型和默认值建表。
2. `defineSynchedData(SynchedEntityData.Builder)` 在 `Entity` 构造期间调用，子类普通字段可能还未初始化。继承 `Mob` 等已有实现时先调父实现再 `define`；直接继承抽象 `Entity` 时没有父方法体可调。见 `Entity:263 / 326`、`Mob:257 / 286`。
3. 服务端校验交互者、所有权及距离，再用 `entityData.set` 更新。AI 读同一状态并停止跟随，客户端读它决定表现。可变对象应复制修改后再提交，原地改同一引用可能无法触发差异检测。`onSyncedDataUpdated` 适合刷新派生缓存；客户端一次性反馈要另行判断执行侧和触发时机。
4. 新观察者依赖 `getNonDefaultValues`；已有观察者接收 `packDirty` 的增量。恢复默认值也要通过 `set`，否则老观察者可能保持旧状态。业务代码不要自行调用 `packDirty` 消耗脏标记。查 `SynchedEntityData:75 / 74`、`94 / 92`，`ServerEntity:83 / 94`、`322 / 375`。
5. `addAdditionalSaveData` 写模式，`readAdditionalSaveData` 为旧存档设缺省值并经同一 setter 恢复。1.21.1 两者均用 `CompoundTag`，26.4 分别为 `ValueOutput`、`ValueInput`。`Mob` 这两个覆写从旧版 `public` 变成新版 `protected`。保留父类读写。见 `Entity:1823 / 2293`、`Mob:371 / 387`、`431 / 413`。

**判断缺哪条链**：仅新观察者看错，查默认值与首次配对；只有在线观察者不变，查脏标记；重载区块后丢失，查存档；玩家重生后丢失，查实例复制。持续姿态用状态，一次性声音或动画触发不要依赖反复写同一个布尔值。

## 6. 玩家能力与重生复制

**临时飞行**：服务端从 `ServerPlayer.getAbilities()` 获取能力，`mayfly` 是许可，`flying` 是当前状态。若只授予许可，改 `mayfly` 并保留原飞行状态；撤销时先确认其他来源或游戏模式是否仍允许飞行。确实失去许可时一并结束飞行。修改后调用 `onUpdateAbilities()` 向本人发送能力包。不要只改本地玩家，也不要覆盖整份能力对象。见 `Player:1371 / 1321`、`ServerPlayer:1459 / 1838`。

**死亡后保留自定义进度**：按玩家身份保存长期数据，不长期持有旧 `ServerPlayer` 引用。区分登录读档、旧实例向新实例复制、向新连接同步三个环节。通用实体复制看 `Entity.restoreFrom(Entity)`；玩家重生查 `ServerPlayer.restoreFrom(ServerPlayer, boolean)`，布尔参数选择是否完整恢复。非完整恢复时，物品去留另看保留物品规则和旧玩家的旁观状态。

| `restoreFrom` 分支 | 1.21.1:1336 | 26.4:1699 |
|---|---|---|
| 公共步骤 | 复制游戏模式、更新能力、复制属性基础值，先设满血 | 同样复制模式、更新能力和复制基础值，血量由后续分支决定 |
| 完整恢复 | 恢复原血量、食物、效果副本、物品和经验等 | 还显式调用 `assignPermanentModifiers`，再恢复原血量等 |
| 非完整恢复 | 保留物品规则或旧玩家为旁观者时进入物品等复制分支 | 设为最大生命，再按 `KEEP_INVENTORY` 或旧玩家旁观状态转移物品、经验和分数 |

自定义进度要明确选哪一支；临时冷却、当前跟随对象等不要跟着整份数据无条件复制。永久属性除存档外还要核对重生分支是否复制；按来源重算时避免复制后又叠一次。

## 7. 做一个可撤销的速度加成

为生物建立默认属性时先检查父类属性构建器是否包含 `Attributes.MOVEMENT_SPEED`，再确认类型已接入加载器的默认属性注册。运行时 `getAttribute` 取得可修改的 `AttributeInstance`，缺失时先修注册或跳过不支持的对象。`getBaseValue` 读基础值，`getValue` 读合成值；不要读取最终值再写回基础值。

- 临时装备或区域加成用 `addTransientModifier`，来源消失时仅 `removeModifier` 自己的 ID。确需跟随属性存档的成长使用 `addPermanentModifier`。相同来源重复触发先判断已有修饰符，更新时按原 ID 替换；不同来源要可独立撤销。
- 旧版修饰符 ID 类型为 `ResourceLocation`，新版为 `Identifier`。查 `AttributeInstance:115 / 121`。不要用每次随机生成的 ID，否则无法准确撤销。
- 计算顺序见 `AttributeInstance:142 / 148`。令 `A = 基础值 + ΣADD_VALUE`，再算 `B = A + A × ΣADD_MULTIPLIED_BASE`，最后逐项乘 `1 + ADD_MULTIPLIED_TOTAL`，再由属性限制结果。基础值 10、固定加 2、基础倍率加 50%、总倍率加 10%，限制前为 **(10 + 2) × 1.5 × 1.1 = 19.8**。多个基础倍率相加，多个总倍率相乘。
- 服务端数值变了而客户端没变，查属性是否允许同步及 `getAttributesToSync`。`ServerEntity:329 / 382` 通过独立于 `SynchedEntityData` 的属性通道发送更新。

## 8. 做一个有持续时间和等级的效果

`MobEffect` 定义效果行为，`MobEffectInstance` 保存每个目标自己的可变时长、放大等级和隐藏链。为每个目标创建独立实例；通常一级对应 amplifier 0，持续时间按游戏刻给出。服务端调用 `LivingEntity.addEffect(instance, source)` 保留来源；结合返回值和施加前后的效果区分新增与更新。

1. `canBeAffected` 先检查能否施加；没有同种效果时新增，有则进入 `MobEffectInstance.update`。同等级更长时可延长，强而短的效果可把旧效果压入隐藏链，弱而长的效果也可能只进入隐藏链。即使当前等级未变，到期时仍可能由隐藏链中的另一等级接替。查 `LivingEntity:931 / 1003`、`MobEffectInstance:129 / 132`。
2. 要周期执行，先看 `shouldApplyEffectTickThisTick` 的计数输入，再实现 `applyEffectTick`。旧版调用传目标和等级，新版首参增加 `ServerLevel`。`applyEffectTick` 返回 `false` 会使当前效果的正常持续流程提前结束；只想跳过某刻应在周期判定处过滤。见 `MobEffectInstance:217 / 230`。
3. 26.4 `LivingEntity:844` 调 `tickServer`，`855` 调 `tickClient`。不要在两侧都结算资源变化。主动撤销整个效果用 `removeEffect(Holder<MobEffect>)`，不要直接移除内部映射条目；要让隐藏效果自然接替，应让当前效果正常到期。

**最小核对场景**：先施加长弱效果，再施加短强效果；分别观察强效果自然结束、主动移除整个效果、玩家非完整重生。三种情况的期望不同。若加成残留，先追踪效果添加、更新、移除时使用的修饰符 ID，再检查是否另有手动加成。
