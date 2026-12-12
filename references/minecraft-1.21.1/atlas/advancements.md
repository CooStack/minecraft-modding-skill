# 进度 · 1.21.1

[全局地图](index.md)

## 工作流

从条件触发追到要求组合和奖励。

## 关键符号（归档行号）

### `net/minecraft/advancements/Advancement.java`

- class `Advancement` L28–222

- method `Advancement.Builder#display` L157–172

- method `Advancement.Builder#display` L144–155

- method `Advancement#Advancement` L56–65

- method `Advancement#read` L92–101

- field `Advancement#CODEC` L39–53

- field `Advancement#CRITERIA_CODEC` L37–38

### `net/minecraft/advancements/critereon/EntityPredicate.java`

- class `EntityPredicate` L27–328

- method `EntityPredicate#matches` L90–160

- method `EntityPredicate.Builder#build` L295–313

- method `EntityPredicate#createContext` L162–168

- method `EntityPredicate#wrap` L81–84

- field `EntityPredicate#CODEC` L44–66

- field `EntityPredicate.LocationWrapper#CODEC` L319–326

### `net/minecraft/advancements/critereon/PlayerPredicate.java`

- class `PlayerPredicate` L45–253

- method `PlayerPredicate#matches` L71–126

- method `PlayerPredicate.StatMatcher#createTypedCodec` L234–247

- method `PlayerPredicate.AdvancementCriterionsPredicate#test` L137–146

- method `PlayerPredicate.Builder#setLevel` L185–188

- field `PlayerPredicate#CODEC` L54–68

- field `PlayerPredicate.AdvancementPredicate#CODEC` L159–170

### `net/minecraft/advancements/critereon/EntitySubPredicates.java`

- class `EntitySubPredicates` L40–248

- method `EntitySubPredicates.EntityHolderVariantPredicateType#EntityHolderVariantPredicateType` L175–181

- method `EntitySubPredicates.EntityVariantPredicateType#EntityVariantPredicateType` L218–224

- method `EntitySubPredicates#register` L142–147

- method `EntitySubPredicates.EntityHolderVariantPredicateType#create` L169–173

- field `EntitySubPredicates#MOOSHROOM` L64–70

- field `EntitySubPredicates#VILLAGER` L89–95

### `net/minecraft/advancements/critereon/MinMaxBounds.java`

- class `MinMaxBounds` L16–238

- method `MinMaxBounds#fromReader` L51–87

- method `MinMaxBounds#readNumber` L89–108

- method `MinMaxBounds#createCodec` L34–49

- method `MinMaxBounds#isAllowedInputChat` L110–117

- field `MinMaxBounds#ERROR_EMPTY` L17–17

- field `MinMaxBounds#ERROR_SWAPPED` L18–18

### `net/minecraft/advancements/TreeNodePosition.java`

- class `TreeNodePosition` L7–225

- method `TreeNodePosition#apportion` L136–184

- method `TreeNodePosition#firstWalk` L57–81

- method `TreeNodePosition#TreeNodePosition` L24–41

- method `TreeNodePosition#run` L211–224

- field `TreeNodePosition#node` L8–8

- field `TreeNodePosition#parent` L10–10

### `net/minecraft/advancements/critereon/StatePropertiesPredicate.java`

- class `StatePropertiesPredicate` L23–200

- method `StatePropertiesPredicate.RangedMatcher#match` L152–169

- method `StatePropertiesPredicate#checkState` L58–67

- method `StatePropertiesPredicate#matches` L40–48

- method `StatePropertiesPredicate.ExactMatcher#match` L108–112

- field `StatePropertiesPredicate.ValueMatcher#CODEC` L173–184

- field `StatePropertiesPredicate.ValueMatcher#STREAM_CODEC` L185–196

## 跨模块关系（静态导入证据）

- 依赖 [基础设施](base.md)：`net/minecraft/advancements/Advancement.java:12` 导入 `net.minecraft.ChatFormatting`

- 依赖 [核心容器](core.md)：`net/minecraft/advancements/Advancement.java:14` 导入 `net.minecraft.core.HolderGetter`

