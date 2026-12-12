# 放置规则 · 26.4

[全局地图](index.md)

## 工作流

逐层记录修饰器前后的候选坐标。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/placement/PlacedFeature.java`

- class `PlacedFeature` L17–42

- method `PlacedFeature#place` L29–32

- method `PlacedFeature#getFeatures` L34–36

- method `PlacedFeature#toString` L39–41

- field `PlacedFeature#DIRECT_CODEC` L18–23

- field `PlacedFeature#LIST_OF_LISTS_CODEC` L26–27

### `net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java`

- class `CountOnEveryLayerPlacement` L16–87

- method `CountOnEveryLayerPlacement#modify` L30–50

- method `CountOnEveryLayerPlacement#findOnGroundYPosition` L62–82

- method `CountOnEveryLayerPlacement#of` L21–23

- method `CountOnEveryLayerPlacement#of` L25–27

- field `CountOnEveryLayerPlacement#CODEC` L17–19

- field `CountOnEveryLayerPlacement#count` L16–16

### `net/minecraft/world/level/levelgen/placement/EnvironmentScanPlacement.java`

- class `EnvironmentScanPlacement` L14–76

- method `EnvironmentScanPlacement#modify` L39–65

- method `EnvironmentScanPlacement#scanningFor` L28–32

- method `EnvironmentScanPlacement#scanningFor` L34–36

- method `EnvironmentScanPlacement#modifyXzDomain` L68–70

- field `EnvironmentScanPlacement#CODEC` L16–26

- field `EnvironmentScanPlacement#directionOfSearch` L14–14

### `net/minecraft/world/level/levelgen/placement/FeaturePlacer.java`

- class `FeaturePlacer` L16–76

- method `FeaturePlacer#place` L36–75

- method `FeaturePlacer#FeaturePlacer` L23–26

- method `FeaturePlacer#place` L28–30

- method `FeaturePlacer#placeWithBiomeCheck` L32–34

- field `FeaturePlacer#level` L17–17

- field `FeaturePlacer#generator` L18–18

### `net/minecraft/world/level/levelgen/placement/OffsetPlacement.java`

- class `OffsetPlacement` L15–69

- method `OffsetPlacement#modifyXzDomain` L59–63

- method `OffsetPlacement#of` L25–27

- method `OffsetPlacement#ofTriangle` L29–31

- method `OffsetPlacement#vertical` L33–35

- field `OffsetPlacement#CODEC` L16–23

- field `OffsetPlacement#x` L15–15

### `net/minecraft/world/level/levelgen/placement/FixedPlacement.java`

- class `FixedPlacement` L13–59

- method `FixedPlacement#modifyXzDomain` L35–49

- method `FixedPlacement#modify` L23–32

- method `FixedPlacement#of` L18–20

- method `FixedPlacement#isSameChunk` L51–53

- field `FixedPlacement#CODEC` L14–16

- field `FixedPlacement#positions` L13–13

### `net/minecraft/world/level/levelgen/placement/RandomlySelectedPlacement.java`

- class `RandomlySelectedPlacement` L13–46

- method `RandomlySelectedPlacement#modifyXzDomain` L29–40

- method `RandomlySelectedPlacement#RandomlySelectedPlacement` L19–21

- method `RandomlySelectedPlacement#modify` L24–26

- method `RandomlySelectedPlacement#codec` L43–45

- field `RandomlySelectedPlacement#CODEC` L14–17

- field `RandomlySelectedPlacement#placements` L13–13

## 跨模块关系（静态导入证据）

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:39` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:136` 导入 `net.minecraft.world.level.levelgen.placement.PlacementModifier`

- 被引用 [数据生成](data.md)：`net/minecraft/data/registries/VanillaRegistries.java:70` 导入 `net.minecraft.world.level.levelgen.placement.BiomeFilter`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:85` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:40` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/GrassBlock.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:76` 导入 `net.minecraft.world.level.levelgen.placement.FeaturePlacer`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/CoralClawFeature.java:14` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/flat/FlatLevelGeneratorPresets.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:6` 导入 `net.minecraft.util.RandomSource`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:7` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/placement/BlockPredicateFilter.java:7` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/placement/EnvironmentScanPlacement.java:11` 导入 `net.minecraft.world.level.WorldGenLevel`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/placement/FeaturePlacer.java:8` 导入 `net.minecraft.SharedConstants`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/placement/FeaturePlacer.java:12` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/placement/FeaturePlacer.java:13` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:10` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pools/FeaturePoolElement.java:21` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

## 排错

候选归零时检查群系过滤与随机次数。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-levelgen-placement PlacedFeature
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref PlacedFeature
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/levelgen/placement/PlacedFeature.java:17"
```

## 包覆盖

- `net.minecraft.world.level.levelgen.placement`：26 文件
