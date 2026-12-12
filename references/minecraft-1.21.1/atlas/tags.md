# 标签 · 1.21.1

[全局地图](index.md)

## 工作流

从标签文件追到依赖排序与集合绑定。

## 关键符号（归档行号）

### `net/minecraft/tags/TagLoader.java`

- class `TagLoader` L31–137

- method `TagLoader#build` L82–113

- method `TagLoader#load` L41–67

- method `TagLoader#build` L69–80

- method `TagLoader#TagLoader` L36–39

- field `TagLoader#LOGGER` L32–32

- field `TagLoader#idToValue` L33–33

### `net/minecraft/tags/BlockTags.java`

- class `BlockTags` L7–199

- method `BlockTags#create` L196–198

- method `BlockTags#BlockTags` L193–194

- field `BlockTags#WOOL` L8–8

- field `BlockTags#PLANKS` L9–9

### `net/minecraft/tags/ItemTags.java`

- class `ItemTags` L7–162

- method `ItemTags#bind` L159–161

- method `ItemTags#ItemTags` L156–157

- field `ItemTags#WOOL` L8–8

- field `ItemTags#PLANKS` L9–9

### `net/minecraft/tags/TagEntry.java`

- class `TagEntry` L14–121

- method `TagEntry#build` L63–81

- method `TagEntry#toString` L100–112

- method `TagEntry#TagEntry` L31–35

- method `TagEntry#TagEntry` L37–41

- field `TagEntry#FULL_CODEC` L15–21

- field `TagEntry#CODEC` L22–26

### `net/minecraft/tags/TagNetworkSerialization.java`

- class `TagNetworkSerialization` L22–96

- method `TagNetworkSerialization#serializeToNetwork` L32–49

- method `TagNetworkSerialization#deserializeTagsFromNetwork` L51–62

- method `TagNetworkSerialization#serializeTagsToNetwork` L23–30

- method `TagNetworkSerialization.NetworkPayload#applyToRegistry` L83–89

- field `TagNetworkSerialization.NetworkPayload#tags` L65–65

### `net/minecraft/tags/BiomeTags.java`

- class `BiomeTags` L7–85

- method `BiomeTags#create` L82–84

- method `BiomeTags#BiomeTags` L79–80

- field `BiomeTags#IS_DEEP_OCEAN` L8–8

- field `BiomeTags#IS_OCEAN` L9–9

### `net/minecraft/tags/TagManager.java`

- class `TagManager` L19–60

- method `TagManager#reload` L32–47

- method `TagManager#createLoader` L49–56

- method `TagManager#TagManager` L23–25

- method `TagManager#getResult` L27–29

- field `TagManager#registryAccess` L20–20

- field `TagManager#results` L21–21

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/BlockPredicate.java:19` 导入 `net.minecraft.tags.TagKey`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:6` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:39` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:44` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:6` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FogRenderer.java:14` 导入 `net.minecraft.tags.BiomeTags`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ItemRenderer.java:31` 导入 `net.minecraft.tags.ItemTags`

- 被引用 [命令](commands.md)：`net/minecraft/commands/Commands.java:136` 导入 `net.minecraft.tags.TagKey`

- 被引用 [核心容器](core.md)：`net/minecraft/core/Holder.java:12` 导入 `net.minecraft.tags.TagKey`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:62` 导入 `net.minecraft.tags.DamageTypeTags`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:29` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [网络](network.md)：`net/minecraft/network/codec/ByteBufCodecs.java:39` 导入 `net.minecraft.tags.TagKey`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/ClientboundUpdateTagsPacket.java:10` 导入 `net.minecraft.tags.TagNetworkSerialization`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/HolderSetCodec.java:16` 导入 `net.minecraft.tags.TagKey`

- 被引用 [服务端](server.md)：`net/minecraft/server/ReloadableServerResources.java:23` 导入 `net.minecraft.tags.TagKey`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/LocateCommand.java:31` 导入 `net.minecraft.tags.TagKey`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:71` 导入 `net.minecraft.tags.TagKey`

- 依赖 [注册表](core-registries.md)：`net/minecraft/tags/BannerPatternTags.java:3` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/tags/BannerPatternTags.java:4` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/tags/BannerPatternTags.java:5` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/tags/BiomeTags.java:5` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块](world-level-block.md)：`net/minecraft/tags/BlockTags.java:5` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [实体](world-entity.md)：`net/minecraft/tags/CatVariantTags.java:5` 导入 `net.minecraft.world.entity.animal.CatVariant`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/tags/DamageTypeTags.java:5` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [物品](world-item.md)：`net/minecraft/tags/EnchantmentTags.java:5` 导入 `net.minecraft.world.item.enchantment.Enchantment`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/tags/FlatLevelGeneratorPresetTags.java:5` 导入 `net.minecraft.world.level.levelgen.flat.FlatLevelGeneratorPreset`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/tags/FluidTags.java:5` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [世界](world-level.md)：`net/minecraft/tags/GameEventTags.java:5` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/tags/PoiTypeTags.java:5` 导入 `net.minecraft.world.entity.ai.village.poi.PoiType`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/tags/StructureTags.java:5` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [工具](util.md)：`net/minecraft/tags/TagEntry.java:12` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [核心容器](core.md)：`net/minecraft/tags/TagKey.java:8` 导入 `net.minecraft.core.Registry`

- 依赖 [资源包](server-packs.md)：`net/minecraft/tags/TagLoader.java:26` 导入 `net.minecraft.server.packs.resources.Resource`

- 依赖 [网络](network.md)：`net/minecraft/tags/TagNetworkSerialization.java:17` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [服务端](server.md)：`net/minecraft/tags/TagNetworkSerialization.java:20` 导入 `net.minecraft.server.RegistryLayer`

- 依赖 [基础设施](base.md)：`net/minecraft/tags/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatTracker.java:13` 导入 `net.minecraft.tags.DamageTypeTags`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:69` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:10` 导入 `net.minecraft.tags.DamageTypeTags`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:5` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/CatLieOnBedGoal.java:5` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:16` 导入 `net.minecraft.tags.TagKey`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:25` 导入 `net.minecraft.tags.EntityTypeTags`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AnvilMenu.java:10` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AxeItem.java:12` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/ArmorDyeRecipe.java:6` 导入 `net.minecraft.tags.ItemTags`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ClipContext.java:5` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:10` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:23` 导入 `net.minecraft.tags.ItemTags`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:28` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/GeodeBlockSettings.java:8` 导入 `net.minecraft.tags.TagKey`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:6` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/structures/MineshaftPieces.java:13` 导入 `net.minecraft.tags.BiomeTags`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/FlowingFluid.java:14` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/NodeEvaluator.java:6` 导入 `net.minecraft.tags.BlockTags`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/entries/TagEntry.java:12` 导入 `net.minecraft.tags.TagKey`

## 排错

缺成员区分可选引用和循环依赖。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic tags TagLoader
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref TagLoader
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/tags/TagLoader.java:31"
```

## 包覆盖

- `net.minecraft.tags`：24 文件
