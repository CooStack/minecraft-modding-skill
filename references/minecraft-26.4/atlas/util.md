# 工具 · 26.4

[全局地图](index.md)

## 工作流

从调用参数追到转换结果与边界处理。

## 关键符号（归档行号）

### `net/minecraft/util/Mth.java`

- class `Mth` L16–799

- method `Mth#atan2` L383–430

- method `Mth#hsvToArgb` L461–506

- method `Mth#rayIntersectsAABB` L344–381

- method `Mth#outFromOrigin` L754–780

- field `Mth#SIN` L36–45

- field `Mth#MULTIPLY_DE_BRUIJN_BIT_POSITION` L46–48

### `net/minecraft/util/Util.java`

- class `Util` L97–1192

- method `Util#runNamed` L326–376

- method `Util#makeExecutor` L194–227

- method `Util#allOf` L435–459

- method `Util#anyOf` L513–537

- field `Util#CONTROL_CHARACTER_ESCAPER` L123–143

- field `Util#TICKER` L112–116

### `net/minecraft/util/ExtraCodecs.java`

- class `ExtraCodecs` L89–787

- method `ExtraCodecs#dispatchOptionalValue` L582–617

- method `ExtraCodecs#singleKeyDispatch` L688–716

- method `ExtraCodecs#intervalCodec` L282–307

- method `ExtraCodecs.StrictUnboundedMapCodec#decode` L738–761

- field `ExtraCodecs#PROPERTY_MAP` L205–222

- field `ExtraCodecs#MATRIX4F` L124–140

### `net/minecraft/util/GsonHelper.java`

- class `GsonHelper` L33–567

- method `GsonHelper#writeValue` L476–510

- method `GsonHelper#getType` L373–403

- method `GsonHelper#fromJson` L405–418

- method `GsonHelper#toStableString` L463–474

- field `GsonHelper#GSON` L34–34

- field `GsonHelper.CountedAppendable#totalCount` L536–536

### `net/minecraft/util/filefix/FileFixerUpper.java`

- class `FileFixerUpper` L51–511

- method `FileFixerUpper#swapInFixedWorld` L263–397

- method `FileFixerUpper#fix` L81–126

- method `FileFixerUpper#startOrContinueFileFixing` L128–156

- method `FileFixerUpper.Builder#addFixer` L463–489

- field `FileFixerUpper#FILE_FIXER_INTRODUCTION_VERSION` L52–52

- field `FileFixerUpper#GSON` L53–53

### `net/minecraft/util/ArrayListDeque.java`

- class `ArrayListDeque` L14–462

- method `ArrayListDeque#add` L75–102

- method `ArrayListDeque#remove` L113–133

- method `ArrayListDeque#removeIf` L136–152

- method `ArrayListDeque#removeFirstOccurrence` L259–269

- field `ArrayListDeque#MIN_GROWTH` L15–15

- field `ArrayListDeque#contents` L16–16

### `net/minecraft/util/ARGB.java`

- class `ARGB` L9–453

- method `ARGB#setBrightness` L373–452

- method `ARGB#alphaBlend` L193–211

- method `ARGB#alphaBlend` L223–241

- method `ARGB#alphaBlend` L213–221

- field `ARGB#SRGB_TO_LINEAR` L11–16

- field `ARGB#LINEAR_TO_SRGB` L17–22

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/Blaze3D.java:6` 导入 `net.minecraft.util.TimeUtil`

- 被引用 [基础设施](base.md)：`com/mojang/math/OctahedralGroup.java:8` 导入 `net.minecraft.util.StringRepresentable`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:21` 导入 `net.minecraft.util.ProblemReporter`

