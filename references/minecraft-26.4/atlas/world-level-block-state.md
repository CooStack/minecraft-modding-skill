# 方块状态 · 26.4

[全局地图](index.md)

## 工作流

从属性定义追到默认状态和状态迁移。

## 关键符号（归档行号）

### `net/minecraft/world/level/block/state/BlockState.java`

- class `BlockState` L9–26

- method `BlockState#BlockState` L18–20

- method `BlockState#asState` L23–25

- field `BlockState#CODEC` L13–16

- field `BlockState#FULL_CODEC` L10–11

### `net/minecraft/world/level/block/state/BlockBehaviour.java`

- class `BlockBehaviour` L87–1356

- method `BlockBehaviour.Properties#ofLegacyCopy` L1083–1112

- method `BlockBehaviour#onExplosionHit` L168–192

- method `BlockBehaviour.BlockStateBase#initCache` L515–539

- method `BlockBehaviour.BlockStateBase.Cache#Cache` L966–990

- field `BlockBehaviour#UPDATE_SHAPE_ORDER` L88–90

- field `BlockBehaviour.Properties#drops` L1032–1034

### `net/minecraft/world/level/block/state/StateDefinition.java`

- class `StateDefinition` L25–277

- method `StateDefinition#createMultiPropertyStates` L102–126

- method `StateDefinition.Builder#validateProperty` L195–216

- method `StateDefinition#createSinglePropertyStates` L80–100

- method `StateDefinition#StateDefinition` L35–53

- field `StateDefinition#NAME_PATTERN` L26–26

- field `StateDefinition#EMPTY_VALUES` L27–27

### `net/minecraft/world/level/block/state/pattern/BlockPattern.java`

- class `BlockPattern` L15–192

- method `BlockPattern#find` L76–94

- method `BlockPattern.BlockPatternMatch#BlockPatternMatch` L140–156

- method `BlockPattern#translateAndRotate` L100–115

- method `BlockPattern#BlockPattern` L21–35

- field `BlockPattern#pattern` L16–16

- field `BlockPattern#depth` L17–17

### `net/minecraft/world/level/block/state/properties/BlockSetType.java`

- class `BlockSetType` L9–179

- field `BlockSetType#DEFAULT_WOOD` L24–38

- field `BlockSetType#IRON` L39–53

### `net/minecraft/world/level/block/state/StateHolder.java`

- class `StateHolder` L16–165

- method `StateHolder#codec` L150–164

- method `StateHolder#toString` L42–52

- method `StateHolder#valueIndex` L68–76

- method `StateHolder#getValue` L87–94

- field `StateHolder#VALUE_NOT_FOUND` L17–17

- field `StateHolder#ID_TAG` L18–18

### `net/minecraft/world/level/block/state/properties/BlockStateProperties.java`

- class `BlockStateProperties` L9–161

- field `BlockStateProperties#RAIL_SHAPE_STRAIGHT` L76–83

- field `BlockStateProperties#FACING` L54–56

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`net/minecraft/CrashReportUtil.java:7` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:23` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:24` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:73` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:115` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BlockMarker.java:7` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:86` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/CopperGolemRenderer.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BlockStateDefinitions.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:14` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:14` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:35` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:99` 导入 `net.minecraft.world.level.block.state.properties.BlockStateProperties`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:29` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundAddTransientBlockPacket.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:47` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:30` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:32` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:24` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [工具](util.md)：`net/minecraft/util/BlockUtil.java:14` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Containers.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/FellFromLocation.java:7` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:31` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/control/MoveControl.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreathAirGoal.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:118` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:38` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AnvilMenu.java:19` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:19` 导入 `net.minecraft.world.level.block.state.pattern.BlockInWorld`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockCollisions.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:37` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:9` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:40` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:13` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:17` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:19` 导入 `net.minecraft.resources.DependantName`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:21` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:22` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [工具](util.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:25` 导入 `net.minecraft.util.Mth`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:28` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:31` 导入 `net.minecraft.world.damagesource.FellFromLocation`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:32` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:36` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:37` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:42` 导入 `net.minecraft.world.item.Item`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:45` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:52` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:61` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:68` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:73` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:75` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:79` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/block/state/SolidDebugger.java:9` 导入 `net.minecraft.SharedConstants`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/block/state/properties/BlockSetType.java:4` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/block/state/properties/StructureMode.java:4` 导入 `net.minecraft.network.chat.Component`

- 依赖 [网络](network.md)：`net/minecraft/world/level/block/state/properties/TestBlockMode.java:6` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BlockColumn.java:3` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:16` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:27` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:8` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyBlockState.java:19` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

## 排错

非法属性先比对属性实例与允许值。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-block-state BlockState
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref BlockState
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/block/state/BlockState.java:9"
```

## 包覆盖

- `net.minecraft.world.level.block.state`：6 文件

- `net.minecraft.world.level.block.state.pattern`：4 文件

- `net.minecraft.world.level.block.state.predicate`：3 文件

- `net.minecraft.world.level.block.state.properties`：33 文件
