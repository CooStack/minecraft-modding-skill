# 进度 · 26.4

[全局地图](index.md)

## 工作流

从条件触发追到要求组合和奖励。

## 关键符号（归档行号）

### `net/minecraft/advancements/Advancement.java`

- class `Advancement` L26–242

- method `Advancement#validate` L77–91

- method `Advancement.Builder#rootDisplay` L144–157

- method `Advancement.Builder#rootDisplay` L159–170

- method `Advancement.Builder#display` L172–182

- field `Advancement#CODEC` L37–51

- field `Advancement#STREAM_CODEC` L52–64

### `net/minecraft/advancements/predicates/MinMaxBounds.java`

- class `MinMaxBounds` L22–324

- method `MinMaxBounds.Bounds#fromNumberReader` L144–173

- method `MinMaxBounds.Bounds#createStreamCodec` L122–142

- method `MinMaxBounds.Bounds#readNumber` L175–194

- method `MinMaxBounds.Doubles#fromReader` L244–255

- field `MinMaxBounds.Doubles#CODEC` L208–210

- field `MinMaxBounds.Ints#CODEC` L275–277

### `net/minecraft/advancements/predicates/entity/PlayerPredicate.java`

- class `PlayerPredicate` L49–274

- method `PlayerPredicate#matches` L77–142

- method `PlayerPredicate.AdvancementCriterionsPredicate#test` L148–160

- method `PlayerPredicate.StatMatcher#createTypedCodec` L260–268

- method `PlayerPredicate.Builder#setLevel` L201–204

- field `PlayerPredicate#CODEC` L60–74

- field `PlayerPredicate.AdvancementPredicate#CODEC` L173–184

### `net/minecraft/advancements/predicates/entity/EntityPredicate.java`

- class `EntityPredicate` L38–272

- method `EntityPredicate#combine` L115–134

- method `EntityPredicate.Builder#components` L224–234

- method `EntityPredicate#createContext` L92–98

- method `EntityPredicate#EntityPredicate` L63–66

- field `EntityPredicate#PREDICATE_TYPE_ORDER` L43–59

- field `EntityPredicate#MAP_CODEC` L39–41

### `net/minecraft/advancements/TreeNodePosition.java`

- class `TreeNodePosition` L7–223

- method `TreeNodePosition#apportion` L136–182

- method `TreeNodePosition#firstWalk` L59–83

- method `TreeNodePosition#TreeNodePosition` L21–44

- method `TreeNodePosition#run` L209–222

- field `TreeNodePosition#node` L8–8

- field `TreeNodePosition#parent` L9–9

### `net/minecraft/advancements/predicates/StatePropertiesPredicate.java`

- class `StatePropertiesPredicate` L20–198

- method `StatePropertiesPredicate.RangedMatcher#match` L150–167

- method `StatePropertiesPredicate#checkState` L56–65

- method `StatePropertiesPredicate#matches` L38–46

- method `StatePropertiesPredicate.ExactMatcher#match` L106–110

- field `StatePropertiesPredicate.ValueMatcher#CODEC` L171–182

- field `StatePropertiesPredicate.ValueMatcher#STREAM_CODEC` L183–194

### `net/minecraft/advancements/predicates/LocationPredicate.java`

- class `LocationPredicate` L18–190

- method `LocationPredicate#matches` L44–76

- method `LocationPredicate.Builder#setX` L111–114

- method `LocationPredicate.Builder#setY` L116–119

- method `LocationPredicate.Builder#setZ` L121–124

- field `LocationPredicate#CODEC` L29–42

- field `LocationPredicate.PositionPredicate#CODEC` L173–180

## 跨模块关系（静态导入证据）

- 依赖 [基础设施](base.md)：`net/minecraft/advancements/Advancement.java:9` 导入 `net.minecraft.ChatFormatting`

- 依赖 [核心容器](core.md)：`net/minecraft/advancements/Advancement.java:11` 导入 `net.minecraft.core.ClientAsset`

- 依赖 [数据生成](data.md)：`net/minecraft/advancements/Advancement.java:12` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [网络](network.md)：`net/minecraft/advancements/Advancement.java:13` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [文本](network-chat.md)：`net/minecraft/advancements/Advancement.java:14` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/advancements/Advancement.java:20` 导入 `net.minecraft.resources.Identifier`

- 依赖 [工具](util.md)：`net/minecraft/advancements/Advancement.java:21` 导入 `net.minecraft.util.ProblemReporter`

- 依赖 [物品](world-item.md)：`net/minecraft/advancements/Advancement.java:22` 导入 `net.minecraft.world.item.Item`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/advancements/Advancement.java:24` 导入 `net.minecraft.world.level.storage.loot.ValidationContextSource`

