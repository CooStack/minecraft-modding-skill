# 注册表 · 1.21.1

[全局地图](index.md)

## 工作流

从注册键追到引导回调和冻结。

## 关键符号（归档行号）

### `net/minecraft/core/registries/BuiltInRegistries.java`

- class `BuiltInRegistries` L130–363

- method `BuiltInRegistries#validate` L346–357

- method `BuiltInRegistries#internalRegister` L314–322

- method `BuiltInRegistries#createContents` L330–336

- method `BuiltInRegistries#freeze` L338–344

- field `BuiltInRegistries#WRITABLE_REGISTRY` L133–135

- field `BuiltInRegistries#ENTITY_TYPE` L141–143

### `net/minecraft/core/registries/Registries.java`

- class `Registries` L112–258

- method `Registries#levelStemToLevel` L239–241

- method `Registries#levelToLevelStem` L243–245

- method `Registries#createRegistryKey` L247–249

- method `Registries#elementsDirPath` L251–253

- field `Registries#ENCHANTMENT_ENTITY_EFFECT_TYPE` L133–135

- field `Registries#ENCHANTMENT_LEVEL_BASED_VALUE_TYPE` L136–138

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:12` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [客户端](client.md)：`net/minecraft/client/ClientRecipeBook.java:16` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:42` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:13` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ParticleEngine.java:51` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:47` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderers.java:13` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BlockStateModelLoader.java:31` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:25` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [核心容器](core.md)：`net/minecraft/core/GlobalPos.java:8` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponentPatch.java:15` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:5` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [基础设施](base.md)：`net/minecraft/core/registries/BuiltInRegistries.java:9` 导入 `net.minecraft.Util`

- 依赖 [进度](advancements.md)：`net/minecraft/core/registries/BuiltInRegistries.java:10` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [命令](commands.md)：`net/minecraft/core/registries/BuiltInRegistries.java:16` 导入 `net.minecraft.commands.synchronization.ArgumentTypeInfo`

- 依赖 [核心容器](core.md)：`net/minecraft/core/registries/BuiltInRegistries.java:18` 导入 `net.minecraft.core.DefaultedMappedRegistry`

- 依赖 [数据组件](core-component.md)：`net/minecraft/core/registries/BuiltInRegistries.java:24` 导入 `net.minecraft.core.component.DataComponentType`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/core/registries/BuiltInRegistries.java:26` 导入 `net.minecraft.core.particles.ParticleType`

- 依赖 [文本](network-chat.md)：`net/minecraft/core/registries/BuiltInRegistries.java:28` 导入 `net.minecraft.network.chat.numbers.NumberFormatType`

- 依赖 [资源标识](resources.md)：`net/minecraft/core/registries/BuiltInRegistries.java:30` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端](server.md)：`net/minecraft/core/registries/BuiltInRegistries.java:32` 导入 `net.minecraft.server.Bootstrap`

- 依赖 [声音](sounds.md)：`net/minecraft/core/registries/BuiltInRegistries.java:33` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [统计](stats.md)：`net/minecraft/core/registries/BuiltInRegistries.java:35` 导入 `net.minecraft.stats.StatType`

- 依赖 [工具](util.md)：`net/minecraft/core/registries/BuiltInRegistries.java:37` 导入 `net.minecraft.util.valueproviders.FloatProviderType`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/core/registries/BuiltInRegistries.java:39` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/core/registries/BuiltInRegistries.java:41` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/core/registries/BuiltInRegistries.java:42` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [容器](world-inventory.md)：`net/minecraft/core/registries/BuiltInRegistries.java:54` 导入 `net.minecraft.world.inventory.MenuType`

- 依赖 [物品](world-item.md)：`net/minecraft/core/registries/BuiltInRegistries.java:55` 导入 `net.minecraft.world.item.ArmorMaterial`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/core/registries/BuiltInRegistries.java:65` 导入 `net.minecraft.world.item.crafting.RecipeSerializer`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/core/registries/BuiltInRegistries.java:74` 导入 `net.minecraft.world.level.biome.BiomeSource`

- 依赖 [方块](world-level-block.md)：`net/minecraft/core/registries/BuiltInRegistries.java:76` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/core/registries/BuiltInRegistries.java:79` 导入 `net.minecraft.world.level.block.entity.BlockEntityType`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/core/registries/BuiltInRegistries.java:82` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [世界](world-level.md)：`net/minecraft/core/registries/BuiltInRegistries.java:85` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/core/registries/BuiltInRegistries.java:87` 导入 `net.minecraft.world.level.levelgen.DensityFunction`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/core/registries/BuiltInRegistries.java:92` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/core/registries/BuiltInRegistries.java:100` 导入 `net.minecraft.world.level.levelgen.placement.PlacementModifierType`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/core/registries/BuiltInRegistries.java:101` 导入 `net.minecraft.world.level.levelgen.structure.StructureType`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/core/registries/BuiltInRegistries.java:111` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/core/registries/BuiltInRegistries.java:115` 导入 `net.minecraft.world.level.storage.loot.entries.LootPoolEntries`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/core/registries/Registries.java:20` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/BlockFamilies.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:28` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:49` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:11` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/custom/GameEventDebugPayload.java:3` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:31` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:17` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:17` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:53` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvent.java:9` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:24` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BannerPatternTags.java:3` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [工具](util.md)：`net/minecraft/util/GsonHelper.java:28` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:6` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSources.java:6` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:16` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:14` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:28` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/StackedContents.java:15` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:12` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:22` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorMaterial.java:8` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/Ingredient.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:9` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:16` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AttachedStemBlock.java:13` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:18` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:22` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:38` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:16` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/ConfiguredFeature.java:9` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:13` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:3` 导入 `net.minecraft.core.registries.Registries`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:10` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:6` 导入 `net.minecraft.core.registries.Registries`

## 排错

缺项先检查命名空间与初始化次序。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic core-registries BuiltInRegistries
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref BuiltInRegistries
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/core/registries/BuiltInRegistries.java:130"
```

## 包覆盖

- `net.minecraft.core.registries`：3 文件
