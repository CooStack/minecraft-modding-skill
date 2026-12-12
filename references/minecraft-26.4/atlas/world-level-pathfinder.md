# 寻路 · 26.4

[全局地图](index.md)

## 工作流

从节点代价追到开放集和路径重建。

## 关键符号（归档行号）

### `net/minecraft/world/level/pathfinder/PathFinder.java`

- class `PathFinder` L21–176

- method `PathFinder#findPath` L64–146

- method `PathFinder#findPath` L42–62

- method `PathFinder#reconstructPath` L164–175

- method `PathFinder#getBestH` L152–162

- field `PathFinder#FUDGING` L22–22

- field `PathFinder#neighbors` L23–23

### `net/minecraft/world/level/pathfinder/WalkNodeEvaluator.java`

- class `WalkNodeEvaluator` L27–545

- method `WalkNodeEvaluator#getStart` L49–94

- method `WalkNodeEvaluator#getNeighbors` L114–154

- method `WalkNodeEvaluator#findAcceptedNode` L222–262

- method `WalkNodeEvaluator#getPathTypeOfMob` L373–413

- field `WalkNodeEvaluator#SPACE_BETWEEN_WALL_POSTS` L28–28

- field `WalkNodeEvaluator#DEFAULT_MOB_JUMP_HEIGHT` L29–29

### `net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java`

- class `FlyNodeEvaluator` L15–343

- method `FlyNodeEvaluator#getNeighbors` L76–257

- method `FlyNodeEvaluator#getStart` L36–62

- method `FlyNodeEvaluator#iteratePathfindingStartNodeCandidatePositions` L316–342

- method `FlyNodeEvaluator#getPathType` L289–314

- field `FlyNodeEvaluator#pathTypeByPosCache` L16–16

- field `FlyNodeEvaluator#SMALL_MOB_SIZE` L17–17

### `net/minecraft/world/level/pathfinder/Path.java`

- class `Path` L15–188

- method `Path#equals` L129–137

- method `Path#getEntityPosAtNode` L96–102

- method `Path#Path` L47–52

- method `Path#copy` L170–175

- field `Path#DEBUG_STREAM_CODEC` L16–39

- field `Path.DebugData#STREAM_CODEC` L178–186

### `net/minecraft/world/level/pathfinder/Node.java`

- class `Node` L12–157

- method `Node#createDebugStreamCodec` L28–56

- method `Node#cloneAndMove` L65–77

- method `Node#Node` L58–63

- method `Node#distanceTo` L83–88

- field `Node#DEBUG_STREAM_CODEC` L13–13

- field `Node#x` L14–14

### `net/minecraft/world/level/pathfinder/BinaryHeap.java`

- class `BinaryHeap` L5–147

- method `BinaryHeap#downHeap` L94–138

- method `BinaryHeap#upHeap` L74–92

- method `BinaryHeap#insert` L9–24

- method `BinaryHeap#remove` L46–58

- field `BinaryHeap#heap` L6–6

- field `BinaryHeap#size` L7–7

### `net/minecraft/world/level/pathfinder/SwimNodeEvaluator.java`

- class `SwimNodeEvaluator` L17–134

- method `SwimNodeEvaluator#getNeighbors` L48–73

- method `SwimNodeEvaluator#getPathTypeOfMob` L111–133

- method `SwimNodeEvaluator#findAcceptedNode` L83–99

- method `SwimNodeEvaluator#prepare` L26–29

- field `SwimNodeEvaluator#allowBreaching` L18–18

- field `SwimNodeEvaluator#pathTypesByPosCache` L19–19

## 跨模块关系（静态导入证据）

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/debug/PathfindingRenderer.java:13` 导入 `net.minecraft.world.level.pathfinder.Node`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:78` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugPathCommand.java:16` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:165` 导入 `net.minecraft.world.level.pathfinder.PathTypeCache`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugPathInfo.java:6` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityType.java:43` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:23` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:11` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:11` 导入 `net.minecraft.world.level.pathfinder.Path`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:35` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:73` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:3` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:5` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:6` 导入 `net.minecraft.world.entity.Mob`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:7` 导入 `net.minecraft.world.level.PathNavigationRegion`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:10` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:12` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [网络](network.md)：`net/minecraft/world/level/pathfinder/Node.java:6` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/pathfinder/NodeEvaluator.java:6` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/pathfinder/PathfindingContext.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/pathfinder/SwimNodeEvaluator.java:14` 导入 `net.minecraft.world.level.material.FluidState`

## 排错

提前结束检查访问预算与可达距离。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-pathfinder PathFinder
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref PathFinder
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/pathfinder/PathFinder.java:21"
```

## 包覆盖

- `net.minecraft.world.level.pathfinder`：15 文件