- 依赖 [注册表](core-registries.md)：`net/minecraft/advancements/AdvancementHolder.java:4` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [命令](commands.md)：`net/minecraft/advancements/AdvancementRewards.java:9` 导入 `net.minecraft.commands.CacheableFunction`

- 依赖 [服务端](server.md)：`net/minecraft/advancements/AdvancementRewards.java:16` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/advancements/AdvancementRewards.java:18` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/advancements/AdvancementRewards.java:21` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [实体](world-entity.md)：`net/minecraft/advancements/AdvancementRewards.java:24` 导入 `net.minecraft.world.entity.item.ItemEntity`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/advancements/AdvancementRewards.java:26` 导入 `net.minecraft.world.item.crafting.Recipe`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [标签](tags.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:19` 导入 `net.minecraft.tags.TagKey`

- 依赖 [世界](world-level.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:20` 导入 `net.minecraft.world.level.LevelReader`

- 依赖 [方块](world-level-block.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:21` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:22` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:23` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/advancements/predicates/DamagePredicate.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [物理](world-phys.md)：`net/minecraft/advancements/predicates/DamageSourcePredicate.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [数据组件](core-component.md)：`net/minecraft/advancements/predicates/DataComponentMatchers.java:8` 导入 `net.minecraft.core.component.DataComponentExactPredicate`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/advancements/predicates/FluidPredicate.java:11` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [游戏规则](world.md)：`net/minecraft/advancements/predicates/FoodPredicate.java:5` 导入 `net.minecraft.world.food.FoodData`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/advancements/predicates/InputPredicate.java:6` 导入 `net.minecraft.world.entity.player.Input`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/advancements/predicates/LocationPredicate.java:14` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/advancements/predicates/LocationPredicate.java:16` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/advancements/predicates/MobEffectsPredicate.java:15` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/advancements/predicates/NbtPredicate.java:19` 导入 `net.minecraft.world.level.storage.TagValueOutput`

- 依赖 [容器](world-inventory.md)：`net/minecraft/advancements/predicates/SlotsPredicate.java:9` 导入 `net.minecraft.world.inventory.SlotRange`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/advancements/predicates/entity/FishingHookPredicate.java:8` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 依赖 [统计](stats.md)：`net/minecraft/advancements/predicates/entity/PlayerPredicate.java:35` 导入 `net.minecraft.stats.ServerRecipeBook`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/toasts/AdvancementToast.java:5` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:9` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [客户端](client.md)：`net/minecraft/client/telemetry/WorldSessionTelemetryManager.java:5` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/DoubleArgument.java:9` 导入 `net.minecraft.advancements.predicates.MinMaxBounds`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:8` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:6` 导入 `net.minecraft.advancements.predicates.entity.EntitySubPredicate`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/AdvancementProvider.java:4` 导入 `net.minecraft.advancements.Advancement`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/contents/data/EntityDataSource.java:8` 导入 `net.minecraft.advancements.predicates.NbtPredicate`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAdvancementsPacket.java:8` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:26` 导入 `net.minecraft.advancements.Advancement`

- 被引用 [服务端](server.md)：`net/minecraft/server/PlayerAdvancements.java:27` 导入 `net.minecraft.advancements.Advancement`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:15` 导入 `net.minecraft.advancements.Advancement`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:31` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:14` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/LockCode.java:4` 导入 `net.minecraft.advancements.predicates.ItemPredicate`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Bucketable.java:4` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:6` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/BrewingStandMenu.java:3` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:9` 导入 `net.minecraft.advancements.predicates.BlockPredicate`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BookCloningRecipe.java:6` 导入 `net.minecraft.advancements.predicates.MinMaxBounds`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BeehiveBlock.java:5` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:10` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/dimension/end/EnderDragonFight.java:19` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/blockpredicates/BlockPredicate.java:6` 导入 `net.minecraft.advancements.predicates.StatePropertiesPredicate`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/FilteredFunction.java:6` 导入 `net.minecraft.advancements.predicates.ItemPredicate`

## 排错

未解锁检查条件分组与监听注册。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic advancements Advancement
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Advancement
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/advancements/Advancement.java:26"
```

## 包覆盖

- `net.minecraft.advancements`：13 文件

- `net.minecraft.advancements.predicates`：24 文件

- `net.minecraft.advancements.predicates.entity`：29 文件

- `net.minecraft.advancements.triggers`：49 文件
