# 世界生成 · 26.4

[全局地图](index.md)

## 工作流

用固定种子比对密度采样、填充和表面阶段。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/NoiseBasedChunkGenerator.java`

- class `NoiseBasedChunkGenerator` L48–304

- method `NoiseBasedChunkGenerator#generateCarvingMask` L164–217

- method `NoiseBasedChunkGenerator#buildTerrain` L243–277

- method `NoiseBasedChunkGenerator#buildTerrain` L226–241

- method `NoiseBasedChunkGenerator#createFluidPicker` L66–78

- field `NoiseBasedChunkGenerator#CODEC` L49–55

- field `NoiseBasedChunkGenerator#DEBUG_DENSITY_FORMAT` L56–56

### `net/minecraft/world/level/levelgen/NoiseRouterData.java`

- class `NoiseRouterData` L25–632

- method `NoiseRouterData#bootstrap` L113–173

- method `NoiseRouterData#registerTerrainNoises` L184–238

- method `NoiseRouterData#registerOreVeins` L397–422

- method `NoiseRouterData#createOreVeinDensity` L438–462

- field `NoiseRouterData#OVERWORLD_FUNCTIONS` L52–65

- field `NoiseRouterData#AMPLIFIED_OVERWORLD_FUNCTIONS` L66–79

### `net/minecraft/world/level/levelgen/Aquifer.java`

- class `Aquifer` L27–583

- method `Aquifer.NoiseBasedAquifer#computeSubstance` L218–362

- method `Aquifer.NoiseBasedAquifer#calculatePressure` L374–436

- method `Aquifer.NoiseBasedAquifer#computeFluid` L474–510

- method `Aquifer.NoiseBasedAquifer#computeSurfaceLevel` L516–550

- field `Aquifer.Config#CODEC` L54–64

- field `Aquifer.NoiseBasedAquifer#SURFACE_SAMPLING_OFFSETS_IN_CHUNKS` L138–140

### `net/minecraft/world/level/levelgen/blending/Blender.java`

- class `Blender` L40–496

- method `Blender#generateBorderTicks` L304–345

- method `Blender#blendDensity` L195–235

- method `Blender#of` L74–112

- method `Blender#blendOffsetAndFactor` L150–186

- field `Blender#EMPTY` L44–59

- field `Blender#CONTEXT_KEY` L41–41

### `net/minecraft/world/level/levelgen/densityfunction/DensityFunctions.java`

- class `DensityFunctions` L44–483

- method `DensityFunctions#bootstrap` L59–99

- method `DensityFunctions#yClampedGradient` L305–314

- method `DensityFunctions#yClampedGradient` L316–325

- method `DensityFunctions#upscale` L182–188

- field `DensityFunctions#DIRECT_CODEC` L50–56

- field `DensityFunctions#FULL_DIRECT_CODEC` L47–49

### `net/minecraft/world/level/levelgen/blending/BlendingData.java`

- class `BlendingData` L37–440

- method `BlendingData#calculateData` L130–174

- method `BlendingData#getDensityColumn` L221–244

- method `BlendingData#getBiomeColumn` L246–269

- method `BlendingData#getHeightAtXZ` L185–205

- field `BlendingData#SURFACE_BLOCKS` L52–64

- field `BlendingData.Packed#CODEC` L424–432

### `net/minecraft/world/level/levelgen/densityfunction/op/upscale/UpscaleFunction.java`

- class `UpscaleFunction` L23–417

- method `UpscaleFunction.Axis#planUpsample` L81–128

- method `UpscaleFunction.Sampler#sampleAndUpscale` L340–386

- method `UpscaleFunction.NearestNeighborSampler#upscale` L218–262

- method `UpscaleFunction.Sampler#sampleAndUpscaleFallback` L306–338

- field `UpscaleFunction#CODEC` L24–32

- field `UpscaleFunction.Axis#CODEC` L72–78

