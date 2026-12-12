# 世界 · 1.21.1

[全局地图](index.md)

## 工作流

从位置读取追到写入通知和刻调度。

## 关键符号（归档行号）

### `net/minecraft/world/level/Level.java`

- class `Level` L79–1122

- method `Level#setBlock` L211–255

- method `Level#explode` L655–697

- method `Level#Level` L118–157

- method `Level#getEntities` L828–854

- field `Level#RESOURCE_KEY_CODEC` L80–80

- field `Level#OVERWORLD` L81–81

### `net/minecraft/world/level/saveddata/maps/MapItemSavedData.java`

- class `MapItemSavedData` L46–607

- method `MapItemSavedData#addDecoration` L288–360

- method `MapItemSavedData#tickCarriedBy` L205–269

- method `MapItemSavedData#load` L102–155

- method `MapItemSavedData#toggleBanner` L392–418

- field `MapItemSavedData.MapPatch#STREAM_CODEC` L569–571

- field `MapItemSavedData#LOGGER` L47–47

### `net/minecraft/world/level/border/WorldBorder.java`

- class `WorldBorder` L18–594

- method `WorldBorder.StaticBorderExtent#updateBox` L547–572

- method `WorldBorder.MovingBorderExtent#getCollisionShape` L374–387

- method `WorldBorder.Settings#Settings` L401–413

- method `WorldBorder#applySettings` L250–261

- field `WorldBorder#MAX_SIZE` L19–19

- field `WorldBorder#MAX_CENTER_COORDINATE` L20–20

### `net/minecraft/world/level/dimension/end/EndDragonFight.java`

- class `EndDragonFight` L64–577

- method `EndDragonFight#findExitPortal` L275–314

- method `EndDragonFight#tick` L153–191

- method `EndDragonFight#scanState` L193–225

- method `EndDragonFight#tryRespawn` L480–511

- field `EndDragonFight.Data#CODEC` L561–572

- field `EndDragonFight#dragonEvent` L75–79

### `net/minecraft/world/level/GameRules.java`

- class `GameRules` L31–573

- method `GameRules.IntegerValue#safeParse` L433–443

- method `GameRules.Type#Type` L507–517

- method `GameRules.IntegerValue#create` L378–387

- method `GameRules#register` L207–215

- field `GameRules#RULE_REDUCEDDEBUGINFO` L80–88

- field `GameRules#RULE_LIMITED_CRAFTING` L104–110

### `net/minecraft/world/level/NaturalSpawner.java`

- class `NaturalSpawner` L48–524

- method `NaturalSpawner#spawnCategoryForPosition` L136–216

- method `NaturalSpawner#spawnMobsForChunkGeneration` L341–418

- method `NaturalSpawner#createState` L61–96

- method `NaturalSpawner#isValidSpawnPostitionForType` L229–253

- field `NaturalSpawner#SPAWNING_CATEGORIES` L54–56

- field `NaturalSpawner#LOGGER` L49–49

### `net/minecraft/world/level/Explosion.java`

- class `Explosion` L42–466

- method `Explosion#explode` L216–315

- method `Explosion#finalizeExplosion` L317–371

- method `Explosion#getSeenPercent` L174–206

- method `Explosion#Explosion` L67–96

- field `Explosion#EXPLOSION_DAMAGE_CALCULATOR` L43–43

- field `Explosion#MAX_DROPS_PER_COMBINED_STACK` L44–44

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/client/FileDownload.java:26` 导入 `net.minecraft.world.level.validation.ContentValidationException`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:26` 导入 `net.minecraft.world.level.ItemLike`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:10` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:56` 导入 `net.minecraft.world.level.GameType`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:17` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/VibrationSignalParticle.java:9` 导入 `net.minecraft.world.level.gameevent.PositionSource`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BiomeColors.java:4` 导入 `net.minecraft.world.level.BlockAndTintGetter`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:45` 导入 `net.minecraft.world.level.Level`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:26` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:40` 导入 `net.minecraft.world.level.GameRules`

