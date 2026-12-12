# 流体材质 · 26.4

[全局地图](index.md)

## 工作流

从流体状态追到扩散方向和计划刻。

## 关键符号（归档行号）

### `net/minecraft/world/level/material/FlowingFluid.java`

- class `FlowingFluid` L34–541

- method `FlowingFluid#canPassThroughWall` L206–260

- method `FlowingFluid#getFlow` L64–109

- method `FlowingFluid#getSpread` L383–422

- method `FlowingFluid#getNewLiquid` L169–204

- field `FlowingFluid#OCCLUSION_CACHE` L38–45

- field `FlowingFluid#SOURCE` L35–35

### `net/minecraft/world/level/material/Fluid.java`

- class `Fluid` L29–256

- method `Fluid#Fluid` L46–62

- method `Fluid#getAABB` L143–150

- method `Fluid.Properties#bucketItem` L201–204

- method `Fluid.Properties#soundEvent` L206–209

- field `Fluid#FLUID_STATE_REGISTRY` L30–30

- field `Fluid#stateDefinition` L31–31

### `net/minecraft/world/level/material/LavaFluid.java`

- class `LavaFluid` L26–203

- method `LavaFluid#randomTick` L66–101

- method `LavaFluid#animateTick` L37–63

- method `LavaFluid#spreadTo` L184–198

- method `LavaFluid#getSpreadDelay` L160–172

- field `LavaFluid#LIGHT_EMISSION` L27–27

- field `LavaFluid#MIN_LEVEL_CUTOFF` L28–28

### `net/minecraft/world/level/material/MapColor.java`

- class `MapColor` L8–168

- method `MapColor#MapColor` L111–119

- method `MapColor#byId` L125–128

- method `MapColor#byIdUnsafe` L130–133

- method `MapColor#getColorFromPackedId` L135–138

- field `MapColor#DYE_TO_DEFAULT_COLOR` L72–89

- field `MapColor#DYE_TO_TERRACOTTA_COLOR` L90–107

### `net/minecraft/world/level/material/FluidState.java`

- class `FluidState` L25–151

- method `FluidState#shouldRenderBackwardUpFace` L85–97

- method `FluidState#getHeightForCamera` L62–71

- method `FluidState#FluidState` L30–32

- method `FluidState#getType` L34–36

- field `FluidState#CODEC` L26–26

- field `FluidState#AMOUNT_MAX` L27–27

### `net/minecraft/world/level/material/WaterFluid.java`

- class `WaterFluid` L22–90

- method `WaterFluid#animateTick` L30–49

- method `WaterFluid#WaterFluid` L25–27

- method `WaterFluid#canConvertToSource` L52–54

- method `WaterFluid#entityInside` L57–59

- field `WaterFluid#FLOW_SCALE` L23–23

### `net/minecraft/world/level/material/EmptyFluid.java`

- class `EmptyFluid` L13–72

- method `EmptyFluid#EmptyFluid` L14–16

- method `EmptyFluid#canBeReplacedWith` L19–21

- method `EmptyFluid#getFlow` L24–26

- method `EmptyFluid#getTickDelay` L29–31

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/FluidPredicate.java:11` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:25` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/debug/DebugEntryLookingAt.java:16` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:125` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/DripParticle.java:15` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:93` 导入 `net.minecraft.world.level.material.FogType`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/MapTextureManager.java:17` 导入 `net.minecraft.world.level.material.MapColor`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:31` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:151` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [数据生成](data.md)：`net/minecraft/data/tags/FluidTagsProvider.java:8` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:163` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:217` 导入 `net.minecraft.world.level.material.Fluids`

- 被引用 [标签](tags.md)：`net/minecraft/tags/FluidTags.java:5` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:23` 导入 `net.minecraft.world.level.material.PushReaction`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/Swim.java:8` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:10` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:122` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:39` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BucketItem.java:28` 导入 `net.minecraft.world.level.material.FlowingFluid`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockGetter.java:17` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:45` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:16` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/PotentSulfurBlockEntity.java:29` 导入 `net.minecraft.world.level.material.Fluids`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:68` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:53` 导入 `net.minecraft.world.level.material.Fluid`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:18` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/GeodeFeature.java:34` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:33` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/material/EmptyFluid.java:3` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/material/EmptyFluid.java:5` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/material/EmptyFluid.java:7` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/material/EmptyFluid.java:8` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/material/EmptyFluid.java:9` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/material/FlowingFluid.java:12` 导入 `net.minecraft.SharedConstants`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/material/FlowingFluid.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/material/FlowingFluid.java:16` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/material/Fluid.java:9` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/material/Fluid.java:10` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/material/Fluid.java:12` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/material/Fluid.java:14` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [工具](util.md)：`net/minecraft/world/level/material/Fluid.java:15` 导入 `net.minecraft.util.RandomSource`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/material/Fluid.java:16` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/material/Fluid.java:18` 导入 `net.minecraft.world.item.Item`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/material/LavaFluid.java:12` 导入 `net.minecraft.world.attribute.EnvironmentAttributes`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/SwimNodeEvaluator.java:14` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:12` 导入 `net.minecraft.world.level.material.FluidState`

## 排错

停流先检查相邻空隙与调度条件。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-material FlowingFluid
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref FlowingFluid
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/material/FlowingFluid.java:34"
```

## 包覆盖

- `net.minecraft.world.level.material`：12 文件
