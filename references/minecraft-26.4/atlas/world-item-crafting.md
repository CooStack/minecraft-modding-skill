# 配方 · 26.4

[全局地图](index.md)

## 工作流

从配方加载追到输入匹配与结果装配。

## 关键符号（归档行号）

### `net/minecraft/world/item/crafting/RecipeManager.java`

- class `RecipeManager` L27–257

- method `RecipeManager#finalizeRecipeLoading` L62–94

- method `RecipeManager#unpackRecipeInfo` L188–219

- method `RecipeManager#createCheck` L169–186

- method `RecipeManager#getRecipeFor` L174–184

- field `RecipeManager#RECIPE_PROPERTY_SETS` L29–48

- field `RecipeManager#LOGGER` L28–28

### `net/minecraft/world/item/crafting/display/SlotDisplay.java`

- class `SlotDisplay` L37–446

- method `SlotDisplay#applyDemoTransformation` L83–113

- method `SlotDisplay#applyDemoTransformation` L58–81

- method `SlotDisplay.WithAnyPotion#resolve` L390–406

- method `SlotDisplay.AnyFuel#resolve` L135–144

- field `SlotDisplay.SmithingTrimDemoSlotDisplay#STREAM_CODEC` L327–335

- field `SlotDisplay.SmithingTrimDemoSlotDisplay#MAP_CODEC` L319–326

### `net/minecraft/world/item/crafting/ShapedRecipePattern.java`

- class `ShapedRecipePattern` L22–245

- method `ShapedRecipePattern#shrink` L101–134

- method `ShapedRecipePattern#unpack` L68–98

- method `ShapedRecipePattern#matches` L174–192

- method `ShapedRecipePattern#matches` L156–172

- field `ShapedRecipePattern.Data#PATTERN_CODEC` L207–229

- field `ShapedRecipePattern#STREAM_CODEC` L30–38

### `net/minecraft/world/item/crafting/TransmuteRecipe.java`

- class `TransmuteRecipe` L23–225

- method `TransmuteRecipe#matches` L99–141

- method `TransmuteRecipe#assemble` L143–170

- method `TransmuteRecipe#display` L173–191

- method `TransmuteRecipe#TransmuteRecipe` L66–81

- field `TransmuteRecipe#STREAM_CODEC` L42–58

- field `TransmuteRecipe#MAP_CODEC` L30–41

### `net/minecraft/world/item/crafting/FireworkStarRecipe.java`

- class `FireworkStarRecipe` L23–170

- method `FireworkStarRecipe#matches` L86–136

- method `FireworkStarRecipe#assemble` L138–164

- method `FireworkStarRecipe#FireworkStarRecipe` L60–74

- method `FireworkStarRecipe#findShape` L76–84

- field `FireworkStarRecipe#STREAM_CODEC` L37–51

- field `FireworkStarRecipe#MAP_CODEC` L24–36

### `net/minecraft/world/item/crafting/BookCloningRecipe.java`

- class `BookCloningRecipe` L16–149

- method `BookCloningRecipe#matches` L58–91

- method `BookCloningRecipe#assemble` L93–125

- method `BookCloningRecipe#getRemainingItems` L128–143

- method `BookCloningRecipe#BookCloningRecipe` L47–52

- field `BookCloningRecipe#STREAM_CODEC` L30–40

- field `BookCloningRecipe#MAP_CODEC` L21–29

### `net/minecraft/world/item/crafting/CraftingInput.java`

- class `CraftingInput` L8–149

- method `CraftingInput#ofPositioned` L36–84

- method `CraftingInput#CraftingInput` L16–30

- method `CraftingInput#equals` L126–137

- method `CraftingInput#hashCode` L140–144

- field `CraftingInput#EMPTY` L9–9

- field `CraftingInput#width` L10–10

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:26` 导入 `net.minecraft.world.item.crafting.Recipe`

- 被引用 [客户端](client.md)：`net/minecraft/client/ClientRecipeBook.java:18` 导入 `net.minecraft.world.item.crafting.ExtendedRecipeBookCategory`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/toasts/RecipeToast.java:12` 导入 `net.minecraft.world.item.crafting.display.RecipeDisplay`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:98` 导入 `net.minecraft.world.item.crafting.RecipeAccess`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:31` 导入 `net.minecraft.world.item.crafting.Recipe`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:99` 导入 `net.minecraft.world.item.crafting.Recipe`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:87` 导入 `net.minecraft.world.item.crafting.RecipeBookCategories`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:86` 导入 `net.minecraft.world.item.crafting.Recipe`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundPlaceGhostRecipePacket.java:8` 导入 `net.minecraft.world.item.crafting.display.RecipeDisplay`

- 被引用 [基础设施](base.md)：`net/minecraft/recipebook/PlaceRecipeHelper.java:5` 导入 `net.minecraft.world.item.crafting.Recipe`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:61` 导入 `net.minecraft.world.item.crafting.Recipe`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:149` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/RecipeCommand.java:21` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:112` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:20` 导入 `net.minecraft.world.item.crafting.Recipe`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:102` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractCraftingMenu.java:9` 导入 `net.minecraft.world.item.crafting.CraftingRecipe`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/DyeColor.java:15` 导入 `net.minecraft.world.item.crafting.CraftingInput`

- 依赖 [网络](network.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:7` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [物品](world-item.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:10` 导入 `net.minecraft.world.item.Item`

- 依赖 [核心容器](core.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:5` 导入 `net.minecraft.core.NonNullList`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [世界](world-level.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:13` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:14` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 依赖 [进度](advancements.md)：`net/minecraft/world/item/crafting/BookCloningRecipe.java:6` 导入 `net.minecraft.advancements.predicates.MinMaxBounds`

- 依赖 [工具](util.md)：`net/minecraft/world/item/crafting/CookingBookCategory.java:7` 导入 `net.minecraft.util.StringRepresentable`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/item/crafting/CraftingInput.java:5` 导入 `net.minecraft.world.entity.player.StackedItemContents`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/item/crafting/Ingredient.java:11` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [标签](tags.md)：`net/minecraft/world/item/crafting/PotionIngredient.java:11` 导入 `net.minecraft.tags.ItemTags`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/item/crafting/Recipe.java:16` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/item/crafting/RecipeCache.java:7` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/item/crafting/RecipeManager.java:19` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:58` 导入 `net.minecraft.world.item.crafting.RecipeAccess`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/CampfireBlock.java:23` 导入 `net.minecraft.world.item.crafting.CampfireCookingRecipe`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:33` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SmeltItemFunction.java:10` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

## 排错

不匹配先检查配方类型和输入槽位。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-item-crafting RecipeManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref RecipeManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/item/crafting/RecipeManager.java:27"
```

## 包覆盖

- `net.minecraft.world.item.crafting`：56 文件

- `net.minecraft.world.item.crafting.display`：14 文件
