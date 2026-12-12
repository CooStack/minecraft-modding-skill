# 区块 · 1.21.1

[全局地图](index.md)

## 工作流

从区块状态追到分节读写和高度图。

## 关键符号（归档行号）

### `net/minecraft/world/level/chunk/ChunkAccess.java`

- class `ChunkAccess` L60–479

- method `ChunkAccess#ChunkAccess` L86–112

- method `ChunkAccess#findBlocks` L321–341

- method `ChunkAccess#isYSpaceEmpty` L247–263

- method `ChunkAccess#getNoiseBiome` L423–436

- field `ChunkAccess#NO_FILLED_SECTION` L61–61

- field `ChunkAccess#LOGGER` L62–62

### `net/minecraft/world/level/chunk/LevelChunk.java`

- class `LevelChunk` L53–777

- method `LevelChunk#setBlockState` L238–308

- method `LevelChunk#LevelChunk` L116–151

- method `LevelChunk#getBlockState` L177–210

- method `LevelChunk.BoundTickingBlockEntity#tick` L676–707

- field `LevelChunk#NULL_TICKER` L55–74

- field `LevelChunk#LOGGER` L54–54

### `net/minecraft/world/level/chunk/ChunkGenerator.java`

- class `ChunkGenerator` L80–625

- method `ChunkGenerator#applyBiomeDecoration` L316–408

- method `ChunkGenerator#findNearestMapStructure` L132–210

- method `ChunkGenerator#createStructures` L461–533

- method `ChunkGenerator#createReferences` L566–599

- field `ChunkGenerator#CODEC` L81–83

- field `ChunkGenerator#biomeSource` L84–84

### `net/minecraft/world/level/chunk/storage/ChunkSerializer.java`

- class `ChunkSerializer` L69–537

- method `ChunkSerializer#read` L85–269

- method `ChunkSerializer#write` L281–394

- method `ChunkSerializer#unpackStructureReferences` L486–513

- method `ChunkSerializer#postLoadChunk` L407–431

- field `ChunkSerializer#BLOCK_STATE_CODEC` L70–72

- field `ChunkSerializer#LOGGER` L73–73

### `net/minecraft/world/level/chunk/UpgradeData.java`

- class `UpgradeData` L44–452

- method `UpgradeData#upgradeInside` L160–204

- method `UpgradeData#write` L216–251

- method `UpgradeData#UpgradeData` L60–93

- method `UpgradeData#upgradeSides` L122–153

- field `UpgradeData.BlockFixers#LEAVES` L356–417

- field `UpgradeData.BlockFixers#BLACKLIST` L261–319

### `net/minecraft/world/level/chunk/storage/RegionFile.java`

- class `RegionFile` L25–405

- method `RegionFile#RegionFile` L52–101

- method `RegionFile#doesChunkExist` L220–266

- method `RegionFile#getChunkDataInputStream` L113–154

- method `RegionFile#write` L288–318

- field `RegionFile#LOGGER` L26–26

- field `RegionFile#SECTOR_BYTES` L27–27

### `net/minecraft/world/level/chunk/PalettedContainer.java`

- class `PalettedContainer` L29–388

- method `PalettedContainer#unpack` L193–228

- method `PalettedContainer#pack` L231–256

- method `PalettedContainer#codec` L56–73

- method `PalettedContainer#swapPalette` L258–271

- field `PalettedContainer.Strategy#SECTION_STATES` L345–355

- field `PalettedContainer.Strategy#SECTION_BIOMES` L356–365

## 跨模块关系（静态导入证据）

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:67` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:21` 导入 `net.minecraft.world.level.chunk.ChunkSource`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/chunk/RenderChunk.java:15` 导入 `net.minecraft.world.level.chunk.EmptyLevelChunk`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:49` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [客户端](client.md)：`net/minecraft/client/server/IntegratedServer.java:32` 导入 `net.minecraft.world.level.chunk.storage.RegionStorageInfo`

- 被引用 [核心容器](core.md)：`net/minecraft/core/SectionPos.java:10` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:82` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundChunksBiomesPacket.java:11` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:51` 导入 `net.minecraft.world.level.chunk.storage.RegionFileVersion`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ExecuteCommand.java:109` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:9` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [工具](util.md)：`net/minecraft/util/profiling/jfr/JfrProfiler.java:46` 导入 `net.minecraft.world.level.chunk.storage.RegionFileVersion`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:20` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/navigation/GroundPathNavigation.java:11` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/MapItem.java:31` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:58` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/NyliumBlock.java:17` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:24` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/chunk/BlockColumn.java:3` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:6` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:8` 导入 `net.minecraft.world.level.LevelAccessor`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:22` 导入 `net.minecraft.CrashReport`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:32` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [工具](util.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:33` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:34` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:38` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:44` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:48` 导入 `net.minecraft.world.level.levelgen.BelowZeroRetrogen`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:52` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:54` 导入 `net.minecraft.world.level.lighting.ChunkSkyLightSources`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:55` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:56` 导入 `net.minecraft.world.ticks.SerializableTickContainer`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:38` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:40` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:41` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:42` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:67` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [网络](network.md)：`net/minecraft/world/level/chunk/GlobalPalette.java:6` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/chunk/storage/ChunkSerializer.java:34` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/chunk/storage/ChunkStorage.java:18` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/chunk/storage/ChunkStorage.java:23` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:25` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/ConfiguredFeature.java:14` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/PlacedFeature.java:17` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:19` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:10` 导入 `net.minecraft.world.level.chunk.LightChunk`

## 排错

方块丢失时分开检查节索引与保存标记。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-chunk ChunkAccess
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ChunkAccess
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/chunk/ChunkAccess.java:60"
```

## 包覆盖

- `net.minecraft.world.level.chunk`：28 文件

- `net.minecraft.world.level.chunk.status`：9 文件

- `net.minecraft.world.level.chunk.storage`：16 文件
