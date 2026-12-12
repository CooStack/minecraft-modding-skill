# 数据生成 · 1.21.1

[全局地图](index.md)

## 工作流

从提供者注册追到输出路径与缓存。

## 关键符号（归档行号）

### `net/minecraft/data/DataGenerator.java`

- class `DataGenerator` L16–90

- method `DataGenerator#run` L32–50

- method `DataGenerator.PackGenerator#addProvider` L76–88

- method `DataGenerator#DataGenerator` L25–30

- method `DataGenerator.PackGenerator#PackGenerator` L70–74

- field `DataGenerator#LOGGER` L17–17

- field `DataGenerator#rootOutputFolder` L18–18

### `net/minecraft/data/models/BlockModelGenerators.java`

- class `BlockModelGenerators` L80–5610

- method `BlockModelGenerators#run` L4566–5269

- method `BlockModelGenerators#createStairs` L667–1007

- method `BlockModelGenerators#createTripwire` L3917–4228

- method `BlockModelGenerators#createChorusPlant` L2677–2830

- field `BlockModelGenerators#texturedModels` L90–127

- field `BlockModelGenerators#MULTIFACE_GENERATOR` L144–181

### `net/minecraft/data/recipes/packs/VanillaRecipeProvider.java`

- class `VanillaRecipeProvider` L53–2793

- method `VanillaRecipeProvider#buildRecipes` L84–2763

- method `VanillaRecipeProvider#smithingTrims` L2765–2789

- method `VanillaRecipeProvider#run` L70–81

- method `VanillaRecipeProvider#VanillaRecipeProvider` L65–67

- field `VanillaRecipeProvider#GOLD_SMELTABLES` L57–59

- field `VanillaRecipeProvider#COAL_SMELTABLES` L54–54

### `net/minecraft/data/loot/packs/VanillaChestLoot.java`

- class `VanillaChestLoot` L40–2221

- method `VanillaChestLoot#generate` L42–1273

- method `VanillaChestLoot#spawnerLootTables` L1275–1389

- method `VanillaChestLoot#bastionOtherLootTable` L1806–1902

- method `VanillaChestLoot#endCityTreasureLootTable` L1616–1707

- field `VanillaChestLoot#registries` L40–40

### `net/minecraft/data/tags/VanillaBlockTagsProvider.java`

- class `VanillaBlockTagsProvider` L11–1792

- method `VanillaBlockTagsProvider#addTags` L17–1791

- method `VanillaBlockTagsProvider#VanillaBlockTagsProvider` L12–14

### `net/minecraft/data/loot/packs/VanillaBlockLoot.java`

- class `VanillaBlockLoot` L62–1531

- method `VanillaBlockLoot#generate` L101–1474

- method `VanillaBlockLoot#createPitcherCropLoot` L1498–1530

- method `VanillaBlockLoot#createDecoratedPotTable` L1476–1496

- method `VanillaBlockLoot#VanillaBlockLoot` L96–98

- field `VanillaBlockLoot#EXPLOSION_RESISTANT` L64–94

- field `VanillaBlockLoot#JUNGLE_LEAVES_SAPLING_CHANGES` L63–63

### `net/minecraft/data/loot/packs/VanillaEntityLoot.java`

- class `VanillaEntityLoot` L41–1194

- method `VanillaEntityLoot#generate` L47–1145

- method `VanillaEntityLoot#elderGuardianLootTable` L1147–1193

- method `VanillaEntityLoot#VanillaEntityLoot` L42–44

## 跨模块关系（静态导入证据）

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/item/ItemProperties.java:8` 导入 `net.minecraft.data.models.ItemModelGenerators`

- 被引用 [命令](commands.md)：`net/minecraft/commands/Commands.java:38` 导入 `net.minecraft.data.registries.VanillaRegistries`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrySetBuilder.java:18` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [注册表](core-registries.md)：`net/minecraft/data/BlockFamilies.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [方块](world-level-block.md)：`net/minecraft/data/BlockFamilies.java:7` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [工具](util.md)：`net/minecraft/data/BlockFamily.java:7` 导入 `net.minecraft.util.StringUtil`

- 依赖 [基础设施](base.md)：`net/minecraft/data/CachedOutput.java:7` 导入 `net.minecraft.FileUtil`

- 依赖 [服务端](server.md)：`net/minecraft/data/DataGenerator.java:13` 导入 `net.minecraft.server.Bootstrap`

- 依赖 [核心容器](core.md)：`net/minecraft/data/DataProvider.java:20` 导入 `net.minecraft.core.HolderLookup`

- 依赖 [资源标识](resources.md)：`net/minecraft/data/DataProvider.java:21` 导入 `net.minecraft.resources.RegistryOps`

- 依赖 [文本](network-chat.md)：`net/minecraft/data/Main.java:56` 导入 `net.minecraft.network.chat.Component`

- 依赖 [游戏规则](world.md)：`net/minecraft/data/Main.java:58` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [物品](world-item.md)：`net/minecraft/data/Main.java:60` 导入 `net.minecraft.world.item.Item`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/data/Main.java:61` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/data/Main.java:63` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/data/Main.java:64` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [进度](advancements.md)：`net/minecraft/data/advancements/AdvancementProvider.java:10` 导入 `net.minecraft.advancements.Advancement`

