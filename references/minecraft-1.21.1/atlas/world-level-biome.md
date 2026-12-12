# 群系 · 1.21.1

[全局地图](index.md)

## 工作流

从气候采样追到群系持有者再查生成设置。

## 关键符号（归档行号）

### `net/minecraft/world/level/biome/Biome.java`

- class `Biome` L35–418

- method `Biome#shouldFreeze` L136–162

- method `Biome.BiomeBuilder#toString` L325–341

- method `Biome#getTemperature` L115–130

- method `Biome#shouldSnow` L176–191

- field `Biome.TemperatureModifier#FROZEN` L383–398

- field `Biome.ClimateSettings#CODEC` L345–355

### `net/minecraft/world/level/biome/OverworldBiomeBuilder.java`

- class `OverworldBiomeBuilder` L20–1146

- method `OverworldBiomeBuilder#addMidSlice` L477–649

- method `OverworldBiomeBuilder#addLowSlice` L651–787

- method `OverworldBiomeBuilder#addHighSlice` L357–475

- method `OverworldBiomeBuilder#addValleys` L789–901

- field `OverworldBiomeBuilder#erosions` L50–58

- field `OverworldBiomeBuilder#temperatures` L36–42

### `net/minecraft/world/level/biome/Climate.java`

- class `Climate` L27–563

- method `Climate.RTree#build` L276–319

- method `Climate.SpawnFinder#getSpawnPositionAndFitness` L529–551

- method `Climate.RTree#buildParameterSpace` L369–388

- method `Climate.SpawnFinder#radialSearch` L508–527

- field `Climate.ParameterPoint#CODEC` L212–226

- field `Climate.Parameter#CODEC` L92–101

### `net/minecraft/world/level/biome/BiomeSpecialEffects.java`

- class `BiomeSpecialEffects` L14–254

- method `BiomeSpecialEffects#BiomeSpecialEffects` L47–73

- method `BiomeSpecialEffects.Builder#build` L197–212

- method `BiomeSpecialEffects.Builder#fogColor` L137–140

- method `BiomeSpecialEffects.Builder#waterColor` L142–145

- field `BiomeSpecialEffects#CODEC` L15–33

- field `BiomeSpecialEffects.GrassColorModifier#SWAMP` L228–234

### `net/minecraft/world/level/biome/BiomeSource.java`

- class `BiomeSource` L27–169

- method `BiomeSource#findBiomeHorizontal` L108–162

- method `BiomeSource#findClosestBiome3d` L78–105

- method `BiomeSource#getBiomesWithin` L44–68

- method `BiomeSource#findBiomeHorizontal` L71–75

- field `BiomeSource#possibleBiomes` L29–31

- field `BiomeSource#CODEC` L28–28

### `net/minecraft/world/level/biome/MobSpawnSettings.java`

- class `MobSpawnSettings` L28–156

- method `MobSpawnSettings.Builder#build` L99–108

- method `MobSpawnSettings#MobSpawnSettings` L55–63

- method `MobSpawnSettings.SpawnerData#SpawnerData` L144–149

- method `MobSpawnSettings.Builder#addSpawn` L84–87

- field `MobSpawnSettings#CODEC` L33–50

- field `MobSpawnSettings.SpawnerData#CODEC` L122–135

### `net/minecraft/world/level/biome/BiomeGenerationSettings.java`

- class `BiomeGenerationSettings` L33–139

- method `BiomeGenerationSettings#BiomeGenerationSettings` L57–69

- method `BiomeGenerationSettings.PlainBuilder#build` L132–137

- method `BiomeGenerationSettings.PlainBuilder#addFeature` L115–119

- method `BiomeGenerationSettings.PlainBuilder#addFeatureStepsUpTo` L126–130

- field `BiomeGenerationSettings#CODEC` L36–51

- field `BiomeGenerationSettings#LOGGER` L34–34

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/LocationPredicate.java:15` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:237` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:62` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:20` 导入 `net.minecraft.world.level.biome.Biomes`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BiomeColors.java:6` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/sounds/BiomeAmbientSoundsHandler.java:16` 导入 `net.minecraft.world.level.biome.AmbientAdditionsSettings`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:74` 导入 `net.minecraft.world.level.biome.BiomeSource`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:61` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:45` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:47` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:145` 导入 `net.minecraft.world.level.biome.BiomeManager`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/FillBiomeCommand.java:29` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:121` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BiomeTags.java:5` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/Fox.java:85` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BoneMealItem.java:18` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ColorResolver.java:3` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/biome/AmbientAdditionsSettings.java:6` 导入 `net.minecraft.core.Holder`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/biome/AmbientAdditionsSettings.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/biome/AmbientParticleSettings.java:6` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [工具](util.md)：`net/minecraft/world/level/biome/AmbientParticleSettings.java:8` 导入 `net.minecraft.util.RandomSource`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/biome/Biome.java:11` 导入 `net.minecraft.Util`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/biome/Biome.java:16` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/biome/Biome.java:17` 导入 `net.minecraft.resources.RegistryFileCodec`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/biome/Biome.java:22` 导入 `net.minecraft.world.level.FoliageColor`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/biome/Biome.java:26` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/biome/Biome.java:28` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/biome/Biome.java:29` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/biome/Biome.java:32` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:28` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:30` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/biome/MobSpawnSettings.java:24` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/biome/MultiNoiseBiomeSourceParameterLists.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/Block.java:49` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:38` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:10` 导入 `net.minecraft.world.level.biome.OverworldBiomeBuilder`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/SnowAndFreezeFeature.java:7` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:7` 导入 `net.minecraft.world.level.biome.Biome`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:29` 导入 `net.minecraft.world.level.biome.Biome`

## 排错

分布偏移先核对四分之一坐标换算。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-biome Biome
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Biome
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/biome/Biome.java:35"
```

## 包覆盖

- `net.minecraft.world.level.biome`：22 文件
