# 物理 · 1.21.1

[全局地图](index.md)

## 工作流

从边界盒追到射线相交和碰撞裁剪。

## 关键符号（归档行号）

### `net/minecraft/world/phys/AABB.java`

- class `AABB` L11–532

- method `AABB#getDirection` L343–455

- method `AABB#contract` L137–163

- method `AABB#expandTowards` L169–195

- method `AABB#clipPoint` L458–483

- field `AABB#EPSILON` L12–12

- field `AABB#minX` L13–13

### `net/minecraft/world/phys/shapes/Shapes.java`

- class `Shapes` L15–337

- method `Shapes#joinIsNotEmpty` L166–206

- method `Shapes#create` L54–88

- method `Shapes#joinUnoptimized` L130–164

- method `Shapes#mergedFaceOccludes` L274–300

- field `Shapes#INFINITY` L23–30

- field `Shapes#EMPTY` L31–36

### `net/minecraft/world/phys/shapes/VoxelShape.java`

- class `VoxelShape` L18–294

- method `VoxelShape#collideX` L235–288

- method `VoxelShape#clip` L160–179

- method `VoxelShape#getFaceShape` L198–215

- method `VoxelShape#forAllBoxes` L111–127

- field `VoxelShape#shape` L19–19

- field `VoxelShape#faces` L21–21

### `net/minecraft/world/phys/Vec3.java`

- class `Vec3` L14–280

- method `Vec3#equals` L169–179

- method `Vec3#hashCode` L182–189

- method `Vec3#xRot` L200–207

- method `Vec3#yRot` L209–216

- field `Vec3#CODEC` L15–20

- field `Vec3#ZERO` L21–21

### `net/minecraft/world/phys/shapes/DiscreteVoxelShape.java`

- class `DiscreteVoxelShape` L6–242

- method `DiscreteVoxelShape#forAllAxisEdges` L132–184

- method `DiscreteVoxelShape#forAllAxisFaces` L196–233

- method `DiscreteVoxelShape#firstFull` L64–85

- method `DiscreteVoxelShape#lastFull` L87–108

- field `DiscreteVoxelShape#AXIS_VALUES` L7–7

- field `DiscreteVoxelShape#xSize` L8–8

### `net/minecraft/world/phys/shapes/BitSetDiscreteVoxelShape.java`

- class `BitSetDiscreteVoxelShape` L6–233

- method `BitSetDiscreteVoxelShape#join` L112–153

- method `BitSetDiscreteVoxelShape#forAllBoxes` L155–195

- method `BitSetDiscreteVoxelShape#BitSetDiscreteVoxelShape` L45–69

- method `BitSetDiscreteVoxelShape#withFilledBounds` L23–43

- field `BitSetDiscreteVoxelShape#storage` L7–7

- field `BitSetDiscreteVoxelShape#xMin` L8–8

### `net/minecraft/world/phys/shapes/IndirectMerger.java`

- class `IndirectMerger` L7–87

- method `IndirectMerger#IndirectMerger` L14–63

- method `IndirectMerger#forMergedIndexes` L66–76

- method `IndirectMerger#size` L79–81

- method `IndirectMerger#getList` L84–86

- field `IndirectMerger#EMPTY` L8–8

- field `IndirectMerger#result` L9–9

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/audio/Channel.java:10` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/DamageSourcePredicate.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:16` 导入 `net.minecraft.world.phys.HitResult`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:60` 导入 `net.minecraft.world.phys.BlockHitResult`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/ElytraModel.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:85` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ItemPickupParticle.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/DimensionSpecialEffects.java:11` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/CatRenderer.java:13` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/sounds/SimpleSoundInstance.java:9` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:43` 导入 `net.minecraft.world.phys.Vec2`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockBox.java:7` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/DustColorTransitionOptions.java:10` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:60` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:65` 导入 `net.minecraft.world.phys.BlockHitResult`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/custom/BeeDebugPayload.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:166` 导入 `net.minecraft.world.phys.Vec2`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ExecuteCommand.java:116` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:97` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [工具](util.md)：`net/minecraft/util/CubicSampler.java:3` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:20` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:36` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:24` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/control/LookControl.java:8` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:109` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:45` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/GrindstoneMenu.java:21` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorItem.java:28` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:21` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:23` 导入 `net.minecraft.world.phys.BlockHitResult`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:47` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:78` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/blockpredicates/UnobstructedPredicate.java:9` 导入 `net.minecraft.world.phys.shapes.Shapes`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/LargeDripstoneFeature.java:18` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pools/JigsawPlacement.java:41` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/ChunkSkyLightSources.java:15` 导入 `net.minecraft.world.phys.shapes.Shapes`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:11` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:13` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:27` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [核心容器](core.md)：`net/minecraft/world/phys/AABB.java:5` 导入 `net.minecraft.core.BlockPos`

- 依赖 [工具](util.md)：`net/minecraft/world/phys/AABB.java:7` 导入 `net.minecraft.util.Mth`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/phys/AABB.java:8` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/phys/EntityHitResult.java:3` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [基础设施](base.md)：`net/minecraft/world/phys/Vec3.java:6` 导入 `net.minecraft.Util`

- 依赖 [物品](world-item.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:5` 导入 `net.minecraft.world.item.Item`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:6` 导入 `net.minecraft.world.level.material.FluidState`

## 排错

假命中检查局部与世界坐标。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-phys AABB
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref AABB
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/phys/AABB.java:11"
```

## 包覆盖

- `net.minecraft.world.phys`：7 文件

- `net.minecraft.world.phys.shapes`：19 文件
