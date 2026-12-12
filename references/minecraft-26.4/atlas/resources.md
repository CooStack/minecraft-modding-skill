# 资源标识 · 26.4

[全局地图](index.md)

## 工作流

从标识解析追到注册表键与上下文查找。

## 关键符号（归档行号）

### `net/minecraft/resources/ResourceKey.java`

- class `ResourceKey` L13–86

- method `ResourceKey#ResourceKey` L46–49

- method `ResourceKey#codec` L22–24

- method `ResourceKey#streamCodec` L26–28

- method `ResourceKey#create` L30–32

- field `ResourceKey#REGISTRY_CODEC` L14–15

- field `ResourceKey#REGISTRY_STREAM_CODEC` L16–17

### `net/minecraft/resources/RegistryDataLoader.java`

- class `RegistryDataLoader` L100–363

- method `RegistryDataLoader#load` L247–284

- method `RegistryDataLoader#createReportWithBriefInfo` L322–344

- method `RegistryDataLoader#printFullDetailsToLog` L305–320

- method `RegistryDataLoader#load` L231–245

- field `RegistryDataLoader#WORLD_REGISTRIES` L103–157

- field `RegistryDataLoader#SYNCHRONIZED_REGISTRIES` L171–206

### `net/minecraft/resources/DelegatingOps.java`

- class `DelegatingOps` L22–302

- method `DelegatingOps.DelegateListBuilder#add` L204–207

- method `DelegatingOps.DelegateListBuilder#add` L209–212

- method `DelegatingOps.DelegateListBuilder#add` L214–217

- method `DelegatingOps.DelegateListBuilder#addAll` L219–222

- field `DelegatingOps#delegate` L23–23

- field `DelegatingOps.DelegateListBuilder#original` L190–190

### `net/minecraft/resources/Identifier.java`

- class `Identifier` L18–277

- method `Identifier#tryBySeparator` L75–90

- method `Identifier#bySeparator` L60–73

- method `Identifier#readNonEmpty` L211–224

- method `Identifier#isValidNamespace` L240–252

- field `Identifier#CODEC` L19–19

- field `Identifier#STREAM_CODEC` L20–20

### `net/minecraft/resources/RegistryLoadTask.java`

- class `RegistryLoadTask` L30–141

- method `RegistryLoadTask.PendingRegistration#findAndLoadFromResource` L111–126

- method `RegistryLoadTask.PendingRegistration#loadFromResource` L98–109

- method `RegistryLoadTask.PendingRegistration#loadFromNetwork` L128–139

- method `RegistryLoadTask#registerElements` L59–68

- field `RegistryLoadTask#registryWriteLock` L31–31

- field `RegistryLoadTask#data` L32–32

### `net/minecraft/resources/NetworkRegistryLoadTask.java`

- class `NetworkRegistryLoadTask` L24–89

- method `NetworkRegistryLoadTask#load` L42–88

- method `NetworkRegistryLoadTask#NetworkRegistryLoadTask` L29–39

- field `NetworkRegistryLoadTask#NETWORK_REGISTRATION_INFO` L25–25

- field `NetworkRegistryLoadTask#entries` L26–26

### `net/minecraft/resources/RegistryOps.java`

- class `RegistryOps` L15–86

- method `RegistryOps#equals` L40–49

- method `RegistryOps#retrieveElement` L76–85

- method `RegistryOps#retrieveGetter` L67–74

- method `RegistryOps#retrieveRegistryContext` L56–61

- field `RegistryOps#getterProvider` L16–16

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/pipeline/GlslCompiler.java:13` 导入 `net.minecraft.resources.Identifier`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:78` 导入 `net.minecraft.resources.Identifier`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:20` 导入 `net.minecraft.resources.Identifier`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyMapping.java:16` 导入 `net.minecraft.resources.Identifier`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:63` 导入 `net.minecraft.resources.Identifier`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/EntityModel.java:8` 导入 `net.minecraft.resources.Identifier`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:19` 导入 `net.minecraft.resources.Identifier`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ParticleDescription.java:8` 导入 `net.minecraft.resources.Identifier`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CloudRenderer.java:20` 导入 `net.minecraft.resources.Identifier`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:10` 导入 `net.minecraft.resources.Identifier`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:13` 导入 `net.minecraft.resources.Identifier`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:12` 导入 `net.minecraft.resources.Identifier`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CacheableFunction.java:7` 导入 `net.minecraft.resources.Identifier`

- 被引用 [核心容器](core.md)：`net/minecraft/core/ClientAsset.java:7` 导入 `net.minecraft.resources.Identifier`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:17` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BootstrapRegistry.java:14` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [数据生成](data.md)：`net/minecraft/data/AtlasIds.java:3` 导入 `net.minecraft.resources.Identifier`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:26` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:45` 导入 `net.minecraft.resources.Identifier`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:14` 导入 `net.minecraft.resources.Identifier`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketType.java:3` 导入 `net.minecraft.resources.Identifier`

- 依赖 [核心容器](core.md)：`net/minecraft/resources/FileToIdConverter.java:5` 导入 `net.minecraft.core.Registry`

- 依赖 [注册表](core-registries.md)：`net/minecraft/resources/FileToIdConverter.java:6` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源包](server-packs.md)：`net/minecraft/resources/FileToIdConverter.java:7` 导入 `net.minecraft.server.packs.resources.Resource`

- 依赖 [基础设施](base.md)：`net/minecraft/resources/Identifier.java:12` 导入 `net.minecraft.IdentifierException`

- 依赖 [文本](network-chat.md)：`net/minecraft/resources/Identifier.java:13` 导入 `net.minecraft.network.chat.Component`

- 依赖 [网络](network.md)：`net/minecraft/resources/Identifier.java:14` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/resources/NetworkRegistryLoadTask.java:17` 导入 `net.minecraft.nbt.NbtOps`

