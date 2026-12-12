# 方块 · 26.4

[全局地图](index.md)

## 工作流

从放置上下文追到邻居更新与掉落。

## 关键符号（归档行号）

### `net/minecraft/world/level/block/Block.java`

- class `Block` L81–635

- method `Block#shouldRenderFace` L302–335

- method `Block#dropFromBlockInteractLootTable` L262–283

- method `Block#updateOrDestroy` L219–236

- method `Block#getShapeForEachState` L585–601

- field `Block#SHAPE_FULL_BLOCK_CACHE` L89–96

- field `Block#OCCLUSION_CACHE` L118–125

### `net/minecraft/world/level/block/Blocks.java`

- class `Blocks` L55–5817

- method `Blocks#leavesProperties` L5690–5702

- method `Blocks#shulkerBoxProperties` L5704–5713

- method `Blocks#candleProperties` L5732–5740

- method `Blocks#logProperties` L5661–5668

- field `Blocks#COPPER_BULB` L5177–5196

- field `Blocks#PUMPKIN_STEM` L2437–2454

### `net/minecraft/world/level/block/RedstoneWireBlock.java`

- class `RedstoneWireBlock` L40–513

- method `RedstoneWireBlock#getConnectionState` L114–144

- method `RedstoneWireBlock#updateShape` L160–184

- method `RedstoneWireBlock#updateIndirectNeighbourShapes` L201–224

- method `RedstoneWireBlock#makeShapes` L83–102

- field `RedstoneWireBlock#COLORS` L49–57

- field `RedstoneWireBlock#PROPERTY_BY_DIRECTION` L46–48

### `net/minecraft/world/level/block/SpeleothemBlock.java`

- class `SpeleothemBlock` L42–496

- method `SpeleothemBlock#updateShape` L86–122

- method `SpeleothemBlock#findBlockVertical` L355–379

- method `SpeleothemBlock#growStalagmiteBelow` L433–457

- method `SpeleothemBlock#calculateSpeleothemThickness` L157–177

- field `SpeleothemBlock#TIP_DIRECTION` L43–43

- field `SpeleothemBlock#THICKNESS` L44–44

### `net/minecraft/world/level/block/FireBlock.java`

- class `FireBlock` L29–495

- method `FireBlock#bootStrap` L298–494

- method `FireBlock#tick` L134–207

- method `FireBlock#getStateForPlacement` L108–125

- method `FireBlock#checkBurnOut` L225–241

- field `FireBlock#PROPERTY_BY_DIRECTION` L37–41

- field `FireBlock#MAX_AGE` L30–30

### `net/minecraft/world/level/block/SculkSpreader.java`

- class `SculkSpreader` L37–399

- method `SculkSpreader#updateCursors` L163–210

- method `SculkSpreader.ChargeCursor#update` L281–323

- method `SculkSpreader.ChargeCursor#isMovementUnobstructed` L370–392

- method `SculkSpreader.ChargeCursor#getValidMovementPos` L339–359

- field `SculkSpreader.ChargeCursor#CODEC` L228–237

- field `SculkSpreader.ChargeCursor#NON_CORNER_NEIGHBOURS` L213–219

### `net/minecraft/world/level/block/piston/PistonMovingBlockEntity.java`

- class `PistonMovingBlockEntity` L30–388

- method `PistonMovingBlockEntity#moveCollidedEntities` L118–174

- method `PistonMovingBlockEntity#tick` L291–324

- method `PistonMovingBlockEntity#getCollisionShape` L347–375

- method `PistonMovingBlockEntity#finalTick` L259–280

- field `PistonMovingBlockEntity#TICKS_TO_EXTEND` L31–31

