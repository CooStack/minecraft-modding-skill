# 核心容器 · 1.21.1

[全局地图](index.md)

## 工作流

从键查找追到持有者绑定与访问视图。

## 关键符号（归档行号）

### `net/minecraft/core/Registry.java`

- class `Registry` L25–218

- method `Registry#asHolderIdMap` L173–194

- method `Registry#asTagAddingLookup` L200–217

- method `Registry#referenceHolderWithLifecycle` L37–48

- method `Registry#getOrThrow` L89–96

### `net/minecraft/core/BlockPos.java`

- class `BlockPos` L33–633

- method `BlockPos#withinManhattan` L312–363

- method `BlockPos#computeNext` L326–361

- method `BlockPos#spiralAround` L444–476

- method `BlockPos#breadthFirstTraversal` L478–503

- field `BlockPos#STREAM_CODEC` L40–48

- field `BlockPos#CODEC` L34–39

### `net/minecraft/core/dispenser/DispenseItemBehavior.java`

- class `DispenseItemBehavior` L66–538

- method `DispenseItemBehavior#bootStrap` L72–537

- method `DispenseItemBehavior#execute` L501–534

- method `DispenseItemBehavior#execute` L273–298

- method `DispenseItemBehavior#execute` L345–370

- field `DispenseItemBehavior#LOGGER` L67–67

- field `DispenseItemBehavior#NOOP` L68–68

### `net/minecraft/core/Direction.java`

- class `Direction` L30–535

- method `Direction#orderedByNearest` L70–99

- method `Direction#fromDelta` L268–294

- method `Direction#getNearest` L320–333

- method `Direction#Direction` L58–68

- field `Direction.Axis#X` L375–385

- field `Direction.Axis#Y` L386–396

### `net/minecraft/core/MappedRegistry.java`

- class `MappedRegistry` L34–444

- method `MappedRegistry#register` L116–149

- method `MappedRegistry#bindTags` L370–401

- method `MappedRegistry#freeze` L325–352

- method `MappedRegistry#createRegistrationLookup` L410–433

- field `MappedRegistry#lookup` L48–78

- field `MappedRegistry#LOGGER` L35–35

### `net/minecraft/core/RegistrySetBuilder.java`

- class `RegistrySetBuilder` L25–437

- method `RegistrySetBuilder#buildProviderWithContext` L83–127

- method `RegistrySetBuilder#createLazyFullPatchedRegistries` L168–200

- method `RegistrySetBuilder#lookupFromMap` L37–64

- method `RegistrySetBuilder#createLazyFullPatchedRegistries` L141–166

- field `RegistrySetBuilder#entries` L26–26

- field `RegistrySetBuilder.Entry#lookup` L86–86

### `net/minecraft/core/cauldron/CauldronInteraction.java`

- class `CauldronInteraction` L33–320

- method `CauldronInteraction#bootStrap` L120–266

- method `CauldronInteraction#fillBucket` L274–300

- method `CauldronInteraction#emptyBucket` L302–316

- method `CauldronInteraction#newInteractionMap` L108–116

- field `CauldronInteraction#BANNER` L76–91

- field `CauldronInteraction#SHULKER_BOX` L61–75

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/vertex/SheetedDecalTextureGenerator.java:3` 导入 `net.minecraft.core.Direction`

- 被引用 [基础设施](base.md)：`com/mojang/math/OctahedralGroup.java:12` 导入 `net.minecraft.core.Direction`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:14` 导入 `net.minecraft.core.HolderGetter`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:30` 导入 `net.minecraft.core.BlockPos`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/geom/ModelPart.java:10` 导入 `net.minecraft.core.Direction`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:12` 导入 `net.minecraft.core.SectionPos`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BiomeColors.java:3` 导入 `net.minecraft.core.BlockPos`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AllayRenderer.java:6` 导入 `net.minecraft.core.BlockPos`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/MobEffectTextureManager.java:6` 导入 `net.minecraft.core.Holder`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandBuildContext.java:5` 导入 `net.minecraft.core.HolderLookup`

- 依赖 [网络](network.md)：`net/minecraft/core/BlockBox.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [物理](world-phys.md)：`net/minecraft/core/BlockBox.java:7` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [基础设施](base.md)：`net/minecraft/core/BlockMath.java:5` 导入 `com.mojang.math.Transformation`

- 依赖 [工具](util.md)：`net/minecraft/core/BlockPos.java:22` 导入 `net.minecraft.util.Mth`

