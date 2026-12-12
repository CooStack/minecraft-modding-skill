# 行为 · 26.4

[全局地图](index.md)

## 工作流

从记忆前置条件追到启动和停止。

## 关键符号（归档行号）

### `net/minecraft/world/entity/ai/behavior/Behavior.java`

- class `Behavior` L11–113

- method `Behavior#tryStart` L44–54

- method `Behavior#hasRequiredMemories` L97–107

- method `Behavior#tickOrStop` L60–66

- method `Behavior#Behavior` L27–31

- field `Behavior#DEFAULT_DURATION` L12–12

- field `Behavior#entryCondition` L13–13

### `net/minecraft/world/entity/ai/behavior/TransportItemsBetweenContainers.java`

- class `TransportItemsBetweenContainers` L41–668

- method `TransportItemsBetweenContainers#TransportItemsBetweenContainers` L66–97

- method `TransportItemsBetweenContainers#getTransportTarget` L282–312

- method `TransportItemsBetweenContainers#isTargetValidToPick` L314–339

- method `TransportItemsBetweenContainers#addItemsToContainer` L557–582

- field `TransportItemsBetweenContainers#TARGET_INTERACTION_TIME` L42–42

- field `TransportItemsBetweenContainers#VISITED_POSITIONS_MEMORY_TIME` L43–43

### `net/minecraft/world/entity/ai/behavior/declarative/BehaviorBuilder.java`

- class `BehaviorBuilder` L26–492

- method `BehaviorBuilder.Instance#ap4` L351–429

- method `BehaviorBuilder.Instance#ap3` L291–349

- method `BehaviorBuilder.Instance#ap2` L247–289

- method `BehaviorBuilder.Instance#lift1` L180–217

- field `BehaviorBuilder#trigger` L27–27

### `net/minecraft/world/entity/ai/behavior/VillagerGoalPackages.java`

- class `VillagerGoalPackages` L26–330

- method `VillagerGoalPackages#getIdlePackage` L184–228

- method `VillagerGoalPackages#getCorePackage` L32–71

- method `VillagerGoalPackages#getWorkPackage` L78–109

- method `VillagerGoalPackages#getMeetPackage` L156–182

- field `VillagerGoalPackages#STROLL_SPEED_MODIFIER` L27–27

- field `VillagerGoalPackages#INTERACT_DIST_SQR` L28–28

### `net/minecraft/world/entity/ai/behavior/LongJumpToRandomPos.java`

- class `LongJumpToRandomPos` L30–210

- method `LongJumpToRandomPos#LongJumpToRandomPos` L66–91

- method `LongJumpToRandomPos#pickCandidate` L154–176

- method `LongJumpToRandomPos#start` L116–135

- method `LongJumpToRandomPos#tick` L137–152

- field `LongJumpToRandomPos#FIND_JUMP_TRIES` L31–31

- field `LongJumpToRandomPos#PREPARE_JUMP_DURATION` L32–32

### `net/minecraft/world/entity/ai/behavior/PrepareRamNearestTarget.java`

- class `PrepareRamNearestTarget` L28–188

- method `PrepareRamNearestTarget#PrepareRamNearestTarget` L40–69

- method `PrepareRamNearestTarget#calculateRammingStartPosition` L124–153

- method `PrepareRamNearestTarget#tick` L90–115

- method `PrepareRamNearestTarget#stop` L78–84

- field `PrepareRamNearestTarget#TIME_OUT_DURATION` L29–29

- field `PrepareRamNearestTarget#getCooldownOnFail` L30–30

### `net/minecraft/world/entity/ai/behavior/AcquirePoi.java`

- class `AcquirePoi` L27–183

- method `AcquirePoi#create` L49–125

- method `AcquirePoi#findPathToPois` L127–141

- method `AcquirePoi#create` L30–38

- method `AcquirePoi.JitteredLinearRetry#toString` L173–181

- field `AcquirePoi#SCAN_RANGE` L28–28

- field `AcquirePoi.JitteredLinearRetry#MIN_INTERVAL_INCREASE` L144–144

## 跨模块关系（静态导入证据）

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugBrainDump.java:28` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorControl`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/ActivityData.java:11` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorControl`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:12` 导入 `net.minecraft.core.BlockPos`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:16` 导入 `net.minecraft.util.RandomSource`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:17` 导入 `net.minecraft.world.entity.Mob`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:20` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:23` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:8` 导入 `net.minecraft.tags.DamageTypeTags`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:12` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:21` 导入 `net.minecraft.world.level.LevelReader`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:24` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [服务端](server.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:7` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/ai/behavior/BehaviorUtils.java:21` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:7` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:12` 导入 `net.minecraft.world.entity.projectile.FireworkRocketEntity`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/ai/behavior/ChargeAttack.java:8` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/ai/behavior/ChargeAttack.java:10` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/ai/behavior/FollowTemptation.java:16` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:7` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:16` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:11` 导入 `net.minecraft.world.SimpleContainer`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:19` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/ai/behavior/MoveToSkySeeingSpot.java:11` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/ai/behavior/Swim.java:8` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/entity/ai/behavior/TransportItemsBetweenContainers.java:28` 导入 `net.minecraft.world.level.block.entity.BaseContainerBlockEntity`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/entity/ai/behavior/TransportItemsBetweenContainers.java:33` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/ai/behavior/warden/SonicBoom.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/MoveBackToVillageGoal.java:7` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/allay/Allay.java:43` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

## 排错

行为中断先核对超时与记忆擦除。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-entity-ai-behavior Behavior
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Behavior
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/entity/ai/behavior/Behavior.java:11"
```

## 包覆盖

- `net.minecraft.world.entity.ai.behavior`：104 文件

- `net.minecraft.world.entity.ai.behavior.declarative`：5 文件

- `net.minecraft.world.entity.ai.behavior.warden`：10 文件
