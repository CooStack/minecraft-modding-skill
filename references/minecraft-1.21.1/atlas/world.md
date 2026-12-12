# 游戏规则 · 1.21.1

[全局地图](index.md)

## 工作流

从交互结果追到消费判定和后续操作。

## 关键符号（归档行号）

### `net/minecraft/world/InteractionResult.java`

- class `InteractionResult` L3–26

- method `InteractionResult#consumesAction` L11–13

- method `InteractionResult#shouldSwing` L15–17

- method `InteractionResult#indicateItemUse` L19–21

- method `InteractionResult#sidedSuccess` L23–25

- field `InteractionResult#SUCCESS` L4–4

- field `InteractionResult#SUCCESS_NO_ITEM_USED` L5–5

### `net/minecraft/world/scores/Scoreboard.java`

- class `Scoreboard` L31–383

- method `Scoreboard#getOrCreatePlayerScore` L79–164

- method `Scoreboard#set` L91–113

- method `Scoreboard#removeObjective` L222–241

- method `Scoreboard#addObjective` L46–63

- field `Scoreboard#HIDDEN_SCORE_PREFIX` L32–32

- field `Scoreboard#LOGGER` L33–33

### `net/minecraft/world/ticks/LevelTicks.java`

- class `LevelTicks` L31–290

- method `LevelTicks#sortContainersToTick` L103–127

- method `LevelTicks#copyAreaFrom` L259–279

- method `LevelTicks#drainFromCurrentContainer` L156–173

- method `LevelTicks#clearArea` L237–253

- field `LevelTicks#chunkScheduleUpdater` L42–46

- field `LevelTicks#CONTAINER_DRAIN_ORDER` L32–33

### `net/minecraft/world/SimpleContainer.java`

- class `SimpleContainer` L16–239

- method `SimpleContainer#removeItemType` L67–87

- method `SimpleContainer#addItem` L89–102

- method `SimpleContainer#canAddItem` L104–115

- method `SimpleContainer#createTag` L223–234

- field `SimpleContainer#size` L17–17

- field `SimpleContainer#items` L18–18

### `net/minecraft/world/scores/ScoreboardSaveData.java`

- class `ScoreboardSaveData` L18–216

- method `ScoreboardSaveData#loadTeams` L41–100

- method `ScoreboardSaveData#saveTeams` L148–177

- method `ScoreboardSaveData#saveObjectives` L194–215

- method `ScoreboardSaveData#loadObjectives` L119–137

- field `ScoreboardSaveData#LOGGER` L19–19

- field `ScoreboardSaveData#FILE_ID` L20–20

### `net/minecraft/world/RandomSequences.java`

- class `RandomSequences` L18–193

- method `RandomSequences#load` L80–99

- method `RandomSequences#save` L61–74

- method `RandomSequences.DirtyMarkingRandomSource#equals` L183–191

- method `RandomSequences#factory` L26–30

- field `RandomSequences#LOGGER` L19–19

- field `RandomSequences#worldSeed` L20–20

### `net/minecraft/world/scores/PlayerTeam.java`

- class `PlayerTeam` L15–186

- method `PlayerTeam#packOptions` L159–170

- method `PlayerTeam#getFormattedDisplayName` L52–60

- method `PlayerTeam#getFormattedName` L95–103

- method `PlayerTeam#setDisplayName` L62–69

- field `PlayerTeam#BIT_FRIENDLY_FIRE` L16–16

