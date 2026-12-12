# 光照 · 1.21.1

[全局地图](index.md)

## 工作流

从光源变化追到区块分节传播。

## 关键符号（归档行号）

### `net/minecraft/world/level/lighting/LevelLightEngine.java`

- class `LevelLightEngine` L12–164

- method `LevelLightEngine#runLightUpdates` L43–54

- method `LevelLightEngine#getDebugData` L97–107

- method `LevelLightEngine#getDebugSectionType` L109–119

- method `LevelLightEngine#checkBlock` L27–35

- field `LevelLightEngine#LIGHT_SECTION_PADDING` L13–13

- field `LevelLightEngine#levelHeightAccessor` L14–14

### `net/minecraft/world/level/lighting/SkyLightEngine.java`

- class `SkyLightEngine` L16–348

- method `SkyLightEngine#propagateLightSources` L296–347

- method `SkyLightEngine#propagateIncrease` L139–175

- method `SkyLightEngine#propagateFromEmptySections` L228–263

- method `SkyLightEngine#addSourcesAbove` L109–136

- field `SkyLightEngine#REMOVE_TOP_SKY_SOURCE_ENTRY` L17–17

- field `SkyLightEngine#REMOVE_SKY_SOURCE_ENTRY` L18–18

### `net/minecraft/world/level/lighting/LayerLightSectionStorage.java`

- class `LayerLightSectionStorage` L20–335

- method `LayerLightSectionStorage#markNewInconsistencies` L132–174

- method `LayerLightSectionStorage#updateSectionStatus` L212–233

- method `LayerLightSectionStorage#swapSectionMap` L260–278

- method `LayerLightSectionStorage#setStoredLevel` L91–107

- field `LayerLightSectionStorage#layer` L21–21

- field `LayerLightSectionStorage#chunkSource` L22–22

### `net/minecraft/world/level/lighting/LightEngine.java`

- class `LightEngine` L21–334

- method `LightEngine.QueueEntry#increaseSkySourceInDirections` L281–304

- method `LightEngine#getChunk` L96–115

- method `LightEngine#propagateIncreases` L164–182

- method `LightEngine#runLightUpdates` L146–162

- field `LightEngine#MAX_LEVEL` L22–22

- field `LightEngine#MIN_OPACITY` L23–23

### `net/minecraft/world/level/lighting/SpatialLongSet.java`

- class `SpatialLongSet` L9–222

- method `SpatialLongSet.InternalMap#addBit` L76–123

- method `SpatialLongSet.InternalMap#removeBit` L131–155

- method `SpatialLongSet.InternalMap#removeFromEntry` L177–196

- method `SpatialLongSet.InternalMap#removeFromNullEntry` L157–175

- field `SpatialLongSet#map` L10–10

- field `SpatialLongSet.InternalMap#X_BITS` L43–43

### `net/minecraft/world/level/lighting/ChunkSkyLightSources.java`

- class `ChunkSkyLightSources` L18–185

- method `ChunkSkyLightSources#findLowestSourceY` L47–75

- method `ChunkSkyLightSources#update` L77–96

- method `ChunkSkyLightSources#findLowestSourceBelow` L115–132

- method `ChunkSkyLightSources#updateEdge` L98–113

- field `ChunkSkyLightSources#SIZE` L19–19

- field `ChunkSkyLightSources#NEGATIVE_INFINITY` L20–20

### `net/minecraft/world/level/lighting/DynamicGraphMinFixedPoint.java`

- class `DynamicGraphMinFixedPoint` L10–170

- method `DynamicGraphMinFixedPoint#checkEdge` L69–99

- method `DynamicGraphMinFixedPoint#runUpdates` L125–151

- method `DynamicGraphMinFixedPoint#checkNeighbor` L101–119

- method `DynamicGraphMinFixedPoint#DynamicGraphMinFixedPoint` L18–34

- field `DynamicGraphMinFixedPoint#SOURCE` L11–11

- field `DynamicGraphMinFixedPoint#NO_COMPUTED_LEVEL` L12–12

## 跨模块关系（静态导入证据）

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:25` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:126` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkWithLightPacket.java:11` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:30` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockAndTintGetter.java:5` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/NyliumBlock.java:19` 导入 `net.minecraft.world.level.lighting.LightEngine`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:54` 导入 `net.minecraft.world.level.lighting.ChunkSkyLightSources`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:7` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:8` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:10` 导入 `net.minecraft.world.level.chunk.LightChunk`

- 依赖 [工具](util.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:6` 导入 `net.minecraft.util.BitStorage`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:15` 导入 `net.minecraft.world.phys.shapes.Shapes`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/lighting/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

## 排错

残影先核对天空光与方块光队列。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-lighting LevelLightEngine
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref LevelLightEngine
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/lighting/LevelLightEngine.java:12"
```

## 包覆盖

- `net.minecraft.world.level.lighting`：15 文件
