# 物理 · 26.4

[全局地图](index.md)

## 工作流

从边界盒追到射线相交和碰撞裁剪。

## 关键符号（归档行号）

### `net/minecraft/world/phys/AABB.java`

- class `AABB` L13–527

- method `AABB#getDirection` L339–372

- method `AABB#contract` L129–155

- method `AABB#expandTowards` L161–187

- method `AABB#clipPoint` L374–399

- field `AABB#EPSILON` L14–14

- field `AABB#minX` L15–15

### `net/minecraft/world/phys/shapes/Shapes.java`

- class `Shapes` L21–469

- method `Shapes#joinIsNotEmpty` L176–216

- method `Shapes#create` L61–97

- method `Shapes#joinUnoptimized` L140–174

- method `Shapes#rotate` L324–349

- field `Shapes#INFINITY` L30–37

- field `Shapes#EMPTY` L38–43

### `net/minecraft/world/phys/Vec3.java`

- class `Vec3` L18–334

- method `Vec3#equals` L201–215

- method `Vec3#hashCode` L218–225

- method `Vec3#xRot` L236–243

- method `Vec3#yRot` L245–252

- field `Vec3#STREAM_CODEC` L25–35

- field `Vec3#CODEC` L19–24

### `net/minecraft/world/phys/shapes/VoxelShape.java`

- class `VoxelShape` L21–317

- method `VoxelShape#collideX` L251–306

- method `VoxelShape#clip` L158–177

- method `VoxelShape#getFaceShape` L197–214

- method `VoxelShape#closestPointTo` L179–195

- field `VoxelShape#shape` L22–22

- field `VoxelShape#faces` L23–23

### `net/minecraft/world/phys/shapes/DiscreteVoxelShape.java`

- class `DiscreteVoxelShape` L8–271

- method `DiscreteVoxelShape#forAllAxisEdges` L164–216

- method `DiscreteVoxelShape#forAllAxisFaces` L228–262

- method `DiscreteVoxelShape#rotate` L24–50

- method `DiscreteVoxelShape#firstFull` L96–117

- field `DiscreteVoxelShape#AXIS_VALUES` L9–9

- field `DiscreteVoxelShape#xSize` L10–10

### `net/minecraft/world/phys/shapes/BitSetDiscreteVoxelShape.java`

- class `BitSetDiscreteVoxelShape` L6–231

- method `BitSetDiscreteVoxelShape#join` L112–158

- method `BitSetDiscreteVoxelShape#forAllBoxes` L160–200

- method `BitSetDiscreteVoxelShape#BitSetDiscreteVoxelShape` L45–69

- method `BitSetDiscreteVoxelShape#withFilledBounds` L23–43

- field `BitSetDiscreteVoxelShape#storage` L7–7

- field `BitSetDiscreteVoxelShape#xMin` L8–8

### `net/minecraft/world/phys/shapes/EntityCollisionContext.java`

- class `EntityCollisionContext` L14–102

- method `EntityCollisionContext#EntityCollisionContext` L22–36

- method `EntityCollisionContext#EntityCollisionContext` L39–48

- method `EntityCollisionContext#isHoldingItem` L51–53

- method `EntityCollisionContext#alwaysCollideWithFluid` L56–58

- field `EntityCollisionContext#descending` L15–15

- field `EntityCollisionContext#entityBottom` L16–16

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/audio/Channel.java:9` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/DamageSourcePredicate.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:27` 导入 `net.minecraft.world.phys.HitResult`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:75` 导入 `net.minecraft.world.phys.BlockHitResult`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/monster/guardian/GuardianModel.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientExplosionTracker.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ItemPickupParticle.java:6` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CloudRenderer.java:26` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractMinecartRenderer.java:20` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/sounds/DirectionalSoundInstance.java:7` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:34` 导入 `net.minecraft.world.phys.Vec2`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockBox.java:7` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/TrailParticleOption.java:9` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DispenseBehaviors.java:39` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestEntityBuilder.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [网络](network.md)：`net/minecraft/network/LpVec3.java:5` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityMotionPacket.java:8` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:184` 导入 `net.minecraft.world.phys.Vec2`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/EnvironmentAttributeCommand.java:21` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:104` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [工具](util.md)：`net/minecraft/util/ARGB.java:3` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:18` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AbstractInterpolationHandler.java:4` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:39` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:24` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:125` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EyeOfEnder.java:20` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/GrindstoneMenu.java:20` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorStandItem.java:19` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:28` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:36` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:45` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:79` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/blockpredicates/UnobstructedPredicate.java:8` 导入 `net.minecraft.world.phys.shapes.Shapes`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/EndSpikeFeature.java:31` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pools/JigsawPlacement.java:39` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:15` 导入 `net.minecraft.world.phys.shapes.Shapes`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:9` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:12` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:26` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [核心容器](core.md)：`net/minecraft/world/phys/AABB.java:5` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/phys/AABB.java:7` 导入 `net.minecraft.util.Mth`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/phys/AABB.java:8` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [网络](network.md)：`net/minecraft/world/phys/BlockHitResult.java:6` 导入 `net.minecraft.network.codec.StreamCodec`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/phys/EntityHitResult.java:3` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:6` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:8` 导入 `net.minecraft.world.item.Item`

- 依赖 [世界](world-level.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:10` 导入 `net.minecraft.world.level.CollisionGetter`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:12` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [基础设施](base.md)：`net/minecraft/world/phys/shapes/DiscreteVoxelShape.java:3` 导入 `com.mojang.math.OctahedralGroup`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/phys/shapes/MinecartCollisionContext.java:6` 导入 `net.minecraft.world.level.block.BaseRailBlock`

## 排错

假命中检查局部与世界坐标。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-phys AABB
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref AABB
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/phys/AABB.java:13"
```

## 包覆盖

- `net.minecraft.world.phys`：7 文件

- `net.minecraft.world.phys.shapes`：21 文件
