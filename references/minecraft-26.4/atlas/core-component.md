# 数据组件 · 26.4

[全局地图](index.md)

## 工作流

从组件类型追到默认值与差异应用。

## 关键符号（归档行号）

### `net/minecraft/core/component/DataComponentPatch.java`

- class `DataComponentPatch` L22–319

- method `DataComponentPatch#createStreamCodec` L70–147

- method `DataComponentPatch#encode` L96–141

- method `DataComponentPatch#toString` L218–245

- method `DataComponentPatch#decode` L72–94

- field `DataComponentPatch#CODEC` L24–51

- field `DataComponentPatch.PatchKey#CODEC` L286–309

### `net/minecraft/core/component/DataComponents.java`

- class `DataComponents` L115–478

- method `DataComponents#register` L475–477

- field `DataComponents#COMMON_ITEM_COMPONENTS` L461–473

- field `DataComponents#PROVIDES_BANNER_PATTERNS` L301–306

### `net/minecraft/core/component/BlockTransformer.java`

- class `BlockTransformer` L44–385

- method `BlockTransformer#transformBlock` L51–123

- method `BlockTransformer.BlockTransformData.Builder#build` L263–276

- method `BlockTransformer#playerHasBlockingItemUseIntent` L125–131

- method `BlockTransformer.DropStrategy#DropStrategy` L292–296

- field `BlockTransformer.BlockTransformData#STREAM_CODEC` L166–188

- field `BlockTransformer.BlockTransformData#CODEC` L145–165

### `net/minecraft/core/component/PatchedDataComponentMap.java`

- class `PatchedDataComponentMap` L17–248

- method `PatchedDataComponentMap#iterator` L172–195

- method `PatchedDataComponentMap#keySet` L150–169

- method `PatchedDataComponentMap#isPatchSanitized` L42–59

- method `PatchedDataComponentMap#size` L198–212

- field `PatchedDataComponentMap#prototype` L18–18

- field `PatchedDataComponentMap#patch` L19–19

### `net/minecraft/core/component/DataComponentMap.java`

- class `DataComponentMap` L23–202

- method `DataComponentMap#makeCodecFromMap` L46–63

- method `DataComponentMap#composite` L65–78

- method `DataComponentMap#filter` L107–119

- method `DataComponentMap.Builder#buildFromMapTrusted` L160–168

- field `DataComponentMap#EMPTY` L24–39

- field `DataComponentMap#CODEC` L40–40

### `net/minecraft/core/component/DataComponentInitializers.java`

- class `DataComponentInitializers` L16–148

- method `DataComponentInitializers#createInitializerForRegistry` L63–99

- method `DataComponentInitializers#runInitializers` L23–32

- method `DataComponentInitializers#addBuilder` L42–51

- method `DataComponentInitializers#build` L53–61

- field `DataComponentInitializers#initializers` L17–17

- field `DataComponentInitializers.BakedEntry#element` L101–101

### `net/minecraft/core/component/predicates/DataComponentPredicate.java`

- class `DataComponentPredicate` L18–132

- method `DataComponentPredicate.Single#wrapCodec` L66–73

- method `DataComponentPredicate.TypeBase#TypeBase` L110–115

- method `DataComponentPredicate.AnyValueType#AnyValueType` L41–44

- method `DataComponentPredicate#singleCodec` L32–34

- field `DataComponentPredicate#STREAM_CODEC` L24–30

- field `DataComponentPredicate.Type#CODEC` L81–84

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/DataComponentMatchers.java:8` 导入 `net.minecraft.core.component.DataComponentExactPredicate`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:178` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:56` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/effects/SpearAnimations.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:79` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:15` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/CopperGolemRenderer.java:15` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/item/ItemInput.java:8` 导入 `net.minecraft.core.component.DataComponentPatch`

- 被引用 [核心容器](core.md)：`net/minecraft/core/Holder.java:11` 导入 `net.minecraft.core.component.DataComponentMap`

- 依赖 [进度](advancements.md)：`net/minecraft/core/component/BlockTransformer.java:8` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [核心容器](core.md)：`net/minecraft/core/component/BlockTransformer.java:9` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/core/component/BlockTransformer.java:12` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [网络](network.md)：`net/minecraft/core/component/BlockTransformer.java:14` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [资源标识](resources.md)：`net/minecraft/core/component/BlockTransformer.java:17` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/core/component/BlockTransformer.java:18` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/core/component/BlockTransformer.java:20` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [工具](util.md)：`net/minecraft/core/component/BlockTransformer.java:22` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [游戏规则](world.md)：`net/minecraft/core/component/BlockTransformer.java:24` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [实体](world-entity.md)：`net/minecraft/core/component/BlockTransformer.java:26` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/core/component/BlockTransformer.java:27` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/core/component/BlockTransformer.java:28` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界](world-level.md)：`net/minecraft/core/component/BlockTransformer.java:30` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块](world-level-block.md)：`net/minecraft/core/component/BlockTransformer.java:31` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/core/component/BlockTransformer.java:35` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/core/component/BlockTransformer.java:38` 导入 `net.minecraft.world.level.levelgen.blockpredicates.BlockPredicate`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/core/component/BlockTransformer.java:39` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/core/component/BlockTransformer.java:41` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [文本](network-chat.md)：`net/minecraft/core/component/DataComponents.java:13` 导入 `net.minecraft.network.chat.Component`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/core/component/DataComponents.java:24` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/core/component/DataComponents.java:99` 导入 `net.minecraft.world.item.crafting.Recipe`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/core/component/DataComponents.java:106` 导入 `net.minecraft.world.level.block.entity.BannerPattern`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/core/component/predicates/AttributeModifiersPredicate.java:17` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/core/component/predicates/PotionsPredicate.java:18` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [服务端](server.md)：`net/minecraft/core/component/predicates/WritableBookPredicate.java:11` 导入 `net.minecraft.server.network.Filterable`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:16` 导入 `net.minecraft.core.component.DataComponentInitializers`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DispenseBehaviors.java:5` 导入 `net.minecraft.core.component.BlockTransformer`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:23` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [网络](network.md)：`net/minecraft/network/HashedPatchMap.java:9` 导入 `net.minecraft.core.component.DataComponentPatch`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:32` 导入 `net.minecraft.core.component.BlockTransformer`

- 被引用 [服务端](server.md)：`net/minecraft/server/ReloadableServerResources.java:12` 导入 `net.minecraft.core.component.DataComponentInitializers`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:24` 导入 `net.minecraft.core.component.DataComponentMap`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerEntity.java:12` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatTracker.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:7` 导入 `net.minecraft.core.component.DataComponentGetter`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:7` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RangedCrossbowAttackGoal.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:13` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FireworkRocketEntity.java:7` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AirItem.java:3` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BeehiveBlock.java:8` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:13` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/saveddata/maps/MapId.java:7` 导入 `net.minecraft.core.component.DataComponentGetter`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:6` 导入 `net.minecraft.core.component.DataComponentType`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/waypoints/Waypoint.java:7` 导入 `net.minecraft.core.component.DataComponents`

## 排错

同步缺值核对持久化与网络编解码器。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic core-component DataComponentPatch
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref DataComponentPatch
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/core/component/DataComponentPatch.java:22"
```

## 包覆盖

- `net.minecraft.core.component`：14 文件

- `net.minecraft.core.component.predicates`：18 文件
