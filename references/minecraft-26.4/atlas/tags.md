# 标签 · 26.4

[全局地图](index.md)

## 工作流

从标签文件追到依赖排序与集合绑定。

## 关键符号（归档行号）

### `net/minecraft/tags/TagLoader.java`

- class `TagLoader` L38–212

- method `TagLoader#build` L89–116

- method `TagLoader#load` L48–74

- method `TagLoader#tryBuildTag` L76–87

- method `TagLoader#findTagsForRegistry` L161–171

- field `TagLoader#LOGGER` L39–39

- field `TagLoader#elementLookup` L40–40

### `net/minecraft/tags/BlockTags.java`

- class `BlockTags` L7–318

- method `BlockTags#create` L315–317

- method `BlockTags#BlockTags` L312–313

- field `BlockTags#WOOL` L8–8

- field `BlockTags#PLANKS` L9–9

### `net/minecraft/tags/ItemTags.java`

- class `ItemTags` L7–238

- method `ItemTags#bind` L235–237

- method `ItemTags#ItemTags` L232–233

- field `ItemTags#WOOL` L8–8

- field `ItemTags#PLANKS` L9–9

### `net/minecraft/tags/TagEntry.java`

- class `TagEntry` L13–115

- method `TagEntry#build` L59–77

- method `TagEntry#toString` L96–108

- method `TagEntry#TagEntry` L27–31

- method `TagEntry#TagEntry` L33–37

- field `TagEntry#FULL_CODEC` L14–20

- field `TagEntry#CODEC` L21–22

### `net/minecraft/tags/BiomeTags.java`

- class `BiomeTags` L7–104

- method `BiomeTags#create` L101–103

- method `BiomeTags#BiomeTags` L98–99

- field `BiomeTags#IS_DEEP_OCEAN` L8–8

- field `BiomeTags#IS_OCEAN` L9–9

### `net/minecraft/tags/BlockItemTags.java`

- class `BlockItemTags` L3–88

- field `BlockItemTags#WOOL` L4–4

- field `BlockItemTags#PLANKS` L5–5

### `net/minecraft/tags/VillagerTradeTags.java`

- class `VillagerTradeTags` L7–88

- method `VillagerTradeTags#create` L85–87

- method `VillagerTradeTags#VillagerTradeTags` L82–83

- field `VillagerTradeTags#FARMER_LEVEL_1` L8–8

- field `VillagerTradeTags#FARMER_LEVEL_2` L9–9

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:19` 导入 `net.minecraft.tags.TagKey`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:217` 导入 `net.minecraft.tags.DialogTags`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/BundleMouseActions.java:7` 导入 `net.minecraft.tags.ItemTags`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:70` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:10` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/debug/WaterDebugRenderer.java:9` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/HumanoidMobRenderer.java:11` 导入 `net.minecraft.tags.ItemTags`

- 被引用 [命令](commands.md)：`net/minecraft/commands/PlaceholderRegistries.java:15` 导入 `net.minecraft.tags.TagKey`

- 被引用 [核心容器](core.md)：`net/minecraft/core/Holder.java:14` 导入 `net.minecraft.tags.TagKey`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BootstrapRegistry.java:15` 导入 `net.minecraft.tags.TagKey`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/AdvancementSubProvider.java:9` 导入 `net.minecraft.tags.DamageTypeTags`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:37` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [网络](network.md)：`net/minecraft/network/codec/ByteBufCodecs.java:57` 导入 `net.minecraft.tags.TagKey`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/ClientboundUpdateTagsPacket.java:12` 导入 `net.minecraft.tags.TagNetworkSerialization`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/NetworkRegistryLoadTask.java:20` 导入 `net.minecraft.tags.TagKey`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:109` 导入 `net.minecraft.tags.TagLoader`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/SpreadPlayersCommand.java:27` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerEntityGetter.java:5` 导入 `net.minecraft.tags.TagKey`

- 依赖 [注册表](core-registries.md)：`net/minecraft/tags/BannerPatternTags.java:3` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/tags/BannerPatternTags.java:4` 导入 `net.minecraft.resources.Identifier`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/tags/BannerPatternTags.java:5` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/tags/BiomeTags.java:5` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [物品](world-item.md)：`net/minecraft/tags/BlockItemTagId.java:5` 导入 `net.minecraft.world.item.Item`

- 依赖 [方块](world-level-block.md)：`net/minecraft/tags/BlockItemTagId.java:6` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/tags/DamageTypeTags.java:5` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [服务端](server.md)：`net/minecraft/tags/DialogTags.java:5` 导入 `net.minecraft.server.dialog.Dialog`

- 依赖 [实体](world-entity.md)：`net/minecraft/tags/EntityTypeTags.java:5` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/tags/FeatureTags.java:5` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/tags/FlatLevelGeneratorPresetTags.java:5` 导入 `net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorPreset`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/tags/FluidTags.java:5` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [世界](world-level.md)：`net/minecraft/tags/GameEventTags.java:5` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/tags/PoiTypeTags.java:5` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/tags/StructureTags.java:5` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [工具](util.md)：`net/minecraft/tags/TagEntry.java:10` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [核心容器](core.md)：`net/minecraft/tags/TagKey.java:9` 导入 `net.minecraft.core.Registry`

- 依赖 [网络](network.md)：`net/minecraft/tags/TagKey.java:10` 导入 `net.minecraft.network.codec.StreamCodec`

- 依赖 [资源包](server-packs.md)：`net/minecraft/tags/TagLoader.java:31` 导入 `net.minecraft.server.packs.resources.Resource`

- 依赖 [游戏规则](world.md)：`net/minecraft/tags/TimelineTags.java:5` 导入 `net.minecraft.world.timeline.Timeline`

- 被引用 [工具](util.md)：`net/minecraft/util/PlaceholderLookupProvider.java:15` 导入 `net.minecraft.tags.TagKey`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatTracker.java:12` 导入 `net.minecraft.tags.DamageTypeTags`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:13` 导入 `net.minecraft.tags.EntityTypeTags`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:8` 导入 `net.minecraft.tags.DamageTypeTags`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:5` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/CatLieOnBlockGoal.java:5` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:17` 导入 `net.minecraft.tags.TagKey`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:20` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AnvilMenu.java:9` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BoneMealItem.java:9` 导入 `net.minecraft.tags.BiomeTags`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/PotionIngredient.java:11` 导入 `net.minecraft.tags.ItemTags`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ClipContext.java:5` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/BiomeGenerationSettings.java:17` 导入 `net.minecraft.tags.FeatureTags`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:9` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:17` 导入 `net.minecraft.tags.ItemTags`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:22` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/ChunkTerrainBuilder.java:9` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:7` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/structures/MineshaftPieces.java:9` 导入 `net.minecraft.tags.BiomeTags`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/FlowingFluid.java:16` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/NodeEvaluator.java:6` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/Validatable.java:10` 导入 `net.minecraft.tags.TagKey`

## 排错

缺成员区分可选引用和循环依赖。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic tags TagLoader
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref TagLoader
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/tags/TagLoader.java:38"
```

## 包覆盖

- `net.minecraft.tags`：30 文件