- 被引用 [客户端](client.md)：`net/minecraft/client/AttackIndicatorStatus.java:6` 导入 `net.minecraft.util.ByIdMap`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/ActiveTextCollector.java:12` 导入 `net.minecraft.util.ARGB`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AnimationUtils.java:5` 导入 `net.minecraft.util.Mth`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:23` 导入 `net.minecraft.util.DevUtil`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/AshParticle.java:5` 导入 `net.minecraft.util.RandomSource`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CloudRenderer.java:23` 导入 `net.minecraft.util.ARGB`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:11` 导入 `net.minecraft.util.Mth`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/MipmapGenerator.java:7` 导入 `net.minecraft.util.ARGB`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:24` 导入 `net.minecraft.util.DevUtil`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:27` 导入 `net.minecraft.util.Mth`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockMath.java:7` 导入 `net.minecraft.util.Util`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:22` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BubbleColumnUpParticleOptions.java:8` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:53` 导入 `net.minecraft.util.context.ContextKeySet`

- 被引用 [数据生成](data.md)：`net/minecraft/data/BlockFamily.java:6` 导入 `net.minecraft.util.StringUtil`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtIo.java:21` 导入 `net.minecraft.util.DelegateDataOutput`

- 被引用 [网络](network.md)：`net/minecraft/network/BandwidthDebugMonitor.java:4` 导入 `net.minecraft.util.debugchart.LocalSampleLogger`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:11` 导入 `net.minecraft.util.StringRepresentable`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/ProtocolInfoBuilder.java:14` 导入 `net.minecraft.util.Unit`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/NetworkRegistryLoadTask.java:22` 导入 `net.minecraft.util.Util`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:20` 导入 `net.minecraft.util.DevUtil`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:28` 导入 `net.minecraft.util.ArrayListDeque`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:6` 导入 `net.minecraft.util.StaticCache2D`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/FixedPathPackResources.java:23` 导入 `net.minecraft.util.FileUtil`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/Music.java:6` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:34` 导入 `net.minecraft.util.FileUtil`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagEntry.java:10` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [物理](world-phys.md)：`net/minecraft/util/ARGB.java:3` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [核心容器](core.md)：`net/minecraft/util/BlockUtil.java:10` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/util/BlockUtil.java:12` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [方块](world-level-block.md)：`net/minecraft/util/BlockUtil.java:13` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/util/BlockUtil.java:14` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [文本](network-chat.md)：`net/minecraft/util/CompilableString.java:10` 导入 `net.minecraft.network.chat.Component`

- 依赖 [基础设施](base.md)：`net/minecraft/util/DelegateDataOutput.java:5` 导入 `net.minecraft.SuppressForbidden`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/util/EncoderCache.java:10` 导入 `net.minecraft.nbt.Tag`

- 依赖 [资源标识](resources.md)：`net/minecraft/util/ExtraCodecs.java:70` 导入 `net.minecraft.resources.Identifier`

- 依赖 [游戏规则](world.md)：`net/minecraft/util/KeyframeTrack.java:12` 导入 `net.minecraft.world.attribute.LerpFunction`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/util/ParticleUtils.java:6` 导入 `net.minecraft.core.particles.BlockParticleOption`

- 依赖 [标签](tags.md)：`net/minecraft/util/PlaceholderLookupProvider.java:15` 导入 `net.minecraft.tags.TagKey`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/util/RandomSource.java:4` 导入 `net.minecraft.world.level.levelgen.LegacyRandomSource`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/util/SpawnUtil.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [实体](world-entity.md)：`net/minecraft/util/SpawnUtil.java:8` 导入 `net.minecraft.world.entity.EntitySpawnReason`

- 依赖 [网络](network.md)：`net/minecraft/util/Unit.java:6` 导入 `net.minecraft.network.codec.StreamCodec`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/util/Util.java:91` 导入 `net.minecraft.util.datafix.DataFixers`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/DataFixers.java:23` 导入 `net.minecraft.util.Util`

- 依赖 [注册表](core-registries.md)：`net/minecraft/util/debug/DebugBrainDump.java:17` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [协议](network-protocol.md)：`net/minecraft/util/debug/DebugBrainDump.java:20` 导入 `net.minecraft.network.protocol.game.DebugEntityNameGenerator`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/util/debug/DebugBrainDump.java:24` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/util/debug/DebugBrainDump.java:27` 导入 `net.minecraft.world.entity.ai.Brain`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/util/debug/DebugBrainDump.java:28` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorControl`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/util/debug/DebugHiveInfo.java:8` 导入 `net.minecraft.world.level.block.entity.BeehiveBlockEntity`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/util/debug/DebugPathInfo.java:6` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/util/debug/DebugStructureInfo.java:7` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/util/debug/LevelDebugSynchronizers.java:22` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [服务端](server.md)：`net/minecraft/util/debug/ServerDebugSubscribers.java:9` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/util/filefix/FileFixerUpper.java:43` 导入 `net.minecraft.world.level.storage.LevelResource`

