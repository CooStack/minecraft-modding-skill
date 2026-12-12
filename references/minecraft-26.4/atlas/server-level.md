# 服务端世界 · 26.4

[全局地图](index.md)

## 工作流

从世界刻追到区块加载与实体跟踪。

## 关键符号（归档行号）

### `net/minecraft/server/level/ServerLevel.java`

- class `ServerLevel` L187–2101

- method `ServerLevel#tick` L355–472

- method `ServerLevel#advanceWeatherCycle` L713–798

- method `ServerLevel#ServerLevel` L228–310

- method `ServerLevel#saveDebugReport` L1694–1747

- field `ServerLevel#END_SPAWN_POINT` L188–188

- field `ServerLevel#RAIN_DELAY` L189–189

### `net/minecraft/server/level/ServerPlayer.java`

- class `ServerPlayer` L216–2429

- method `ServerPlayer#doTick` L703–788

- method `ServerPlayer#die` L939–999

- method `ServerPlayer#teleport` L1185–1242

- method `ServerPlayer#startSleepInBed` L1279–1334

- field `ServerPlayer#containerSynchronizer` L288–336

- field `ServerPlayer#commandSource` L354–374

### `net/minecraft/server/level/ChunkMap.java`

- class `ChunkMap` L109–1457

- method `ChunkMap#dumpChunks` L844–893

- method `ChunkMap#getChunkRangeFuture` L279–323

- method `ChunkMap#ChunkMap` L152–193

- method `ChunkMap#save` L736–774

- field `ChunkMap#UNLOADED_CHUNK_LIST_FUTURE` L111–113

- field `ChunkMap#UNLOADED_CHUNK_LIST_RESULT` L110–110

### `net/minecraft/server/level/ServerChunkCache.java`

- class `ServerChunkCache` L58–632

- method `ServerChunkCache#ServerChunkCache` L78–121

- method `ServerChunkCache#tickChunks` L362–401

- method `ServerChunkCache#getChunk` L144–173

- method `ServerChunkCache#getChunkNow` L176–204

- field `ServerChunkCache#LOGGER` L59–59

- field `ServerChunkCache#distanceManager` L60–60

### `net/minecraft/server/level/WorldGenRegion.java`

- class `WorldGenRegion` L65–550

- method `WorldGenRegion#setBlock` L313–352

- method `WorldGenRegion#getBlockEntity` L204–235

- method `WorldGenRegion#getChunk` L125–153

- method `WorldGenRegion#anyHeightMatches` L455–481

- field `WorldGenRegion#LOGGER` L66–66

- field `WorldGenRegion#WORLDGEN_REGION_RANDOM` L67–67

### `net/minecraft/server/level/ServerPlayerGameMode.java`

- class `ServerPlayerGameMode` L38–459

- method `ServerPlayerGameMode#handleBlockBreakAction` L165–265

- method `ServerPlayerGameMode#useItemOn` L375–454

- method `ServerPlayerGameMode#useItem` L330–373

- method `ServerPlayerGameMode#destroyBlock` L288–328

- field `ServerPlayerGameMode#FLIGHT_DISABLE_RANGE` L39–39

- field `ServerPlayerGameMode#LOGGER` L40–40

### `net/minecraft/server/level/ServerEntity.java`

- class `ServerEntity` L55–398

- method `ServerEntity#sendChanges` L97–218

- method `ServerEntity#sendPairingData` L306–351

- method `ServerEntity#handleMinecartPosRot` L263–292

- method `ServerEntity#createMovePacket` L220–241

- field `ServerEntity#LOGGER` L56–56

- field `ServerEntity#TOLERANCE_LEVEL_ROTATION` L57–57

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:18` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [客户端](client.md)：`net/minecraft/client/GraphicsPreset.java:7` 导入 `net.minecraft.server.level.ParticleStatus`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:39` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientExplosionTracker.java:8` 导入 `net.minecraft.server.level.ParticleStatus`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/SectionOcclusionGraph.java:35` 导入 `net.minecraft.server.level.ChunkTrackingView`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderer.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:23` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:18` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [核心容器](core.md)：`net/minecraft/core/dispenser/BlockSource.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:44` 导入 `net.minecraft.server.level.TicketType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/worldgen/features/EndFeatures.java:7` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestBatchFactory.java:14` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatDecorator.java:3` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketUtils.java:9` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:81` 导入 `net.minecraft.server.level.ChunkLoadCounter`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:31` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [核心容器](core.md)：`net/minecraft/server/level/BlockDestructionProgress.java:3` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/server/level/ChunkGenerationTask.java:6` 导入 `net.minecraft.util.StaticCache2D`

