# 特征生成 · 1.21.1

[全局地图](index.md)

## 工作流

从配置解码追到放置返回值。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/feature/Feature.java`

- class `Feature` L58–236

- method `Feature#checkNeighbors` L207–218

- method `Feature#markAboveForPostProcessing` L224–235

- method `Feature#safeSetBlock` L181–185

- method `Feature#place` L189–193

- field `Feature#NO_BONEMEAL_FLOWER` L62–64

- field `Feature#REPLACE_SINGLE_BLOCK` L69–71

### `net/minecraft/world/level/levelgen/feature/IcebergFeature.java`

- class `IcebergFeature` L14–295

- method `IcebergFeature#place` L20–72

- method `IcebergFeature#generateCutOut` L74–113

- method `IcebergFeature#smooth` L259–294

- method `IcebergFeature#generateIcebergBlock` L146–174

### `net/minecraft/world/level/levelgen/feature/LargeDripstoneFeature.java`

- class `LargeDripstoneFeature` L20–246

- method `LargeDripstoneFeature#place` L26–95

- method `LargeDripstoneFeature.LargeDripstone#placeBlocks` L175–208

- method `LargeDripstoneFeature.LargeDripstone#moveBackUntilBaseIsInsideStoneAndShrinkRadiusIfNecessary` L147–169

- method `LargeDripstoneFeature#placeDebugMarkers` L105–118

- field `LargeDripstoneFeature.LargeDripstone#root` L121–121

- field `LargeDripstoneFeature.LargeDripstone#pointingUp` L122–122

### `net/minecraft/world/level/levelgen/feature/TreeFeature.java`

- class `TreeFeature` L33–233

- method `TreeFeature#updateLeaves` L170–232

- method `TreeFeature#place` L120–168

- method `TreeFeature#doPlace` L56–91

- method `TreeFeature#getMaxFreeTreeHeight` L93–112

- field `TreeFeature#BLOCK_UPDATE_FLAGS` L34–34

### `net/minecraft/world/level/levelgen/feature/foliageplacers/FoliagePlacer.java`

- class `FoliagePlacer` L20–217

- method `FoliagePlacer#placeLeavesRowWithHangingLeavesBelow` L115–151

- method `FoliagePlacer#placeLeavesRow` L92–113

- method `FoliagePlacer#tryPlaceLeaf` L169–186

- method `FoliagePlacer#tryPlaceExtension` L153–167

- field `FoliagePlacer#CODEC` L21–23

- field `FoliagePlacer#radius` L24–24

### `net/minecraft/world/level/levelgen/feature/DripstoneClusterFeature.java`

- class `DripstoneClusterFeature` L21–216

- method `DripstoneClusterFeature#placeColumn` L53–146

- method `DripstoneClusterFeature#place` L27–51

- method `DripstoneClusterFeature#canPlacePool` L164–181

- method `DripstoneClusterFeature#getChanceOfStalagmiteOrStalactite` L200–211

### `net/minecraft/world/level/levelgen/feature/SpikeFeature.java`

- class `SpikeFeature` L31–215

- method `SpikeFeature#placeSpike` L68–131

- method `SpikeFeature#place` L49–66

- method `SpikeFeature.SpikeCacheLoader#load` L198–213

- method `SpikeFeature.EndSpike#EndSpike` L151–165

- field `SpikeFeature.EndSpike#CODEC` L134–143

- field `SpikeFeature#SPIKE_CACHE` L34–36

## 跨模块关系（静态导入证据）

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:32` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:92` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [数据生成](data.md)：`net/minecraft/data/worldgen/features/AquaticFeatures.java:8` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:55` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/PlaceCommand.java:34` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/boss/enderdragon/EnderDragon.java:46` 导入 `net.minecraft.world.level.levelgen.feature.EndPodiumFeature`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/enchantment/Enchantments.java:62` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:28` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/EndPortalBlock.java:20` 导入 `net.minecraft.world.level.levelgen.feature.EndPlatformFeature`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:25` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/dimension/end/DragonRespawnAnimation.java:10` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/GeodeBlockSettings.java:12` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:6` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:7` 导入 `net.minecraft.util.RandomSource`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:8` 导入 `net.minecraft.world.level.LevelAccessor`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/feature/BambooFeature.java:8` 导入 `net.minecraft.world.level.block.BambooStalkBlock`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/feature/BambooFeature.java:12` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:6` 导入 `net.minecraft.Util`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:10` 导入 `net.minecraft.world.RandomizableContainer`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:17` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/feature/ConfiguredFeature.java:9` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/levelgen/feature/ConfiguredFeature.java:11` 导入 `net.minecraft.resources.RegistryFileCodec`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/feature/ConfiguredFeature.java:14` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/levelgen/feature/DesertWellFeature.java:11` 导入 `net.minecraft.world.level.block.entity.BlockEntityType`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:17` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/feature/FossilFeature.java:14` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/levelgen/feature/GeodeFeature.java:26` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/levelgen/feature/LargeDripstoneFeature.java:18` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/levelgen/feature/MonsterRoomFeature.java:12` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/feature/SnowAndFreezeFeature.java:7` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:18` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pieces/PieceGenerator.java:7` 导入 `net.minecraft.world.level.levelgen.feature.configurations.FeatureConfiguration`

## 排错

地形已生成却无特征时检查基岩替换条件与高度。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-levelgen-feature Feature
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Feature
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/levelgen/feature/Feature.java:58"
```

## 包覆盖

- `net.minecraft.world.level.levelgen.feature`：72 文件

- `net.minecraft.world.level.levelgen.feature.configurations`：36 文件

- `net.minecraft.world.level.levelgen.feature.featuresize`：5 文件

- `net.minecraft.world.level.levelgen.feature.foliageplacers`：14 文件

- `net.minecraft.world.level.levelgen.feature.rootplacers`：6 文件

- `net.minecraft.world.level.levelgen.feature.stateproviders`：12 文件

- `net.minecraft.world.level.levelgen.feature.treedecorators`：9 文件

- `net.minecraft.world.level.levelgen.feature.trunkplacers`：12 文件
