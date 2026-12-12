# 方块状态 · 1.21.1

[全局地图](index.md)

## 工作流

从属性定义追到默认状态和状态迁移。

## 关键符号（归档行号）

### `net/minecraft/world/level/block/state/BlockState.java`

- class `BlockState` L10–21

- method `BlockState#BlockState` L13–15

- method `BlockState#asState` L18–20

- field `BlockState#CODEC` L11–11

### `net/minecraft/world/level/block/state/BlockBehaviour.java`

- class `BlockBehaviour` L85–1241

- method `BlockBehaviour.BlockStateBase.Cache#Cache` L875–915

- method `BlockBehaviour.Properties#ofLegacyCopy` L999–1027

- method `BlockBehaviour#onExplosionHit` L167–189

- method `BlockBehaviour.BlockStateBase#BlockStateBase` L425–447

- field `BlockBehaviour.Properties#isValidSpawn` L963–966

- field `BlockBehaviour#UPDATE_SHAPE_ORDER` L86–88

### `net/minecraft/world/level/block/state/properties/BlockSetType.java`

- class `BlockSetType` L11–231

- method `BlockSetType#BlockSetType` L199–216

- method `BlockSetType#register` L218–221

- method `BlockSetType#values` L223–225

- field `BlockSetType#IRON` L29–46

- field `BlockSetType#COPPER` L47–64

### `net/minecraft/world/level/block/state/pattern/BlockPattern.java`

- class `BlockPattern` L15–184

- method `BlockPattern#find` L77–95

- method `BlockPattern#BlockPattern` L21–35

- method `BlockPattern#translateAndRotate` L101–114

- method `BlockPattern#matches` L62–74

- field `BlockPattern#pattern` L16–16

- field `BlockPattern#depth` L17–17

### `net/minecraft/world/level/block/state/StateHolder.java`

- class `StateHolder` L20–177

- method `StateHolder#populateNeighbours` L135–153

- method `StateHolder#findNextInCollection` L52–66

- method `StateHolder#setValue` L103–117

- method `StateHolder#trySetValue` L119–133

- field `StateHolder#PROPERTY_ENTRY_TO_STRING_FUNCTION` L23–36

- field `StateHolder#NAME_TAG` L21–21

### `net/minecraft/world/level/block/state/StateDefinition.java`

- class `StateDefinition` L27–163

- method `StateDefinition#StateDefinition` L33–73

- method `StateDefinition.Builder#validateProperty` L132–153

- method `StateDefinition#appendPropertyCodec` L75–84

- method `StateDefinition.Builder#add` L123–130

- field `StateDefinition#NAME_PATTERN` L28–28

- field `StateDefinition#owner` L29–29

### `net/minecraft/world/level/block/state/properties/BlockStateProperties.java`

- class `BlockStateProperties` L8–149

- field `BlockStateProperties#RAIL_SHAPE_STRAIGHT` L70–77

- field `BlockStateProperties#FACING` L50–52

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`net/minecraft/BlockUtil.java:13` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/AnyBlockInteractionTrigger.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:13` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:65` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/geom/LayerDefinitions.java:109` 导入 `net.minecraft.world.level.block.state.properties.WoodType`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:72` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BlockMarker.java:6` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:49` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EndermanRenderer.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BakedModel.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:30` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [数据生成](data.md)：`net/minecraft/data/info/BlockListReport.java:19` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:35` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBlockUpdatePacket.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:35` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:29` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:25` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:179` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 被引用 [工具](util.md)：`net/minecraft/util/ParticleUtils.java:13` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Containers.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/FallLocation.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:34` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:24` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:44` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AnvilMenu.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:20` 导入 `net.minecraft.world.level.block.state.pattern.BlockInWorld`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockCollisions.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:28` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:10` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:46` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:18` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:22` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:24` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:25` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:27` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:28` 导入 `net.minecraft.tags.FluidTags`

- 依赖 [工具](util.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:30` 导入 `net.minecraft.util.Mth`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:32` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:36` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:38` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:39` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:44` 导入 `net.minecraft.world.item.DyeColor`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:48` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:54` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:62` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:67` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:72` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:73` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:78` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/block/state/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/block/state/properties/BlockSetType.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/block/state/properties/StructureMode.java:3` 导入 `net.minecraft.network.chat.Component`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BlockColumn.java:3` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:32` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyBlockState.java:18` 导入 `net.minecraft.world.level.block.state.BlockState`

## 排错

非法属性先比对属性实例与允许值。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-block-state BlockState
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref BlockState
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/block/state/BlockState.java:10"
```

## 包覆盖

- `net.minecraft.world.level.block.state`：5 文件

- `net.minecraft.world.level.block.state.pattern`：4 文件

- `net.minecraft.world.level.block.state.predicate`：3 文件

- `net.minecraft.world.level.block.state.properties`：30 文件
