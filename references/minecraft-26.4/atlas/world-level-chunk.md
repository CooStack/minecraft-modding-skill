# 区块 · 26.4

[全局地图](index.md)

## 工作流

从区块状态追到分节读写和高度图。

## 关键符号（归档行号）

### `net/minecraft/world/level/chunk/ChunkAccess.java`

- class `ChunkAccess` L59–488

- method `ChunkAccess#ChunkAccess` L81–107

- method `ChunkAccess#isYSpaceEmpty` L247–263

- method `ChunkAccess#findBlocks` L327–341

- method `ChunkAccess#getHeightmap` L180–192

- field `ChunkAccess#NO_FILLED_SECTION` L60–60

- field `ChunkAccess#LOGGER` L61–61

### `net/minecraft/world/level/chunk/LevelChunk.java`

- class `LevelChunk` L67–838

- method `LevelChunk#setBlockState` L257–340

- method `LevelChunk#postProcessGeneration` L550–590

- method `LevelChunk#LevelChunk` L129–167

- method `LevelChunk#setBlockEntity` L411–440

- field `LevelChunk#NULL_TICKER` L69–88

- field `LevelChunk#LOGGER` L68–68

### `net/minecraft/world/level/chunk/storage/SerializableChunkData.java`

- class `SerializableChunkData` L91–707

- method `SerializableChunkData#parse` L128–242

- method `SerializableChunkData#read` L244–353

- method `SerializableChunkData#copyOf` L359–430

- method `SerializableChunkData#write` L432–501

- field `SerializableChunkData#containerFactory` L92–92

- field `SerializableChunkData#chunkPos` L93–93

### `net/minecraft/world/level/chunk/ChunkGenerator.java`

- class `ChunkGenerator` L91–638

- method `ChunkGenerator#applyBiomeDecoration` L363–459

- method `ChunkGenerator#findNearestMapStructure` L173–258

- method `ChunkGenerator#getNearestGeneratedStructure` L293–326

- method `ChunkGenerator#getNearestGeneratedStructure` L260–291

- field `ChunkGenerator#CODEC` L92–92

- field `ChunkGenerator#biomeSource` L93–93

### `net/minecraft/world/level/chunk/UpgradeData.java`

- class `UpgradeData` L43–490

- method `UpgradeData#upgradeInside` L151–196

- method `UpgradeData#upgradeSides` L111–142

- method `UpgradeData#write` L208–239

- method `UpgradeData.BlockFixers#updateShape` L347–376

- field `UpgradeData.BlockFixers#LEAVES` L378–450

- field `UpgradeData.BlockFixers#BLACKLIST` L260–331

### `net/minecraft/world/level/chunk/PalettedContainer.java`

- class `PalettedContainer` L25–408

- method `PalettedContainer#unpack` L222–262

- method `PalettedContainer#pack` L265–288

- method `PalettedContainer.Data#copyFrom` L368–388

- method `PalettedContainer#reencodeContents` L290–308

- field `PalettedContainer#MIN_PALETTE_BITS` L26–26

- field `PalettedContainer#data` L27–27

### `net/minecraft/world/level/chunk/storage/RegionFile.java`

- class `RegionFile` L25–402

- method `RegionFile#RegionFile` L52–101

- method `RegionFile#doesChunkExist` L217–263

- method `RegionFile#getChunkDataInputStream` L112–153

- method `RegionFile#write` L285–315

- field `RegionFile#LOGGER` L26–26

- field `RegionFile#SECTOR_BYTES` L27–27

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/SectionUpdateTracker.java:7` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:48` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:19` 导入 `net.minecraft.world.level.chunk.ChunkSource`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/chunk/RenderRegionCache.java:8` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderer.java:28` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [核心容器](core.md)：`net/minecraft/core/SectionPos.java:13` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:111` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundChunksBiomesPacket.java:12` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:53` 导入 `net.minecraft.world.level.chunk.storage.RegionFileVersion`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ExecuteCommand.java:110` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:10` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/LevelDebugSynchronizers.java:22` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityFluidInteraction.java:16` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/TransportItemsBetweenContainers.java:33` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:17` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/navigation/GroundPathNavigation.java:12` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/MapItem.java:27` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ChunkPos.java:16` 导入 `net.minecraft.world.level.chunk.status.ChunkPyramid`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/BiomeResolver.java:5` 导入 `net.minecraft.world.level.chunk.PalettedContainer`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/NyliumBlock.java:15` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:20` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/chunk/BlockColumn.java:3` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:6` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:8` 导入 `net.minecraft.world.level.LevelAccessor`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:22` 导入 `net.minecraft.CrashReport`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:30` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [工具](util.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:31` 导入 `net.minecraft.util.Continuation`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:34` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:37` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:41` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:47` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:50` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:52` 导入 `net.minecraft.world.level.lighting.ChunkSkyLightSources`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:53` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:54` 导入 `net.minecraft.world.ticks.SavedTick`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:39` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:41` 导入 `net.minecraft.resources.Identifier`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:43` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:75` 导入 `net.minecraft.world.level.levelgen.feature.FeatureCountTracker`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:76` 导入 `net.minecraft.world.level.levelgen.placement.FeaturePlacer`

- 依赖 [网络](network.md)：`net/minecraft/world/level/chunk/GlobalPalette.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/chunk/LevelChunk.java:26` 导入 `net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/chunk/LevelChunk.java:61` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/chunk/storage/RecreatingSimpleRegionStorage.java:9` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/chunk/storage/SerializableChunkData.java:54` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/ChunkTerrainBuilder.java:16` 导入 `net.minecraft.world.level.chunk.BlockColumn`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:12` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/FeaturePlacer.java:12` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:18` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:10` 导入 `net.minecraft.world.level.chunk.LightChunk`

## 排错

方块丢失时分开检查节索引与保存标记。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-chunk ChunkAccess
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ChunkAccess
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/chunk/ChunkAccess.java:59"
```

## 包覆盖

- `net.minecraft.world.level.chunk`：32 文件

- `net.minecraft.world.level.chunk.status`：9 文件

- `net.minecraft.world.level.chunk.storage`：15 文件
