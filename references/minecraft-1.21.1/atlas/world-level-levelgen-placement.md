# 放置规则 · 1.21.1

[全局地图](index.md)

## 工作流

逐层记录修饰器前后的候选坐标。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/placement/PlacedFeature.java`

- class `PlacedFeature` L21–69

- method `PlacedFeature#placeWithContext` L44–59

- method `PlacedFeature#place` L36–38

- method `PlacedFeature#placeWithBiomeCheck` L40–42

- method `PlacedFeature#getFeatures` L61–63

- field `PlacedFeature#DIRECT_CODEC` L22–28

- field `PlacedFeature#LIST_OF_LISTS_CODEC` L31–34

### `net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java`

- class `CountOnEveryLayerPlacement` L15–89

- method `CountOnEveryLayerPlacement#getPositions` L34–57

- method `CountOnEveryLayerPlacement#findOnGroundYPosition` L64–84

- method `CountOnEveryLayerPlacement#CountOnEveryLayerPlacement` L21–23

- method `CountOnEveryLayerPlacement#of` L25–27

- field `CountOnEveryLayerPlacement#CODEC` L16–18

- field `CountOnEveryLayerPlacement#count` L19–19

### `net/minecraft/world/level/levelgen/placement/EnvironmentScanPlacement.java`

- class `EnvironmentScanPlacement` L14–76

- method `EnvironmentScanPlacement#getPositions` L47–70

- method `EnvironmentScanPlacement#EnvironmentScanPlacement` L31–36

- method `EnvironmentScanPlacement#scanningFor` L38–40

- method `EnvironmentScanPlacement#scanningFor` L42–44

- field `EnvironmentScanPlacement#CODEC` L19–29

- field `EnvironmentScanPlacement#directionOfSearch` L15–15

### `net/minecraft/world/level/levelgen/placement/PlacementContext.java`

- class `PlacementContext` L15–54

- method `PlacementContext#PlacementContext` L20–25

- method `PlacementContext#getHeight` L27–29

- method `PlacementContext#getCarvingMask` L31–33

- method `PlacementContext#getBlockState` L35–37

- field `PlacementContext#level` L16–16

- field `PlacementContext#generator` L17–17

### `net/minecraft/world/level/levelgen/placement/RandomOffsetPlacement.java`

- class `RandomOffsetPlacement` L12–52

- method `RandomOffsetPlacement#getPositions` L41–46

- method `RandomOffsetPlacement#RandomOffsetPlacement` L35–38

- method `RandomOffsetPlacement#of` L23–25

- method `RandomOffsetPlacement#vertical` L27–29

- field `RandomOffsetPlacement#CODEC` L13–19

- field `RandomOffsetPlacement#xzSpread` L20–20

### `net/minecraft/world/level/levelgen/placement/FixedPlacement.java`

- class `FixedPlacement` L12–51

- method `FixedPlacement#getPositions` L28–41

- method `FixedPlacement#of` L19–21

- method `FixedPlacement#FixedPlacement` L23–25

- method `FixedPlacement#isSameChunk` L43–45

- field `FixedPlacement#CODEC` L13–16

- field `FixedPlacement#positions` L17–17

### `net/minecraft/world/level/levelgen/placement/HeightRangePlacement.java`

- class `HeightRangePlacement` L14–46

- method `HeightRangePlacement#HeightRangePlacement` L21–23

- method `HeightRangePlacement#of` L25–27

- method `HeightRangePlacement#uniform` L29–31

- method `HeightRangePlacement#triangle` L33–35

- field `HeightRangePlacement#CODEC` L15–18

- field `HeightRangePlacement#height` L19–19

## 跨模块关系（静态导入证据）

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:39` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:100` 导入 `net.minecraft.world.level.levelgen.placement.PlacementModifierType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/registries/RegistryPatchGenerator.java:13` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:57` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:30` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/GrassBlock.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:67` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/SurfaceRules.java:31` 导入 `net.minecraft.world.level.levelgen.placement.CaveSurface`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:6` 导入 `net.minecraft.util.RandomSource`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:7` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/placement/BlockPredicateFilter.java:8` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/placement/CarvingMaskPlacement.java:7` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:10` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:13` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:14` 导入 `net.minecraft.resources.RegistryFileCodec`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:17` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:18` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/placement/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pools/FeaturePoolElement.java:22` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

## 排错

候选归零时检查群系过滤与随机次数。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-levelgen-placement PlacedFeature
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref PlacedFeature
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/levelgen/placement/PlacedFeature.java:21"
```

## 包覆盖

- `net.minecraft.world.level.levelgen.placement`：24 文件
