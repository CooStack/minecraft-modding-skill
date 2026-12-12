# 方块实体 · 1.21.1

[全局地图](index.md)

## 工作流

从创建追到加载、更新和保存。

## 关键符号（归档行号）

### `net/minecraft/world/level/block/entity/BlockEntity.java`

- class `BlockEntity` L30–329

- method `BlockEntity#loadStatic` L154–181

- method `BlockEntity#applyComponents` L262–282

- method `BlockEntity#saveWithoutMetadata` L104–112

- method `BlockEntity#saveId` L126–133

- field `BlockEntity#LOGGER` L31–31

- field `BlockEntity#type` L32–32

### `net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java`

- class `AbstractFurnaceBlockEntity` L49–498

- method `AbstractFurnaceBlockEntity#getFuel` L123–191

- method `AbstractFurnaceBlockEntity#serverTick` L252–315

- method `AbstractFurnaceBlockEntity#canBurn` L317–337

- method `AbstractFurnaceBlockEntity#burn` L339–359

- field `AbstractFurnaceBlockEntity#dataAccess` L70–108

- field `AbstractFurnaceBlockEntity#SLOT_INPUT` L50–50

### `net/minecraft/world/level/block/entity/HopperBlockEntity.java`

- class `HopperBlockEntity` L31–474

- method `HopperBlockEntity#tryMoveInItem` L322–354

- method `HopperBlockEntity#ejectItems` L139–168

- method `HopperBlockEntity#suckInItems` L214–242

- method `HopperBlockEntity#tryMoveItems` L104–127

- field `HopperBlockEntity#MOVE_ITEM_SPEED` L32–32

- field `HopperBlockEntity#HOPPER_CONTAINER_SIZE` L33–33

### `net/minecraft/world/level/block/entity/StructureBlockEntity.java`

- class `StructureBlockEntity` L34–468

- method `StructureBlockEntity#loadAdditional` L84–128

- method `StructureBlockEntity#detectSize` L257–288

- method `StructureBlockEntity#saveStructure` L321–348

- method `StructureBlockEntity#saveAdditional` L61–81

- field `StructureBlockEntity#SCAN_CORNER_BLOCKS_RANGE` L35–35

- field `StructureBlockEntity#MAX_OFFSET_PER_AXIS` L36–36

### `net/minecraft/world/level/block/entity/BeehiveBlockEntity.java`

- class `BeehiveBlockEntity` L44–442

- method `BeehiveBlockEntity#releaseOccupant` L200–260

- method `BeehiveBlockEntity#addOccupant` L166–194

- method `BeehiveBlockEntity#tickOccupants` L266–290

- method `BeehiveBlockEntity#emptyAllLivingFromHive` L123–139

- field `BeehiveBlockEntity#IGNORED_BEE_TAGS` L48–79

- field `BeehiveBlockEntity.Occupant#STREAM_CODEC` L389–397

### `net/minecraft/world/level/block/entity/trialspawner/TrialSpawner.java`

- class `TrialSpawner` L46–409

- method `TrialSpawner#spawnMob` L184–256

- method `TrialSpawner#codec` L66–84

- method `TrialSpawner#TrialSpawner` L90–108

- method `TrialSpawner#tickClient` L271–289

- field `TrialSpawner#NORMAL_CONFIG_TAG_NAME` L47–47

- field `TrialSpawner#OMINOUS_CONFIG_TAG_NAME` L48–48

### `net/minecraft/world/level/block/entity/BeaconBlockEntity.java`

- class `BeaconBlockEntity` L48–397

- method `BeaconBlockEntity#tick` L120–200

- method `BeaconBlockEntity#updateBase` L202–228

- method `BeaconBlockEntity#applyEffects` L236–260

- method `BeaconBlockEntity#set` L88–103

- field `BeaconBlockEntity#dataAccess` L76–109