- field `PlayerTeam#BIT_SEE_INVISIBLES` L17–17

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/gui/screens/RealmsSlotOptionsScreen.java:19` 导入 `net.minecraft.world.Difficulty`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/EntityPredicate.java:25` 导入 `net.minecraft.world.scores.Team`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:226` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:44` 导入 `net.minecraft.world.MenuProvider`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/DrownedModel.java:11` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:30` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/ItemInHandRenderer.java:18` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/LivingEntityRenderer.java:25` 导入 `net.minecraft.world.scores.Team`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandBuildContext.java:8` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [核心容器](core.md)：`net/minecraft/core/HolderLookup.java:13` 导入 `net.minecraft.world.flag.FeatureElement`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:17` 导入 `net.minecraft.world.LockCode`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:58` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/contents/ScoreContents.java:21` 导入 `net.minecraft.world.scores.Objective`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBossEventPacket.java:11` 导入 `net.minecraft.world.BossEvent`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:47` 导入 `net.minecraft.world.flag.FeatureFlags`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/BossBarCommands.java:27` 导入 `net.minecraft.world.BossEvent`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/DemoMode.java:8` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/FeatureFlagsMetadataSection.java:7` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stat.java:11` 导入 `net.minecraft.world.scores.criteria.ObjectiveCriteria`

- 依赖 [基础设施](base.md)：`net/minecraft/world/BossEvent.java:4` 导入 `net.minecraft.ChatFormatting`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/BossEvent.java:5` 导入 `net.minecraft.network.chat.Component`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/CompoundContainer.java:3` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/world/CompoundContainer.java:4` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [核心容器](core.md)：`net/minecraft/world/Container.java:5` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/Container.java:9` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/Container.java:10` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/ContainerHelper.java:7` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/Containers.java:5` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/Containers.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [工具](util.md)：`net/minecraft/world/Difficulty.java:6` 导入 `net.minecraft.util.ByIdMap`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/LockCode.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/MenuProvider.java:4` 导入 `net.minecraft.world.inventory.MenuConstructor`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/RandomSequence.java:7` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/RandomSequence.java:9` 导入 `net.minecraft.world.level.levelgen.RandomSupport`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/RandomSequences.java:13` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [进度](advancements.md)：`net/minecraft/world/RandomizableContainer.java:4` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/RandomizableContainer.java:6` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/RandomizableContainer.java:10` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/RandomizableContainer.java:16` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/RandomizableContainer.java:20` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/BadOmenMobEffect.java:5` 导入 `net.minecraft.world.Difficulty`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:10` 导入 `net.minecraft.world.DifficultyInstance`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/HarvestFarmland.java:12` 导入 `net.minecraft.world.SimpleContainer`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:5` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/targeting/TargetingConditions.java:5` 导入 `net.minecraft.world.Difficulty`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:17` 导入 `net.minecraft.world.Container`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/ProjectileUtil.java:7` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [网络](network.md)：`net/minecraft/world/food/FoodProperties.java:9` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/food/FoodProperties.java:13` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:25` 导入 `net.minecraft.world.Container`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorItem.java:15` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:18` 导入 `net.minecraft.world.InteractionResult`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:8` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:26` 导入 `net.minecraft.world.ContainerHelper`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:32` 导入 `net.minecraft.world.InteractionHand`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:56` 导入 `net.minecraft.world.ticks.SerializableTickContainer`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:10` 导入 `net.minecraft.world.DifficultyInstance`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:10` 导入 `net.minecraft.world.RandomizableContainer`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:11` 导入 `net.minecraft.world.RandomizableContainer`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:7` 导入 `net.minecraft.world.Difficulty`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootTable.java:23` 导入 `net.minecraft.world.Container`

- 依赖 [统计](stats.md)：`net/minecraft/world/scores/criteria/ObjectiveCriteria.java:11` 导入 `net.minecraft.stats.StatType`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/ticks/LevelTicks.java:29` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

## 排错

重复执行检查成功分支是否截断。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world InteractionResult
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref InteractionResult
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/InteractionResult.java:3"
```

## 包覆盖

- `net.minecraft.world`：25 文件

- `net.minecraft.world.flag`：7 文件

- `net.minecraft.world.food`：5 文件

- `net.minecraft.world.scores`：13 文件

- `net.minecraft.world.scores.criteria`：2 文件

- `net.minecraft.world.ticks`：14 文件
