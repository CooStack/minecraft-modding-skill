# 假玩家任务模板

先在[任务入口](minecraft-mcp-control.md#快速开始)合并检查所需能力。每节的清理在最后一个依赖阶段结束后执行。各节以 Java 1.21.1 Fabric 为核对范围，其他组合先看运行时能力。实测记录只覆盖标明的阶段。

## 创建假玩家

**适用与能力**　创建、查询、释放及职责名已有实机记录。需 `fake_player.create`，按需要补充 `actor_inventory` 和 `entity.query`。检查服务端实际许可，预先核对后续物品、实体、输入和录像能力。

**最短路径与判据**　确认已加载、落脚点和站立空间后 `actor_create(x,y,z,duty,retain=false)`。管理员创建默认创造，生存测试显式传 `gameMode="survival"`，核对 `player.gameMode`、存活与位置。用 `actor.actorId` 控制，`actor.profileName` 核对名单。亲手施工用[建筑 Goal](minecraft-mcp-build.md#建造与蓝图)，[眼位取景](minecraft-mcp-evidence.md#多机位录像)用 `player.entityId` 和 `player.playerUUID`。

**恢复与清理**　出生点冲突先重新观察。创建结果不明时先查回执和 `actor_list`，防止重复创建。临时角色用 `actor_release` 释放，再核对任务名单。用户要求保留时核对持有和后续接管条件。

## 初始化物品

**适用与能力**　原版物品和通用服务端指令已有实机记录。模组物品的注册、组件和取得条件单独验证。预检 `fake_player.inventory.supply`、`actor_command_check`、`actor_inventory`、`actor_select_hotbar`。需要正常取得流程的任务按其玩法收集材料，记录来源。

**最短路径与判据**　获准直接供给时用 `capability_search(method="actor_command")` 查 `commandScope`。`server_dispatcher` 表示通过当前服务端命令树分派。后台任务先用 `actor_command_check(roots=["give"])` 查 `roots.give.registered` 和 `allowed`。创建前 `source=owner` 只核对房主身份，有角色后带 `actorId` 再查实际执行者。根节点通过仍须核对参数、物品注册和可用空间。按需经 `actor_command` 传单行服务端命令，`@s` 指向当前假玩家。用 `actor_inventory.slots` 对照前后物品、数量和槽位，选中有效快捷栏后再读 `selectedHotbarSlot` 与手持物。

**恢复与清理**　旧接口未声明范围时标为未知。未注册、缺权限、缺材料、背包满和未观察到结果分别处理。若允许拾取且可用，先 `actor_observe(kind="entities")` 查掉落物的 `item`、`count` 和距离，再靠近并回读背包。无来源就停在供给阶段，不动真人背包。按授权归还或移除测试材料，避免清空其他物品，清点掉落物。

## 模组交互

**适用与能力**　独立容器有实机记录。实体行为按目标模组复测。需 `entity.query`，另按对象选择 `fake_player.interact_entity`、`actor_interact_block` 或 `fake_player.use_item`。先核对交互手、组件、权限和模组前置状态。

**最短路径与判据**　`actor_observe` 必传当前任务 `actorId`。`kind` 按需选 `entities`、`blocks`、`target`、`all`，用 `registryId`、`namespace` 等过滤。`subject.type` 可选 `actor`、`main_player`、`entity` 或 `position`。`distance` 基于观察中心，`inReach` 基于假玩家。检查 `coverage`、`missingChunks` 和 `truncated`。目标唯一且在距离和视线内时，`actor_interact_entity` 带新鲜 `entityId` 和对应 `entityUUID`，按需传 `expectedItem` 和 `hand`。用背包差量、方块或实体状态及目标模组实际反馈验收。容器转到[槽位验证](minecraft-mcp-control.md#gui-与容器)。

**恢复与清理**　区域未加载、覆盖不全、结果截断时保留未知范围，缩小范围或按授权加载后重查。ID 复用、距离不足、视线受阻、物品不符均重新定位。纯客户端按键或专用网络协议需对应适配器。关闭本次菜单，恢复测试道具或方块并回读。

## 孵化和成长

**适用与能力**　模组专属流程，完整链路待目标实测。需物品供给、放置或使用、实体查询、可验证的阶段信号。按目的预检 `wait_condition`、`script_methods` 和 [独立录像](minecraft-mcp-evidence.md#多机位录像)。

**最短路径与判据**　查清生境、温度、方块、喂食、时间及区块运算要求。记录原有实体和位置，确认供给后执行一次真实交互。依次验收物品变化、放置结果、新实体身份、归属和成长阶段。支持时用 `wait_condition` 的 `entity_exists` 配合 `center.actorId`、`entityType`、`radius` 和双重时间上限。匹配后与基线核对身份和阶段。成长或换实体需有阶段字段、事件或足以区分阶段的证据。只有画面变化就只报告可见变化。

**恢复与清理**　超时看 `lastState` 和 `elapsedTicks`。分清暂停、未加载、未运算、条件未满足和无法读取。缺少等待工具时用已公开的脚本方法做有界循环。不得通过重复放置、替换实体或强制修改阶段证明自然成长。停止等待和录像，按授权保留或清理产物、实体与环境。

## 骑乘与飞行

**适用与能力**　对目标载具检查 `fake_player.mount`、观测和下乘。验驾驶再查 `fake_player.ride_input` 和目标模组的操控适配；普通乘客或自动航线不要求乘客有驾驶权。通用适配器对未测载具的控制能力标为未知。

**最短路径与判据**　先查归属、装备、空手要求、距离及降落区域。用目标实体交互并按 Schema 传 `mount=true`。检查 `mounted`、`reachedTarget`，再核对 `isPassenger`、`vehicleUUID`、`vehicleConfirmed` 和 `controllingVehicle`。手控时先确认控制权和输入适配，再在安全范围短时操作。验飞行时回读载具自身位置、高度和飞行状态，按时间对照离地、途中多帧及降落结果。按[骑乘与控制交接](gameplay-review.md#从触发到受影响者)分段验收；指定实体直接交互时，另查任务涉及的准星点取和本人首帧，缺证留待验。

**恢复与清理**　只有乘客关系时单列已上乘。驾驶缺控制证据、飞行缺轨迹或状态证据时分别标注受阻，别用传送或机位移动充当飞行证据。停止本次控制，确认安全落地，再 `actor_dismount` 双向确认乘客关系解除，最后释放临时角色与机位。