- field `BeaconBlockEntity#BEACON_EFFECTS` L50–55

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/BlockPredicate.java:22` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:41` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/inventory/AbstractSignEditScreen.java:17` 导入 `net.minecraft.world.level.block.entity.SignBlockEntity`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:288` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:39` 导入 `net.minecraft.world.level.block.entity.BannerBlockEntity`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:11` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:29` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:50` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:79` 导入 `net.minecraft.world.level.block.entity.BlockEntityType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:63` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:52` 导入 `net.minecraft.world.level.block.entity.BaseContainerBlockEntity`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/contents/BlockDataSource.java:17` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBlockEntityDataPacket.java:13` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:49` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 被引用 [服务端](server.md)：`net/minecraft/server/ReloadableServerResources.java:29` 导入 `net.minecraft.world.level.block.entity.AbstractFurnaceBlockEntity`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:28` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:24` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BannerPatternTags.java:5` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Container.java:10` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/CatSitOnBlockGoal.java:10` 导入 `net.minecraft.world.level.block.entity.ChestBlockEntity`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/Bee.java:78` 导入 `net.minecraft.world.level.block.entity.BeehiveBlockEntity`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:102` 导入 `net.minecraft.world.level.block.entity.CommandBlockEntity`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:33` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BannerItem.java:10` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:11` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:20` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:8` 导入 `net.minecraft.world.level.block.entity.BannerBlockEntity`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:10` 导入 `net.minecraft.SharedConstants`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:12` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:18` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:19` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:20` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:21` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:23` 导入 `net.minecraft.tags.ItemTags`

- 依赖 [工具](util.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:25` 导入 `net.minecraft.util.Mth`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:26` 导入 `net.minecraft.world.ContainerHelper`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:28` 导入 `net.minecraft.world.entity.ExperienceOrb`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:29` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:31` 导入 `net.minecraft.world.inventory.ContainerData`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:34` 导入 `net.minecraft.world.item.Item`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:37` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:42` 导入 `net.minecraft.world.level.ItemLike`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:44` 导入 `net.minecraft.world.level.block.AbstractFurnaceBlock`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:46` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:47` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:7` 导入 `net.minecraft.core.component.DataComponentMap`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:11` 导入 `net.minecraft.network.chat.Component`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:12` 导入 `net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket`

- 依赖 [网络](network.md)：`net/minecraft/world/level/block/entity/BannerPattern.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/block/entity/BannerPatterns.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/block/entity/BarrelBlockEntity.java:9` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:11` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:32` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:45` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:6` 导入 `net.minecraft.core.particles.ColorParticleOption`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:15` 导入 `net.minecraft.world.entity.ai.memory.MemoryModuleType`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/block/entity/BlockEntityType.java:14` 导入 `net.minecraft.util.datafix.fixes.References`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/block/entity/BrushableBlockEntity.java:27` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/block/entity/CommandBlockEntity.java:3` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/block/entity/JigsawBlockEntity.java:19` 导入 `net.minecraft.world.level.levelgen.structure.pools.JigsawPlacement`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/block/entity/SculkCatalystBlockEntity.java:17` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/block/entity/SculkShriekerBlockEntity.java:33` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/block/entity/ShulkerBoxBlockEntity.java:31` 导入 `net.minecraft.world.level.material.PushReaction`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/block/entity/SignBlockEntity.java:23` 导入 `net.minecraft.server.network.FilteredText`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:24` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/block/entity/TheEndGatewayBlockEntity.java:25` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [统计](stats.md)：`net/minecraft/world/level/block/entity/vault/VaultBlockEntity.java:28` 导入 `net.minecraft.stats.Stats`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:62` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:44` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/DesertWellFeature.java:11` 导入 `net.minecraft.world.level.block.entity.BlockEntityType`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:29` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/WaterFluid.java:24` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyComponentsFunction.java:18` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

## 排错

重进丢值先核对变脏通知与序列化键。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-block-entity BlockEntity
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref BlockEntity
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/block/entity/BlockEntity.java:30"
```

## 包覆盖

- `net.minecraft.world.level.block.entity`：61 文件

- `net.minecraft.world.level.block.entity.trialspawner`：6 文件

- `net.minecraft.world.level.block.entity.vault`：7 文件
