# 配方 · 1.21.1

[全局地图](index.md)

## 工作流

从配方加载追到输入匹配与结果装配。

## 关键符号（归档行号）

### `net/minecraft/world/item/crafting/RecipeManager.java`

- class `RecipeManager` L36–197

- method `RecipeManager#apply` L49–71

- method `RecipeManager#createCheck` L174–192

- method `RecipeManager#getRemainingItemsFor` L116–129

- method `RecipeManager#replaceRecipes` L159–172

- field `RecipeManager#GSON` L37–37

- field `RecipeManager#LOGGER` L38–38

### `net/minecraft/world/item/crafting/ShapedRecipePattern.java`

- class `ShapedRecipePattern` L22–252

- method `ShapedRecipePattern#shrink` L93–126

- method `ShapedRecipePattern#unpack` L65–90

- method `ShapedRecipePattern#matches` L166–184

- method `ShapedRecipePattern#matches` L148–164

- field `ShapedRecipePattern.Data#PATTERN_CODEC` L216–236

- field `ShapedRecipePattern.Data#SYMBOL_CODEC` L237–243

### `net/minecraft/world/item/crafting/Ingredient.java`

- class `Ingredient` L30–202

- method `Ingredient#codec` L123–144

- method `Ingredient#test` L58–72

- method `Ingredient#getStackingIds` L74–87

- method `Ingredient.TagValue#getItems` L177–185

- field `Ingredient.Value#CODEC` L189–198

- field `Ingredient.ItemValue#CODEC` L147–150

### `net/minecraft/world/item/crafting/CraftingInput.java`

- class `CraftingInput` L8–147

- method `CraftingInput#ofPositioned` L36–82

- method `CraftingInput#CraftingInput` L16–30

- method `CraftingInput#equals` L124–135

- method `CraftingInput#hashCode` L138–142

- field `CraftingInput#EMPTY` L9–9

- field `CraftingInput#width` L10–10

### `net/minecraft/world/item/crafting/FireworkStarRecipe.java`

- class `FireworkStarRecipe` L18–138

- method `FireworkStarRecipe#matches` L51–96

- method `FireworkStarRecipe#assemble` L98–122

- method `FireworkStarRecipe#FireworkStarRecipe` L47–49

- method `FireworkStarRecipe#canCraftInDimensions` L125–127

- field `FireworkStarRecipe#SHAPE_INGREDIENT` L19–30

- field `FireworkStarRecipe#SHAPE_BY_ITEM` L33–44

### `net/minecraft/world/item/crafting/ShapelessRecipe.java`

- class `ShapelessRecipe` L16–135

- method `ShapelessRecipe.Serializer#toNetwork` L123–133

- method `ShapelessRecipe#matches` L54–62

- method `ShapelessRecipe.Serializer#fromNetwork` L113–121

- method `ShapelessRecipe#ShapelessRecipe` L22–27

- field `ShapelessRecipe.Serializer#CODEC` L74–98

- field `ShapelessRecipe.Serializer#STREAM_CODEC` L99–101

### `net/minecraft/world/item/crafting/ShapedRecipe.java`

- class `ShapedRecipe` L14–132

- method `ShapedRecipe.Serializer#fromNetwork` L115–122

- method `ShapedRecipe#ShapedRecipe` L21–27

- method `ShapedRecipe.Serializer#toNetwork` L124–130

- method `ShapedRecipe#isIncomplete` L85–88

- field `ShapedRecipe.Serializer#CODEC` L91–100

- field `ShapedRecipe.Serializer#STREAM_CODEC` L101–103

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/RecipeUnlockedTrigger.java:11` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [客户端](client.md)：`net/minecraft/client/ClientRecipeBook.java:18` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/toasts/RecipeToast.java:9` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:60` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceLocationArgument.java:14` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:65` 导入 `net.minecraft.world.item.crafting.RecipeSerializer`

- 被引用 [数据生成](data.md)：`net/minecraft/data/recipes/RecipeBuilder.java:8` 导入 `net.minecraft.world.item.crafting.CraftingBookCategory`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundPlaceGhostRecipePacket.java:8` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [基础设施](base.md)：`net/minecraft/recipebook/PlaceRecipe.java:5` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:135` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/RecipeCommand.java:16` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:109` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBook.java:9` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/Sheep.java:52` 导入 `net.minecraft.world.item.crafting.CraftingInput`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:94` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:10` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorMaterial.java:11` 导入 `net.minecraft.world.item.crafting.Ingredient`

- 依赖 [核心容器](core.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:3` 导入 `net.minecraft.core.HolderLookup`

- 依赖 [物品](world-item.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:5` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界](world-level.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:6` 导入 `net.minecraft.world.level.Level`

- 依赖 [标签](tags.md)：`net/minecraft/world/item/crafting/ArmorDyeRecipe.java:6` 导入 `net.minecraft.tags.ItemTags`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:5` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/item/crafting/BannerDuplicateRecipe.java:11` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/item/crafting/BlastingRecipe.java:4` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [工具](util.md)：`net/minecraft/world/item/crafting/CookingBookCategory.java:3` 导入 `net.minecraft.util.StringRepresentable`

- 依赖 [网络](network.md)：`net/minecraft/world/item/crafting/CraftingBookCategory.java:6` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/item/crafting/CraftingInput.java:5` 导入 `net.minecraft.world.entity.player.StackedContents`

- 依赖 [基础设施](base.md)：`net/minecraft/world/item/crafting/FireworkStarRecipe.java:8` 导入 `net.minecraft.Util`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/item/crafting/Ingredient.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/item/crafting/RecipeHolder.java:5` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [资源包](server-packs.md)：`net/minecraft/world/item/crafting/RecipeManager.java:29` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:48` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/CampfireBlock.java:27` 导入 `net.minecraft.world.item.crafting.CampfireCookingRecipe`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:37` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SmeltItemFunction.java:10` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

## 排错

不匹配先检查配方类型和输入槽位。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-item-crafting RecipeManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref RecipeManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/item/crafting/RecipeManager.java:36"
```

## 包覆盖

- `net.minecraft.world.item.crafting`：45 文件
