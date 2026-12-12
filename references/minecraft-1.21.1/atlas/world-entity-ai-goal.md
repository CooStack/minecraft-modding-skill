# 目标 · 1.21.1

[全局地图](index.md)

## 工作流

从优先级追到互斥标志和继续判定。

## 关键符号（归档行号）

### `net/minecraft/world/entity/ai/goal/GoalSelector.java`

- class `GoalSelector` L14–139

- method `GoalSelector#tick` L74–105

- method `GoalSelector#tickRunningGoals` L107–118

- method `GoalSelector#removeGoal` L44–52

- method `GoalSelector#goalContainsAnyFlags` L54–62

- field `GoalSelector#NO_GOAL` L15–25

- field `GoalSelector#lockedFlags` L26–26

### `net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java`

- class `RemoveBlockGoal` L24–165

- method `RemoveBlockGoal#tick` L71–133

- method `RemoveBlockGoal#getPosWithBlock` L136–152

- method `RemoveBlockGoal#canUse` L37–50

- method `RemoveBlockGoal#isValidTarget` L155–164

- field `RemoveBlockGoal#blockToRemove` L25–25

- field `RemoveBlockGoal#removerMob` L26–26

### `net/minecraft/world/entity/ai/goal/MoveThroughVillageGoal.java`

- class `MoveThroughVillageGoal` L25–161

- method `MoveThroughVillageGoal#canUse` L49–125

- method `MoveThroughVillageGoal#MoveThroughVillageGoal` L36–46

- method `MoveThroughVillageGoal#hasNotVisited` L146–154

- method `MoveThroughVillageGoal#canContinueToUse` L128–132

- field `MoveThroughVillageGoal#mob` L26–26

- field `MoveThroughVillageGoal#speedModifier` L27–27

### `net/minecraft/world/entity/ai/goal/MeleeAttackGoal.java`

- class `MeleeAttackGoal` L11–154

- method `MeleeAttackGoal#tick` L92–125

- method `MeleeAttackGoal#canUse` L33–49

- method `MeleeAttackGoal#canContinueToUse` L52–65

- method `MeleeAttackGoal#stop` L76–84

- field `MeleeAttackGoal#mob` L12–12

- field `MeleeAttackGoal#speedModifier` L13–13

### `net/minecraft/world/entity/ai/goal/RangedCrossbowAttackGoal.java`

- class `RangedCrossbowAttackGoal` L17–141

- method `RangedCrossbowAttackGoal#tick` L71–129

- method `RangedCrossbowAttackGoal#stop` L53–63

- method `RangedCrossbowAttackGoal#RangedCrossbowAttackGoal` L27–32

- method `RangedCrossbowAttackGoal#canUse` L35–37

- field `RangedCrossbowAttackGoal#PATHFINDING_DELAY_RANGE` L18–18

- field `RangedCrossbowAttackGoal#mob` L19–19

### `net/minecraft/world/entity/ai/goal/RangedBowAttackGoal.java`

- class `RangedBowAttackGoal` L12–139

- method `RangedBowAttackGoal#tick` L70–138

- method `RangedBowAttackGoal#RangedBowAttackGoal` L23–29

- method `RangedBowAttackGoal#stop` L56–62

- method `RangedBowAttackGoal#start` L50–53

- field `RangedBowAttackGoal#mob` L13–13

- field `RangedBowAttackGoal#speedModifier` L14–14

### `net/minecraft/world/entity/ai/goal/target/TargetGoal.java`

- class `TargetGoal` L13–137

- method `TargetGoal#canContinueToUse` L38–71

- method `TargetGoal#canAttack` L90–114

- method `TargetGoal#canReach` L116–131

- method `TargetGoal#TargetGoal` L31–35

- field `TargetGoal#EMPTY_REACH_CACHE` L14–14

- field `TargetGoal#CAN_REACH_CACHE` L15–15

## 跨模块关系（静态导入证据）

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/DebugPackets.java:30` 导入 `net.minecraft.world.entity.ai.goal.GoalSelector`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Mob.java:50` 导入 `net.minecraft.world.entity.ai.goal.Goal`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:6` 导入 `net.minecraft.world.entity.EntitySelector`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:9` 导入 `net.minecraft.world.entity.ai.navigation.PathNavigation`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:12` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:5` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:8` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:11` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/ai/goal/BreakDoorGoal.java:7` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:5` 导入 `net.minecraft.util.Mth`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/ai/goal/BreedGoal.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/ai/goal/CatLieOnBedGoal.java:5` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/entity/ai/goal/CatSitOnBlockGoal.java:10` 导入 `net.minecraft.world.level.block.entity.ChestBlockEntity`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:9` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/goal/MoveBackToVillageGoal.java:8` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/ai/goal/PanicGoal.java:10` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/ai/goal/RangedBowAttackGoal.java:8` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/ai/goal/RangedCrossbowAttackGoal.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:6` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:20` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/ai/goal/StrollThroughVillageGoal.java:12` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/ai/goal/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

## 排错

目标饥饿检查高优先级占用。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-entity-ai-goal GoalSelector
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref GoalSelector
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/entity/ai/goal/GoalSelector.java:14"
```

## 包覆盖

- `net.minecraft.world.entity.ai.goal`：62 文件

- `net.minecraft.world.entity.ai.goal.target`：11 文件