- 依赖 [网络](network.md)：`net/minecraft/advancements/Advancement.java:15` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [文本](network-chat.md)：`net/minecraft/advancements/Advancement.java:17` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/advancements/Advancement.java:23` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [工具](util.md)：`net/minecraft/advancements/Advancement.java:24` 导入 `net.minecraft.util.ProblemReporter`

- 依赖 [物品](world-item.md)：`net/minecraft/advancements/Advancement.java:25` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界](world-level.md)：`net/minecraft/advancements/Advancement.java:26` 导入 `net.minecraft.world.level.ItemLike`

- 依赖 [命令](commands.md)：`net/minecraft/advancements/AdvancementRewards.java:9` 导入 `net.minecraft.commands.CacheableFunction`

- 依赖 [注册表](core-registries.md)：`net/minecraft/advancements/AdvancementRewards.java:12` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [服务端](server.md)：`net/minecraft/advancements/AdvancementRewards.java:15` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/advancements/AdvancementRewards.java:16` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [声音](sounds.md)：`net/minecraft/advancements/AdvancementRewards.java:17` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [实体](world-entity.md)：`net/minecraft/advancements/AdvancementRewards.java:19` 导入 `net.minecraft.world.entity.item.ItemEntity`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/advancements/AdvancementRewards.java:21` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/advancements/critereon/AnyBlockInteractionTrigger.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [方块](world-level-block.md)：`net/minecraft/advancements/critereon/BeeNestDestroyedTrigger.java:13` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/advancements/critereon/BlockPredicate.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [标签](tags.md)：`net/minecraft/advancements/critereon/BlockPredicate.java:19` 导入 `net.minecraft.tags.TagKey`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/advancements/critereon/BlockPredicate.java:22` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/advancements/critereon/DamagePredicate.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [物理](world-phys.md)：`net/minecraft/advancements/critereon/DamageSourcePredicate.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [数据组件](core-component.md)：`net/minecraft/advancements/critereon/EntityEquipmentPredicate.java:9` 导入 `net.minecraft.core.component.DataComponentPredicate`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/advancements/critereon/EntityFlagsPredicate.java:9` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [游戏规则](world.md)：`net/minecraft/advancements/critereon/EntityPredicate.java:25` 导入 `net.minecraft.world.scores.Team`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/advancements/critereon/FishingHookPredicate.java:11` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/advancements/critereon/FluidPredicate.java:12` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/advancements/critereon/ItemAttributeModifiersPredicate.java:15` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/advancements/critereon/LocationPredicate.java:15` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/advancements/critereon/LocationPredicate.java:17` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/advancements/critereon/MobEffectsPredicate.java:12` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [统计](stats.md)：`net/minecraft/advancements/critereon/PlayerPredicate.java:33` 导入 `net.minecraft.stats.RecipeBook`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/advancements/critereon/RecipeUnlockedTrigger.java:11` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [容器](world-inventory.md)：`net/minecraft/advancements/critereon/SlotsPredicate.java:9` 导入 `net.minecraft.world.inventory.SlotRange`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/toasts/AdvancementToast.java:4` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:9` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [客户端](client.md)：`net/minecraft/client/telemetry/WorldSessionTelemetryManager.java:6` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/RangeArgument.java:9` 导入 `net.minecraft.advancements.critereon.MinMaxBounds`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:10` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/AdvancementProvider.java:10` 导入 `net.minecraft.advancements.Advancement`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/contents/EntityDataSource.java:12` 导入 `net.minecraft.advancements.critereon.NbtPredicate`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAdvancementsPacket.java:8` 导入 `net.minecraft.advancements.AdvancementHolder`

- 被引用 [服务端](server.md)：`net/minecraft/server/PlayerAdvancements.java:28` 导入 `net.minecraft.advancements.Advancement`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:14` 导入 `net.minecraft.advancements.Advancement`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:21` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:11` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:4` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:32` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/GoAndGiveItemsToTarget.java:7` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:18` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:8` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/BrewingStandMenu.java:4` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:12` 导入 `net.minecraft.advancements.critereon.BlockPredicate`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BeehiveBlock.java:7` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:11` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/dimension/end/EndDragonFight.java:21` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/FilteredFunction.java:7` 导入 `net.minecraft.advancements.critereon.ItemPredicate`

## 排错

未解锁检查条件分组与监听注册。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic advancements Advancement
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Advancement
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/advancements/Advancement.java:28"
```

## 包覆盖

- `net.minecraft.advancements`：16 文件

- `net.minecraft.advancements.critereon`：95 文件
