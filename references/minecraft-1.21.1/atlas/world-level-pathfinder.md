# 寻路 · 1.21.1

[全局地图](index.md)

## 工作流

从节点代价追到开放集和路径重建。

## 关键符号（归档行号）

### `net/minecraft/world/level/pathfinder/PathFinder.java`

- class `PathFinder` L20–150

- method `PathFinder#findPath` L55–120

- method `PathFinder#findPath` L34–52

- method `PathFinder#reconstructPath` L138–149

- method `PathFinder#getBestH` L126–136

- field `PathFinder#FUDGING` L21–21

- field `PathFinder#neighbors` L22–22

### `net/minecraft/world/level/pathfinder/WalkNodeEvaluator.java`

- class `WalkNodeEvaluator` L31–543

- method `WalkNodeEvaluator#getStart` L53–101

- method `WalkNodeEvaluator#getPathTypeFromState` L497–542

- method `WalkNodeEvaluator#getNeighbors` L121–159

- method `WalkNodeEvaluator#findAcceptedNode` L226–264

- field `WalkNodeEvaluator#SPACE_BETWEEN_WALL_POSTS` L32–32

- field `WalkNodeEvaluator#DEFAULT_MOB_JUMP_HEIGHT` L33–33

### `net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java`

- class `FlyNodeEvaluator` L15–348

- method `FlyNodeEvaluator#getNeighbors` L76–257

- method `FlyNodeEvaluator#getStart` L36–62

- method `FlyNodeEvaluator#iteratePathfindingStartNodeCandidatePositions` L321–347

- method `FlyNodeEvaluator#getPathType` L294–319

- field `FlyNodeEvaluator#pathTypeByPosCache` L16–16

- field `FlyNodeEvaluator#SMALL_MOB_SIZE` L17–17

### `net/minecraft/world/level/pathfinder/Path.java`

- class `Path` L13–207

- method `Path#sameAs` L101–117

- method `Path#createFromStream` L143–153

- method `Path#writeToStream` L133–141

- method `Path#readNodeArray` L168–176

- field `Path#nodes` L14–14

- field `Path#debugData` L16–16

### `net/minecraft/world/level/pathfinder/Node.java`

- class `Node` L9–149

- method `Node#cloneAndMove` L32–44

- method `Node#writeToStream` L125–134

- method `Node#readContents` L142–148

- method `Node#Node` L25–30

- field `Node#x` L10–10

- field `Node#y` L11–11

### `net/minecraft/world/level/pathfinder/BinaryHeap.java`

- class `BinaryHeap` L5–147

- method `BinaryHeap#downHeap` L94–138

- method `BinaryHeap#upHeap` L74–92

- method `BinaryHeap#insert` L9–24

- method `BinaryHeap#remove` L46–58

- field `BinaryHeap#heap` L6–6

- field `BinaryHeap#size` L7–7

### `net/minecraft/world/level/pathfinder/SwimNodeEvaluator.java`

- class `SwimNodeEvaluator` L17–139

- method `SwimNodeEvaluator#getNeighbors` L50–75

- method `SwimNodeEvaluator#getPathTypeOfMob` L117–138

- method `SwimNodeEvaluator#findAcceptedNode` L86–102

- method `SwimNodeEvaluator#getCachedBlockType` L104–109

- field `SwimNodeEvaluator#allowBreaching` L18–18

- field `SwimNodeEvaluator#pathTypesByPosCache` L19–19

## 跨模块关系（静态导入证据）

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/debug/PathfindingRenderer.java:13` 导入 `net.minecraft.world.level.pathfinder.Node`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:59` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/custom/BeeDebugPayload.java:13` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugPathCommand.java:16` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:153` 导入 `net.minecraft.world.level.pathfinder.PathTypeCache`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityType.java:165` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:26` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:11` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:12` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:19` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:72` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:6` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:7` 导入 `net.minecraft.world.entity.Mob`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:8` 导入 `net.minecraft.world.level.PathNavigationRegion`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:13` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [网络](network.md)：`net/minecraft/world/level/pathfinder/Node.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/pathfinder/NodeEvaluator.java:6` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/pathfinder/PathfindingContext.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/pathfinder/SwimNodeEvaluator.java:15` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/pathfinder/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

## 排错

提前结束检查访问预算与可达距离。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-pathfinder PathFinder
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref PathFinder
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/pathfinder/PathFinder.java:20"
```

## 包覆盖

- `net.minecraft.world.level.pathfinder`：15 文件
