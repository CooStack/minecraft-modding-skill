# 注册表 · 26.4

[全局地图](index.md)

## 工作流

从注册键追到引导回调和冻结。

## 关键符号（归档行号）

### `net/minecraft/core/registries/BuiltInRegistries.java`

- class `BuiltInRegistries` L171–436

- method `BuiltInRegistries#bootStrap` L433–435

- field `BuiltInRegistries#GAME_EVENT` L174–176

- field `BuiltInRegistries#SOUND_EVENT` L177–179

### `net/minecraft/core/registries/Registries.java`

- class `Registries` L153–365

- method `Registries#levelStemToLevel` L338–340

- method `Registries#levelToLevelStem` L342–344

- method `Registries#createRegistryKey` L346–348

- method `Registries#registryDirPath` L350–352

- field `Registries#BLOCK_STATE_PROVIDER_TYPE` L160–162

- field `Registries#ENCHANTMENT_ENTITY_EFFECT_TYPE` L181–183

### `net/minecraft/core/registries/BootstrapRegistry.java`

- class `BootstrapRegistry` L18–154

- method `BootstrapRegistry#BootstrapRegistry` L23–26

- method `BootstrapRegistry.FrozenStorage#FrozenStorage` L70–73

- method `BootstrapRegistry#key` L29–31

- method `BootstrapRegistry#registryLifecycle` L34–36

- field `BootstrapRegistry#key` L19–19

- field `BootstrapRegistry#lifecycle` L20–20

### `net/minecraft/core/registries/PatchedRegistry.java`

- class `PatchedRegistry` L24–139

- method `PatchedRegistry#createLazyFullPatchedRegistries` L64–95

- method `PatchedRegistry#applyPatches` L97–115

- method `PatchedRegistry.LazyHolder#value` L131–137

- method `PatchedRegistry#PatchedRegistry` L29–32

- field `PatchedRegistry#key` L25–25

- field `PatchedRegistry#lifecycle` L26–26

### `net/minecraft/core/registries/BuiltinRegistryBuilder.java`

- class `BuiltinRegistryBuilder` L18–110

- method `BuiltinRegistryBuilder#validate` L76–87

- method `BuiltinRegistryBuilder#internalRegister` L48–55

- method `BuiltinRegistryBuilder#freeze` L67–74

- method `BuiltinRegistryBuilder#registerSimpleWithIntrusiveHolders` L30–34

- field `BuiltinRegistryBuilder#loaders` L19–19

- field `BuiltinRegistryBuilder#registry` L20–20

### `net/minecraft/core/registries/codec/HolderSetCodec.java`

- class `HolderSetCodec` L20–84

- method `HolderSetCodec#decode` L40–62

- method `HolderSetCodec#encode` L70–83

- method `HolderSetCodec#create` L29–33

- method `HolderSetCodec#lookupTag` L64–68

- field `HolderSetCodec#registryKey` L21–21

- field `HolderSetCodec#tagKeyOrValuesCodec` L22–22

### `net/minecraft/core/registries/codec/RegistryFileCodec.java`

- class `RegistryFileCodec` L17–79

- method `RegistryFileCodec#decode` L48–73

- method `RegistryFileCodec#encode` L32–46

- method `RegistryFileCodec#RegistryFileCodec` L26–30

- method `RegistryFileCodec#create` L22–24

- field `RegistryFileCodec#registryKey` L18–18

- field `RegistryFileCodec#elementCodec` L19–19

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementHolder.java:4` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:35` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/CreateBuffetWorldScreen.java:20` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:12` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ParticleResources.java:31` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelEventHandler.java:22` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderers.java:19` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BlockStateDefinitions.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [命令](commands.md)：`net/minecraft/commands/ArgumentUtils.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [核心容器](core.md)：`net/minecraft/core/GlobalPos.java:7` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:12` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:5` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [核心容器](core.md)：`net/minecraft/core/registries/BootstrapRegistry.java:10` 导入 `net.minecraft.core.Holder`

- 依赖 [资源标识](resources.md)：`net/minecraft/core/registries/BootstrapRegistry.java:14` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [标签](tags.md)：`net/minecraft/core/registries/BootstrapRegistry.java:15` 导入 `net.minecraft.tags.TagKey`

- 依赖 [进度](advancements.md)：`net/minecraft/core/registries/BuiltInRegistries.java:6` 导入 `net.minecraft.advancements.predicates.entity.EntitySubPredicate`

- 依赖 [命令](commands.md)：`net/minecraft/core/registries/BuiltInRegistries.java:10` 导入 `net.minecraft.commands.arguments.SerializableArgument`

