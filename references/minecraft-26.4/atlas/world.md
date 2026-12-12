# 游戏规则 · 26.4

[全局地图](index.md)

## 工作流

从交互结果追到消费判定和后续操作。

## 关键符号（归档行号）

### `net/minecraft/world/InteractionResult.java`

- class `InteractionResult` L6–68

- method `InteractionResult#consumesAction` L18–20

- method `InteractionResult.Success#shouldSwing` L34–36

- method `InteractionResult.Success#consumesAction` L39–41

- method `InteractionResult.Success#heldItemTransformedTo` L43–45

- field `InteractionResult#SUCCESS` L11–11

- field `InteractionResult#SUCCESS_SERVER` L12–12

### `net/minecraft/world/scores/Scoreboard.java`

- class `Scoreboard` L29–434

- method `Scoreboard#getOrCreatePlayerScore` L75–159

- method `Scoreboard#set` L87–109

- method `Scoreboard#removeObjective` L216–235

- method `Scoreboard#addObjective` L43–60

- field `Scoreboard.PackedScore#CODEC` L425–432

- field `Scoreboard#HIDDEN_SCORE_PREFIX` L30–30

### `net/minecraft/world/attribute/EnvironmentAttributeSystem.java`

- class `EnvironmentAttributeSystem` L32–412

- method `EnvironmentAttributeSystem.ValueSampler#getValuePerLayer` L379–410

- method `EnvironmentAttributeSystem#bakeLayerSampler` L45–62

- method `EnvironmentAttributeSystem.ValueSampler#computeValuePositional` L347–362

- method `EnvironmentAttributeSystem#describeModifier` L151–164

- field `EnvironmentAttributeSystem#attributeSamplers` L33–33

- field `EnvironmentAttributeSystem.BiomeLayer#attribute` L183–183

### `net/minecraft/world/waypoints/TrackedWaypoint.java`

- class `TrackedWaypoint` L20–336

- method `TrackedWaypoint.Vec3iWaypoint#pitchDirectionToCamera` L304–329

- method `TrackedWaypoint.AzimuthWaypoint#pitchDirectionToCamera` L118–127

- method `TrackedWaypoint.ChunkWaypoint#pitchDirectionToCamera` L182–191

- method `TrackedWaypoint#write` L39–45

- field `TrackedWaypoint#LOGGER` L21–21

- field `TrackedWaypoint#STREAM_CODEC` L22–22

### `net/minecraft/world/ticks/LevelTicks.java`

- class `LevelTicks` L32–284

- method `LevelTicks#sortContainersToTick` L101–125

- method `LevelTicks#drainFromCurrentContainer` L154–173

- method `LevelTicks#clearArea` L237–253

- method `LevelTicks#drainContainers` L127–142

- field `LevelTicks#chunkScheduleUpdater` L41–45

- field `LevelTicks#CONTAINER_DRAIN_ORDER` L33–33

### `net/minecraft/world/scores/PlayerTeam.java`

- class `PlayerTeam` L23–239

- method `PlayerTeam#pack` L47–61

- method `PlayerTeam#packOptions` L176–187

- method `PlayerTeam#setDisplayName` L85–92

- method `PlayerTeam#PlayerTeam` L40–45

- field `PlayerTeam.Packed#CODEC` L222–237

- field `PlayerTeam#BIT_FRIENDLY_FIRE` L24–24

### `net/minecraft/world/timeline/Timelines.java`

- class `Timelines` L23–218

- method `Timelines#bootstrap` L36–213

- method `Timelines#key` L215–217

- field `Timelines#OVERWORLD_DAY` L24–24

- field `Timelines#MOON` L25–25

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/dto/RealmsWorldOptions.java:6` 导入 `net.minecraft.world.Difficulty`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/FoodPredicate.java:5` 导入 `net.minecraft.world.food.FoodData`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:14` 导入 `net.minecraft.world.attribute.EnvironmentAttributeProbe`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:55` 导入 `net.minecraft.world.MenuProvider`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/HumanoidModel.java:24` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:39` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:18` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/LivingEntityRenderer.java:35` 导入 `net.minecraft.world.scores.Team`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/WaypointStyleManager.java:14` 导入 `net.minecraft.world.waypoints.WaypointStyleAsset`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandBuildContext.java:3` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [核心容器](core.md)：`net/minecraft/core/HolderLookup.java:13` 导入 `net.minecraft.world.flag.FeatureElement`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:24` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:60` 导入 `net.minecraft.world.attribute.AttributeType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:58` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/contents/ScoreContents.java:21` 导入 `net.minecraft.world.scores.Objective`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBossEventPacket.java:11` 导入 `net.minecraft.world.BossEvent`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:43` 导入 `net.minecraft.world.clock.WorldClock`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:26` 导入 `net.minecraft.world.flag.FeatureFlags`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/BossBarCommands.java:30` 导入 `net.minecraft.world.BossEvent`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/DemoMode.java:8` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/FeatureFlagsMetadataSection.java:6` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stat.java:10` 导入 `net.minecraft.world.scores.criteria.ObjectiveCriteria`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TimelineTags.java:5` 导入 `net.minecraft.world.timeline.Timeline`

- 被引用 [工具](util.md)：`net/minecraft/util/KeyframeTrack.java:12` 导入 `net.minecraft.world.attribute.LerpFunction`

- 依赖 [基础设施](base.md)：`net/minecraft/world/BossEvent.java:5` 导入 `net.minecraft.ChatFormatting`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/BossEvent.java:6` 导入 `net.minecraft.network.chat.Component`

