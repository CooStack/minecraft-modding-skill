# 实体智能 · 1.21.1

[全局地图](index.md)

## 工作流

从传感器写入追到活动选择和记忆消费。

## 关键符号（归档行号）

### `net/minecraft/world/entity/ai/Brain.java`

- class `Brain` L45–544

- method `Brain#codec` L66–124

- method `Brain#Brain` L126–151

- method `Brain#decode` L84–105

- method `Brain#addActivityAndRemoveMemoriesWhenStopped` L361–378

- field `Brain#LOGGER` L46–46

- field `Brain#codec` L47–47

### `net/minecraft/world/entity/ai/navigation/PathNavigation.java`

- class `PathNavigation` L29–404

- method `PathNavigation#doStuckDetection` L274–306

- method `PathNavigation#shouldTargetNextNodeInDirection` L246–272

- method `PathNavigation#createPath` L131–155

- method `PathNavigation#moveTo` L170–194

- field `PathNavigation#MAX_TIME_RECOMPUTE` L30–30

- field `PathNavigation#STUCK_CHECK_INTERVAL` L31–31

### `net/minecraft/world/entity/ai/village/poi/PoiManager.java`

- class `PoiManager` L41–318

- method `PoiManager#PoiManager` L47–65

- method `PoiManager#updateFromSection` L246–258

- method `PoiManager#checkConsistencyWithBlocks` L229–240

- method `PoiManager#getRandom` L165–175

- field `PoiManager#MAX_VILLAGE_DISTANCE` L42–42

- field `PoiManager#VILLAGE_SECTION_SIZE` L43–43

### `net/minecraft/world/entity/ai/gossip/GossipContainer.java`

- class `GossipContainer` L33–246

- method `GossipContainer#selectGossipsForTransfer` L64–88

- method `GossipContainer.EntityGossips#decay` L197–209

- method `GossipContainer#decay` L48–58

- method `GossipContainer#remove` L141–151

- field `GossipContainer.GossipEntry#CODEC` L232–239

- field `GossipContainer#LOGGER` L34–34

### `net/minecraft/world/entity/ai/attributes/AttributeInstance.java`

- class `AttributeInstance` L19–215

- method `AttributeInstance#calculateValue` L142–160

- method `AttributeInstance#save` L178–196

- method `AttributeInstance#load` L198–214

- method `AttributeInstance#removeModifier` L115–125

- field `AttributeInstance#modifiersByOperation` L24–26

- field `AttributeInstance#BASE_FIELD` L20–20

### `net/minecraft/world/entity/ai/attributes/DefaultAttributes.java`

- class `DefaultAttributes` L87–192

- method `DefaultAttributes#validate` L184–191

- method `DefaultAttributes#getSupplier` L176–178

- method `DefaultAttributes#hasSupplier` L180–182

- field `DefaultAttributes#SUPPLIERS` L89–174

- field `DefaultAttributes#LOGGER` L88–88

### `net/minecraft/world/entity/ai/control/MoveControl.java`

- class `MoveControl` L15–173

- method `MoveControl#tick` L57–117

- method `MoveControl#rotlerp` L135–153

- method `MoveControl#isWalkable` L119–133

- method `MoveControl#setWantedPosition` L40–48

- field `MoveControl#MIN_SPEED` L16–16

- field `MoveControl#MIN_SPEED_SQR` L17–17

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/ItemAttributeModifiersPredicate.java:15` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:52` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:257` 导入 `net.minecraft.world.entity.ai.attributes.AttributeInstance`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/AbstractClientPlayer.java:11` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:30` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:42` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [数据生成](data.md)：`net/minecraft/data/tags/PoiTypeTagsProvider.java:8` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAttributesPacket.java:15` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:22` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:22` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:70` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 被引用 [标签](tags.md)：`net/minecraft/tags/PoiTypeTags.java:5` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:29` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/LivingEntity.java:81` 导入 `net.minecraft.world.entity.ai.Brain`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/ai/Brain.java:28` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/ai/Brain.java:29` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/ai/Brain.java:30` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/ai/Brain.java:31` 导入 `net.minecraft.util.VisibleForDebug`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/ai/Brain.java:32` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/Brain.java:33` 导入 `net.minecraft.world.entity.ai.behavior.Behavior`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:4` 导入 `net.minecraft.ChatFormatting`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:5` 导入 `net.minecraft.core.Holder`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/entity/ai/attributes/AttributeInstance.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/ai/attributes/DefaultAttributes.java:84` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:23` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/ai/control/LookControl.java:8` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:5` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:11` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:9` 导入 `net.minecraft.world.entity.ai.navigation.PathNavigation`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/ai/memory/MemoryModuleType.java:16` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/ai/navigation/AmphibiousPathNavigation.java:5` 导入 `net.minecraft.world.level.Level`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/ai/navigation/FlyingPathNavigation.java:4` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/ai/navigation/GroundPathNavigation.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/entity/ai/navigation/GroundPathNavigation.java:11` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/ai/sensing/TemptingSensor.java:17` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/ai/targeting/TargetingConditions.java:5` 导入 `net.minecraft.world.Difficulty`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/ai/village/VillageSiege.java:15` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/entity/ai/village/poi/PoiManager.java:29` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:71` 导入 `net.minecraft.world.entity.ai.attributes.AttributeSupplier`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:35` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorItem.java:22` 导入 `net.minecraft.world.entity.ai.attributes.AttributeModifier`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/EntityGetter.java:13` 导入 `net.minecraft.world.entity.ai.targeting.TargetingConditions`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:15` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/storage/ChunkSerializer.java:34` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SetAttributesFunction.java:21` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

## 排错

不行动先核对记忆注册与过期时间。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-entity-ai Brain
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Brain
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/entity/ai/Brain.java:45"
```

## 包覆盖

- `net.minecraft.world.entity.ai`：2 文件

- `net.minecraft.world.entity.ai.attributes`：9 文件

- `net.minecraft.world.entity.ai.control`：9 文件

- `net.minecraft.world.entity.ai.gossip`：3 文件

- `net.minecraft.world.entity.ai.memory`：6 文件

- `net.minecraft.world.entity.ai.navigation`：7 文件

- `net.minecraft.world.entity.ai.sensing`：26 文件

- `net.minecraft.world.entity.ai.targeting`：2 文件

- `net.minecraft.world.entity.ai.util`：8 文件

- `net.minecraft.world.entity.ai.village`：3 文件

- `net.minecraft.world.entity.ai.village.poi`：6 文件
