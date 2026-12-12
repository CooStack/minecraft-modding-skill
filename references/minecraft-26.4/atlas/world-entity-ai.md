# 实体智能 · 26.4

[全局地图](index.md)

## 工作流

从传感器写入追到活动选择和记忆消费。

## 关键符号（归档行号）

### `net/minecraft/world/entity/ai/Brain.java`

- class `Brain` L42–505

- method `Brain#Brain` L75–106

- method `Brain#addActivity` L354–380

- method `Brain#pack` L117–139

- method `Brain#startEachNonRunningBehavior` L416–431

- field `Brain.Packed#CODEC` L472–474

- field `Brain#SCHEDULE_UPDATE_DELAY` L43–43

### `net/minecraft/world/entity/ai/navigation/PathNavigation.java`

- class `PathNavigation` L33–458

- method `PathNavigation#createPath` L140–173

- method `PathNavigation#doStuckDetection` L300–332

- method `PathNavigation#shouldTargetNextNodeInDirection` L270–298

- method `PathNavigation#moveTo` L192–218

- field `PathNavigation#MAX_TIME_RECOMPUTE` L34–34

- field `PathNavigation#STUCK_CHECK_INTERVAL` L35–35

### `net/minecraft/world/entity/ai/village/poi/PoiManager.java`

- class `PoiManager` L43–338

- method `PoiManager#PoiManager` L49–68

- method `PoiManager#findClosest` L167–178

- method `PoiManager#checkConsistencyWithBlocks` L251–262

- method `PoiManager#take` L180–190

- field `PoiManager#MAX_VILLAGE_DISTANCE` L44–44

- field `PoiManager#VILLAGE_SECTION_SIZE` L45–45

### `net/minecraft/world/entity/ai/gossip/GossipContainer.java`

- class `GossipContainer` L27–239

- method `GossipContainer#selectGossipsForTransfer` L67–91

- method `GossipContainer.EntityGossips#decay` L191–203

- method `GossipContainer#decay` L51–61

- method `GossipContainer#remove` L140–150

- field `GossipContainer.GossipEntry#CODEC` L226–233

- field `GossipContainer#CODEC` L28–30

### `net/minecraft/world/entity/ai/attributes/AttributeInstance.java`

- class `AttributeInstance` L21–213

- method `AttributeInstance#calculateValue` L148–166

- method `AttributeInstance#replaceFrom` L172–184

- method `AttributeInstance#removeModifier` L121–131

- method `AttributeInstance#apply` L190–200

- field `AttributeInstance.Packed#CODEC` L203–210

- field `AttributeInstance#attribute` L22–22

### `net/minecraft/world/entity/ai/attributes/DefaultAttributes.java`

- class `DefaultAttributes` L95–210

- method `DefaultAttributes#validate` L202–209

- method `DefaultAttributes#getSupplier` L194–196

- method `DefaultAttributes#hasSupplier` L198–200

- field `DefaultAttributes#SUPPLIERS` L97–192

- field `DefaultAttributes#LOGGER` L96–96

### `net/minecraft/world/entity/ai/memory/MemoryModuleType.java`

- class `MemoryModuleType` L32–179

- method `MemoryModuleType#MemoryModuleType` L155–157

- method `MemoryModuleType#toString` L160–162

- method `MemoryModuleType#getCodec` L164–166

- method `MemoryModuleType#canSerialize` L168–170

- field `MemoryModuleType#VISITED_BLOCK_POSITIONS` L85–87

- field `MemoryModuleType#UNREACHABLE_TRANSPORT_BLOCK_POSITIONS` L88–90

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:18` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:64` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:282` 导入 `net.minecraft.world.entity.ai.attributes.AttributeInstance`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/LivingEntityRenderer.java:28` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:30` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/predicates/AttributeModifiersPredicate.java:17` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:68` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [数据生成](data.md)：`net/minecraft/data/tags/PoiTypeTagsProvider.java:8` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/StructureUtils.java:17` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAttributesPacket.java:14` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:24` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:27` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:79` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 被引用 [标签](tags.md)：`net/minecraft/tags/PoiTypeTags.java:5` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugBrainDump.java:27` 导入 `net.minecraft.world.entity.ai.Brain`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:29` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/ConversionType.java:7` 导入 `net.minecraft.world.entity.ai.Brain`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/ai/ActivityData.java:10` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/ActivityData.java:11` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorControl`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/ai/Brain.java:23` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/ai/Brain.java:24` 导入 `net.minecraft.util.RandomSource`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/ai/Brain.java:26` 导入 `net.minecraft.world.attribute.EnvironmentAttribute`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/ai/Brain.java:39` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:4` 导入 `net.minecraft.ChatFormatting`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:5` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/ai/attributes/AttributeInstance.java:17` 导入 `net.minecraft.resources.Identifier`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/ai/attributes/DefaultAttributes.java:92` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:20` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:5` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:11` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:8` 导入 `net.minecraft.world.entity.ai.navigation.PathNavigation`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/ai/memory/MemoryModuleType.java:18` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/ai/navigation/AmphibiousPathNavigation.java:5` 导入 `net.minecraft.world.level.Level`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/entity/ai/navigation/GroundPathNavigation.java:12` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/ai/sensing/PiglinSpecificSensor.java:24` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/ai/sensing/TemptingSensor.java:19` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/ai/village/VillageSiege.java:19` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/entity/ai/village/poi/PoiManager.java:31` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:79` 导入 `net.minecraft.world.entity.ai.attributes.AttributeSupplier`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/arrow/AbstractArrow.java:33` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/Item.java:58` 导入 `net.minecraft.world.entity.ai.attributes.AttributeModifier`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ServerExplosion.java:22` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:14` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/storage/SerializableChunkData.java:54` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SetAttributesFunction.java:18` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/waypoints/Waypoint.java:15` 导入 `net.minecraft.world.entity.ai.attributes.AttributeModifier`

## 排错

不行动先核对记忆注册与过期时间。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-entity-ai Brain
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Brain
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/entity/ai/Brain.java:42"
```

## 包覆盖

- `net.minecraft.world.entity.ai`：3 文件

- `net.minecraft.world.entity.ai.attributes`：9 文件

- `net.minecraft.world.entity.ai.control`：10 文件

- `net.minecraft.world.entity.ai.gossip`：3 文件

- `net.minecraft.world.entity.ai.memory`：8 文件

- `net.minecraft.world.entity.ai.navigation`：7 文件

- `net.minecraft.world.entity.ai.sensing`：27 文件

- `net.minecraft.world.entity.ai.targeting`：2 文件

- `net.minecraft.world.entity.ai.util`：8 文件

- `net.minecraft.world.entity.ai.village`：3 文件

- `net.minecraft.world.entity.ai.village.poi`：7 文件