- 依赖 [工具](util.md)：`net/minecraft/world/BossEvent.java:7` 导入 `net.minecraft.util.StringRepresentable`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/CompoundContainer.java:3` 导入 `net.minecraft.world.entity.ContainerUser`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/CompoundContainer.java:4` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/world/CompoundContainer.java:5` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [核心容器](core.md)：`net/minecraft/world/Container.java:8` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/Container.java:15` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/Container.java:16` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/ContainerHelper.java:7` 导入 `net.minecraft.world.level.storage.ValueInput`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/Containers.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [网络](network.md)：`net/minecraft/world/Difficulty.java:4` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [进度](advancements.md)：`net/minecraft/world/LockCode.java:4` 导入 `net.minecraft.advancements.predicates.ItemPredicate`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/MenuProvider.java:4` 导入 `net.minecraft.world.inventory.MenuConstructor`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/RandomSequence.java:6` 导入 `net.minecraft.resources.Identifier`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/RandomSequence.java:8` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/RandomSequences.java:12` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/RandomizableContainer.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/RandomizableContainer.java:14` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/RandomizableContainer.java:18` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [声音](sounds.md)：`net/minecraft/world/attribute/AmbientAdditionsSettings.java:6` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/attribute/AmbientParticle.java:6` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/attribute/AttributeType.java:7` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/attribute/AttributeTypes.java:15` 导入 `net.minecraft.world.level.biome.MobSpawnSettings`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/clock/ServerClockManager.java:11` 导入 `net.minecraft.network.protocol.game.ClientboundSetTimePacket`

- 依赖 [服务端](server.md)：`net/minecraft/world/clock/ServerClockManager.java:14` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [数据生成](data.md)：`net/minecraft/world/clock/WorldClocks.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/BadOmenMobEffect.java:5` 导入 `net.minecraft.world.Difficulty`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:14` 导入 `net.minecraft.world.DifficultyInstance`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:26` 导入 `net.minecraft.world.attribute.EnvironmentAttribute`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:11` 导入 `net.minecraft.world.SimpleContainer`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:5` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:19` 导入 `net.minecraft.world.Container`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/ProjectileUtil.java:10` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:25` 导入 `net.minecraft.world.Container`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorStandItem.java:9` 导入 `net.minecraft.world.InteractionResult`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/RecipeManager.java:19` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:13` 导入 `net.minecraft.world.Difficulty`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:25` 导入 `net.minecraft.world.attribute.EnvironmentAttribute`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:13` 导入 `net.minecraft.world.InteractionResult`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:19` 导入 `net.minecraft.world.ContainerHelper`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:28` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:54` 导入 `net.minecraft.world.ticks.SavedTick`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:6` 导入 `net.minecraft.world.attribute.EnvironmentAttributes`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:11` 导入 `net.minecraft.world.RandomizableContainer`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:11` 导入 `net.minecraft.world.RandomizableContainer`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/LavaFluid.java:12` 导入 `net.minecraft.world.attribute.EnvironmentAttributes`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:4` 导入 `net.minecraft.world.Difficulty`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootTable.java:25` 导入 `net.minecraft.world.Container`

- 依赖 [统计](stats.md)：`net/minecraft/world/scores/criteria/ObjectiveCriteria.java:14` 导入 `net.minecraft.stats.StatType`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/ticks/LevelTicks.java:30` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/waypoints/Waypoint.java:7` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/waypoints/Waypoint.java:15` 导入 `net.minecraft.world.entity.ai.attributes.AttributeModifier`

## 排错

重复执行检查成功分支是否截断。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world InteractionResult
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref InteractionResult
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/InteractionResult.java:6"
```

## 包覆盖

- `net.minecraft.world`：25 文件

- `net.minecraft.world.attribute`：24 文件

- `net.minecraft.world.attribute.modifier`：9 文件

- `net.minecraft.world.clock`：11 文件

- `net.minecraft.world.flag`：7 文件

- `net.minecraft.world.food`：6 文件

- `net.minecraft.world.scores`：14 文件

- `net.minecraft.world.scores.criteria`：2 文件

- `net.minecraft.world.ticks`：14 文件

- `net.minecraft.world.timeline`：5 文件

- `net.minecraft.world.waypoints`：9 文件
