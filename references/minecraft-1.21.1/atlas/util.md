# 工具 · 1.21.1

[全局地图](index.md)

## 工作流

从调用参数追到转换结果与边界处理。

## 关键符号（归档行号）

### `net/minecraft/util/Mth.java`

- class `Mth` L16–701

- method `Mth#atan2` L348–395

- method `Mth#hsvToArgb` L426–471

- method `Mth#rayIntersectsAABB` L309–346

- method `Mth#outFromOrigin` L659–682

- field `Mth#SIN` L32–36

- field `Mth#MULTIPLY_DE_BRUIJN_BIT_POSITION` L38–40

### `net/minecraft/util/ExtraCodecs.java`

- class `ExtraCodecs` L67–588

- method `ExtraCodecs#dispatchOptionalValue` L471–511

- method `ExtraCodecs#retrieveContext` L386–410

- method `ExtraCodecs#intervalCodec` L221–244

- method `ExtraCodecs.StrictUnboundedMapCodec#decode` L535–558

- field `ExtraCodecs#MATRIX4F` L98–114

- field `ExtraCodecs#PROPERTY_MAP` L168–181

### `net/minecraft/util/GsonHelper.java`

- class `GsonHelper` L34–582

- method `GsonHelper#writeValue` L535–569

- method `GsonHelper#getType` L401–425

- method `GsonHelper#toStableString` L522–533

- method `GsonHelper#sortByKeyIfNeeded` L571–581

- field `GsonHelper#GSON` L35–35

### `net/minecraft/util/worldupdate/WorldUpgrader.java`

- class `WorldUpgrader` L50–470

- method `WorldUpgrader.AbstractUpgrader#upgrade` L172–229

- method `WorldUpgrader.ChunkUpgrader#tryProcessOnePosition` L345–386

- method `WorldUpgrader.AbstractUpgrader#getAllChunkPositions` L254–289

- method `WorldUpgrader.AbstractUpgrader#processOnePosition` L291–312

- field `WorldUpgrader#LOGGER` L51–51

- field `WorldUpgrader#THREAD_FACTORY` L52–52

### `net/minecraft/util/ArrayListDeque.java`

- class `ArrayListDeque` L14–466

- method `ArrayListDeque#add` L75–102

- method `ArrayListDeque#remove` L113–133

- method `ArrayListDeque#removeIf` L136–152

- method `ArrayListDeque#removeFirstOccurrence` L263–273

- field `ArrayListDeque#MIN_GROWTH` L15–15

- field `ArrayListDeque#contents` L16–16

### `net/minecraft/util/SimpleBitStorage.java`

- class `SimpleBitStorage` L7–370

- method `SimpleBitStorage#SimpleBitStorage` L211–238

- method `SimpleBitStorage#unpack` L334–358

- method `SimpleBitStorage#SimpleBitStorage` L244–264

- method `SimpleBitStorage#getAll` L319–331

- field `SimpleBitStorage#MAGIC` L8–201

- field `SimpleBitStorage#data` L202–202

### `net/minecraft/util/CubicSpline.java`

- class `CubicSpline` L18–322

- method `CubicSpline.Multipoint#create` L188–245

- method `CubicSpline#codec` L24–78

- method `CubicSpline.Multipoint#apply` L261–283

- method `CubicSpline.Multipoint#parityString` L291–301

- field `CubicSpline.Point#location` L27–27

- field `CubicSpline.Point#value` L27–27

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/audio/Library.java:14` 导入 `net.minecraft.util.Mth`

- 被引用 [基础设施](base.md)：`com/mojang/math/OctahedralGroup.java:14` 导入 `net.minecraft.util.StringRepresentable`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:24` 导入 `net.minecraft.util.ProblemReporter`

- 被引用 [客户端](client.md)：`net/minecraft/client/AttackIndicatorStatus.java:4` 导入 `net.minecraft.util.ByIdMap`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:23` 导入 `net.minecraft.util.FormattedCharSequence`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AllayModel.java:13` 导入 `net.minecraft.util.Mth`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:28` 导入 `net.minecraft.util.Crypt`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BaseAshSmokeParticle.java:4` 导入 `net.minecraft.util.Mth`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/DimensionSpecialEffects.java:8` 导入 `net.minecraft.util.Mth`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ArmorStandRenderer.java:15` 导入 `net.minecraft.util.Mth`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/SpriteLoader.java:25` 导入 `net.minecraft.util.Mth`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/FoliageColorReloadListener.java:7` 导入 `net.minecraft.util.profiling.ProfilerFiller`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:36` 导入 `net.minecraft.util.Mth`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockPos.java:22` 导入 `net.minecraft.util.Mth`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponentPatch.java:19` 导入 `net.minecraft.util.Unit`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/ColorParticleOption.java:7` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:37` 导入 `net.minecraft.util.valueproviders.FloatProviderType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/BlockFamily.java:7` 导入 `net.minecraft.util.StringUtil`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/DoubleTag.java:6` 导入 `net.minecraft.util.Mth`

- 被引用 [网络](network.md)：`net/minecraft/network/BandwidthDebugMonitor.java:4` 导入 `net.minecraft.util.debugchart.LocalSampleLogger`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:13` 导入 `net.minecraft.util.ByIdMap`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketUtils.java:11` 导入 `net.minecraft.util.thread.BlockableEventLoop`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/HolderSetCodec.java:17` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [服务端](server.md)：`net/minecraft/server/Eula.java:10` 导入 `net.minecraft.util.CommonLinks`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugCommand.java:37` 导入 `net.minecraft.util.TimeUtil`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:7` 导入 `net.minecraft.util.StaticCache2D`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/AbstractPackResources.java:13` 导入 `net.minecraft.util.GsonHelper`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagEntry.java:12` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [基础设施](base.md)：`net/minecraft/util/ClassInstanceMultiMap.java:14` 导入 `net.minecraft.Util`

- 依赖 [核心容器](core.md)：`net/minecraft/util/CrudeIncrementalIntIdentityHashBiMap.java:8` 导入 `net.minecraft.core.IdMap`

- 依赖 [网络](network.md)：`net/minecraft/util/Crypt.java:26` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [物理](world-phys.md)：`net/minecraft/util/CubicSampler.java:3` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/util/EncoderCache.java:10` 导入 `net.minecraft.nbt.Tag`

