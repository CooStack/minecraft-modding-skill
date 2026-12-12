# 服务端世界 · 1.21.1

[全局地图](index.md)

## 工作流

从世界刻追到区块加载与实体跟踪。

## 关键符号（归档行号）

### `net/minecraft/server/level/ServerLevel.java`

- class `ServerLevel` L169–1756

- method `ServerLevel#tick` L329–428

- method `ServerLevel#ServerLevel` L208–301

- method `ServerLevel#advanceWeatherCycle` L643–727

- method `ServerLevel#tickChunk` L467–538

- field `ServerLevel#END_SPAWN_POINT` L170–170

- field `ServerLevel#RAIN_DELAY` L171–171

### `net/minecraft/server/level/ServerPlayer.java`

- class `ServerPlayer` L165–1971

- method `ServerPlayer#doTick` L549–618

- method `ServerPlayer#die` L658–717

- method `ServerPlayer#changeDimension` L856–905

- method `ServerPlayer#addAdditionalSaveData` L385–433

- field `ServerPlayer#containerSynchronizer` L228–257

- field `ServerPlayer#containerListener` L258–272

### `net/minecraft/server/level/ChunkMap.java`

- class `ChunkMap` L101–1317

- method `ChunkMap#ChunkMap` L145–205

- method `ChunkMap#dumpChunks` L844–892

- method `ChunkMap#getChunkRangeFuture` L293–334

- method `ChunkMap#processUnloads` L464–502

- field `ChunkMap#UNLOADED_CHUNK_LIST_FUTURE` L103–105

- field `ChunkMap#UNLOADED_CHUNK_LIST_RESULT` L102–102

### `net/minecraft/server/level/ServerChunkCache.java`

- class `ServerChunkCache` L48–561

- method `ServerChunkCache#tickChunks` L326–382

- method `ServerChunkCache#ServerChunkCache` L68–107

- method `ServerChunkCache#getChunk` L136–165

- method `ServerChunkCache#getChunkNow` L169–198

- field `ServerChunkCache#CHUNK_STATUSES` L49–49

- field `ServerChunkCache#distanceManager` L50–50

### `net/minecraft/server/level/DistanceManager.java`

- class `DistanceManager` L38–511

- method `DistanceManager#runAllUpdates` L106–145

- method `DistanceManager#purgeStaleTickets` L66–92

- method `DistanceManager#removeTicketsOnClosing` L293–319

- method `DistanceManager.PlayerTicketTracker#onLevelChange` L454–479

- field `DistanceManager#LOGGER` L39–39

- field `DistanceManager#PLAYER_TICKET_LEVEL` L40–40

### `net/minecraft/server/level/WorldGenRegion.java`

- class `WorldGenRegion` L63–473

- method `WorldGenRegion#setBlock` L276–312

- method `WorldGenRegion#getChunk` L113–144

- method `WorldGenRegion#getBlockEntity` L210–241

- method `WorldGenRegion#ensureCanWrite` L244–273

- field `WorldGenRegion#LOGGER` L64–64

- field `WorldGenRegion#cache` L65–65

### `net/minecraft/server/level/ServerPlayerGameMode.java`

- class `ServerPlayerGameMode` L32–365

- method `ServerPlayerGameMode#handleBlockBreakAction` L135–228

- method `ServerPlayerGameMode#useItemOn` L307–360

- method `ServerPlayerGameMode#destroyBlock` L239–273

- method `ServerPlayerGameMode#useItem` L275–305

- field `ServerPlayerGameMode#LOGGER` L33–33

