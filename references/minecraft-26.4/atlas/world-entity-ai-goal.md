# 目标 · 26.4

[全局地图](index.md)

## 工作流

从优先级追到互斥标志和继续判定。

## 关键符号（归档行号）

### `net/minecraft/world/entity/ai/goal/GoalSelector.java`

- class `GoalSelector` L12–128

- method `GoalSelector#tick` L66–94

- method `GoalSelector#tickRunningGoals` L96–107

- method `GoalSelector#removeAllGoals` L32–40

- method `GoalSelector#goalContainsAnyFlags` L46–54

- field `GoalSelector#NO_GOAL` L13–23

- field `GoalSelector#lockedFlags` L24–24

### `net/minecraft/world/entity/ai/goal/SpearUseGoal.java`

- class `SpearUseGoal` L16–175

- method `SpearUseGoal#tick` L82–136

- method `SpearUseGoal#SpearUseGoal` L29–42

- method `SpearUseGoal.SpearUseState#tickAndCheckFleeing` L163–173

- method `SpearUseGoal.SpearUseState#tickAndCheckEngagement` L152–161

- field `SpearUseGoal#MIN_REPOSITION_DISTANCE` L17–17

- field `SpearUseGoal#MAX_REPOSITION_DISTANCE` L18–18

### `net/minecraft/world/entity/ai/goal/MeleeAttackGoal.java`

- class `MeleeAttackGoal` L11–159

- method `MeleeAttackGoal#tick` L97–130

- method `MeleeAttackGoal#canUse` L38–56

- method `MeleeAttackGoal#canContinueToUse` L59–70

- method `MeleeAttackGoal#stop` L81–89

- field `MeleeAttackGoal#mob` L12–12

- field `MeleeAttackGoal#speedModifier` L13–13

### `net/minecraft/world/entity/ai/goal/MoveThroughVillageGoal.java`

- class `MoveThroughVillageGoal` L24–152

- method `MoveThroughVillageGoal#canUse` L49–118

- method `MoveThroughVillageGoal#MoveThroughVillageGoal` L34–46

- method `MoveThroughVillageGoal#hasNotVisited` L137–145

- method `MoveThroughVillageGoal#stop` L131–135

- field `MoveThroughVillageGoal#mob` L25–25

- field `MoveThroughVillageGoal#speedModifier` L26–26

### `net/minecraft/world/entity/ai/goal/TemptGoal.java`

- class `TemptGoal` L15–148

- method `TemptGoal#canContinueToUse` L67–88

- method `TemptGoal#TemptGoal` L41–49

- method `TemptGoal#canUse` L52–60

- method `TemptGoal#tick` L111–118

- field `TemptGoal#TEMPT_TARGETING` L16–16

- field `TemptGoal#DEFAULT_STOP_DISTANCE` L17–17

### `net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java`

- class `RemoveBlockGoal` L23–144

- method `RemoveBlockGoal#tick` L70–119

- method `RemoveBlockGoal#getPosWithBlock` L121–135

- method `RemoveBlockGoal#canUse` L36–49

- method `RemoveBlockGoal#isValidTarget` L138–143

- field `RemoveBlockGoal#blockToRemove` L24–24

- field `RemoveBlockGoal#removerMob` L25–25

### `net/minecraft/world/entity/ai/goal/target/TargetGoal.java`

- class `TargetGoal` L13–142

- method `TargetGoal#canContinueToUse` L37–72

- method `TargetGoal#canAttack` L91–119

- method `TargetGoal#canReach` L121–136

- method `TargetGoal#TargetGoal` L30–34

- field `TargetGoal#EMPTY_REACH_CACHE` L14–14

- field `TargetGoal#CAN_REACH_CACHE` L15–15

## 跨模块关系（静态导入证据）

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Mob.java:56` 导入 `net.minecraft.world.entity.ai.goal.Goal`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:5` 导入 `net.minecraft.world.entity.EntitySelector`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:8` 导入 `net.minecraft.world.entity.ai.navigation.PathNavigation`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:11` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:4` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:5` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:8` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/ai/goal/BreakDoorGoal.java:6` 导入 `net.minecraft.world.level.block.LevelEvent`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/ai/goal/BreakDoorGoal.java:7` 导入 `net.minecraft.world.level.gamerules.GameRules`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/ai/goal/CatLieOnBlockGoal.java:5` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/entity/ai/goal/CatSitOnBlockGoal.java:13` 导入 `net.minecraft.world.level.block.entity.ChestBlockEntity`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:8` 导入 `net.minecraft.util.Mth`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:10` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/goal/MoveBackToVillageGoal.java:7` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/ai/goal/PanicGoal.java:9` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/ai/goal/RangedBowAttackGoal.java:8` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/ai/goal/RangedCrossbowAttackGoal.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:5` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:17` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/ai/goal/StrollThroughVillageGoal.java:11` 导入 `net.minecraft.world.level.levelgen.Heightmap`

## 排错

目标饥饿检查高优先级占用。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-entity-ai-goal GoalSelector
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref GoalSelector
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/entity/ai/goal/GoalSelector.java:12"
```

## 包覆盖

- `net.minecraft.world.entity.ai.goal`：62 文件

- `net.minecraft.world.entity.ai.goal.target`：11 文件