- 被引用 [核心容器](core.md)：`net/minecraft/core/GlobalPos.java:11` 导入 `net.minecraft.world.level.Level`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:53` 导入 `net.minecraft.world.level.saveddata.maps.MapId`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/VibrationParticleOption.java:11` 导入 `net.minecraft.world.level.gameevent.EntityPositionSource`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:85` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:48` 导入 `net.minecraft.world.level.Level`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:63` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/Component.java:36` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/custom/GameEventDebugPayload.java:7` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:50` 导入 `net.minecraft.world.level.dimension.DimensionType`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:26` 导入 `net.minecraft.world.level.GameRules`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ChaseCommand.java:18` 导入 `net.minecraft.world.level.Level`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkGenerationTask.java:8` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/repository/BuiltInPackSource.java:19` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 被引用 [标签](tags.md)：`net/minecraft/tags/GameEventTags.java:5` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 被引用 [工具](util.md)：`net/minecraft/util/ParticleUtils.java:11` 导入 `net.minecraft.world.level.Level`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Container.java:9` 导入 `net.minecraft.world.level.Level`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSources.java:15` 导入 `net.minecraft.world.level.Explosion`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:12` 导入 `net.minecraft.world.level.Level`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:12` 导入 `net.minecraft.world.level.Level`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:23` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:11` 导入 `net.minecraft.world.level.Level`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/navigation/AmphibiousPathNavigation.java:5` 导入 `net.minecraft.world.level.Level`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:98` 导入 `net.minecraft.world.level.BaseCommandBlock`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:41` 导入 `net.minecraft.world.level.ClipContext`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:31` 导入 `net.minecraft.world.level.Level`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorItem.java:26` 导入 `net.minecraft.world.level.Level`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:6` 导入 `net.minecraft.world.level.Level`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/BaseCommandBlock.java:6` 导入 `net.minecraft.CrashReport`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/BaseCommandBlock.java:9` 导入 `net.minecraft.commands.CommandSource`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/BaseCommandBlock.java:11` 导入 `net.minecraft.core.HolderLookup`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/BaseCommandBlock.java:12` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/BaseCommandBlock.java:13` 导入 `net.minecraft.network.chat.CommonComponents`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/BaseCommandBlock.java:15` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:16` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/level/BaseCommandBlock.java:17` 导入 `net.minecraft.util.StringUtil`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/BaseCommandBlock.java:18` 导入 `net.minecraft.world.InteractionResult`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/BaseCommandBlock.java:19` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/BaseCommandBlock.java:20` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/BaseCommandBlock.java:21` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/level/BaseSpawner.java:8` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/BaseSpawner.java:9` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/BaseSpawner.java:18` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/world/level/BlockAndTintGetter.java:5` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/BlockCollisions.java:11` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/BlockCollisions.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/BlockGetter.java:15` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/ClipContext.java:5` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/ColorResolver.java:3` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/CommonLevelAccessor.java:10` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/EntityGetter.java:13` 导入 `net.minecraft.world.entity.ai.targeting.TargetingConditions`

- 依赖 [声音](sounds.md)：`net/minecraft/world/level/Explosion.java:18` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/Explosion.java:23` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/level/Explosion.java:31` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/Explosion.java:32` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/ForcedChunksSavedData.java:7` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/level/GameRules.java:24` 导入 `net.minecraft.network.protocol.game.ClientboundEntityEventPacket`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/Level.java:25` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/Level.java:48` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/Level.java:58` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/Level.java:73` 导入 `net.minecraft.world.level.storage.LevelData`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/NaturalSpawner.java:41` 导入 `net.minecraft.world.level.levelgen.structure.BuiltinStructures`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/Spawner.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:22` 导入 `net.minecraft.world.level.FoliageColor`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:7` 导入 `net.minecraft.world.level.LevelReader`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:42` 导入 `net.minecraft.world.level.ItemLike`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:48` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/BulkSectionAccess.java:8` 导入 `net.minecraft.world.level.LevelAccessor`

- 依赖 [网络](network.md)：`net/minecraft/world/level/dimension/DimensionType.java:15` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/dimension/end/DragonRespawnAnimation.java:10` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/dimension/end/EndDragonFight.java:21` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/dimension/end/EndDragonFight.java:28` 导入 `net.minecraft.data.worldgen.features.EndFeatures`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:9` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/AbstractHugeMushroomFeature.java:8` 导入 `net.minecraft.world.level.LevelAccessor`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/CarvingMaskPlacement.java:7` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:18` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/BlockLightEngine.java:7` 导入 `net.minecraft.world.level.ChunkPos`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:7` 导入 `net.minecraft.world.level.BlockGetter`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:8` 导入 `net.minecraft.world.level.PathNavigationRegion`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:11` 导入 `net.minecraft.world.level.saveddata.SavedData`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/entries/LootItem.java:12` 导入 `net.minecraft.world.level.ItemLike`

## 排错

两端不一致先确认逻辑侧与区块加载状态。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level Level
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Level
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/Level.java:79"
```

## 包覆盖

- `net.minecraft.world.level`：49 文件

- `net.minecraft.world.level.border`：4 文件

- `net.minecraft.world.level.dimension`：5 文件

- `net.minecraft.world.level.dimension.end`：3 文件

- `net.minecraft.world.level.entity`：17 文件

- `net.minecraft.world.level.gameevent`：11 文件

- `net.minecraft.world.level.gameevent.vibrations`：4 文件

- `net.minecraft.world.level.portal`：4 文件

- `net.minecraft.world.level.redstone`：5 文件

- `net.minecraft.world.level.saveddata`：2 文件

- `net.minecraft.world.level.saveddata.maps`：9 文件

- `net.minecraft.world.level.timers`：6 文件

- `net.minecraft.world.level.validation`：5 文件
