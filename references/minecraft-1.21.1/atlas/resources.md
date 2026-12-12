# 资源标识 · 1.21.1

[全局地图](index.md)

## 工作流

从标识解析追到注册表键与上下文查找。

## 关键符号（归档行号）

### `net/minecraft/resources/ResourceKey.java`

- class `ResourceKey` L12–71

- method `ResourceKey#create` L33–37

- method `ResourceKey#ResourceKey` L39–42

- method `ResourceKey#codec` L17–19

- method `ResourceKey#streamCodec` L21–23

- field `ResourceKey#VALUES` L13–13

- field `ResourceKey#registryName` L14–14

### `net/minecraft/resources/RegistryDataLoader.java`

- class `RegistryDataLoader` L66–321

- method `RegistryDataLoader#loadContentsFromNetwork` L245–286

- method `RegistryDataLoader#load` L130–158

- method `RegistryDataLoader#loadContentsFromManager` L215–243

- method `RegistryDataLoader#logErrors` L180–197

- field `RegistryDataLoader#WORLDGEN_REGISTRIES` L73–99

- field `RegistryDataLoader#SYNCHRONIZED_REGISTRIES` L103–115

### `net/minecraft/resources/ResourceLocation.java`

- class `ResourceLocation` L25–293

- method `ResourceLocation#tryBySeparator` L89–104

- method `ResourceLocation#bySeparator` L73–86

- method `ResourceLocation#readNonEmpty` L210–223

- method `ResourceLocation#read` L198–208

- field `ResourceLocation#CODEC` L26–28

- field `ResourceLocation#STREAM_CODEC` L29–30

### `net/minecraft/resources/DelegatingOps.java`

- class `DelegatingOps` L20–226

- method `DelegatingOps#DelegatingOps` L23–25

- method `DelegatingOps#empty` L28–30

- method `DelegatingOps#emptyMap` L33–35

- method `DelegatingOps#emptyList` L38–40

- field `DelegatingOps#delegate` L21–21

### `net/minecraft/resources/RegistryOps.java`

- class `RegistryOps` L18–139

- method `RegistryOps#retrieveElement` L79–91

- method `RegistryOps.HolderLookupAdapter#equals` L111–122

- method `RegistryOps#retrieveGetter` L67–77

- method `RegistryOps#equals` L51–60

- field `RegistryOps#lookupProvider` L19–19

- field `RegistryOps.HolderLookupAdapter#lookupProvider` L94–94

### `net/minecraft/resources/HolderSetCodec.java`

- class `HolderSetCodec` L19–111

- method `HolderSetCodec#decode` L48–69

- method `HolderSetCodec#decodeWithoutRegistry` L92–106

- method `HolderSetCodec#encode` L77–90

- method `HolderSetCodec#homogenousList` L25–34

- field `HolderSetCodec#registryKey` L20–20

- field `HolderSetCodec#elementCodec` L21–21

### `net/minecraft/resources/RegistryFileCodec.java`

- class `RegistryFileCodec` L14–84

- method `RegistryFileCodec#decode` L53–78

- method `RegistryFileCodec#encode` L33–50

- method `RegistryFileCodec#RegistryFileCodec` L27–31

- method `RegistryFileCodec#create` L19–21

- field `RegistryFileCodec#registryKey` L15–15

- field `RegistryFileCodec#elementCodec` L16–16

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/systems/RenderSystem.java:31` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:79` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:23` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [客户端](client.md)：`net/minecraft/client/GuiMessageTag.java:8` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:22` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AgeableHierarchicalModel.java:7` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:19` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ParticleDescription.java:9` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CubeMap.java:14` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractZombieRenderer.java:5` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/AbstractTexture.java:8` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:13` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CacheableFunction.java:6` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [核心容器](core.md)：`net/minecraft/core/Cloner.java:9` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponentPatch.java:18` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:30` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DataProvider.java:21` 导入 `net.minecraft.resources.RegistryOps`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:31` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:57` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:16` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketType.java:3` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [资源包](server-packs.md)：`net/minecraft/resources/FileToIdConverter.java:5` 导入 `net.minecraft.server.packs.resources.Resource`

- 依赖 [核心容器](core.md)：`net/minecraft/resources/HolderSetCodec.java:11` 导入 `net.minecraft.core.Holder`

- 依赖 [标签](tags.md)：`net/minecraft/resources/HolderSetCodec.java:16` 导入 `net.minecraft.tags.TagKey`

- 依赖 [工具](util.md)：`net/minecraft/resources/HolderSetCodec.java:17` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [基础设施](base.md)：`net/minecraft/resources/RegistryDataLoader.java:24` 导入 `net.minecraft.Util`

- 依赖 [注册表](core-registries.md)：`net/minecraft/resources/RegistryDataLoader.java:31` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/resources/RegistryDataLoader.java:32` 导入 `net.minecraft.nbt.NbtOps`

- 依赖 [文本](network-chat.md)：`net/minecraft/resources/RegistryDataLoader.java:34` 导入 `net.minecraft.network.chat.ChatType`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/resources/RegistryDataLoader.java:39` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [实体](world-entity.md)：`net/minecraft/resources/RegistryDataLoader.java:40` 导入 `net.minecraft.world.entity.animal.WolfVariant`

- 依赖 [物品](world-item.md)：`net/minecraft/resources/RegistryDataLoader.java:42` 导入 `net.minecraft.world.item.JukeboxSong`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/resources/RegistryDataLoader.java:47` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/resources/RegistryDataLoader.java:49` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 依赖 [世界](world-level.md)：`net/minecraft/resources/RegistryDataLoader.java:50` 导入 `net.minecraft.world.level.dimension.DimensionType`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/resources/RegistryDataLoader.java:52` 导入 `net.minecraft.world.level.levelgen.DensityFunction`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/resources/RegistryDataLoader.java:55` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/resources/RegistryDataLoader.java:57` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/resources/RegistryDataLoader.java:59` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [网络](network.md)：`net/minecraft/resources/ResourceKey.java:10` 导入 `net.minecraft.network.codec.StreamCodec`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:19` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:19` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:63` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/CompositePackResources.java:13` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvent.java:13` 导入 `net.minecraft.resources.RegistryFileCodec`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBook.java:6` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BannerPatternTags.java:4` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [工具](util.md)：`net/minecraft/util/ExtraCodecs.java:58` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/schemas/NamespacedSchema.java:10` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomSequence.java:7` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:7` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:22` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:20` 导入 `net.minecraft.resources.RegistryOps`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:29` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:12` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:36` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:20` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/ArmorSlot.java:5` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AnimalArmorItem.java:6` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/RecipeHolder.java:5` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:25` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:17` 导入 `net.minecraft.resources.RegistryFileCodec`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AttachedStemBlock.java:14` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:20` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:25` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:41` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:18` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/ConfiguredFeature.java:11` 导入 `net.minecraft.resources.RegistryFileCodec`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:14` 导入 `net.minecraft.resources.RegistryFileCodec`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:4` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:9` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:7` 导入 `net.minecraft.resources.ResourceKey`

## 排错

查找失败核对路径大小写和注册表维度。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic resources ResourceKey
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ResourceKey
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/resources/ResourceKey.java:12"
```

## 包覆盖

- `net.minecraft.resources`：10 文件
