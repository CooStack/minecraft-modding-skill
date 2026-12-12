# 世界 · 26.4

[全局地图](index.md)

## 工作流

从位置读取追到写入通知和刻调度。

## 关键符号（归档行号）

### `net/minecraft/world/level/Level.java`

- class `Level` L91–1122

- method `Level#setBlock` L209–251

- method `Level#explode` L643–669

- method `Level#getEntities` L794–820

- method `Level#explode` L591–615

- field `Level#DEFAULT_EXPLOSION_BLOCK_PARTICLES` L103–106

- field `Level#RESOURCE_KEY_CODEC` L92–92

### `net/minecraft/world/level/saveddata/maps/MapItemSavedData.java`

- class `MapItemSavedData` L43–600

- method `MapItemSavedData#tickCarriedBy` L171–235

- method `MapItemSavedData#addDecoration` L263–295

- method `MapItemSavedData#toggleBanner` L389–417

- method `MapItemSavedData#MapItemSavedData` L103–129

- field `MapItemSavedData#CODEC` L49–63

- field `MapItemSavedData.MapPatch#STREAM_CODEC` L562–564

### `net/minecraft/world/level/border/WorldBorder.java`

- class `WorldBorder` L21–591

- method `WorldBorder.StaticBorderExtent#updateBox` L552–569

- method `WorldBorder#applyInitialSettings` L289–304

- method `WorldBorder.MovingBorderExtent#getCollisionShape` L444–457

- method `WorldBorder.Settings#Settings` L479–491

- field `WorldBorder.Settings#CODEC` L464–477

- field `WorldBorder#TYPE` L25–27

### `net/minecraft/world/level/dimension/end/EnderDragonFight.java`

- class `EnderDragonFight` L67–589

- method `EnderDragonFight#tick` L175–223

- method `EnderDragonFight#findExitPortal` L311–351

- method `EnderDragonFight#scanState` L225–259

- method `EnderDragonFight#tryRespawn` L521–552

- field `EnderDragonFight#CODEC` L105–118

- field `EnderDragonFight#exitPortalPattern` L84–91

### `net/minecraft/world/level/NaturalSpawner.java`

- class `NaturalSpawner` L56–537

- method `NaturalSpawner#spawnCategoryForPosition` L147–222

- method `NaturalSpawner#spawnMobsForChunkGeneration` L353–426

- method `NaturalSpawner#createState` L68–98

- method `NaturalSpawner#isValidSpawnPostitionForType` L240–263

- field `NaturalSpawner#LOGGER` L57–57

- field `NaturalSpawner#MIN_SPAWN_DISTANCE` L58–58

### `net/minecraft/world/level/entity/PersistentEntitySectionManager.java`

- class `PersistentEntitySectionManager` L33–460

- method `PersistentEntitySectionManager#dumpSections` L312–344

- method `PersistentEntitySectionManager#updateChunkStatus` L139–170

- method `PersistentEntitySectionManager.Callback#updateStatus` L399–427

- method `PersistentEntitySectionManager#storeChunkSections` L179–203

- field `PersistentEntitySectionManager#LOGGER` L34–34

- field `PersistentEntitySectionManager#knownUuids` L35–35

### `net/minecraft/world/level/gameevent/vibrations/VibrationSystem.java`

- class `VibrationSystem` L34–435

- method `VibrationSystem.Listener#handleGameEvent` L210–237

- method `VibrationSystem.User#isValidVibration` L405–430

- method `VibrationSystem.Ticker#tryReloadVibrationParticle` L317–340

- method `VibrationSystem.Ticker#tick` L279–298

- field `VibrationSystem#VIBRATION_FREQUENCY_FOR_EVENT` L53–100

