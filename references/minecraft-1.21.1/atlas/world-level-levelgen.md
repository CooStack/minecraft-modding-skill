# 世界生成 · 1.21.1

[全局地图](index.md)

## 工作流

用固定种子比对密度采样、填充和表面阶段。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/NoiseBasedChunkGenerator.java`

- class `NoiseBasedChunkGenerator` L50–458

- method `NoiseBasedChunkGenerator#doFill` L353–427

- method `NoiseBasedChunkGenerator#iterateNoiseColumn` L156–229

- method `NoiseBasedChunkGenerator#applyCarvers` L273–321

- method `NoiseBasedChunkGenerator#addDebugScreenInfo` L127–154

- field `NoiseBasedChunkGenerator#CODEC` L51–57

- field `NoiseBasedChunkGenerator#AIR` L58–58

### `net/minecraft/world/level/levelgen/DensityFunctions.java`

- class `DensityFunctions` L31–1351

- method `DensityFunctions.TwoArgumentSimpleFunction#create` L1161–1215

- method `DensityFunctions.Ap2#fillArray` L278–311

- method `DensityFunctions#bootstrap` L45–77

- method `DensityFunctions.EndIslandDensityFunction#getHeightValue` L519–543

- field `DensityFunctions.ShiftedNoise#DATA_CODEC` L992–1002

- field `DensityFunctions.RangeChoice#DATA_CODEC` L842–851

### `net/minecraft/world/level/levelgen/SurfaceRules.java`

- class `SurfaceRules` L34–844

- method `SurfaceRules.Context#getMinSurfaceLevel` L344–372

- method `SurfaceRules.VerticalGradientConditionSource#apply` L744–770

- method `SurfaceRules.StoneDepthCheck#apply` L654–674

- method `SurfaceRules.Context.SteepMaterialCondition#compute` L398–415

- field `SurfaceRules.StoneDepthCheck#CODEC` L637–647

- field `SurfaceRules.NoiseThresholdConditionSource#CODEC` L501–510

### `net/minecraft/world/level/levelgen/NoiseChunk.java`

- class `NoiseChunk` L24–778

- method `NoiseChunk#NoiseChunk` L96–160

- method `NoiseChunk#wrapNew` L354–382

- method `NoiseChunk.NoiseInterpolator#compute` L729–751

- method `NoiseChunk#fillSlice` L219–236

- field `NoiseChunk#sliceFillingContextProvider` L60–80

- field `NoiseChunk#noiseSettings` L25–25

### `net/minecraft/world/level/levelgen/NoiseRouterData.java`

- class `NoiseRouterData` L15–544

- method `NoiseRouterData#bootstrap` L66–136

- method `NoiseRouterData#registerTerrainNoises` L138–208

- method `NoiseRouterData#overworld` L337–397

- method `NoiseRouterData#noNewCaves` L399–424

- field `NoiseRouterData#GLOBAL_OFFSET` L16–16

- field `NoiseRouterData#ORE_THICKNESS` L17–17

### `net/minecraft/world/level/levelgen/Aquifer.java`

- class `Aquifer` L16–451

- method `Aquifer.NoiseBasedAquifer#computeSubstance` L142–250

- method `Aquifer.NoiseBasedAquifer#calculatePressure` L262–320

- method `Aquifer.NoiseBasedAquifer#computeFluid` L352–388

- method `Aquifer.NoiseBasedAquifer#NoiseBasedAquifer` L100–131

- field `Aquifer.NoiseBasedAquifer#SURFACE_SAMPLING_OFFSETS_IN_CHUNKS` L96–98

- field `Aquifer.FluidStatus#fluidLevel` L54–54

### `net/minecraft/world/level/levelgen/blending/Blender.java`

- class `Blender` L38–405

- method `Blender#blendDensity` L158–198

- method `Blender#generateBorderTicks` L269–308

- method `Blender#blendOffsetAndFactor` L111–149

- method `Blender#of` L68–104

- field `Blender#EMPTY` L39–54

- field `Blender#SHIFT_NOISE` L55–55

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/util/LevelType.java:5` 导入 `net.minecraft.world.level.levelgen.presets.WorldPreset`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:70` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:125` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/HeightmapTypeArgument.java:9` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:87` 导入 `net.minecraft.world.level.levelgen.DensityFunction`

- 被引用 [数据生成](data.md)：`net/minecraft/data/loot/LootTableProvider.java:31` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkPacketData.java:23` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:52` 导入 `net.minecraft.world.level.levelgen.DensityFunction`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:53` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:90` 导入 `net.minecraft.world.level.levelgen.NoiseBasedChunkGenerator`

- 被引用 [标签](tags.md)：`net/minecraft/tags/FlatLevelGeneratorPresetTags.java:5` 导入 `net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorPreset`

- 被引用 [工具](util.md)：`net/minecraft/util/RandomSource.java:4` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomSequence.java:9` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:111` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/MoveToSkySeeingSpot.java:13` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/StrollThroughVillageGoal.java:12` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/village/VillageSiege.java:15` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/MapItem.java:32` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/CommonLevelAccessor.java:10` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:29` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/LightningRodBlock.java:20` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:45` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:48` 导入 `net.minecraft.world.level.levelgen.BelowZeroRetrogen`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/Aquifer.java:5` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/Aquifer.java:7` 导入 `net.minecraft.util.Mth`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/Aquifer.java:9` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/Aquifer.java:10` 导入 `net.minecraft.world.level.biome.OverworldBiomeBuilder`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/Aquifer.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/Aquifer.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/Beardifier.java:7` 导入 `net.minecraft.Util`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/Beardifier.java:11` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:16` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:17` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:18` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:25` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:15` 导入 `net.minecraft.server.level.WorldGenRegion`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/levelgen/GeodeBlockSettings.java:8` 导入 `net.minecraft.tags.TagKey`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/GeodeBlockSettings.java:12` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/levelgen/NoiseGeneratorSettings.java:9` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:8` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:11` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [统计](stats.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:6` 导入 `net.minecraft.stats.ServerStatsCounter`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:10` 导入 `net.minecraft.world.DifficultyInstance`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:19` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/SurfaceRules.java:31` 导入 `net.minecraft.world.level.levelgen.placement.CaveSurface`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/levelgen/WorldDimensions.java:34` 导入 `net.minecraft.world.level.storage.PrimaryLevelData`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/levelgen/blockpredicates/UnobstructedPredicate.java:9` 导入 `net.minecraft.world.phys.shapes.Shapes`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BambooFeature.java:12` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/levelgen/flat/FlatLevelGeneratorPreset.java:10` 导入 `net.minecraft.world.item.Item`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BlockPredicateFilter.java:8` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/ScatteredFeaturePiece.java:7` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelDataAndDimensions.java:3` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

## 排错

地形断层先检查采样坐标和噪声设置。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-levelgen NoiseBasedChunkGenerator
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref NoiseBasedChunkGenerator
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/levelgen/NoiseBasedChunkGenerator.java:50"
```

## 包覆盖

- `net.minecraft.world.level.levelgen`：43 文件

- `net.minecraft.world.level.levelgen.blending`：3 文件

- `net.minecraft.world.level.levelgen.blockpredicates`：18 文件

- `net.minecraft.world.level.levelgen.carver`：11 文件

- `net.minecraft.world.level.levelgen.flat`：5 文件

- `net.minecraft.world.level.levelgen.heightproviders`：9 文件

- `net.minecraft.world.level.levelgen.material`：3 文件

- `net.minecraft.world.level.levelgen.presets`：3 文件

- `net.minecraft.world.level.levelgen.synth`：8 文件