- 依赖 [数据组件](core-component.md)：`net/minecraft/core/registries/BuiltInRegistries.java:16` 导入 `net.minecraft.core.component.DataComponentInitializers`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/core/registries/BuiltInRegistries.java:23` 导入 `net.minecraft.core.particles.ParticleType`

- 依赖 [基础设施](base.md)：`net/minecraft/core/registries/BuiltInRegistries.java:25` 导入 `net.minecraft.gametest.framework.BuiltinTestFunctions`

- 依赖 [文本](network-chat.md)：`net/minecraft/core/registries/BuiltInRegistries.java:29` 导入 `net.minecraft.network.chat.numbers.NumberFormatType`

- 依赖 [服务端](server.md)：`net/minecraft/core/registries/BuiltInRegistries.java:32` 导入 `net.minecraft.server.dialog.Dialog`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/core/registries/BuiltInRegistries.java:44` 导入 `net.minecraft.server.level.TicketType`

- 依赖 [声音](sounds.md)：`net/minecraft/core/registries/BuiltInRegistries.java:49` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [统计](stats.md)：`net/minecraft/core/registries/BuiltInRegistries.java:51` 导入 `net.minecraft.stats.StatType`

- 依赖 [工具](util.md)：`net/minecraft/core/registries/BuiltInRegistries.java:53` 导入 `net.minecraft.util.context.ContextKeySet`

- 依赖 [游戏规则](world.md)：`net/minecraft/core/registries/BuiltInRegistries.java:60` 导入 `net.minecraft.world.attribute.AttributeType`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/core/registries/BuiltInRegistries.java:64` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/core/registries/BuiltInRegistries.java:66` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/core/registries/BuiltInRegistries.java:68` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [容器](world-inventory.md)：`net/minecraft/core/registries/BuiltInRegistries.java:79` 导入 `net.minecraft.world.inventory.MenuType`

- 依赖 [物品](world-item.md)：`net/minecraft/core/registries/BuiltInRegistries.java:80` 导入 `net.minecraft.world.item.CreativeModeTab`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/core/registries/BuiltInRegistries.java:87` 导入 `net.minecraft.world.item.crafting.RecipeBookCategories`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/core/registries/BuiltInRegistries.java:105` 导入 `net.minecraft.world.level.biome.BiomeSource`

- 依赖 [方块](world-level-block.md)：`net/minecraft/core/registries/BuiltInRegistries.java:107` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/core/registries/BuiltInRegistries.java:109` 导入 `net.minecraft.world.level.block.entity.BlockEntityType`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/core/registries/BuiltInRegistries.java:111` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [世界](world-level.md)：`net/minecraft/core/registries/BuiltInRegistries.java:114` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/core/registries/BuiltInRegistries.java:118` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicateType`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/core/registries/BuiltInRegistries.java:123` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/core/registries/BuiltInRegistries.java:136` 导入 `net.minecraft.world.level.levelgen.placement.PlacementModifier`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/core/registries/BuiltInRegistries.java:138` 导入 `net.minecraft.world.level.levelgen.structure.StructureType`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/core/registries/BuiltInRegistries.java:151` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/core/registries/BuiltInRegistries.java:155` 导入 `net.minecraft.world.level.storage.loot.entries.LootPoolEntries`

- 依赖 [数据生成](data.md)：`net/minecraft/core/registries/MultiRegistryBootstrap.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/core/registries/Registries.java:43` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/BlockFamilies.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/BuiltinTestFunctions.java:6` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:23` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:37` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:9` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityPacket.java:5` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/FileToIdConverter.java:6` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:18` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:29` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:55` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvent.java:8` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:29` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BannerPatternTags.java:3` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugBrainDump.java:17` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/attribute/AttributeType.java:7` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSources.java:4` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:14` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityType.java:11` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/arrow/AbstractArrow.java:14` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BoneMealItem.java:7` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/Ingredient.java:11` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:7` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:19` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AttachedStemBlock.java:8` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerPattern.java:6` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:17` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:39` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:15` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/Feature.java:11` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:10` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:3` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:10` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:6` 导入 `net.minecraft.core.registries.Registries`

## 排错

缺项先检查命名空间与初始化次序。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic core-registries BuiltInRegistries
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref BuiltInRegistries
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/core/registries/BuiltInRegistries.java:171"
```

## 包覆盖

- `net.minecraft.core.registries`：11 文件

- `net.minecraft.core.registries.codec`：5 文件
