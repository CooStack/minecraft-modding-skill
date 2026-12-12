# 核心容器 · 26.4

[全局地图](index.md)

## 工作流

从键查找追到持有者绑定与访问视图。

## 关键符号（归档行号）

### `net/minecraft/core/Registry.java`

- class `Registry` L22–189

- method `Registry#asHolderIdMap` L150–170

- method `Registry#referenceHolderWithLifecycle` L34–45

- method `Registry#getValueOrThrow` L80–87

- method `Registry#safeCastToReference` L47–51

### `net/minecraft/core/BlockPos.java`

- class `BlockPos` L29–754

- method `BlockPos#betweenCornersInDirection` L555–629

- method `BlockPos#manhattanOrdered` L290–340

- method `BlockPos#breadthFirstTraversal` L496–535

- method `BlockPos#computeNext` L303–338

- field `BlockPos#STREAM_CODEC` L35–43

- field `BlockPos#CODEC` L30–34

### `net/minecraft/core/Direction.java`

- class `Direction` L31–580

- method `Direction#orderedByNearest` L86–115

- method `Direction#Direction` L66–84

- method `Direction#getApproximateNearest` L323–336

- method `Direction#getNearest` L343–356

- field `Direction#BY_2D_DATA` L61–64

- field `Direction#STREAM_CODEC` L41–43

### `net/minecraft/core/MappedRegistry.java`

- class `MappedRegistry` L34–509

- method `MappedRegistry#prepareTagReload` L391–450

- method `MappedRegistry#register` L89–122

- method `MappedRegistry#freeze` L276–309

- method `MappedRegistry#createRegistrationLookup` L360–388

- field `MappedRegistry#key` L35–35

- field `MappedRegistry#byId` L36–36

### `net/minecraft/core/SectionPos.java`

- class `SectionPos` L16–292

- method `SectionPos#aroundAndAtBlockPos` L273–291

- method `SectionPos#betweenClosedStream` L249–263

- method `SectionPos#tryAdvance` L254–261

- method `SectionPos#sectionRelativePos` L93–98

- field `SectionPos#SECTION_BITS` L17–17

- field `SectionPos#SECTION_SIZE` L18–18

### `net/minecraft/core/cauldron/CauldronInteractions.java`

- class `CauldronInteractions` L33–288

- method `CauldronInteractions#bootStrap` L47–141

- method `CauldronInteractions#fillBucket` L149–175

- method `CauldronInteractions#emptyBucket` L177–197

- method `CauldronInteractions#bannerInteraction` L249–266

- field `CauldronInteractions#ID_MAPPER` L34–34

- field `CauldronInteractions#CODEC` L35–35

### `net/minecraft/core/Holder.java`

- class `Holder` L17–283

- method `Holder.Reference#key` L159–165

- method `Holder.Reference#value` L168–174

- method `Holder.Reference#boundTags` L186–192

- method `Holder.Reference#bindKey` L239–245

- field `Holder.Direct#value` L63–63

- field `Holder.Direct#components` L63–63

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/vertex/SheetedDecalTextureGenerator.java:3` 导入 `net.minecraft.core.Direction`

- 被引用 [基础设施](base.md)：`com/mojang/math/OctahedralGroup.java:6` 导入 `net.minecraft.core.Direction`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:11` 导入 `net.minecraft.core.ClientAsset`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:11` 导入 `net.minecraft.core.BlockPos`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:36` 导入 `net.minecraft.core.BlockPos`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/geom/ModelPart.java:15` 导入 `net.minecraft.core.Direction`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:11` 导入 `net.minecraft.core.SectionPos`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:5` 导入 `net.minecraft.core.BlockPos`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BiomeColors.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AllayRenderer.java:8` 导入 `net.minecraft.core.BlockPos`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/SkinTextureDownloader.java:17` 导入 `net.minecraft.core.ClientAsset`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/DefaultPlayerSkin.java:5` 导入 `net.minecraft.core.ClientAsset`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:14` 导入 `net.minecraft.core.HolderGetter`

- 依赖 [网络](network.md)：`net/minecraft/core/BlockBox.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [物理](world-phys.md)：`net/minecraft/core/BlockBox.java:7` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [基础设施](base.md)：`net/minecraft/core/BlockMath.java:3` 导入 `com.mojang.math.MatrixUtil`

- 依赖 [工具](util.md)：`net/minecraft/core/BlockMath.java:7` 导入 `net.minecraft.util.Util`