- 依赖 [世界](world-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:9` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/server/level/ChunkGenerationTask.java:10` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [协议](network-protocol.md)：`net/minecraft/server/level/ChunkHolder.java:14` 导入 `net.minecraft.network.protocol.Packet`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/server/level/ChunkHolder.java:23` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/server/level/ChunkHolder.java:24` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/server/level/ChunkHolder.java:29` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [基础设施](base.md)：`net/minecraft/server/level/ChunkMap.java:48` 导入 `net.minecraft.CrashReport`

- 依赖 [注册表](core-registries.md)：`net/minecraft/server/level/ChunkMap.java:55` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/server/level/ChunkMap.java:56` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/level/ChunkMap.java:62` 导入 `net.minecraft.resources.Identifier`

- 依赖 [服务端](server.md)：`net/minecraft/server/level/ChunkMap.java:64` 导入 `net.minecraft.server.network.ServerPlayerConnection`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/server/level/ChunkMap.java:71` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [实体](world-entity.md)：`net/minecraft/server/level/ChunkMap.java:76` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/server/level/ChunkMap.java:79` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/server/level/ChunkMap.java:101` 导入 `net.minecraft.world.level.levelgen.RandomState`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/server/level/ChunkMap.java:102` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplateManager`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/level/ChunkMap.java:103` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 依赖 [物理](world-phys.md)：`net/minecraft/server/level/ChunkMap.java:104` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [网络](network.md)：`net/minecraft/server/level/ClientInformation.java:3` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/server/level/ClientInformation.java:5` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/level/DemoMode.java:5` 导入 `net.minecraft.network.chat.Component`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/level/DemoMode.java:8` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [物品](world-item.md)：`net/minecraft/server/level/DemoMode.java:10` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [方块](world-level-block.md)：`net/minecraft/server/level/PlayerSpawnFinder.java:20` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [数据组件](core-component.md)：`net/minecraft/server/level/ServerEntity.java:12` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/server/level/ServerEntity.java:43` 导入 `net.minecraft.world.entity.projectile.arrow.AbstractArrow`

- 依赖 [标签](tags.md)：`net/minecraft/server/level/ServerEntityGetter.java:5` 导入 `net.minecraft.tags.TagKey`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/server/level/ServerLevel.java:44` 导入 `net.minecraft.core.particles.ExplosionParticleInfo`

- 依赖 [声音](sounds.md)：`net/minecraft/server/level/ServerLevel.java:64` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/server/level/ServerLevel.java:88` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/server/level/ServerLevel.java:112` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/server/level/ServerLevel.java:124` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/server/level/ServerLevel.java:163` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/server/level/ServerLevel.java:165` 导入 `net.minecraft.world.level.pathfinder.PathTypeCache`

- 依赖 [进度](advancements.md)：`net/minecraft/server/level/ServerPlayer.java:31` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [命令](commands.md)：`net/minecraft/server/level/ServerPlayer.java:32` 导入 `net.minecraft.commands.CommandSource`

- 依赖 [统计](stats.md)：`net/minecraft/server/level/ServerPlayer.java:103` 导入 `net.minecraft.stats.ServerRecipeBook`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/server/level/ServerPlayer.java:125` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [容器](world-inventory.md)：`net/minecraft/server/level/ServerPlayer.java:161` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:19` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [工具](util.md)：`net/minecraft/util/SpawnUtil.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatRules.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/AbsorptionMobEffect.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:10` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:23` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:16` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:22` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorStandItem.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/RecipeCache.java:7` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:21` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:43` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:17` 导入 `net.minecraft.server.level.WorldGenRegion`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:16` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/FlowingFluid.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/PathfindingContext.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:10` 导入 `net.minecraft.server.level.ServerLevel`

## 排错

不更新时检查区块票据和模拟距离。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic server-level ServerLevel
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ServerLevel
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/server/level/ServerLevel.java:187"
```

## 包覆盖

- `net.minecraft.server.level`：37 文件

- `net.minecraft.server.level.progress`：5 文件
