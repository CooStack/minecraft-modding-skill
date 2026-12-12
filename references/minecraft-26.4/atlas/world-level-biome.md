# 群系 · 26.4

[全局地图](index.md)

## 工作流

从气候采样追到群系持有者再查生成设置。

## 关键符号（归档行号）

### `net/minecraft/world/level/biome/Biome.java`

- class `Biome` L49–486

- method `Biome#validateRegistry` L98–140

- method `Biome#shouldFreeze` L209–233

- method `Biome#getTemperature` L188–203

- method `Biome.BiomeBuilder#toString` L397–411

- field `Biome.TemperatureModifier#FROZEN` L451–466

- field `Biome#FROZEN_TEMPERATURE_NOISE` L71–80

### `net/minecraft/world/level/biome/OverworldBiomeBuilder.java`

- class `OverworldBiomeBuilder` L28–1158

- method `OverworldBiomeBuilder#addMidSlice` L476–636

- method `OverworldBiomeBuilder#addLowSlice` L638–772

- method `OverworldBiomeBuilder#addHighSlice` L360–474

- method `OverworldBiomeBuilder#addValleys` L774–886

- field `OverworldBiomeBuilder#erosions` L58–66

- field `OverworldBiomeBuilder#temperatures` L44–50

### `net/minecraft/world/level/biome/Climate.java`

- class `Climate` L23–539

- method `Climate.RTree#build` L305–352

- method `Climate.ParameterList#validate` L151–172

- method `Climate.RTree#buildParameterSpace` L402–421

- method `Climate.RTree.SubTree#search` L487–506

- field `Climate.ParameterPoint#CODEC` L246–257

- field `Climate.Parameter#CODEC` L88–97

### `net/minecraft/world/level/biome/CachedChunkBiomeResolver.java`

- class `CachedChunkBiomeResolver` L12–204

- method `CachedChunkBiomeResolver#getBiome` L162–196

- method `CachedChunkBiomeResolver#fillUpscaledBiomes` L97–119

- method `CachedChunkBiomeResolver#fill` L37–56

- method `CachedChunkBiomeResolver#fillWithQuery` L140–159

- field `CachedChunkBiomeResolver#QUART_PER_SECTION` L13–13

- field `CachedChunkBiomeResolver#MARGIN` L14–14

### `net/minecraft/world/level/biome/MobSpawnSettings.java`

- class `MobSpawnSettings` L27–183

- method `MobSpawnSettings.Builder#addSpawn` L91–101

- method `MobSpawnSettings.SpawnerData#toString` L172–181

- method `MobSpawnSettings#MobSpawnSettings` L59–65

- method `MobSpawnSettings.Builder#build` L139–144

- field `MobSpawnSettings#CODEC` L41–55

- field `MobSpawnSettings#NO_SPAWNS` L32–40

### `net/minecraft/world/level/biome/BiomeSource.java`

- class `BiomeSource` L28–178

- method `BiomeSource#findBiomeHorizontal` L93–151

- method `BiomeSource#findClosestBiome3d` L57–91

- method `BiomeSource#findBiomeHorizontal` L45–55

- method `BiomeSource#createResolverForChunk` L164–174

- field `BiomeSource#possibleBiomes` L30–32

- field `BiomeSource#CODEC` L29–29

### `net/minecraft/world/level/biome/MultiNoiseBiomeSource.java`

- class `MultiNoiseBiomeSource` L20–123

- method `MultiNoiseBiomeSource#createResolverForChunk` L67–97

- method `MultiNoiseBiomeSource#addDebugInfo` L105–122

- method `MultiNoiseBiomeSource#parameters` L41–44

- method `MultiNoiseBiomeSource#stable` L56–59

- field `MultiNoiseBiomeSource#PRESET_CODEC` L23–25

- field `MultiNoiseBiomeSource#ENTRY_CODEC` L21–21

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/LocationPredicate.java:14` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/debug/DebugEntryBiome.java:10` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:18` 导入 `net.minecraft.world.level.biome.Biomes`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BiomeColors.java:6` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:105` 导入 `net.minecraft.world.level.biome.BiomeSource`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:61` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:62` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:69` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/FillBiomeCommand.java:29` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:124` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BiomeTags.java:5` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/attribute/AttributeTypes.java:15` 导入 `net.minecraft.world.level.biome.MobSpawnSettings`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/chicken/ChickenVariants.java:15` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BoneMealItem.java:17` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ColorResolver.java:3` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/biome/Biome.java:15` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/biome/Biome.java:19` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/biome/Biome.java:21` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [工具](util.md)：`net/minecraft/world/level/biome/Biome.java:22` 导入 `net.minecraft.util.InclusiveRange`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/biome/Biome.java:25` 导入 `net.minecraft.world.attribute.EnvironmentAttribute`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/biome/Biome.java:30` 导入 `net.minecraft.world.level.DryFoliageColor`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/biome/Biome.java:35` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/biome/Biome.java:37` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/biome/Biome.java:38` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/biome/Biome.java:40` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/biome/Biome.java:45` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:17` 导入 `net.minecraft.tags.FeatureTags`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:21` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/biome/BiomeResolver.java:5` 导入 `net.minecraft.world.level.chunk.PalettedContainer`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/biome/BiomeSource.java:15` 导入 `net.minecraft.SharedConstants`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/biome/MobSpawnSettings.java:21` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/biome/MultiNoiseBiomeSourceParameterLists.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/Block.java:61` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:37` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/ChunkTerrainBuilder.java:11` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/SnowAndFreezeFeature.java:8` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:7` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:32` 导入 `net.minecraft.world.level.biome.Biome`

## 排错

分布偏移先核对四分之一坐标换算。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-biome Biome
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Biome
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/biome/Biome.java:49"
```

## 包覆盖

- `net.minecraft.world.level.biome`：22 文件
