# 特征生成 · 26.4

[全局地图](index.md)

## 工作流

从配置解码追到放置返回值。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/feature/Feature.java`

- class `Feature` L20–55

- method `Feature#markAboveForPostProcessing` L43–54

- method `Feature#safeSetBlock` L37–41

- method `Feature#getSubFeatures` L29–31

- method `Feature#setBlock` L33–35

- field `Feature#DIRECT_CODEC` L21–21

- field `Feature#CODEC` L22–22

### `net/minecraft/world/level/levelgen/feature/SpeleothemClusterFeature.java`

- class `SpeleothemClusterFeature` L33–396

- method `SpeleothemClusterFeature#placeColumn` L160–282

- method `SpeleothemClusterFeature#SpeleothemClusterFeature` L79–112

- method `SpeleothemClusterFeature#place` L138–158

- method `SpeleothemClusterFeature#canPlacePool` L314–331

- field `SpeleothemClusterFeature#CODEC` L50–77

- field `SpeleothemClusterFeature.PlacementOptions#CODEC` L385–394

### `net/minecraft/world/level/levelgen/feature/TreeFeature.java`

- class `TreeFeature` L42–358

- method `TreeFeature#place` L154–206

- method `TreeFeature#updateLeaves` L208–259

- method `TreeFeature#doPlace` L91–127

- method `TreeFeature#getMaxFreeTreeHeight` L129–146

- field `TreeFeature#CODEC` L53–66

- field `TreeFeature#trunkProvider` L43–43

### `net/minecraft/world/level/levelgen/feature/CrevasseFeature.java`

- class `CrevasseFeature` L30–340

- method `CrevasseFeature#appendBranchColumns` L157–222

- method `CrevasseFeature#carveColumn` L255–291

- method `CrevasseFeature#removeDisconnectedColumns` L122–155

- method `CrevasseFeature#place` L294–321

- field `CrevasseFeature#CODEC` L46–64

- field `CrevasseFeature#maxWidth` L31–31

### `net/minecraft/world/level/levelgen/feature/IcebergFeature.java`

- class `IcebergFeature` L15–299

- method `IcebergFeature#place` L26–81

- method `IcebergFeature#generateCutOut` L83–122

- method `IcebergFeature#smooth` L266–298

- method `IcebergFeature#carve` L124–155

- field `IcebergFeature#CODEC` L16–18

- field `IcebergFeature#state` L15–15

### `net/minecraft/world/level/levelgen/feature/LargeSpeleothemFeature.java`

- class `LargeSpeleothemFeature` L30–268

- method `LargeSpeleothemFeature#place` L66–118

- method `LargeSpeleothemFeature.LargeSpeleothem#placeBlocks` L195–226

- method `LargeSpeleothemFeature.LargeSpeleothem#moveBackUntilBaseIsInsideStoneAndShrinkRadiusIfNecessary` L167–189

- method `LargeSpeleothemFeature#makeSpeleothem` L120–130

- field `LargeSpeleothemFeature#CODEC` L43–58

- field `LargeSpeleothemFeature#baseBlock` L31–31

### `net/minecraft/world/level/levelgen/feature/OreFeature.java`

- class `OreFeature` L19–232

- method `OreFeature#doPlace` L65–231

- method `OreFeature#place` L45–63

- method `OreFeature#OreFeature` L27–29

- method `OreFeature#OreFeature` L31–33

- field `OreFeature#CODEC` L20–20

- field `OreFeature#STRIDE` L21–21

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:55` 导入 `net.minecraft.world.level.levelgen.feature.FeatureCountTracker`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/FeatureArgument.java:7` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:39` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:123` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [数据生成](data.md)：`net/minecraft/data/tags/FeatureTagsProvider.java:9` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:80` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/PlaceCommand.java:39` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [标签](tags.md)：`net/minecraft/tags/FeatureTags.java:5` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/SulfurCubeArchetypes.java:34` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/component/BlockTransformers.java:24` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.CopyPropertiesProvider`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:21` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BonemealableFeaturePlacerBlock.java:12` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:21` 导入 `net.minecraft.world.level.levelgen.feature.EndGatewayFeature`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:75` 导入 `net.minecraft.world.level.levelgen.feature.FeatureCountTracker`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/dimension/end/DragonRespawnStage.java:12` 导入 `net.minecraft.world.level.levelgen.feature.EndSpikeFeature`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/GeodeBlockSettings.java:13` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:7` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:8` 导入 `net.minecraft.util.RandomSource`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:9` 导入 `net.minecraft.world.level.LevelAccessor`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:12` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:13` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/feature/BambooFeature.java:11` 导入 `net.minecraft.world.level.block.BambooStalkBlock`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/feature/BlockReplacement.java:6` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.RuleTest`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:11` 导入 `net.minecraft.world.RandomizableContainer`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:18` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/feature/CoralClawFeature.java:14` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/levelgen/feature/EndGatewayFeature.java:11` 导入 `net.minecraft.world.level.block.entity.TheEndGatewayBlockEntity`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/levelgen/feature/EndSpikeFeature.java:20` 导入 `net.minecraft.world.entity.EntitySpawnReason`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/levelgen/feature/EndSpikeFeature.java:31` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/feature/Feature.java:11` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:15` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:16` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/levelgen/feature/GeodeFeature.java:34` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/feature/LargeSpeleothemFeature.java:7` 导入 `net.minecraft.SharedConstants`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/feature/SnowAndFreezeFeature.java:8` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/levelgen/feature/treedecorators/PaleMossDecorator.java:12` 导入 `net.minecraft.data.worldgen.features.VegetationFeatures`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/FeaturePlacer.java:13` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

## 排错

地形已生成却无特征时检查基岩替换条件与高度。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-levelgen-feature Feature
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Feature
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/levelgen/feature/Feature.java:20"
```

## 包覆盖

- `net.minecraft.world.level.levelgen.feature`：69 文件

- `net.minecraft.world.level.levelgen.feature.featuresize`：5 文件

- `net.minecraft.world.level.levelgen.feature.foliageplacers`：15 文件

- `net.minecraft.world.level.levelgen.feature.rootplacers`：6 文件

- `net.minecraft.world.level.levelgen.feature.stateproviders`：14 文件

- `net.minecraft.world.level.levelgen.feature.treedecorators`：14 文件

- `net.minecraft.world.level.levelgen.feature.trunkplacers`：13 文件
