# 方块 · 1.21.1

[全局地图](index.md)

## 工作流

从放置上下文追到邻居更新与掉落。

## 关键符号（归档行号）

### `net/minecraft/world/level/block/Block.java`

- class `Block` L64–531

- method `Block#shouldRenderFace` L207–235

- method `Block#pushEntitiesUp` L134–149

- method `Block#popResourceFromFace` L313–326

- method `Block#Block` L183–195

- field `Block#OCCLUSION_CACHE` L97–109

- field `Block#SHAPE_FULL_BLOCK_CACHE` L69–76

### `net/minecraft/world/level/block/Blocks.java`

- class `Blocks` L42–7816

- method `Blocks#leaves` L7715–7730

- method `Blocks#stainedGlass` L7699–7713

- method `Blocks#shulkerBox` L7732–7745

- method `Blocks#pistonBase` L7747–7759

- field `Blocks#BAMBOO` L5925–5942

- field `Blocks#LAVA` L354–370

### `net/minecraft/world/level/block/SoundType.java`

- class `SoundType` L6–817

- method `SoundType#SoundType` L780–788

- method `SoundType#getVolume` L790–792

- method `SoundType#getPitch` L794–796

- method `SoundType#getBreakSound` L798–800

- field `SoundType#LILY_PAD` L19–27

- field `SoundType#POWDER_SNOW` L46–54

### `net/minecraft/world/level/block/PointedDripstoneBlock.java`

- class `PointedDripstoneBlock` L46–622

- method `PointedDripstoneBlock#maybeTransferFluid` L186–227

- method `PointedDripstoneBlock#updateShape` L105–132

- method `PointedDripstoneBlock#growStalagmiteBelow` L343–367

- method `PointedDripstoneBlock#findBlockVertical` L581–605

- field `PointedDripstoneBlock#CODEC` L47–47

- field `PointedDripstoneBlock#TIP_DIRECTION` L48–48

### `net/minecraft/world/level/block/RedStoneWireBlock.java`

- class `RedStoneWireBlock` L36–551

- method `RedStoneWireBlock#getConnectionState` L144–174

- method `RedStoneWireBlock#updateIndirectNeighbourShapes` L220–245

- method `RedStoneWireBlock#RedStoneWireBlock` L95–117

- method `RedStoneWireBlock#calculateTargetStrength` L302–322

- field `RedStoneWireBlock#SHAPES_FLOOR` L52–63

- field `RedStoneWireBlock#SHAPES_UP` L64–75

### `net/minecraft/world/level/block/FireBlock.java`

- class `FireBlock` L33–505

- method `FireBlock#bootStrap` L328–504

- method `FireBlock#tick` L158–233

- method `FireBlock#calculateShape` L90–113

- method `FireBlock#FireBlock` L69–88

- field `FireBlock#PROPERTY_BY_DIRECTION` L42–46

- field `FireBlock#CODEC` L34–34

### `net/minecraft/world/level/block/ComposterBlock.java`

- class `ComposterBlock` L45–454

- method `ComposterBlock#bootStrap` L67–175

- method `ComposterBlock#handleFill` L186–208

- method `ComposterBlock#useItemOn` L233–249

- method `ComposterBlock#addItem` L293–309

- field `ComposterBlock#SHAPES` L54–60

- field `ComposterBlock#CODEC` L46–46

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`net/minecraft/BlockUtil.java:12` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/BeeNestDestroyedTrigger.java:13` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:12` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:58` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:71` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/FallingDustParticle.java:9` 导入 `net.minecraft.world.level.block.FallingBlock`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:32` 导入 `net.minecraft.world.level.block.AbstractBannerBlock`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:47` 导入 `net.minecraft.world.level.block.RenderShape`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BlockStateModelLoader.java:35` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/TemplateMirrorArgument.java:5` 导入 `net.minecraft.world.level.block.Mirror`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockPos.java:24` 导入 `net.minecraft.world.level.block.Rotation`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:9` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:76` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [数据生成](data.md)：`net/minecraft/data/BlockFamilies.java:7` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:33` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBlockEventPacket.java:10` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:34` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:27` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:27` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/PlayerRespawnLogic.java:9` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stats.java:9` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BlockTags.java:5` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [工具](util.md)：`net/minecraft/util/SpawnUtil.java:10` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/FallLocation.java:8` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/WeavingMobEffect.java:15` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:33` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:21` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreakDoorGoal.java:7` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/navigation/GroundPathNavigation.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:43` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:32` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AirItem.java:5` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BlastingRecipe.java:4` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BlockCollisions.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:26` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:5` 导入 `net.minecraft.world.item.DyeColor`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:7` 导入 `net.minecraft.world.level.LevelReader`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:8` 导入 `net.minecraft.world.level.block.entity.BannerBlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:10` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:7` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:8` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:10` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [工具](util.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:11` 导入 `net.minecraft.util.RandomSource`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:12` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:13` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:23` 导入 `net.minecraft.world.phys.BlockHitResult`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:8` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:10` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:17` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:19` 导入 `net.minecraft.world.level.pathfinder.PathComputationType`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/level/block/AbstractFurnaceBlock.java:11` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/block/AnvilBlock.java:7` 导入 `net.minecraft.network.chat.Component`

- 依赖 [统计](stats.md)：`net/minecraft/world/level/block/AnvilBlock.java:8` 导入 `net.minecraft.stats.Stats`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/block/AnvilBlock.java:12` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/block/AttachedStemBlock.java:13` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/block/AttachedStemBlock.java:14` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/block/BeehiveBlock.java:6` 导入 `net.minecraft.Util`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/block/BeehiveBlock.java:7` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/block/BeehiveBlock.java:10` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/block/BeehiveBlock.java:52` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/block/Block.java:49` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/block/Blocks.java:12` 导入 `net.minecraft.data.worldgen.features.TreeFeatures`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/level/block/Blocks.java:19` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/block/CampfireBlock.java:27` 导入 `net.minecraft.world.item.crafting.CampfireCookingRecipe`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/block/EndPortalBlock.java:20` 导入 `net.minecraft.world.level.levelgen.feature.EndPlatformFeature`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/block/GrassBlock.java:18` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/block/JigsawBlock.java:18` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplate`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/block/LightningRodBlock.java:20` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/block/NyliumBlock.java:17` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/world/level/block/NyliumBlock.java:19` 导入 `net.minecraft.world.level.lighting.LightEngine`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/block/SculkSpreader.java:27` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:44` 导入 `net.minecraft.world.level.block.AbstractFurnaceBlock`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:54` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BambooFeature.java:8` 导入 `net.minecraft.world.level.block.BambooStalkBlock`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/CountOnEveryLayerPlacement.java:10` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:18` 导入 `net.minecraft.world.level.block.Rotation`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:8` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:9` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/FlyNodeEvaluator.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyBlockState.java:17` 导入 `net.minecraft.world.level.block.Block`

## 排错

循环更新检查状态相等性和通知标志。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-block Block
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Block
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/block/Block.java:64"
```

## 包覆盖

- `net.minecraft.world.level.block`：293 文件

- `net.minecraft.world.level.block.grower`：2 文件

- `net.minecraft.world.level.block.piston`：7 文件