- 依赖 [方块](world-level-block.md)：`net/minecraft/core/BlockPos.java:22` 导入 `net.minecraft.world.level.block.Rotation`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/core/BlockPos.java:23` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [资源标识](resources.md)：`net/minecraft/core/ClientAsset.java:7` 导入 `net.minecraft.resources.Identifier`

- 依赖 [实体](world-entity.md)：`net/minecraft/core/Direction.java:22` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [注册表](core-registries.md)：`net/minecraft/core/GlobalPos.java:7` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [世界](world-level.md)：`net/minecraft/core/GlobalPos.java:10` 导入 `net.minecraft.world.level.Level`

- 依赖 [数据组件](core-component.md)：`net/minecraft/core/Holder.java:11` 导入 `net.minecraft.core.component.DataComponentMap`

- 依赖 [标签](tags.md)：`net/minecraft/core/Holder.java:14` 导入 `net.minecraft.tags.TagKey`

- 依赖 [游戏规则](world.md)：`net/minecraft/core/HolderLookup.java:13` 导入 `net.minecraft.world.flag.FeatureElement`

- 依赖 [资源包](server-packs.md)：`net/minecraft/core/RegistrationInfo.java:5` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 依赖 [数据生成](data.md)：`net/minecraft/core/RegistrySetBuilder.java:19` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/core/RegistrySynchronization.java:12` 导入 `net.minecraft.nbt.Tag`

- 依赖 [服务端](server.md)：`net/minecraft/core/RegistrySynchronization.java:18` 导入 `net.minecraft.server.RegistryLayer`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/core/SectionPos.java:13` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:11` 导入 `net.minecraft.world.item.Item`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:14` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [声音](sounds.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [统计](stats.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:10` 导入 `net.minecraft.stats.Stats`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:28` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:31` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:9` 导入 `net.minecraft.core.BlockPos`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/core/dispenser/BlockSource.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/core/dispenser/ConvertToMudDispenseBehavior.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/core/dispenser/ShootProjectileDispenseBehavior.java:19` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/ParticleTypes.java:6` 导入 `net.minecraft.core.Registry`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BootstrapRegistry.java:10` 导入 `net.minecraft.core.Holder`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DataProvider.java:22` 导入 `net.minecraft.core.HolderGetter`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:21` 导入 `net.minecraft.core.Holder`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:34` 导入 `net.minecraft.core.BlockPos`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:7` 导入 `net.minecraft.core.Holder`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/ClientboundResourcePackPopPacket.java:5` 导入 `net.minecraft.core.UUIDUtil`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/FileToIdConverter.java:5` 导入 `net.minecraft.core.Registry`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:17` 导入 `net.minecraft.core.cauldron.CauldronInteractions`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:28` 导入 `net.minecraft.core.Holder`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/BlockDestructionProgress.java:3` 导入 `net.minecraft.core.BlockPos`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/Music.java:5` 导入 `net.minecraft.core.Holder`

- 被引用 [统计](stats.md)：`net/minecraft/stats/StatType.java:6` 导入 `net.minecraft.core.Registry`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagKey.java:9` 导入 `net.minecraft.core.Registry`

- 被引用 [工具](util.md)：`net/minecraft/util/BlockUtil.java:10` 导入 `net.minecraft.core.BlockPos`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Container.java:8` 导入 `net.minecraft.core.BlockPos`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:3` 导入 `net.minecraft.core.Holder`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:10` 导入 `net.minecraft.core.Holder`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AbstractInterpolationHandler.java:3` 导入 `net.minecraft.core.PositionAndRotation`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:5` 导入 `net.minecraft.core.Holder`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:12` 导入 `net.minecraft.core.BlockPos`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:11` 导入 `net.minecraft.core.Holder`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FireworkRocketEntity.java:6` 导入 `net.minecraft.core.BlockPos`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:19` 导入 `net.minecraft.core.NonNullList`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:10` 导入 `net.minecraft.core.HolderGetter`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:5` 导入 `net.minecraft.core.NonNullList`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:5` 导入 `net.minecraft.core.BlockPos`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:15` 导入 `net.minecraft.core.BlockPos`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:3` 导入 `net.minecraft.core.BlockPos`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:10` 导入 `net.minecraft.core.BlockPos`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:13` 导入 `net.minecraft.core.BlockPos`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:6` 导入 `net.minecraft.core.BlockPos`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:9` 导入 `net.minecraft.core.BlockPos`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:13` 导入 `net.minecraft.core.BlockPos`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:4` 导入 `net.minecraft.core.BlockPos`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:3` 导入 `net.minecraft.core.BlockPos`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:3` 导入 `net.minecraft.core.BlockPos`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelData.java:9` 导入 `net.minecraft.core.BlockPos`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/FloatRangePredicate.java:7` 导入 `net.minecraft.core.Holder`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/AABB.java:5` 导入 `net.minecraft.core.BlockPos`

## 排错

未绑定时检查注册表所有者与生命周期。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic core Registry
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Registry
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/core/Registry.java:22"
```

## 包覆盖

- `net.minecraft.core`：39 文件

- `net.minecraft.core.cauldron`：3 文件

- `net.minecraft.core.dispenser`：29 文件