- field `PistonMovingBlockEntity#PUSH_OFFSET` L32–32

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:21` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:23` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:72` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:108` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/FallingDustParticle.java:9` 导入 `net.minecraft.world.level.block.FallingBlock`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelEventHandler.java:38` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderer.java:26` 导入 `net.minecraft.world.level.block.RenderShape`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BlockStateDefinitions.java:8` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/TemplateMirrorArgument.java:5` 导入 `net.minecraft.world.level.block.Mirror`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockPos.java:22` 导入 `net.minecraft.world.level.block.Rotation`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:31` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:8` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:107` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [数据生成](data.md)：`net/minecraft/data/BlockFamilies.java:7` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/BlockBasedTestInstance.java:12` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:27` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundAddTransientBlockPacket.java:8` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:45` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:74` 导入 `net.minecraft.world.level.block.sounds.BlockSoundSet`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:29` 导入 `net.minecraft.world.level.block.FireBlock`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:30` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/PlayerSpawnFinder.java:20` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvents.java:24` 导入 `net.minecraft.world.level.block.sounds.BlockSoundCollection`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stats.java:9` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BlockItemTagId.java:6` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [工具](util.md)：`net/minecraft/util/BlockUtil.java:13` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/WeavingMobEffect.java:14` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/ConversionTracker.java:8` 导入 `net.minecraft.world.level.block.LevelEvent`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:19` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreakDoorGoal.java:6` 导入 `net.minecraft.world.level.block.LevelEvent`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/sensing/PiglinSpecificSensor.java:24` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:109` 导入 `net.minecraft.world.level.block.AbstractBedBlock`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:37` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:33` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BannerItem.java:4` 导入 `net.minecraft.world.level.block.AbstractBannerBlock`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockCollisions.java:10` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:35` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:3` 导入 `net.minecraft.core.BlockPos`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:4` 导入 `net.minecraft.world.item.DyeColor`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:6` 导入 `net.minecraft.world.level.LevelReader`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:7` 导入 `net.minecraft.world.level.block.entity.BannerBlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:9` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:8` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:9` 导入 `net.minecraft.resources.Identifier`

- 依赖 [统计](stats.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:10` 导入 `net.minecraft.stats.Stats`

- 依赖 [工具](util.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:11` 导入 `net.minecraft.util.Mth`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:13` 导入 `net.minecraft.world.InteractionResult`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:16` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:19` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:35` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:36` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:5` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:7` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:9` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:12` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:16` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/level/block/AbstractFurnaceBlock.java:9` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/block/AnvilBlock.java:11` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/block/AttachedStemBlock.java:8` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/block/BedBlock.java:3` 导入 `com.mojang.math.OctahedralGroup`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/block/BeehiveBlock.java:5` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/block/BeehiveBlock.java:8` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/block/BeehiveBlock.java:56` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [网络](network.md)：`net/minecraft/world/level/block/Block.java:28` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/block/Block.java:61` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/block/Blocks.java:14` 导入 `net.minecraft.data.worldgen.features.CaveFeatures`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/level/block/Blocks.java:26` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/block/BonemealableFeaturePlacerBlock.java:12` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/block/CampfireBlock.java:23` 导入 `net.minecraft.world.item.crafting.CampfireCookingRecipe`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/block/EndPortalBlock.java:25` 导入 `net.minecraft.world.level.storage.LevelData`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/block/FireflyBushBlock.java:14` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/block/GrassBlock.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/block/JigsawBlock.java:17` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplate`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/block/NyliumBlock.java:15` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/world/level/block/NyliumBlock.java:17` 导入 `net.minecraft.world.level.lighting.LightEngine`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/block/PowderSnowBlock.java:7` 导入 `net.minecraft.network.protocol.game.ClientboundLevelParticlesPacket`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:39` 导入 `net.minecraft.world.level.block.AbstractFurnaceBlock`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/block/piston/PistonMovingBlockEntity.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:52` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:15` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BambooFeature.java:11` 导入 `net.minecraft.world.level.block.BambooStalkBlock`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:17` 导入 `net.minecraft.world.level.block.Rotation`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:8` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:7` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:10` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:9` 导入 `net.minecraft.world.level.block.ColorCollection`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/MinecartCollisionContext.java:6` 导入 `net.minecraft.world.level.block.BaseRailBlock`

## 排错

循环更新检查状态相等性和通知标志。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-block Block
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Block
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/block/Block.java:81"
```

## 包覆盖

- `net.minecraft.world.level.block`：337 文件

- `net.minecraft.world.level.block.grower`：2 文件

- `net.minecraft.world.level.block.piston`：7 文件

- `net.minecraft.world.level.block.sounds`：8 文件