- 依赖 [标签](tags.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:62` 导入 `net.minecraft.tags.DamageTypeTags`

- 依赖 [实体](world-entity.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:65` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:82` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [数据组件](core-component.md)：`net/minecraft/data/advancements/packs/VanillaHusbandryAdvancements.java:39` 导入 `net.minecraft.core.component.DataComponentPredicate`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:44` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [世界](world-level.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:48` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/data/info/BlockListReport.java:19` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [命令](commands.md)：`net/minecraft/data/info/CommandsReport.java:6` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [网络](network.md)：`net/minecraft/data/info/PacketReport.java:13` 导入 `net.minecraft.network.ConnectionProtocol`

- 依赖 [协议](network-protocol.md)：`net/minecraft/data/info/PacketReport.java:15` 导入 `net.minecraft.network.protocol.PacketType`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/data/loot/LootTableProvider.java:31` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 依赖 [资源包](server-packs.md)：`net/minecraft/data/metadata/PackMetadataGenerator.java:15` 导入 `net.minecraft.server.packs.FeatureFlagsMetadataSection`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/data/recipes/RecipeBuilder.java:8` 导入 `net.minecraft.world.item.crafting.CraftingBookCategory`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/data/registries/RegistryPatchGenerator.java:13` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/data/registries/VanillaRegistries.java:26` 导入 `net.minecraft.world.damagesource.DamageTypes`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/data/structures/NbtToSnbt.java:22` 导入 `net.minecraft.nbt.NbtAccounter`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/data/structures/StructureUpdater.java:8` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/data/tags/FluidTagsProvider.java:8` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/data/tags/PoiTypeTagsProvider.java:8` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/data/worldgen/biome/NetherBiomes.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [声音](sounds.md)：`net/minecraft/data/worldgen/biome/NetherBiomes.java:12` 导入 `net.minecraft.sounds.Musics`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/data/worldgen/features/AquaticFeatures.java:8` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/data/worldgen/features/EndFeatures.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/TestCommand.java:31` 导入 `net.minecraft.data.CachedOutput`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:12` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:69` 导入 `net.minecraft.data.worldgen.features.MiscOverworldFeatures`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageTypes.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/WolfVariants.java:8` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/JukeboxSongs.java:6` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/MultiNoiseBiomeSourceParameterLists.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/Blocks.java:12` 导入 `net.minecraft.data.worldgen.features.TreeFeatures`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerPatterns.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/dimension/end/EndDragonFight.java:28` 导入 `net.minecraft.data.worldgen.features.EndFeatures`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/NoiseGeneratorSettings.java:9` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pools/JigsawPlacement.java:15` 导入 `net.minecraft.data.worldgen.Pools`

## 排错

文件缺失检查启用条件和命名空间。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic data DataGenerator
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref DataGenerator
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/data/DataGenerator.java:16"
```

## 包覆盖

- `net.minecraft.data`：9 文件

- `net.minecraft.data.advancements`：3 文件

- `net.minecraft.data.advancements.packs`：7 文件

- `net.minecraft.data.info`：7 文件

- `net.minecraft.data.loot`：5 文件

- `net.minecraft.data.loot.packs`：13 文件

- `net.minecraft.data.metadata`：2 文件

- `net.minecraft.data.models`：4 文件

- `net.minecraft.data.models.blockstates`：10 文件

- `net.minecraft.data.models.model`：8 文件

- `net.minecraft.data.recipes`：12 文件

- `net.minecraft.data.recipes.packs`：3 文件

- `net.minecraft.data.registries`：5 文件

- `net.minecraft.data.structures`：5 文件

- `net.minecraft.data.tags`：23 文件

- `net.minecraft.data.worldgen`：29 文件

- `net.minecraft.data.worldgen.biome`：5 文件

- `net.minecraft.data.worldgen.features`：11 文件

- `net.minecraft.data.worldgen.placement`：11 文件
