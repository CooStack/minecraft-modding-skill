# 容器 · 1.21.1

[全局地图](index.md)

## 工作流

从槽位点击追到快速移动和同步。

## 关键符号（归档行号）

### `net/minecraft/world/inventory/AbstractContainerMenu.java`

- class `AbstractContainerMenu` L36–778

- method `AbstractContainerMenu#doClick` L300–511

- method `AbstractContainerMenu#moveItemStackTo` L594–656

- method `AbstractContainerMenu#broadcastChanges` L167–186

- method `AbstractContainerMenu#sendAllDataToRemote` L134–151

- field `AbstractContainerMenu#LOGGER` L37–37

- field `AbstractContainerMenu#SLOT_CLICKED_OUTSIDE` L38–38

### `net/minecraft/world/inventory/LoomMenu.java`

- class `LoomMenu` L27–309

- method `LoomMenu#LoomMenu` L64–122

- method `LoomMenu#quickMoveStack` L217–267

- method `LoomMenu#slotsChanged` L155–202

- method `LoomMenu#setupResultSlot` L275–292

- field `LoomMenu#inputContainer` L44–51

- field `LoomMenu#outputContainer` L52–58

### `net/minecraft/world/inventory/AnvilMenu.java`

- class `AnvilMenu` L25–301

- method `AnvilMenu#createResult` L114–266

- method `AnvilMenu#onTake` L77–111

- method `AnvilMenu#setItemName` L272–290

- method `AnvilMenu#createInputSlotDefinitions` L58–64

- field `AnvilMenu#INPUT_SLOT` L26–26

- field `AnvilMenu#ADDITIONAL_SLOT` L27–27

### `net/minecraft/world/inventory/EnchantmentMenu.java`

- class `EnchantmentMenu` L34–281

- method `EnchantmentMenu#clickMenuButton` L147–200

- method `EnchantmentMenu#slotsChanged` L98–144

- method `EnchantmentMenu#quickMoveStack` L238–280

- method `EnchantmentMenu#EnchantmentMenu` L54–95

- field `EnchantmentMenu#enchantSlots` L36–42

- field `EnchantmentMenu#EMPTY_SLOT_LAPIS_LAZULI` L35–35

### `net/minecraft/world/inventory/GrindstoneMenu.java`

- class `GrindstoneMenu` L23–265

- method `GrindstoneMenu#GrindstoneMenu` L46–117

- method `GrindstoneMenu#quickMoveStack` L220–264

- method `GrindstoneMenu#mergeItems` L149–175

- method `GrindstoneMenu#removeNonCursesFrom` L190–206

- field `GrindstoneMenu#repairSlots` L33–39

- field `GrindstoneMenu#MAX_NAME_LENGTH` L24–24

### `net/minecraft/world/inventory/StonecutterMenu.java`

- class `StonecutterMenu` L21–241

- method `StonecutterMenu#StonecutterMenu` L52–98

- method `StonecutterMenu#quickMoveStack` L189–233

- method `StonecutterMenu#onTake` L64–80

- method `StonecutterMenu#setupResultSlot` L157–172

- field `StonecutterMenu#container` L38–45

- field `StonecutterMenu#slotUpdateListener` L36–37

### `net/minecraft/world/inventory/MerchantMenu.java`

- class `MerchantMenu` L16–239

- method `MerchantMenu#quickMoveStack` L110–149

- method `MerchantMenu#tryMoveItems` L181–207

- method `MerchantMenu#removed` L160–179

- method `MerchantMenu#MerchantMenu` L38–55

- field `MerchantMenu#PAYMENT1_SLOT` L17–17

- field `MerchantMenu#PAYMENT2_SLOT` L18–18

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/SlotsPredicate.java:9` 导入 `net.minecraft.world.inventory.SlotRange`

- 被引用 [客户端](client.md)：`net/minecraft/client/RecipeBookCategories.java:7` 导入 `net.minecraft.world.inventory.RecipeBookType`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphics.java:49` 导入 `net.minecraft.world.inventory.tooltip.TooltipComponent`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:273` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/TextureAtlas.java:21` 导入 `net.minecraft.world.inventory.InventoryMenu`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/SlotArgument.java:17` 导入 `net.minecraft.world.inventory.SlotRange`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:54` 导入 `net.minecraft.world.inventory.MenuType`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundOpenScreenPacket.java:11` 导入 `net.minecraft.world.inventory.MenuType`

- 被引用 [基础设施](base.md)：`net/minecraft/recipebook/ServerPlaceRecipe.java:12` 导入 `net.minecraft.world.inventory.RecipeBookMenu`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ExecuteCommand.java:102` 导入 `net.minecraft.world.inventory.SlotRange`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:124` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:152` 导入 `net.minecraft.world.inventory.AnvilMenu`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBook.java:7` 导入 `net.minecraft.world.inventory.RecipeBookMenu`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/MenuProvider.java:4` 导入 `net.minecraft.world.inventory.MenuConstructor`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:84` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/vehicle/AbstractMinecartContainer.java:16` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [基础设施](base.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:17` 导入 `net.minecraft.CrashReport`

- 依赖 [核心容器](core.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:20` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:22` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:23` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [工具](util.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:24` 导入 `net.minecraft.util.Mth`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:25` 导入 `net.minecraft.world.Container`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:26` 导入 `net.minecraft.world.entity.SlotAccess`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:27` 导入 `net.minecraft.world.entity.player.Inventory`

- 依赖 [物品](world-item.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:30` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界](world-level.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:31` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:32` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:33` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:10` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/inventory/AnvilMenu.java:8` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/inventory/AnvilMenu.java:9` 导入 `net.minecraft.network.chat.Component`

- 依赖 [标签](tags.md)：`net/minecraft/world/inventory/AnvilMenu.java:10` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/inventory/AnvilMenu.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/inventory/ArmorSlot.java:5` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/inventory/BeaconMenu.java:10` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [进度](advancements.md)：`net/minecraft/world/inventory/BrewingStandMenu.java:4` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [声音](sounds.md)：`net/minecraft/world/inventory/CartographyTableMenu.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/inventory/CraftingMenu.java:6` 导入 `net.minecraft.network.protocol.game.ClientboundContainerSetSlotPacket`

- 依赖 [统计](stats.md)：`net/minecraft/world/inventory/EnchantmentMenu.java:18` 导入 `net.minecraft.stats.Stats`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/inventory/GrindstoneMenu.java:21` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/inventory/PlayerEnderChestContainer.java:5` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BundleItem.java:18` 导入 `net.minecraft.world.inventory.ClickAction`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractFurnaceBlock.java:11` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:31` 导入 `net.minecraft.world.inventory.ContainerData`

## 排错

回弹先核对槽位编号与状态序号。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-inventory AbstractContainerMenu
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref AbstractContainerMenu
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/inventory/AbstractContainerMenu.java:36"
```

## 包覆盖

- `net.minecraft.world.inventory`：57 文件

- `net.minecraft.world.inventory.tooltip`：3 文件