- 依赖 [标签](tags.md)：`net/minecraft/resources/NetworkRegistryLoadTask.java:20` 导入 `net.minecraft.tags.TagKey`

- 依赖 [工具](util.md)：`net/minecraft/resources/NetworkRegistryLoadTask.java:22` 导入 `net.minecraft.util.Util`

- 依赖 [进度](advancements.md)：`net/minecraft/resources/RegistryDataLoader.java:26` 导入 `net.minecraft.advancements.Advancement`

- 依赖 [数据组件](core-component.md)：`net/minecraft/resources/RegistryDataLoader.java:32` 导入 `net.minecraft.core.component.BlockTransformer`

- 依赖 [服务端](server.md)：`net/minecraft/resources/RegistryDataLoader.java:39` 导入 `net.minecraft.server.dialog.Dialog`

- 依赖 [游戏规则](world.md)：`net/minecraft/resources/RegistryDataLoader.java:43` 导入 `net.minecraft.world.clock.WorldClock`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/resources/RegistryDataLoader.java:44` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [实体](world-entity.md)：`net/minecraft/resources/RegistryDataLoader.java:45` 导入 `net.minecraft.world.entity.SulfurCubeArchetype`

- 依赖 [物品](world-item.md)：`net/minecraft/resources/RegistryDataLoader.java:59` 导入 `net.minecraft.world.item.Instrument`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/resources/RegistryDataLoader.java:61` 导入 `net.minecraft.world.item.crafting.Recipe`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/resources/RegistryDataLoader.java:69` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/resources/RegistryDataLoader.java:71` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 依赖 [方块](world-level-block.md)：`net/minecraft/resources/RegistryDataLoader.java:74` 导入 `net.minecraft.world.level.block.sounds.BlockSoundSet`

- 依赖 [世界](world-level.md)：`net/minecraft/resources/RegistryDataLoader.java:75` 导入 `net.minecraft.world.level.dimension.DimensionType`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/resources/RegistryDataLoader.java:77` 导入 `net.minecraft.world.level.levelgen.NoiseGeneratorSettings`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/resources/RegistryDataLoader.java:80` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/resources/RegistryDataLoader.java:85` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/resources/RegistryDataLoader.java:87` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/resources/RegistryDataLoader.java:92` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:78` 导入 `net.minecraft.resources.Identifier`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:24` 导入 `net.minecraft.resources.Identifier`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:62` 导入 `net.minecraft.resources.Identifier`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/FilePackResources.java:18` 导入 `net.minecraft.resources.Identifier`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvent.java:13` 导入 `net.minecraft.resources.Identifier`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:18` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BannerPatternTags.java:4` 导入 `net.minecraft.resources.Identifier`

- 被引用 [工具](util.md)：`net/minecraft/util/ExtraCodecs.java:70` 导入 `net.minecraft.resources.Identifier`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomSequence.java:6` 导入 `net.minecraft.resources.Identifier`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:6` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:20` 导入 `net.minecraft.resources.Identifier`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:73` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/AttributeInstance.java:17` 导入 `net.minecraft.resources.Identifier`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:7` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:31` 导入 `net.minecraft.resources.Identifier`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:7` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/CreativeModeTab.java:8` 导入 `net.minecraft.resources.Identifier`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/Recipe.java:16` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:29` 导入 `net.minecraft.resources.Identifier`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:21` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:9` 导入 `net.minecraft.resources.Identifier`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:14` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:19` 导入 `net.minecraft.resources.DependantName`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:41` 导入 `net.minecraft.resources.Identifier`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:16` 导入 `net.minecraft.resources.RegistryOps`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:15` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:4` 导入 `net.minecraft.resources.Identifier`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:12` 导入 `net.minecraft.resources.ResourceKey`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:9` 导入 `net.minecraft.resources.Identifier`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:7` 导入 `net.minecraft.resources.Identifier`

## 排错

查找失败核对路径大小写和注册表维度。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic resources ResourceKey
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ResourceKey
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/resources/ResourceKey.java:13"
```

## 包覆盖

- `net.minecraft.resources`：12 文件