## 跨模块关系（静态导入证据）

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/debug/DebugEntryChunkGeneration.java:14` 导入 `net.minecraft.world.level.levelgen.RandomState`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:124` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/WeatherEffectRenderer.java:33` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EnderDragonRenderer.java:23` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/HeightmapTypeArgument.java:8` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:38` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:118` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicateType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/loot/LootTableProvider.java:19` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:75` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkPacketData.java:24` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:77` 导入 `net.minecraft.world.level.levelgen.NoiseGeneratorSettings`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:55` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/PlaceCommand.java:37` 导入 `net.minecraft.world.level.levelgen.RandomState`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:101` 导入 `net.minecraft.world.level.levelgen.RandomState`

- 被引用 [标签](tags.md)：`net/minecraft/tags/FlatLevelGeneratorPresetTags.java:5` 导入 `net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorPreset`

- 被引用 [工具](util.md)：`net/minecraft/util/RandomSource.java:4` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomSequence.java:8` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:132` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/MoveToSkySeeingSpot.java:11` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/StrollThroughVillageGoal.java:11` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/village/VillageSiege.java:19` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/MapItem.java:28` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/CommonLevelAccessor.java:9` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:38` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/FireflyBushBlock.java:14` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:44` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:47` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/Aquifer.java:8` 导入 `net.minecraft.SharedConstants`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/Aquifer.java:9` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/Aquifer.java:12` 导入 `net.minecraft.util.Mth`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/Aquifer.java:14` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/Aquifer.java:15` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/Aquifer.java:16` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/Beardifier.java:17` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/levelgen/ChunkTerrainBuilder.java:9` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/ChunkTerrainBuilder.java:11` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/ChunkTerrainBuilder.java:16` 导入 `net.minecraft.world.level.chunk.BlockColumn`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:15` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:16` 导入 `net.minecraft.resources.RegistryOps`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:17` 导入 `net.minecraft.server.level.WorldGenRegion`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:19` 导入 `net.minecraft.world.entity.AgeableMob`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/GeodeBlockSettings.java:13` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 依赖 [网络](network.md)：`net/minecraft/world/level/levelgen/Heightmap.java:12` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/levelgen/NoiseGeneratorSettings.java:11` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:6` 导入 `net.minecraft.world.attribute.EnvironmentAttributes`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [统计](stats.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:6` 导入 `net.minecraft.stats.ServerStatsCounter`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:18` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/levelgen/WorldDimensions.java:35` 导入 `net.minecraft.world.level.storage.PrimaryLevelData`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/levelgen/WorldGenSettings.java:10` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/levelgen/blockpredicates/BlockPredicate.java:6` 导入 `net.minecraft.advancements.predicates.StatePropertiesPredicate`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/levelgen/blockpredicates/UnobstructedPredicate.java:8` 导入 `net.minecraft.world.phys.shapes.Shapes`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:13` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/levelgen/flat/FlatLevelGeneratorPreset.java:8` 导入 `net.minecraft.world.item.Item`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/flat/FlatLevelGeneratorPresets.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BlockPredicateFilter.java:7` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/ScatteredFeaturePiece.java:7` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelDataAndDimensions.java:3` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

## 排错

地形断层先检查采样坐标和噪声设置。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-levelgen NoiseBasedChunkGenerator
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref NoiseBasedChunkGenerator
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/levelgen/NoiseBasedChunkGenerator.java:48"
```

## 包覆盖

- `net.minecraft.world.level.levelgen`：43 文件

- `net.minecraft.world.level.levelgen.blending`：3 文件

- `net.minecraft.world.level.levelgen.blockpredicates`：22 文件

- `net.minecraft.world.level.levelgen.carver`：5 文件

- `net.minecraft.world.level.levelgen.densityfunction`：19 文件

- `net.minecraft.world.level.levelgen.densityfunction.generator`：8 文件

- `net.minecraft.world.level.levelgen.densityfunction.op`：15 文件

- `net.minecraft.world.level.levelgen.densityfunction.op.upscale`：4 文件

- `net.minecraft.world.level.levelgen.flat`：5 文件

- `net.minecraft.world.level.levelgen.heightproviders`：9 文件

- `net.minecraft.world.level.levelgen.material`：4 文件

- `net.minecraft.world.level.levelgen.material.condition`：14 文件

- `net.minecraft.world.level.levelgen.material.rule`：8 文件

- `net.minecraft.world.level.levelgen.presets`：3 文件

- `net.minecraft.world.level.levelgen.synth`：11 文件
