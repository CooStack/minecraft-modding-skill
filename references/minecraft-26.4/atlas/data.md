# 数据生成 · 26.4

[全局地图](index.md)

## 工作流

从提供者注册追到输出路径与缓存。

## 关键符号（归档行号）

### `net/minecraft/data/DataGenerator.java`

- class `DataGenerator` L16–121

- method `DataGenerator.Cached#run` L54–72

- method `DataGenerator.PackGenerator#addProvider` L86–98

- method `DataGenerator.Uncached#run` L107–119

- method `DataGenerator.Cached#Cached` L46–51

- field `DataGenerator#LOGGER` L17–17

- field `DataGenerator#vanillaPackOutput` L18–18

### `net/minecraft/data/recipes/packs/VanillaRecipeProvider.java`

- class `VanillaRecipeProvider` L63–2677

- method `VanillaRecipeProvider#buildRecipes` L96–2647

- method `VanillaRecipeProvider#smithingTrims` L2649–2670

- method `VanillaRecipeProvider#create` L81–93

- method `VanillaRecipeProvider#VanillaRecipeProvider` L77–79

- field `VanillaRecipeProvider#GOLD_SMELTABLES` L67–69

- field `VanillaRecipeProvider#COAL_SMELTABLES` L64–64

### `net/minecraft/data/loot/packs/VanillaChestLoot.java`

- class `VanillaChestLoot` L53–2548

- method `VanillaChestLoot#run` L69–1327

- method `VanillaChestLoot#abandonedCampLootTables` L2288–2501

- method `VanillaChestLoot#spawnerLootTables` L1329–1445

- method `VanillaChestLoot#endCityTreasureLootTable` L1670–1767

- field `VanillaChestLoot#output` L54–54

- field `VanillaChestLoot#biomes` L55–55

### `net/minecraft/data/tags/VanillaBlockTagsProvider.java`

- class `VanillaBlockTagsProvider` L17–1765

- method `VanillaBlockTagsProvider#addTags` L32–1764

- method `VanillaBlockTagsProvider#tag` L22–29

- method `VanillaBlockTagsProvider#VanillaBlockTagsProvider` L18–20

- method `VanillaBlockTagsProvider#convertElement` L25–27

### `net/minecraft/data/loot/packs/VanillaBlockLoot.java`

- class `VanillaBlockLoot` L62–1468

- method `VanillaBlockLoot#generate` L91–1398

- method `VanillaBlockLoot#createPitcherCropLoot` L1420–1452

- method `VanillaBlockLoot#createDecoratedPotTable` L1400–1418

- method `VanillaBlockLoot#createMobSkullDrop` L1454–1467

- field `VanillaBlockLoot#EXPLOSION_RESISTANT` L64–84

- field `VanillaBlockLoot#JUNGLE_LEAVES_SAPLING_CHANGES` L63–63

### `net/minecraft/data/loot/packs/VanillaEntityLoot.java`

- class `VanillaEntityLoot` L44–1358

- method `VanillaEntityLoot#generate` L50–1306

- method `VanillaEntityLoot#elderGuardianLootTable` L1308–1357

- method `VanillaEntityLoot#VanillaEntityLoot` L45–47

### `net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java`

- class `VanillaAdventureAdvancements` L112–1255

- method `VanillaAdventureAdvancements#generate` L207–1020

- method `VanillaAdventureAdvancements#validateMobsToKill` L1206–1254

- method `VanillaAdventureAdvancements#createMonsterHunterAdvancement` L1026–1054

- method `VanillaAdventureAdvancements#placedBlockActivatesCreakingHeart` L1086–1110

- field `VanillaAdventureAdvancements#MOBS_TO_KILL` L121–164

- field `VanillaAdventureAdvancements#EXCEPTIONS_BY_EXPECTED_CATEGORIES` L118–120

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:12` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [客户端](client.md)：`net/minecraft/client/data/AtlasProvider.java:19` 导入 `net.minecraft.data.AtlasIds`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:57` 导入 `net.minecraft.data.AtlasIds`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BreakingItemParticle.java:11` 导入 `net.minecraft.data.AtlasIds`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/MapRenderer.java:13` 导入 `net.minecraft.data.AtlasIds`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/PaintingRenderer.java:16` 导入 `net.minecraft.data.AtlasIds`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/ModelManager.java:40` 导入 `net.minecraft.data.AtlasIds`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrySetBuilder.java:19` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/MultiRegistryBootstrap.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [资源标识](resources.md)：`net/minecraft/data/AtlasIds.java:3` 导入 `net.minecraft.resources.Identifier`

- 依赖 [注册表](core-registries.md)：`net/minecraft/data/BlockFamilies.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [方块](world-level-block.md)：`net/minecraft/data/BlockFamilies.java:7` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [工具](util.md)：`net/minecraft/data/BlockFamily.java:6` 导入 `net.minecraft.util.StringUtil`

- 依赖 [基础设施](base.md)：`net/minecraft/data/DataGenerator.java:12` 导入 `net.minecraft.WorldVersion`

