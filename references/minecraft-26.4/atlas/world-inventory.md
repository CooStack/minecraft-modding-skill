# 容器 · 26.4

[全局地图](index.md)

## 工作流

从槽位点击追到快速移动和同步。

## 关键符号（归档行号）

### `net/minecraft/world/inventory/AbstractContainerMenu.java`

- class `AbstractContainerMenu` L38–841

- method `AbstractContainerMenu#doClick` L336–559

- method `AbstractContainerMenu#moveItemStackTo` L652–714

- method `AbstractContainerMenu#sendAllDataToRemote` L159–180

- method `AbstractContainerMenu#transferState` L799–820

- field `AbstractContainerMenu#LOGGER` L39–39

- field `AbstractContainerMenu#SLOT_CLICKED_OUTSIDE` L40–40

### `net/minecraft/world/inventory/AnvilMenu.java`

- class `AnvilMenu` L23–307

- method `AnvilMenu#createResult` L117–273

- method `AnvilMenu#onTake` L74–114

- method `AnvilMenu#setItemName` L279–297

- method `AnvilMenu#createInputSlotDefinitions` L55–61

- field `AnvilMenu#INPUT_SLOT` L24–24

- field `AnvilMenu#ADDITIONAL_SLOT` L25–25

### `net/minecraft/world/inventory/LoomMenu.java`

- class `LoomMenu` L25–305

- method `LoomMenu#quickMoveStack` L211–261

- method `LoomMenu#LoomMenu` L61–109

- method `LoomMenu#slotsChanged` L149–196

- method `LoomMenu#setupResultSlot` L269–288

- field `LoomMenu#inputContainer` L41–48

- field `LoomMenu#outputContainer` L49–55

### `net/minecraft/world/inventory/EnchantmentMenu.java`

- class `EnchantmentMenu` L32–268

- method `EnchantmentMenu#clickMenuButton` L135–185

- method `EnchantmentMenu#slotsChanged` L86–132

- method `EnchantmentMenu#quickMoveStack` L225–267

- method `EnchantmentMenu#EnchantmentMenu` L52–83

- field `EnchantmentMenu#enchantSlots` L34–40

- field `EnchantmentMenu#EMPTY_SLOT_LAPIS_LAZULI` L33–33

### `net/minecraft/world/inventory/GrindstoneMenu.java`

- class `GrindstoneMenu` L22–257

- method `GrindstoneMenu#GrindstoneMenu` L45–107

- method `GrindstoneMenu#quickMoveStack` L212–256

- method `GrindstoneMenu#mergeItems` L141–167

- method `GrindstoneMenu#computeResult` L122–139

- field `GrindstoneMenu#repairSlots` L32–38

- field `GrindstoneMenu#MAX_NAME_LENGTH` L23–23

### `net/minecraft/world/inventory/MerchantMenu.java`

- class `MerchantMenu` L17–240

- method `MerchantMenu#quickMoveStack` L107–146

- method `MerchantMenu#tryMoveItems` L177–203

- method `MerchantMenu#removed` L156–175

- method `MerchantMenu#moveFromInventoryToPaymentSlot` L205–222

- field `MerchantMenu#PAYMENT1_SLOT` L18–18

- field `MerchantMenu#PAYMENT2_SLOT` L19–19

### `net/minecraft/world/inventory/StonecutterMenu.java`

- class `StonecutterMenu` L21–237

- method `StonecutterMenu#quickMoveStack` L181–229

- method `StonecutterMenu#StonecutterMenu` L51–87

- method `StonecutterMenu#setupResultSlot` L147–164

- method `StonecutterMenu#onTake` L63–79

- field `StonecutterMenu#container` L37–44

- field `StonecutterMenu#INPUT_SLOT` L22–22

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/SlotsPredicate.java:9` 导入 `net.minecraft.world.inventory.SlotRange`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/BundleMouseActions.java:8` 导入 `net.minecraft.world.inventory.ContainerInput`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:301` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/LocalPlayer.java:82` 导入 `net.minecraft.world.inventory.ClickAction`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/SlotArgument.java:15` 导入 `net.minecraft.world.inventory.SlotRange`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:79` 导入 `net.minecraft.world.inventory.MenuType`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundOpenScreenPacket.java:11` 导入 `net.minecraft.world.inventory.MenuType`

- 被引用 [基础设施](base.md)：`net/minecraft/recipebook/ServerPlaceRecipe.java:10` 导入 `net.minecraft.world.inventory.RecipeBookMenu`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:161` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:181` 导入 `net.minecraft.world.inventory.AnvilMenu`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBook.java:3` 导入 `net.minecraft.world.inventory.RecipeBookType`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/MenuProvider.java:4` 导入 `net.minecraft.world.inventory.MenuConstructor`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/equine/AbstractHorse.java:66` 导入 `net.minecraft.world.inventory.AbstractMountInventoryMenu`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:91` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [基础设施](base.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:16` 导入 `net.minecraft.CrashReport`

- 依赖 [核心容器](core.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:19` 导入 `net.minecraft.core.NonNullList`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:21` 导入 `net.minecraft.network.HashedStack`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:22` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [工具](util.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:23` 导入 `net.minecraft.util.Mth`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:25` 导入 `net.minecraft.world.Container`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:26` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:28` 导入 `net.minecraft.world.entity.player.Inventory`

- 依赖 [物品](world-item.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:31` 导入 `net.minecraft.world.item.BundleItem`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:33` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:34` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/inventory/AbstractCraftingMenu.java:9` 导入 `net.minecraft.world.item.crafting.CraftingRecipe`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:4` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:5` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:7` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [世界](world-level.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:19` 导入 `net.minecraft.world.level.Level`

- 依赖 [标签](tags.md)：`net/minecraft/world/inventory/AnvilMenu.java:9` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/inventory/AnvilMenu.java:19` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/inventory/BeaconMenu.java:10` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [进度](advancements.md)：`net/minecraft/world/inventory/BrewingStandMenu.java:3` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [声音](sounds.md)：`net/minecraft/world/inventory/CartographyTableMenu.java:4` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/inventory/CraftingMenu.java:5` 导入 `net.minecraft.network.protocol.game.ClientboundContainerSetSlotPacket`

- 依赖 [统计](stats.md)：`net/minecraft/world/inventory/EnchantmentMenu.java:16` 导入 `net.minecraft.stats.Stats`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/inventory/GrindstoneMenu.java:20` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/inventory/PlayerEnderChestContainer.java:9` 导入 `net.minecraft.world.level.storage.ValueInput`

- 依赖 [命令](commands.md)：`net/minecraft/world/inventory/SlotRanges.java:14` 导入 `net.minecraft.commands.ParserUtils`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BundleItem.java:20` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractFurnaceBlock.java:9` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:25` 导入 `net.minecraft.world.inventory.ContainerData`

## 排错

回弹先核对槽位编号与状态序号。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-inventory AbstractContainerMenu
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref AbstractContainerMenu
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/inventory/AbstractContainerMenu.java:38"
```

## 包覆盖

- `net.minecraft.world.inventory`：62 文件

- `net.minecraft.world.inventory.tooltip`：3 文件
