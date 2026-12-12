# 光照 · 26.4

[全局地图](index.md)

## 工作流

从光源变化追到区块分节传播。

## 关键符号（归档行号）

### `net/minecraft/world/level/lighting/LevelLightEngine.java`

- class `LevelLightEngine` L12–168

- method `LevelLightEngine#runLightUpdates` L48–59

- method `LevelLightEngine#getDebugData` L102–112

- method `LevelLightEngine#getDebugSectionType` L114–124

- method `LevelLightEngine#checkBlock` L32–40

- field `LevelLightEngine#LIGHT_SECTION_PADDING` L13–13

- field `LevelLightEngine#EMPTY` L14–14

### `net/minecraft/world/level/lighting/SkyLightEngine.java`

- class `SkyLightEngine` L16–358

- method `SkyLightEngine#propagateLightSources` L301–357

- method `SkyLightEngine#propagateFromEmptySections` L231–268

- method `SkyLightEngine#propagateIncrease` L139–175

- method `SkyLightEngine#addSourcesAbove` L106–136

- field `SkyLightEngine#REMOVE_TOP_SKY_SOURCE_ENTRY` L17–17

- field `SkyLightEngine#REMOVE_SKY_SOURCE_ENTRY` L18–18

### `net/minecraft/world/level/lighting/LayerLightSectionStorage.java`

- class `LayerLightSectionStorage` L20–342

- method `LayerLightSectionStorage#markNewInconsistencies` L128–174

- method `LayerLightSectionStorage#updateSectionStatus` L216–240

- method `LayerLightSectionStorage#swapSectionMap` L267–285

- method `LayerLightSectionStorage#setStoredLevel` L87–103

- field `LayerLightSectionStorage#layer` L21–21

- field `LayerLightSectionStorage#chunkSource` L22–22

### `net/minecraft/world/level/lighting/LightEngine.java`

- class `LightEngine` L20–324

- method `LightEngine.QueueEntry#increaseSkySourceInDirections` L271–294

- method `LightEngine#getChunk` L87–106

- method `LightEngine#propagateIncreases` L155–173

- method `LightEngine#runLightUpdates` L137–153

- field `LightEngine#MAX_LEVEL` L21–21

- field `LightEngine#MIN_OPACITY` L22–22

### `net/minecraft/world/level/lighting/SpatialLongSet.java`

- class `SpatialLongSet` L10–223

- method `SpatialLongSet.InternalMap#addBit` L76–123

- method `SpatialLongSet.InternalMap#removeBit` L131–157

- method `SpatialLongSet.InternalMap#removeFromEntry` L179–198

- method `SpatialLongSet.InternalMap#removeFromNullEntry` L159–177

- field `SpatialLongSet#map` L11–11

- field `SpatialLongSet.InternalMap#X_BITS` L40–40

### `net/minecraft/world/level/lighting/ChunkSkyLightSources.java`

- class `ChunkSkyLightSources` L18–191

- method `ChunkSkyLightSources#findLowestSourceY` L47–75

- method `ChunkSkyLightSources#updateEdge` L98–119

- method `ChunkSkyLightSources#update` L77–96

- method `ChunkSkyLightSources#findLowestSourceBelow` L121–138

- field `ChunkSkyLightSources#SIZE` L19–19

- field `ChunkSkyLightSources#NEGATIVE_INFINITY` L20–20

### `net/minecraft/world/level/lighting/DynamicGraphMinFixedPoint.java`

- class `DynamicGraphMinFixedPoint` L9–168

- method `DynamicGraphMinFixedPoint#checkEdge` L67–97

- method `DynamicGraphMinFixedPoint#runUpdates` L123–149

- method `DynamicGraphMinFixedPoint#checkNeighbor` L99–117

- method `DynamicGraphMinFixedPoint#DynamicGraphMinFixedPoint` L17–32

- field `DynamicGraphMinFixedPoint#SOURCE` L10–10

- field `DynamicGraphMinFixedPoint#NO_COMPUTED_LEVEL` L11–11

## 跨模块关系（静态导入证据）

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/debug/DebugEntryLight.java:10` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:24` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/block/BlockAndTintGetter.java:10` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkWithLightPacket.java:11` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:29` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockAndLightGetter.java:4` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/NyliumBlock.java:17` 导入 `net.minecraft.world.level.lighting.LightEngine`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:52` 导入 `net.minecraft.world.level.lighting.ChunkSkyLightSources`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:7` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:8` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:10` 导入 `net.minecraft.world.level.chunk.LightChunk`

- 依赖 [工具](util.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:6` 导入 `net.minecraft.util.BitStorage`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:15` 导入 `net.minecraft.world.phys.shapes.Shapes`

## 排错

残影先核对天空光与方块光队列。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-lighting LevelLightEngine
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref LevelLightEngine
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/lighting/LevelLightEngine.java:12"
```

## 包覆盖

- `net.minecraft.world.level.lighting`：15 文件
