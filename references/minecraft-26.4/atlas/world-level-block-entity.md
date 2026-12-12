# 方块实体 · 26.4

[全局地图](index.md)

## 工作流

从创建追到加载、更新和保存。

## 关键符号（归档行号）

### `net/minecraft/world/level/block/entity/BlockEntity.java`

- class `BlockEntity` L42–343

- method `BlockEntity#loadStatic` L169–191

- method `BlockEntity#applyComponents` L281–301

- method `BlockEntity#getPosFromTag` L69–82

- method `BlockEntity#fillCrashReportCategory` L244–253

- field `BlockEntity#TYPE_CODEC` L43–43

- field `BlockEntity#LOGGER` L44–44

### `net/minecraft/world/level/block/entity/StructureBlockEntity.java`

- class `StructureBlockEntity` L40–541

- method `StructureBlockEntity#getRenderableBox` L479–533

- method `StructureBlockEntity#loadAdditional` L104–128

- method `StructureBlockEntity#getEnclosingBoundingBox` L288–312

- method `StructureBlockEntity#saveStructure` L327–351

- field `StructureBlockEntity#SCAN_CORNER_BLOCKS_RANGE` L41–41

- field `StructureBlockEntity#MAX_OFFSET_PER_AXIS` L42–42

### `net/minecraft/world/level/block/entity/TestInstanceBlockEntity.java`

- class `TestInstanceBlockEntity` L53–498

- method `TestInstanceBlockEntity#export` L257–283

- method `TestInstanceBlockEntity#saveTest` L226–250

- method `TestInstanceBlockEntity#runTest` L285–308

- method `TestInstanceBlockEntity#processStructureBoundary` L378–397

- field `TestInstanceBlockEntity.Data#STREAM_CODEC` L434–448

- field `TestInstanceBlockEntity.Data#CODEC` L423–433

### `net/minecraft/world/level/block/entity/HopperBlockEntity.java`

- class `HopperBlockEntity` L31–458

- method `HopperBlockEntity#tryMoveInItem` L314–348

- method `HopperBlockEntity#ejectItems` L143–172

- method `HopperBlockEntity#suckInItems` L218–246

- method `HopperBlockEntity#tryMoveItems` L106–131

- field `HopperBlockEntity#MOVE_ITEM_SPEED` L32–32

- field `HopperBlockEntity#HOPPER_CONTAINER_SIZE` L33–33

### `net/minecraft/world/level/block/entity/trialspawner/TrialSpawner.java`

- class `TrialSpawner` L54–431

- method `TrialSpawner#spawnMob` L162–236

- method `TrialSpawner#tickClient` L254–270

- method `TrialSpawner#ejectReward` L238–252

- method `TrialSpawner#tickServer` L272–283

- field `TrialSpawner.FullConfig#MAP_CODEC` L390–400

- field `TrialSpawner.FullConfig#DEFAULT` L401–403

### `net/minecraft/world/level/block/entity/BeehiveBlockEntity.java`

- class `BeehiveBlockEntity` L52–429

- method `BeehiveBlockEntity#releaseOccupant` L187–249

- method `BeehiveBlockEntity#tickOccupants` L255–277

- method `BeehiveBlockEntity#addOccupant` L162–181

- method `BeehiveBlockEntity.Occupant#createEntity` L396–411

- field `BeehiveBlockEntity#IGNORED_BEE_TAGS` L56–82

- field `BeehiveBlockEntity.Occupant#STREAM_CODEC` L371–379

### `net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java`

- class `AbstractFurnaceBlockEntity` L48–424

- method `AbstractFurnaceBlockEntity#serverTick` L149–225

- method `AbstractFurnaceBlockEntity#getRecipesToAwardAndPopExperience` L383–398

- method `AbstractFurnaceBlockEntity#set` L92–106

- method `AbstractFurnaceBlockEntity#consumeFuel` L227–241

- field `AbstractFurnaceBlockEntity#dataAccess` L74–112