- field `VibrationSystem#RESONANCE_EVENTS` L35–51

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/platform/Lighting.java:10` 导入 `net.minecraft.world.level.CardinalLighting`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:83` 导入 `net.minecraft.world.level.GameType`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:20` 导入 `net.minecraft.world.level.LevelReader`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:21` 导入 `net.minecraft.world.level.ClipContext`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:75` 导入 `net.minecraft.world.level.Level`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:15` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/NoxiousGasCloudParticle.java:8` 导入 `net.minecraft.world.level.Level`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BiomeColors.java:5` 导入 `net.minecraft.world.level.ColorResolver`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EnderDragonRenderer.java:22` 导入 `net.minecraft.world.level.dimension.end.EnderDragonFight`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:25` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:31` 导入 `net.minecraft.world.level.Level`

- 被引用 [核心容器](core.md)：`net/minecraft/core/GlobalPos.java:10` 导入 `net.minecraft.world.level.Level`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:30` 导入 `net.minecraft.world.level.Level`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/VibrationParticleOption.java:10` 导入 `net.minecraft.world.level.gameevent.EntityPositionSource`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:114` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:48` 导入 `net.minecraft.world.level.Level`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:49` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/Component.java:25` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBlockUpdatePacket.java:8` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:75` 导入 `net.minecraft.world.level.dimension.DimensionType`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:31` 导入 `net.minecraft.world.level.gamerules.GameRule`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ChaseCommand.java:18` 导入 `net.minecraft.world.level.Level`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:9` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/repository/BuiltInPackSource.java:16` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 被引用 [标签](tags.md)：`net/minecraft/tags/GameEventTags.java:5` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 被引用 [工具](util.md)：`net/minecraft/util/BlockUtil.java:12` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Container.java:15` 导入 `net.minecraft.world.level.Level`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSources.java:13` 导入 `net.minecraft.world.level.Explosion`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/OozingMobEffect.java:15` 导入 `net.minecraft.world.level.Level`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:21` 导入 `net.minecraft.world.level.Level`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:21` 导入 `net.minecraft.world.level.LevelReader`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BreakDoorGoal.java:7` 导入 `net.minecraft.world.level.gamerules.GameRules`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/navigation/AmphibiousPathNavigation.java:5` 导入 `net.minecraft.world.level.Level`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:107` 导入 `net.minecraft.world.level.GameType`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:16` 导入 `net.minecraft.world.level.Level`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:19` 导入 `net.minecraft.world.level.Level`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorStandItem.java:17` 导入 `net.minecraft.world.level.Level`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:13` 导入 `net.minecraft.world.level.Level`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/BaseCommandBlock.java:7` 导入 `net.minecraft.CrashReport`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/BaseCommandBlock.java:10` 导入 `net.minecraft.commands.CommandSource`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/BaseCommandBlock.java:12` 导入 `net.minecraft.network.chat.CommonComponents`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/level/BaseCommandBlock.java:16` 导入 `net.minecraft.util.StringUtil`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/BaseCommandBlock.java:17` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/BaseCommandBlock.java:19` 导入 `net.minecraft.world.level.storage.ValueInput`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/BaseSpawner.java:5` 导入 `net.minecraft.core.BlockPos`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/BaseSpawner.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/BaseSpawner.java:7` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/BaseSpawner.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/BaseSpawner.java:13` 导入 `net.minecraft.world.Difficulty`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/BaseSpawner.java:14` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/BaseSpawner.java:22` 导入 `net.minecraft.world.item.component.TypedEntityData`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/BaseSpawner.java:28` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/world/level/BlockAndLightGetter.java:4` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/BlockCollisions.java:10` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/BlockCollisions.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/BlockGetter.java:17` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [网络](network.md)：`net/minecraft/world/level/ChunkPos.java:12` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/ChunkPos.java:16` 导入 `net.minecraft.world.level.chunk.status.ChunkPyramid`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/ClipContext.java:5` 导入 `net.minecraft.tags.FluidTags`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/ColorResolver.java:3` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/CommonLevelAccessor.java:9` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/EmptyStructureManager.java:5` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/EntityGetter.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/Explosion.java:4` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/Explosion.java:8` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/Level.java:28` 导入 `net.minecraft.network.protocol.Packet`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/Level.java:29` 导入 `net.minecraft.resources.Identifier`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/Level.java:31` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/Level.java:33` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/Level.java:58` 导入 `net.minecraft.world.item.crafting.RecipeAccess`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/ServerExplosion.java:22` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/TicketStorage.java:27` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:30` 导入 `net.minecraft.world.level.DryFoliageColor`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:6` 导入 `net.minecraft.world.level.LevelReader`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BarrelBlockEntity.java:19` 导入 `net.minecraft.world.level.Level`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:45` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:8` 导入 `net.minecraft.world.level.LevelAccessor`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/dimension/end/DragonRespawnStage.java:12` 导入 `net.minecraft.world.level.levelgen.feature.EndSpikeFeature`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/dimension/end/EnderDragonFight.java:19` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/dimension/end/EnderDragonFight.java:25` 导入 `net.minecraft.data.worldgen.features.EndFeatures`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:14` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:9` 导入 `net.minecraft.world.level.LevelAccessor`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/EnvironmentScanPlacement.java:11` 导入 `net.minecraft.world.level.WorldGenLevel`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:20` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:7` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:5` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:7` 导入 `net.minecraft.world.level.PathNavigationRegion`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/saveddata/maps/MapId.java:7` 导入 `net.minecraft.core.component.DataComponentGetter`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:12` 导入 `net.minecraft.world.level.saveddata.SavedData`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/entries/LootItem.java:10` 导入 `net.minecraft.world.level.ItemLike`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:10` 导入 `net.minecraft.world.level.CollisionGetter`

## 排错

两端不一致先确认逻辑侧与区块加载状态。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level Level
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Level
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/Level.java:91"
```

## 包覆盖

- `net.minecraft.world.level`：53 文件

- `net.minecraft.world.level.blockscan`：7 文件

- `net.minecraft.world.level.border`：4 文件

- `net.minecraft.world.level.dimension`：5 文件

- `net.minecraft.world.level.dimension.end`：3 文件

- `net.minecraft.world.level.entity`：19 文件

- `net.minecraft.world.level.gameevent`：11 文件

- `net.minecraft.world.level.gameevent.vibrations`：4 文件

- `net.minecraft.world.level.gamerules`：7 文件

- `net.minecraft.world.level.portal`：4 文件

- `net.minecraft.world.level.redstone`：10 文件

- `net.minecraft.world.level.saveddata`：5 文件

- `net.minecraft.world.level.saveddata.maps`：9 文件

- `net.minecraft.world.level.timers`：6 文件

- `net.minecraft.world.level.validation`：5 文件
