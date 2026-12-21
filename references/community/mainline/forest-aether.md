# 暮色森林与天境的传送门、区域进度和副本选址

暮色森林 `twilight-forest` 取默认分支 `latest` 的 `f14866440cb6`，天境 `aether` 取 `1.21.1-develop` 的 `e07d30e16fbd`。下文按服务端源码追踪。分支快照和发布标签分开列出，未在游戏中复现。

## 暮色森林投了材料，池面没有变化

先看投掷者。[ProgressionEvents 第 195–210 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/events/ProgressionEvents.java#L195-L210) 玩家刻结束时，服务器检查创建开关和权限。`checkPortalPlacement` 为真时每 20 刻检查一次，为假时每 100 刻检查一次。要求管理员或更高权限时，搜索框从玩家包围盒向外扩 4 格，其余情况扩 32 格。

[ProgressionEvents 第 245–287 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/events/ProgressionEvents.java#L245-L287) 只在配置的起源维度、暮色传送目标或允许其他维度时查找。掉落物必须属于这名玩家、匹配 `PORTAL_ACTIVATOR`，所在方块还得能成门。循环取第一个合格项。普通玩家缺少已解析出的前置进度时会收到提示并提前返回。通过后才尝试建门，成功触发建门进度，失败给追踪该物品的玩家发粒子包。因此看到粒子时，可直接检查池形和位置。

[TFPortalBlock 第 153–192 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/block/TFPortalBlock.java#L153-L192) 起点接受 `PORTAL_POOL` 或禁止返回的门块，下方要能支撑。[TFPortalBlock 第 86–122 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/block/TFPortalBlock.java#L86-L122) 从水平四邻递归检查，池内要求方块状态与起点相同且下方能支撑，岸边要求 `PORTAL_EDGE` 上方有 `PORTAL_DECO`。池面至少 [4 格](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/block/TFPortalBlock.java#L58-L58)，最多 `maxPortalSize`。注意 `!checkPortalPlacement` 分支才调用 `isSafeAround`，失败会在扣物品前退出。通过后消耗一个材料、触发闪电，只替换记录为池面的格子。

## 暮色门已经形成，却进不去或回错维度

[TFPortalBlock 第 214–237 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/block/TFPortalBlock.java#L214-L237) `DISALLOW_RETURN` 为真时跳过碰撞处理。普通服务端玩家还要再次满足门的前置进度。实体通过 `canUsePortal(false)` 后才登记入门并更新冷却附件。遇到单向门时，可回查上面的成门入口，它接受这种门块并在成功时写回默认状态。

[TFPortalBlock 第 284–295 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/block/TFPortalBlock.java#L284-L295) 从暮色离开时使用缓存的 `originDimension`，即使允许在第三个维度建门，这里仍按配置返回。找不到目标世界会返回空值。找到后按维度比例换算门位置的 X、Z，再限制到目标世界边界。[TFTeleporter 第 53–85 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/world/TFTeleporter.java#L53-L85) 优先查已有门，缓存查询用来源实体的 X、Z 列和目标维度。找不到时先选安全坐标建门，再尝试定位。仍无结果则取换算后位置的 `MOTION_BLOCKING_NO_LEAVES` 高度图方块中心。

**核对 1.21.1 分支时**，[TFPortalBlock 第 214–235 行](https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/block/TFPortalBlock.java#L214-L235) 用整个状态与默认状态比较，默认分支直接读单向属性。[TFPortalBlock 第 283–293 行](https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/block/TFPortalBlock.java#L283-L293) 返回 `DimensionTransition`，默认分支返回 `TeleportTransition`。两份代码都从配置取返程维度，排查返程差异时先对照配置值。

## 已经进入暮色建筑，却只能破坏部分方块

[ProgressionEvents 第 94–102 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/events/ProgressionEvents.java#L94-L102) 服务端跳过已取消的事件。[ProgressionEvents 第 291–301 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/events/ProgressionEvents.java#L291-L301) `PROGRESSION_ALLOW_BREAKING` 中的方块直接放行。普通结构部件默认受保护，实现 `ProgressionPiece` 的部件由 `isComponentProtected()` 决定。

[ProgressionEvents 第 155–182 行](https://github.com/TeamTwilight/twilightforest/blob/f14866440cb69d6bff11a028223ff5779621dd28/src/main/java/twilightforest/events/ProgressionEvents.java#L155-L182) 具备即时建造能力、旁观、模拟玩家或未强制进度时放行。其余情况按目标方块所在区块定位地标，要求至少一个受保护部件的包围盒包含该点，结构实现 `ProgressionStructure`，且玩家缺少要求的进度。命中后发送包含该点的部件包围盒，尝试生成提示生物，调用者取消破坏并通知客户端。检查同一建筑内两个位置的差异时，应分别记录方块标签和部件边界。

## 天境门框内有水，右键和邻居更新却表现不同

[DimensionListener 第 62–85 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/event/listeners/DimensionListener.java#L62-L85) 右键把点击面和手持物交给 `createPortal`，邻居通知把当前位置的方块和流体交给 `detectWaterInFrame`。各自的钩子返回真时才取消原事件。两条路径都在服务端执行，限于配置的去程或返程维度。检测到 `immersive_portals_core` 且开启兼容时，两条本地路径都会跳过。

- [DimensionHooks 第 134–163 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/event/hooks/DimensionHooks.java#L134-L163) 右键要求点击面存在、物品属于 `AETHER_PORTAL_ACTIVATION_ITEMS`，从点击面外侧找空框。成功后广播交互并填门。非创造玩家持有多件时扣一件并尝试返还余物，单件可损耗物扣一点耐久，其他单件用余物或空栈替换。
- [DimensionHooks 第 176–192 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/event/hooks/DimensionHooks.java#L176-L192) 邻居通知要求流体匹配 `Fluids.WATER`，且流体转出的方块类型等于当前位置的方块类型。含水方块可能在这里被排除。这条路径显式检查 `disable_aether_portal`，上面的右键钩子没有同一判断。
- [AetherPortalShape 第 28–48 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/block/portal/AetherPortalShape.java#L28-L48) 框架由 `AETHER_PORTAL_BLOCKS` 判定。先试 X 轴，再试 Z 轴，已有门块数必须为零。[AetherPortalShape 第 145–159 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/block/portal/AetherPortalShape.java#L145-L159) 内宽 2 至 21 格、内高 3 至 21 格，成功时按选定轴填满矩形。扫描允许门块，空框判定仍会排除残缺门面。

**核对 1.21.1 的加载器差异时**，[DimensionHooks 第 132–148 行](https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/main/java/com/aetherteam/aether/event/hooks/DimensionHooks.java#L132-L148) Fabric 分支用 `FabricLoader` 判断兼容模组，多件物品扣减后调用 `getRecipeRemainder()`。[DimensionHooks 第 134–156 行](https://github.com/The-Aether-Team/The-Aether/blob/04875348b64822eb5c5dcd344cbc9dddfb39e06f/src/main/java/com/aetherteam/aether/event/hooks/DimensionHooks.java#L134-L156) NeoForge 标签 `1.21.1-1.5.10-neoforge` 与默认分支这段一致，用 `ModList` 和 `hasCraftingRemainingItem()`。要确定功能上线时间，按加载器分别追踪对应提交和发布记录。

## 天境门能进入，出口却没有出现

[AetherPortalBlock 第 58–85 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/block/portal/AetherPortalBlock.java#L58-L85) 实体能用门才登记接触。玩家按无敌能力选择下界门的创造或普通延迟规则，至少一刻，其他实体为零。[LevelUtil 第 18–31 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/LevelUtil.java#L18-L31) 两端维度键来自服务端配置。当前处于目的维度时选返回维度，否则选目的维度。目标世界缺失会返回空值。坐标换算取实体的 X、Z，保留 Y 后按目标边界裁剪。

[AetherPortalBlock 第 89–118 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/block/portal/AetherPortalBlock.java#L89-L118) 优先查询最近的门，从同一方块状态扩展出出口矩形。未找到时沿入口轴尝试建门，缺少轴属性则用 X。建门失败会记录错误并返回空值。日志把世界边界列为可能原因，可先核对候选出口坐标与目标世界边界。成功分支把播放声音和放置区块票据交给传送后的回调。

## 天境青铜地牢偏到相邻区块，或整处缺失

[BronzeDungeonStructure 第 115–149 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java#L115-L149) 在区块四边各向外一格取四角地形列，从最低建造高度加 `aboveBottom` 扫描到最高建造高度减 `belowTop`。[BronzeDungeonStructure 第 159–165 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java#L159-L165) 任一角是空气或属于 `NON_BRONZE_DUNGEON_SPAWNABLE`，这一层就会中断连续计数。

首个候选段的连续厚度必须**严格大于**首领房模板高度加 2。只有遇到不合格层时才比较并记下更厚的段。一直延伸到扫描上限的末段没有额外结算。最终从记录的中断层高度减去厚度与房高之和的一半，按整数除法取值。

[BronzeDungeonStructure 第 51–74 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java#L51-L74) 算出的高度不高于最低建造高度时，[BronzeDungeonStructure 第 87–101 行](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java#L87-L101) 按 X 外循环、Z 内循环从 −1 到 1 检查周围八个区块，取第一个合格结果。全部失败就返回空值。成功则用入选区块最小 X、Z 和选定高度创建生成起点，交给 `BronzeDungeonBuilder.initializeDungeon`。这一步只确定起点，是否达到 `maxRooms` 需继续查房间生成结果。