- field `AbstractFurnaceBlockEntity#SLOT_INPUT` L49–49

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:22` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:53` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:76` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:113` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/NoxiousGasCloudParticle.java:9` 导入 `net.minecraft.world.level.block.entity.PotentSulfurBlockEntity`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelEventHandler.java:45` 导入 `net.minecraft.world.level.block.entity.trialspawner.TrialSpawner`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:13` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:28` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:106` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:109` 导入 `net.minecraft.world.level.block.entity.BlockEntityType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:63` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/BlockBasedTestInstance.java:14` 导入 `net.minecraft.world.level.block.entity.TestBlockEntity`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/contents/data/BlockDataSource.java:16` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBlockEntityDataPacket.java:13` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:71` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:31` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:23` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:205` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BannerPatternTags.java:5` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugHiveInfo.java:8` 导入 `net.minecraft.world.level.block.entity.BeehiveBlockEntity`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Container.java:16` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/ContainerUser.java:4` 导入 `net.minecraft.world.level.block.entity.ContainerOpenersCounter`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/TransportItemsBetweenContainers.java:28` 导入 `net.minecraft.world.level.block.entity.BaseContainerBlockEntity`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/CatSitOnBlockGoal.java:13` 导入 `net.minecraft.world.level.block.entity.ChestBlockEntity`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:110` 导入 `net.minecraft.world.level.block.entity.CommandBlockEntity`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:34` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:18` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:14` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:17` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:7` 导入 `net.minecraft.world.level.block.entity.BannerBlockEntity`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:10` 导入 `net.minecraft.core.BlockPos`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:13` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:14` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:17` 导入 `net.minecraft.tags.ItemTags`

- 依赖 [工具](util.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:18` 导入 `net.minecraft.util.Mth`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:19` 导入 `net.minecraft.world.ContainerHelper`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:22` 导入 `net.minecraft.world.entity.ExperienceOrb`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:23` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:25` 导入 `net.minecraft.world.inventory.ContainerData`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:28` 导入 `net.minecraft.world.item.Item`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:33` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:39` 导入 `net.minecraft.world.level.block.AbstractFurnaceBlock`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:40` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:41` 导入 `net.minecraft.world.level.storage.ValueInput`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:43` 导入 `net.minecraft.world.level.storage.loot.providers.number.floats.ResolvableFloat`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:45` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:9` 导入 `net.minecraft.network.chat.Component`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:11` 导入 `net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/block/entity/BannerPattern.java:6` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [网络](network.md)：`net/minecraft/world/level/block/entity/BannerPattern.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/block/entity/BannerPatternLayers.java:10` 导入 `net.minecraft.ChatFormatting`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/block/entity/BannerPatterns.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/block/entity/BarrelBlockEntity.java:8` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/block/entity/BarrelBlockEntity.java:19` 导入 `net.minecraft.world.level.Level`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:10` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:31` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:44` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:6` 导入 `net.minecraft.core.particles.ColorParticleOption`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:14` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/block/entity/BlockEntityTypes.java:11` 导入 `net.minecraft.util.datafix.fixes.References`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/block/entity/CommandBlockEntity.java:3` 导入 `net.minecraft.commands.CommandSource`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/block/entity/CommandBlockEntity.java:11` 导入 `net.minecraft.server.permissions.LevelBasedPermissionSet`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/block/entity/CreakingHeartBlockEntity.java:22` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/block/entity/JigsawBlockEntity.java:21` 导入 `net.minecraft.world.level.levelgen.structure.pools.JigsawPlacement`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/block/entity/PotentSulfurBlockEntity.java:29` 导入 `net.minecraft.world.level.material.Fluids`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/block/entity/SculkShriekerBlockEntity.java:28` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:20` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:21` 导入 `net.minecraft.world.level.levelgen.feature.EndGatewayFeature`

- 依赖 [统计](stats.md)：`net/minecraft/world/level/block/entity/vault/VaultBlockEntity.java:22` 导入 `net.minecraft.stats.Stats`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:61` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:41` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/EndGatewayFeature.java:11` 导入 `net.minecraft.world.level.block.entity.TheEndGatewayBlockEntity`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:25` 导入 `net.minecraft.world.level.block.entity.ChestBlockEntity`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:18` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

## 排错

重进丢值先核对变脏通知与序列化键。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-block-entity BlockEntity
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref BlockEntity
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/block/entity/BlockEntity.java:42"
```

## 包覆盖

- `net.minecraft.world.level.block.entity`：72 文件

- `net.minecraft.world.level.block.entity.trialspawner`：7 文件

- `net.minecraft.world.level.block.entity.vault`：7 文件