- field `ServerPlayerGameMode#level` L34–34

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:16` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:188` 导入 `net.minecraft.server.level.progress.ProcessorChunkProgressListener`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:46` 导入 `net.minecraft.server.level.ChunkResult`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:80` 导入 `net.minecraft.server.level.BlockDestructionProgress`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:34` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:33` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [核心容器](core.md)：`net/minecraft/core/dispenser/BlockSource.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [数据生成](data.md)：`net/minecraft/data/worldgen/features/EndFeatures.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestBatch.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatDecorator.java:4` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketUtils.java:10` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:39` 导入 `net.minecraft.server.level.progress.LoggerChunkProgressListener`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:25` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [核心容器](core.md)：`net/minecraft/server/level/BlockDestructionProgress.java:3` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/server/level/ChunkGenerationTask.java:7` 导入 `net.minecraft.util.StaticCache2D`

- 依赖 [世界](world-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:8` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/server/level/ChunkGenerationTask.java:9` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [基础设施](base.md)：`net/minecraft/server/level/ChunkHolder.java:13` 导入 `net.minecraft.Util`

- 依赖 [协议](network-protocol.md)：`net/minecraft/server/level/ChunkHolder.java:16` 导入 `net.minecraft.network.protocol.Packet`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/server/level/ChunkHolder.java:24` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/server/level/ChunkHolder.java:25` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/server/level/ChunkHolder.java:30` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [注册表](core-registries.md)：`net/minecraft/server/level/ChunkMap.java:53` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/server/level/ChunkMap.java:54` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [服务端](server.md)：`net/minecraft/server/level/ChunkMap.java:60` 导入 `net.minecraft.server.network.ServerPlayerConnection`

- 依赖 [实体](world-entity.md)：`net/minecraft/server/level/ChunkMap.java:68` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/server/level/ChunkMap.java:70` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/server/level/ChunkMap.java:90` 导入 `net.minecraft.world.level.levelgen.NoiseBasedChunkGenerator`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/server/level/ChunkMap.java:93` 导入 `net.minecraft.world.level.levelgen.structure.StructureStart`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/level/ChunkMap.java:95` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 依赖 [物理](world-phys.md)：`net/minecraft/server/level/ChunkMap.java:97` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [网络](network.md)：`net/minecraft/server/level/ClientInformation.java:3` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/server/level/ClientInformation.java:5` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/level/DemoMode.java:5` 导入 `net.minecraft.network.chat.Component`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/level/DemoMode.java:8` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [物品](world-item.md)：`net/minecraft/server/level/DemoMode.java:10` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [方块](world-level-block.md)：`net/minecraft/server/level/PlayerRespawnLogic.java:9` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [数据组件](core-component.md)：`net/minecraft/server/level/ServerEntity.java:14` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/server/level/ServerEntity.java:38` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/server/level/ServerLevel.java:46` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/level/ServerLevel.java:63` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [声音](sounds.md)：`net/minecraft/server/level/ServerLevel.java:69` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [标签](tags.md)：`net/minecraft/server/level/ServerLevel.java:71` 导入 `net.minecraft.tags.TagKey`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/server/level/ServerLevel.java:78` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/server/level/ServerLevel.java:85` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/server/level/ServerLevel.java:109` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/server/level/ServerLevel.java:121` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/server/level/ServerLevel.java:151` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/server/level/ServerLevel.java:153` 导入 `net.minecraft.world.level.pathfinder.PathTypeCache`

- 依赖 [进度](advancements.md)：`net/minecraft/server/level/ServerPlayer.java:21` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [命令](commands.md)：`net/minecraft/server/level/ServerPlayer.java:22` 导入 `net.minecraft.commands.arguments.EntityAnchorArgument`

- 依赖 [统计](stats.md)：`net/minecraft/server/level/ServerPlayer.java:84` 导入 `net.minecraft.stats.ServerRecipeBook`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/server/level/ServerPlayer.java:97` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [容器](world-inventory.md)：`net/minecraft/server/level/ServerPlayer.java:124` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:17` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [工具](util.md)：`net/minecraft/util/SpawnUtil.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:10` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatRules.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/BadOmenMobEffect.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:9` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:30` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:17` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreedGoal.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:15` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:21` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:23` 导入 `net.minecraft.server.level.ServerPlayer`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorStandItem.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:16` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:21` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:27` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:42` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:15` 导入 `net.minecraft.server.level.WorldGenRegion`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/FeatureCountTracker.java:17` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/PathfindingContext.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:11` 导入 `net.minecraft.server.level.ServerLevel`

## 排错

不更新时检查区块票据和模拟距离。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic server-level ServerLevel
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ServerLevel
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/server/level/ServerLevel.java:169"
```

## 包覆盖

- `net.minecraft.server.level`：32 文件

- `net.minecraft.server.level.progress`：6 文件