- 依赖 [资源标识](resources.md)：`net/minecraft/util/ExtraCodecs.java:58` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [文本](network-chat.md)：`net/minecraft/util/FormattedCharSequence.java:6` 导入 `net.minecraft.network.chat.Style`

- 依赖 [注册表](core-registries.md)：`net/minecraft/util/GsonHelper.java:28` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [物品](world-item.md)：`net/minecraft/util/GsonHelper.java:30` 导入 `net.minecraft.world.item.Item`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/util/ParticleUtils.java:6` 导入 `net.minecraft.core.particles.BlockParticleOption`

- 依赖 [世界](world-level.md)：`net/minecraft/util/ParticleUtils.java:11` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/util/ParticleUtils.java:13` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/util/RandomSource.java:4` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/util/SpawnUtil.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [实体](world-entity.md)：`net/minecraft/util/SpawnUtil.java:7` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [方块](world-level-block.md)：`net/minecraft/util/SpawnUtil.java:10` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/ComponentDataFixUtils.java:11` 导入 `net.minecraft.util.GsonHelper`

- 依赖 [协议](network-protocol.md)：`net/minecraft/util/debugchart/DebugSampleSubscriptionTracker.java:10` 导入 `net.minecraft.network.protocol.game.ClientboundDebugSamplePacket`

- 依赖 [服务端](server.md)：`net/minecraft/util/debugchart/DebugSampleSubscriptionTracker.java:12` 导入 `net.minecraft.server.players.PlayerList`

- 依赖 [命令](commands.md)：`net/minecraft/util/parsing/packrat/commands/Grammar.java:12` 导入 `net.minecraft.commands.SharedSuggestionProvider`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/util/profiling/jfr/JfrProfiler.java:46` 导入 `net.minecraft.world.level.chunk.storage.RegionFileVersion`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/util/worldupdate/WorldUpgrader.java:35` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/util/worldupdate/WorldUpgrader.java:46` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Difficulty.java:6` 导入 `net.minecraft.util.ByIdMap`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatRules.java:4` 导入 `net.minecraft.util.Mth`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:6` 导入 `net.minecraft.util.Mth`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AnimationState.java:4` 导入 `net.minecraft.util.Mth`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:31` 导入 `net.minecraft.util.VisibleForDebug`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:18` 导入 `net.minecraft.util.RandomSource`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:5` 导入 `net.minecraft.util.Mth`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/ChatVisiblity.java:4` 导入 `net.minecraft.util.ByIdMap`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:26` 导入 `net.minecraft.util.Mth`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:24` 导入 `net.minecraft.util.Mth`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:19` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/CookingBookCategory.java:3` 导入 `net.minecraft.util.StringRepresentable`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:17` 导入 `net.minecraft.util.StringUtil`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/AmbientParticleSettings.java:8` 导入 `net.minecraft.util.RandomSource`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:11` 导入 `net.minecraft.util.RandomSource`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:25` 导入 `net.minecraft.util.Mth`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:30` 导入 `net.minecraft.util.Mth`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:33` 导入 `net.minecraft.util.Mth`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:7` 导入 `net.minecraft.util.Mth`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:7` 导入 `net.minecraft.util.RandomSource`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:6` 导入 `net.minecraft.util.RandomSource`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:14` 导入 `net.minecraft.util.RandomSource`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:6` 导入 `net.minecraft.util.BitStorage`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:13` 导入 `net.minecraft.util.RandomSource`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:6` 导入 `net.minecraft.util.Mth`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/DimensionDataStorage.java:21` 导入 `net.minecraft.util.FastBufferedInputStream`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/IntRange.java:15` 导入 `net.minecraft.util.Mth`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/AABB.java:7` 导入 `net.minecraft.util.Mth`

## 排错

精度异常核对舍入方式与溢出。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic util Mth
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Mth
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/util/Mth.java:16"
```

## 包覆盖

- `net.minecraft.util`：74 文件

- `net.minecraft.util.debugchart`：8 文件

- `net.minecraft.util.eventlog`：4 文件

- `net.minecraft.util.monitoring.jmx`：2 文件

- `net.minecraft.util.parsing`：1 文件

- `net.minecraft.util.parsing.packrat`：11 文件

- `net.minecraft.util.parsing.packrat.commands`：8 文件

- `net.minecraft.util.profiling`：12 文件

- `net.minecraft.util.profiling.jfr`：6 文件

- `net.minecraft.util.profiling.jfr.callback`：2 文件

- `net.minecraft.util.profiling.jfr.event`：11 文件

- `net.minecraft.util.profiling.jfr.parse`：3 文件

- `net.minecraft.util.profiling.jfr.serialize`：2 文件

- `net.minecraft.util.profiling.jfr.stats`：12 文件

- `net.minecraft.util.profiling.metrics`：6 文件

- `net.minecraft.util.profiling.metrics.profiling`：6 文件

- `net.minecraft.util.profiling.metrics.storage`：3 文件

- `net.minecraft.util.random`：6 文件

- `net.minecraft.util.thread`：7 文件

- `net.minecraft.util.valueproviders`：17 文件

- `net.minecraft.util.worldupdate`：2 文件