- 依赖 [方块](world-level-block.md)：`net/minecraft/core/BlockPos.java:24` 导入 `net.minecraft.world.level.block.Rotation`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/core/BlockPos.java:25` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [资源标识](resources.md)：`net/minecraft/core/Cloner.java:9` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [实体](world-entity.md)：`net/minecraft/core/Direction.java:23` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [注册表](core-registries.md)：`net/minecraft/core/GlobalPos.java:8` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [世界](world-level.md)：`net/minecraft/core/GlobalPos.java:11` 导入 `net.minecraft.world.level.Level`

- 依赖 [标签](tags.md)：`net/minecraft/core/Holder.java:12` 导入 `net.minecraft.tags.TagKey`

- 依赖 [游戏规则](world.md)：`net/minecraft/core/HolderLookup.java:13` 导入 `net.minecraft.world.flag.FeatureElement`

- 依赖 [资源包](server-packs.md)：`net/minecraft/core/RegistrationInfo.java:5` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 依赖 [数据生成](data.md)：`net/minecraft/core/RegistrySetBuilder.java:18` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/core/RegistrySynchronization.java:12` 导入 `net.minecraft.nbt.Tag`

- 依赖 [服务端](server.md)：`net/minecraft/core/RegistrySynchronization.java:18` 导入 `net.minecraft.server.RegistryLayer`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/core/SectionPos.java:10` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [数据组件](core-component.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [声音](sounds.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:10` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [统计](stats.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:13` 导入 `net.minecraft.stats.Stats`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:17` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:18` 导入 `net.minecraft.world.item.Item`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:29` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:30` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponentType.java:9` 导入 `net.minecraft.core.Registry`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/core/dispenser/BlockSource.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/core/dispenser/DispenseItemBehavior.java:10` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/core/dispenser/ProjectileDispenseBehavior.java:5` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/ParticleTypes.java:6` 导入 `net.minecraft.core.Registry`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:18` 导入 `net.minecraft.core.DefaultedMappedRegistry`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DataProvider.java:20` 导入 `net.minecraft.core.HolderLookup`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:24` 导入 `net.minecraft.core.BlockPos`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:44` 导入 `net.minecraft.core.BlockPos`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:8` 导入 `net.minecraft.core.Holder`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/ClientboundResourcePackPopPacket.java:5` 导入 `net.minecraft.core.UUIDUtil`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/HolderSetCodec.java:11` 导入 `net.minecraft.core.Holder`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:15` 导入 `net.minecraft.core.cauldron.CauldronInteraction`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:16` 导入 `net.minecraft.core.Holder`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/BlockDestructionProgress.java:3` 导入 `net.minecraft.core.BlockPos`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/DownloadQueue.java:26` 导入 `net.minecraft.core.UUIDUtil`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/Music.java:6` 导入 `net.minecraft.core.Holder`

- 被引用 [统计](stats.md)：`net/minecraft/stats/StatType.java:6` 导入 `net.minecraft.core.Registry`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagKey.java:8` 导入 `net.minecraft.core.Registry`

- 被引用 [工具](util.md)：`net/minecraft/util/CrudeIncrementalIntIdentityHashBiMap.java:8` 导入 `net.minecraft.core.IdMap`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/fixes/BlendingDataFix.java:14` 导入 `net.minecraft.core.SectionPos`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Container.java:5` 导入 `net.minecraft.core.BlockPos`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:4` 导入 `net.minecraft.core.Holder`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:12` 导入 `net.minecraft.core.Holder`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:36` 导入 `net.minecraft.core.BlockPos`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:5` 导入 `net.minecraft.core.Holder`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:13` 导入 `net.minecraft.core.BlockPos`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:9` 导入 `net.minecraft.core.NonNullList`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:9` 导入 `net.minecraft.core.BlockPos`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:20` 导入 `net.minecraft.core.BlockPos`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:13` 导入 `net.minecraft.core.Holder`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:3` 导入 `net.minecraft.core.HolderLookup`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:11` 导入 `net.minecraft.core.HolderLookup`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/AmbientAdditionsSettings.java:6` 导入 `net.minecraft.core.Holder`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:12` 导入 `net.minecraft.core.BlockPos`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:18` 导入 `net.minecraft.core.BlockPos`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:6` 导入 `net.minecraft.core.BlockPos`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:5` 导入 `net.minecraft.core.BlockPos`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:14` 导入 `net.minecraft.core.BlockPos`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:3` 导入 `net.minecraft.core.BlockPos`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:7` 导入 `net.minecraft.core.HolderLookup`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:8` 导入 `net.minecraft.core.HolderGetter`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/AABB.java:5` 导入 `net.minecraft.core.BlockPos`

## 排错

未绑定时检查注册表所有者与生命周期。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic core Registry
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Registry
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/core/Registry.java:25"
```

## 包覆盖

- `net.minecraft.core`：36 文件

- `net.minecraft.core.cauldron`：2 文件

- `net.minecraft.core.dispenser`：9 文件