- 依赖 [命令](commands.md)：`net/minecraft/util/parsing/packrat/Suggestion.java:5` 导入 `net.minecraft.commands.suggestions.SuggestionContext`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/BossEvent.java:7` 导入 `net.minecraft.util.StringRepresentable`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatTracker.java:13` 导入 `net.minecraft.util.CommonLinks`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:7` 导入 `net.minecraft.util.Mth`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:17` 导入 `net.minecraft.util.ARGB`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:24` 导入 `net.minecraft.util.RandomSource`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:16` 导入 `net.minecraft.util.RandomSource`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:8` 导入 `net.minecraft.util.Mth`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Abilities.java:5` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EyeOfEnder.java:9` 导入 `net.minecraft.util.Mth`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:23` 导入 `net.minecraft.util.Mth`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:16` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/CookingBookCategory.java:7` 导入 `net.minecraft.util.StringRepresentable`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:16` 导入 `net.minecraft.util.StringUtil`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:22` 导入 `net.minecraft.util.InclusiveRange`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:11` 导入 `net.minecraft.util.Mth`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:18` 导入 `net.minecraft.util.Mth`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:25` 导入 `net.minecraft.util.Mth`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:31` 导入 `net.minecraft.util.Continuation`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:12` 导入 `net.minecraft.util.Mth`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:8` 导入 `net.minecraft.util.RandomSource`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/BiomeFilter.java:6` 导入 `net.minecraft.util.RandomSource`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:18` 导入 `net.minecraft.util.DevUtil`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:6` 导入 `net.minecraft.util.BitStorage`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:15` 导入 `net.minecraft.util.RandomSource`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:5` 导入 `net.minecraft.util.Mth`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:10` 导入 `net.minecraft.util.ExtraCodecs`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:11` 导入 `net.minecraft.util.RandomSource`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/AABB.java:7` 导入 `net.minecraft.util.Mth`

## 排错

精度异常核对舍入方式与溢出。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic util Mth
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Mth
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/util/Mth.java:16"
```

## 包覆盖

- `net.minecraft.util`：93 文件

- `net.minecraft.util.context`：4 文件

- `net.minecraft.util.crypto`：8 文件

- `net.minecraft.util.debug`：19 文件

- `net.minecraft.util.debugchart`：8 文件

- `net.minecraft.util.eventlog`：4 文件

- `net.minecraft.util.filefix`：10 文件

- `net.minecraft.util.filefix.access`：11 文件

- `net.minecraft.util.filefix.fixes`：9 文件

- `net.minecraft.util.filefix.operations`：9 文件

- `net.minecraft.util.filefix.virtualfilesystem`：9 文件

- `net.minecraft.util.filefix.virtualfilesystem.exception`：9 文件

- `net.minecraft.util.monitoring.jmx`：2 文件

- `net.minecraft.util.monomorphizer`：4 文件

- `net.minecraft.util.parsing`：1 文件

- `net.minecraft.util.parsing.packrat`：14 文件

- `net.minecraft.util.parsing.packrat.commands`：14 文件

- `net.minecraft.util.profiling`：15 文件

- `net.minecraft.util.profiling.jfr`：6 文件

- `net.minecraft.util.profiling.jfr.callback`：2 文件

- `net.minecraft.util.profiling.jfr.event`：13 文件

- `net.minecraft.util.profiling.jfr.parse`：3 文件

- `net.minecraft.util.profiling.jfr.serialize`：2 文件

- `net.minecraft.util.profiling.jfr.stats`：14 文件

- `net.minecraft.util.profiling.metrics`：6 文件

- `net.minecraft.util.profiling.metrics.profiling`：6 文件

- `net.minecraft.util.profiling.metrics.storage`：3 文件

- `net.minecraft.util.random`：4 文件

- `net.minecraft.util.thread`：9 文件

- `net.minecraft.util.valueproviders`：19 文件

- `net.minecraft.util.worldupdate`：6 文件
