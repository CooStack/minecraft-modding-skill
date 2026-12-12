# 流体材质 · 1.21.1

[全局地图](index.md)

## 工作流

从流体状态追到扩散方向和计划刻。

## 关键符号（归档行号）

### `net/minecraft/world/level/material/FlowingFluid.java`

- class `FlowingFluid` L33–482

- method `FlowingFluid#getFlow` L54–100

- method `FlowingFluid#getSlopeDistance` L263–306

- method `FlowingFluid#getSpread` L351–392

- method `FlowingFluid#getNewLiquid` L158–194

- field `FlowingFluid#OCCLUSION_CACHE` L37–45

- field `FlowingFluid#FALLING` L34–34

### `net/minecraft/world/level/material/LavaFluid.java`

- class `LavaFluid` L27–254

- method `LavaFluid#randomTick` L75–110

- method `LavaFluid#animateTick` L46–72

- method `LavaFluid#spreadTo` L194–208

- method `LavaFluid#getSpreadDelay` L170–182

- field `LavaFluid#MIN_LEVEL_CUTOFF` L28–28

### `net/minecraft/world/level/material/WaterFluid.java`

- class `WaterFluid` L28–158

- method `WaterFluid#animateTick` L45–70

- method `WaterFluid#beforeDestroyingBlock` L84–87

- method `WaterFluid.Flowing#createFluidStateDefinition` L131–134

- method `WaterFluid#getFlowing` L30–32

### `net/minecraft/world/level/material/MapColor.java`

- class `MapColor` L5–137

- method `MapColor#calculateRGBColor` L82–92

- method `MapColor#MapColor` L72–80

- method `MapColor#byId` L94–97

- method `MapColor#byIdUnsafe` L99–102

- field `MapColor#MATERIAL_COLORS` L6–6

- field `MapColor#NONE` L7–7

### `net/minecraft/world/level/material/FluidState.java`

- class `FluidState` L24–135

- method `FluidState#shouldRenderBackwardUpFace` L61–73

- method `FluidState#FluidState` L29–31

- method `FluidState#getType` L33–35

- method `FluidState#isSource` L37–39

- field `FluidState#CODEC` L25–25

- field `FluidState#AMOUNT_MAX` L26–26

### `net/minecraft/world/level/material/Fluid.java`

- class `Fluid` L23–112

- method `Fluid#Fluid` L29–34

- method `Fluid#getStateDefinition` L39–41

- method `Fluid#registerDefaultState` L43–45

- method `Fluid#defaultFluidState` L47–49

- field `Fluid#FLUID_STATE_REGISTRY` L24–24

- field `Fluid#stateDefinition` L25–25

### `net/minecraft/world/level/material/EmptyFluid.java`

- class `EmptyFluid` L15–75

- method `EmptyFluid#getBucket` L17–19

- method `EmptyFluid#canBeReplacedWith` L22–24

- method `EmptyFluid#getFlow` L27–29

- method `EmptyFluid#getTickDelay` L32–34

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/FluidPredicate.java:12` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:14` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/MapRenderer.java:18` 导入 `net.minecraft.world.level.material.MapColor`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:80` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/DripParticle.java:12` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FogRenderer.java:24` 导入 `net.minecraft.world.level.material.FogType`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/ModelManager.java:38` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:111` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [数据生成](data.md)：`net/minecraft/data/tags/FluidTagsProvider.java:8` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:39` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:151` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [标签](tags.md)：`net/minecraft/tags/FluidTags.java:5` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:27` 导入 `net.minecraft.world.level.material.PushReaction`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/TryLaySpawnOnWaterNearLand.java:15` 导入 `net.minecraft.world.level.material.Fluids`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:9` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:37` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BucketItem.java:25` 导入 `net.minecraft.world.level.material.FlowingFluid`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockGetter.java:15` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:32` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:17` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/ShulkerBoxBlockEntity.java:31` 导入 `net.minecraft.world.level.material.PushReaction`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:67` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:55` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:19` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/GeodeFeature.java:26` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:37` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/material/EmptyFluid.java:3` 导入 `net.minecraft.core.BlockPos`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/material/EmptyFluid.java:5` 导入 `net.minecraft.world.item.Item`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/material/EmptyFluid.java:7` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/material/EmptyFluid.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/material/EmptyFluid.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/material/EmptyFluid.java:11` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/material/FlowingFluid.java:14` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/material/Fluid.java:9` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/material/Fluid.java:10` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/material/Fluid.java:11` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [工具](util.md)：`net/minecraft/world/level/material/Fluid.java:13` 导入 `net.minecraft.util.RandomSource`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/material/WaterFluid.java:24` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/material/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/SwimNodeEvaluator.java:15` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:6` 导入 `net.minecraft.world.level.material.FluidState`

## 排错

停流先检查相邻空隙与调度条件。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-material FlowingFluid
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref FlowingFluid
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/material/FlowingFluid.java:33"
```

## 包覆盖

- `net.minecraft.world.level.material`：11 文件
