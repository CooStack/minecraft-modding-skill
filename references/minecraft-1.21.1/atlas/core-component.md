# 数据组件 · 1.21.1

[全局地图](index.md)

## 工作流

从组件类型追到默认值与差异应用。

## 关键符号（归档行号）

### `net/minecraft/core/component/DataComponentPatch.java`

- class `DataComponentPatch` L21–296

- method `DataComponentPatch#encode` L83–124

- method `DataComponentPatch#toString` L208–233

- method `DataComponentPatch#decode` L59–81

- method `DataComponentPatch#split` L168–183

- field `DataComponentPatch#STREAM_CODEC` L58–129

- field `DataComponentPatch#CODEC` L23–57

### `net/minecraft/core/component/DataComponents.java`

- class `DataComponents` L55–249

- method `DataComponents#bootstrap` L242–244

- method `DataComponents#register` L246–248

- field `DataComponents#COMMON_ITEM_COMPONENTS` L233–240

- field `DataComponents#BEES` L223–228

### `net/minecraft/core/component/PatchedDataComponentMap.java`

- class `PatchedDataComponentMap` L17–235

- method `PatchedDataComponentMap#iterator` L158–180

- method `PatchedDataComponentMap#keySet` L136–155

- method `PatchedDataComponentMap#isPatchSanitized` L42–56

- method `PatchedDataComponentMap#applyPatch` L101–114

- field `PatchedDataComponentMap#prototype` L18–18

- field `PatchedDataComponentMap#patch` L19–19

### `net/minecraft/core/component/DataComponentMap.java`

- class `DataComponentMap` L22–211

- method `DataComponentMap#makeCodecFromMap` L46–63

- method `DataComponentMap#composite` L65–79

- method `DataComponentMap#filter` L122–135

- method `DataComponentMap.Builder#buildFromMapTrusted` L168–176

- field `DataComponentMap#EMPTY` L23–39

- field `DataComponentMap#CODEC` L40–40

### `net/minecraft/core/component/DataComponentPredicate.java`

- class `DataComponentPredicate` L15–111

- method `DataComponentPredicate#test` L61–70

- method `DataComponentPredicate.Builder#expect` L96–105

- method `DataComponentPredicate#asPatch` L80–88

- method `DataComponentPredicate#equals` L43–49

- field `DataComponentPredicate#CODEC` L16–23

- field `DataComponentPredicate#STREAM_CODEC` L24–26

### `net/minecraft/core/component/DataComponentType.java`

- class `DataComponentType` L16–107

- method `DataComponentType#codecOrThrow` L35–42

- method `DataComponentType.Builder#build` L72–78

- method `DataComponentType.Builder#persistent` L57–60

- method `DataComponentType.Builder#networkSynchronized` L62–65

- field `DataComponentType#PERSISTENT_CODEC` L21–25

- field `DataComponentType#STREAM_CODEC` L18–20

### `net/minecraft/core/component/TypedDataComponent.java`

- class `TypedDataComponent` L10–52

- method `TypedDataComponent#decode` L12–15

- method `TypedDataComponent#encodeCap` L25–28

- method `TypedDataComponent#encodeValue` L43–46

- method `TypedDataComponent#decodeTyped` L17–19

- field `TypedDataComponent#STREAM_CODEC` L11–29

- field `TypedDataComponent#type` L10–10

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/EntityEquipmentPredicate.java:9` 导入 `net.minecraft.core.component.DataComponentPredicate`

- 被引用 [客户端](client.md)：`net/minecraft/client/color/item/ItemColors.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:32` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:22` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ItemFrameRenderer.java:15` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/item/ItemInput.java:12` 导入 `net.minecraft.core.component.DataComponentPatch`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [注册表](core-registries.md)：`net/minecraft/core/component/DataComponentPatch.java:15` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/core/component/DataComponentPatch.java:16` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [资源标识](resources.md)：`net/minecraft/core/component/DataComponentPatch.java:18` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [工具](util.md)：`net/minecraft/core/component/DataComponentPatch.java:19` 导入 `net.minecraft.util.Unit`

- 依赖 [基础设施](base.md)：`net/minecraft/core/component/DataComponentType.java:8` 导入 `net.minecraft.Util`

- 依赖 [核心容器](core.md)：`net/minecraft/core/component/DataComponentType.java:9` 导入 `net.minecraft.core.Registry`

- 依赖 [文本](network-chat.md)：`net/minecraft/core/component/DataComponents.java:9` 导入 `net.minecraft.network.chat.Component`

- 依赖 [游戏规则](world.md)：`net/minecraft/core/component/DataComponents.java:17` 导入 `net.minecraft.world.LockCode`

- 依赖 [物品](world-item.md)：`net/minecraft/core/component/DataComponents.java:19` 导入 `net.minecraft.world.item.AdventureModePredicate`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/core/component/DataComponents.java:50` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 依赖 [世界](world-level.md)：`net/minecraft/core/component/DataComponents.java:53` 导入 `net.minecraft.world.level.saveddata.maps.MapId`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:24` 导入 `net.minecraft.core.component.DataComponentType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaHusbandryAdvancements.java:39` 导入 `net.minecraft.core.component.DataComponentPredicate`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/ReportGameListener.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/HoverEvent.java:22` 导入 `net.minecraft.core.component.DataComponentPatch`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:21` 导入 `net.minecraft.core.component.DataComponentMap`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerEntity.java:14` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:40` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/LockCode.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatTracker.java:7` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityType.java:19` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RangedCrossbowAttackGoal.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:10` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:10` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AnvilMenu.java:8` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BannerItem.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:5` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Spawner.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BeehiveBlock.java:10` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:7` 导入 `net.minecraft.core.component.DataComponentMap`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:5` 导入 `net.minecraft.core.component.DataComponentType`

## 排错

同步缺值核对持久化与网络编解码器。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic core-component DataComponentPatch
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref DataComponentPatch
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/core/component/DataComponentPatch.java:21"
```

## 包覆盖

- `net.minecraft.core.component`：9 文件
