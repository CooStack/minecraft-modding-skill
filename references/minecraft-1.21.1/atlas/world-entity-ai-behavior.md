# 行为 · 1.21.1

[全局地图](index.md)

## 工作流

从记忆前置条件追到启动和停止。

## 关键符号（归档行号）

### `net/minecraft/world/entity/ai/behavior/Behavior.java`

- class `Behavior` L10–107

- method `Behavior#tryStart` L38–48

- method `Behavior#hasRequiredMemories` L91–101

- method `Behavior#tickOrStop` L54–60

- method `Behavior#Behavior` L26–30

- field `Behavior#DEFAULT_DURATION` L11–11

- field `Behavior#entryCondition` L12–12

### `net/minecraft/world/entity/ai/behavior/declarative/BehaviorBuilder.java`

- class `BehaviorBuilder` L25–395

- method `BehaviorBuilder.Instance#ap4` L281–340

- method `BehaviorBuilder.Instance#ap3` L229–279

- method `BehaviorBuilder.Instance#ap2` L194–227

- method `BehaviorBuilder.Instance#lift1` L144–171

- field `BehaviorBuilder#trigger` L26–26

### `net/minecraft/world/entity/ai/behavior/VillagerGoalPackages.java`

- class `VillagerGoalPackages` L22–301

- method `VillagerGoalPackages#getIdlePackage` L157–201

- method `VillagerGoalPackages#getWorkPackage` L53–82

- method `VillagerGoalPackages#getMeetPackage` L129–155

- method `VillagerGoalPackages#getCorePackage` L28–51

- field `VillagerGoalPackages#STROLL_SPEED_MODIFIER` L23–23

- field `VillagerGoalPackages#INTERACT_DIST_SQR` L24–24

### `net/minecraft/world/entity/ai/behavior/LongJumpToRandomPos.java`

- class `LongJumpToRandomPos` L31–212

- method `LongJumpToRandomPos#pickCandidate` L147–169

- method `LongJumpToRandomPos#LongJumpToRandomPos` L61–81

- method `LongJumpToRandomPos#start` L109–128

- method `LongJumpToRandomPos#tick` L130–145

- field `LongJumpToRandomPos#FIND_JUMP_TRIES` L32–32

- field `LongJumpToRandomPos#PREPARE_JUMP_DURATION` L33–33

### `net/minecraft/world/entity/ai/behavior/PrepareRamNearestTarget.java`

- class `PrepareRamNearestTarget` L29–190

- method `PrepareRamNearestTarget#PrepareRamNearestTarget` L41–70

- method `PrepareRamNearestTarget#calculateRammingStartPosition` L125–154

- method `PrepareRamNearestTarget#tick` L91–116

- method `PrepareRamNearestTarget#stop` L79–85

- field `PrepareRamNearestTarget#TIME_OUT_DURATION` L30–30

- field `PrepareRamNearestTarget#getCooldownOnFail` L31–31

### `net/minecraft/world/entity/ai/behavior/InteractWithDoor.java`

- class `InteractWithDoor` L28–174

- method `InteractWithDoor#create` L33–90

- method `InteractWithDoor#closeDoorsThatIHaveOpenedOrPassedThrough` L92–126

- method `InteractWithDoor#isMobComingThroughDoor` L138–155

- method `InteractWithDoor#rememberDoorToClose` L161–173

- field `InteractWithDoor#COOLDOWN_BEFORE_RERUNNING_IN_SAME_NODE` L29–29

- field `InteractWithDoor#SKIP_CLOSING_DOOR_IF_FURTHER_AWAY_THAN` L30–30

### `net/minecraft/world/entity/ai/behavior/AcquirePoi.java`

- class `AcquirePoi` L29–166

- method `AcquirePoi#create` L38–107

- method `AcquirePoi#findPathToPois` L110–124

- method `AcquirePoi.JitteredLinearRetry#toString` L156–164

- method `AcquirePoi.JitteredLinearRetry#markAttempt` L140–145

- field `AcquirePoi#SCAN_RANGE` L30–30

- field `AcquirePoi.JitteredLinearRetry#MIN_INTERVAL_INCREASE` L127–127

## 跨模块关系（静态导入证据）

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/DebugPackets.java:28` 导入 `net.minecraft.world.entity.ai.behavior.BlockPosTracker`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:33` 导入 `net.minecraft.world.entity.ai.behavior.Behavior`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:13` 导入 `net.minecraft.core.BlockPos`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:16` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:17` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:18` 导入 `net.minecraft.util.RandomSource`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:19` 导入 `net.minecraft.world.entity.Mob`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:23` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:26` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:10` 导入 `net.minecraft.tags.DamageTypeTags`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:14` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:23` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:24` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [服务端](server.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:7` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/ai/behavior/BehaviorUtils.java:22` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:7` 导入 `net.minecraft.Util`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:13` 导入 `net.minecraft.world.entity.projectile.FireworkRocketEntity`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/ai/behavior/FollowTemptation.java:16` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:12` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:14` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:23` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [进度](advancements.md)：`net/minecraft/world/entity/ai/behavior/GoAndGiveItemsToTarget.java:7` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/ai/behavior/GoAndGiveItemsToTarget.java:11` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:12` 导入 `net.minecraft.world.SimpleContainer`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:21` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:24` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/ai/behavior/MoveToSkySeeingSpot.java:13` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/ai/behavior/TryLaySpawnOnWaterNearLand.java:15` 导入 `net.minecraft.world.level.material.Fluids`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/ai/behavior/warden/SonicBoom.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/MoveBackToVillageGoal.java:8` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/allay/Allay.java:45` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

## 排错

行为中断先核对超时与记忆擦除。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-entity-ai-behavior Behavior
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Behavior
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/entity/ai/behavior/Behavior.java:10"
```

## 包覆盖

- `net.minecraft.world.entity.ai.behavior`：99 文件

- `net.minecraft.world.entity.ai.behavior.declarative`：5 文件

- `net.minecraft.world.entity.ai.behavior.warden`：10 文件