- 依赖 [服务端](server.md)：`net/minecraft/data/DataGenerator.java:13` 导入 `net.minecraft.server.Bootstrap`

- 依赖 [核心容器](core.md)：`net/minecraft/data/DataProvider.java:22` 导入 `net.minecraft.core.HolderGetter`

- 依赖 [数据组件](core-component.md)：`net/minecraft/data/DispenseBehaviors.java:5` 导入 `net.minecraft.core.component.BlockTransformer`

- 依赖 [声音](sounds.md)：`net/minecraft/data/DispenseBehaviors.java:34` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [物品](world-item.md)：`net/minecraft/data/DispenseBehaviors.java:38` 导入 `net.minecraft.world.item.component.BlockTransformers`

- 依赖 [物理](world-phys.md)：`net/minecraft/data/DispenseBehaviors.java:39` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [文本](network-chat.md)：`net/minecraft/data/Main.java:55` 导入 `net.minecraft.network.chat.Component`

- 依赖 [游戏规则](world.md)：`net/minecraft/data/Main.java:58` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/data/Main.java:61` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/data/Main.java:63` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/data/Main.java:64` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [进度](advancements.md)：`net/minecraft/data/advancements/AdvancementProvider.java:4` 导入 `net.minecraft.advancements.Advancement`

- 依赖 [标签](tags.md)：`net/minecraft/data/advancements/AdvancementSubProvider.java:9` 导入 `net.minecraft.tags.DamageTypeTags`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/data/advancements/AdvancementSubProvider.java:10` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [实体](world-entity.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:79` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:86` 导入 `net.minecraft.world.item.crafting.Recipe`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:99` 导入 `net.minecraft.world.level.block.state.properties.BlockStateProperties`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:103` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:42` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [世界](world-level.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:48` 导入 `net.minecraft.world.level.Level`

- 依赖 [命令](commands.md)：`net/minecraft/data/info/CommandsReport.java:5` 导入 `net.minecraft.commands.Commands`

- 依赖 [网络](network.md)：`net/minecraft/data/info/PacketReport.java:12` 导入 `net.minecraft.network.ProtocolInfo`

- 依赖 [协议](network-protocol.md)：`net/minecraft/data/info/PacketReport.java:13` 导入 `net.minecraft.network.protocol.configuration.ConfigurationProtocols`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/data/loot/LootTableProvider.java:19` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 依赖 [资源包](server-packs.md)：`net/minecraft/data/metadata/PackMetadataGenerator.java:15` 导入 `net.minecraft.server.packs.FeatureFlagsMetadataSection`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/data/registries/VanillaRegistries.java:70` 导入 `net.minecraft.world.level.levelgen.placement.BiomeFilter`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/data/structures/NbtToSnbt.java:21` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/data/structures/NbtToSnbt.java:27` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/data/tags/FeatureTagsProvider.java:9` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/data/tags/FluidTagsProvider.java:8` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/data/tags/PoiTypeTagsProvider.java:8` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/data/worldgen/DimensionTypes.java:5` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/data/worldgen/features/EndFeatures.java:7` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestEnvironments.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:10` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:62` 导入 `net.minecraft.data.worldgen.features.MiscOverworldFeatures`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/clock/WorldClocks.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageTypes.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/SulfurCubeArchetypes.java:12` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/HoneycombItem.java:16` 导入 `net.minecraft.data.recipes.RecipeCategory`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/MultiNoiseBiomeSourceParameterLists.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/Blocks.java:14` 导入 `net.minecraft.data.worldgen.features.CaveFeatures`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerPatterns.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/dimension/end/EnderDragonFight.java:25` 导入 `net.minecraft.data.worldgen.features.EndFeatures`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/NoiseGeneratorSettings.java:11` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/treedecorators/PaleMossDecorator.java:12` 导入 `net.minecraft.data.worldgen.features.VegetationFeatures`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pools/FeaturePoolElement.java:12` 导入 `net.minecraft.data.worldgen.Pools`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/predicates/LootPredicates.java:13` 导入 `net.minecraft.data.worldgen.BootstrapContext`

## 排错

文件缺失检查启用条件和命名空间。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic data DataGenerator
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref DataGenerator
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/data/DataGenerator.java:16"
```

## 包覆盖

- `net.minecraft.data`：11 文件

- `net.minecraft.data.advancements`：3 文件

- `net.minecraft.data.advancements.packs`：7 文件

- `net.minecraft.data.info`：9 文件

- `net.minecraft.data.loot`：5 文件

- `net.minecraft.data.loot.packs`：16 文件

- `net.minecraft.data.metadata`：2 文件

- `net.minecraft.data.recipes`：17 文件

- `net.minecraft.data.recipes.packs`：3 文件

- `net.minecraft.data.registries`：5 文件

- `net.minecraft.data.structures`：5 文件

- `net.minecraft.data.tags`：30 文件

- `net.minecraft.data.worldgen`：31 文件

- `net.minecraft.data.worldgen.biome`：5 文件

- `net.minecraft.data.worldgen.features`：11 文件

- `net.minecraft.data.worldgen.material`：6 文件

- `net.minecraft.data.worldgen.placement`：11 文件
