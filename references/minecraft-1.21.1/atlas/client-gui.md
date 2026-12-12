# 界面 · 1.21.1

[全局地图](index.md)

## 工作流

从布局追到裁剪、绘制和输入分派。

## 关键符号（归档行号）

### `net/minecraft/client/gui/GuiGraphics.java`

- class `GuiGraphics` L59–1011

- method `GuiGraphics#blitNineSlicedSprite` L624–748

- method `GuiGraphics#renderTooltipInternal` L916–957

- method `GuiGraphics#innerBlit` L587–622

- method `GuiGraphics#renderItem` L808–841

- field `GuiGraphics#MAX_GUI_Z` L60–60

- field `GuiGraphics#MIN_GUI_Z` L61–61

### `net/minecraft/client/gui/Gui.java`

- class `Gui` L73–1416

- method `Gui#renderPlayerHealth` L781–852

- method `Gui#renderEffects` L429–489

- method `Gui#renderItemHotbar` L518–576

- method `Gui#displayScoreboardSidebar` L686–739

- field `Gui.HeartType#CONTAINER` L1297–1306

- field `Gui.HeartType#NORMAL` L1307–1316

### `net/minecraft/client/gui/screens/inventory/CreativeModeInventoryScreen.java`

- class `CreativeModeInventoryScreen` L54–1029

- method `CreativeModeInventoryScreen#slotClicked` L191–319

- method `CreativeModeInventoryScreen#selectTab` L520–617

- method `CreativeModeInventoryScreen#renderBg` L716–748

- method `CreativeModeInventoryScreen#keyPressed` L392–421

- field `CreativeModeInventoryScreen#UNSELECTED_TOP_TABS` L57–65

- field `CreativeModeInventoryScreen#SELECTED_TOP_TABS` L66–74

### `net/minecraft/client/gui/screens/worldselection/CreateWorldScreen.java`

- class `CreateWorldScreen` L91–781

- method `CreateWorldScreen.GameTab#GameTab` L570–645

- method `CreateWorldScreen#applyNewPackConfig` L381–448

- method `CreateWorldScreen.WorldTab#WorldTab` L697–750

- method `CreateWorldScreen#createNewWorldDirectory` L482–513

- field `CreateWorldScreen#GROUP_BOTTOM` L92–92

- field `CreateWorldScreen#TAB_COLUMN_WIDTH` L93–93

### `net/minecraft/client/gui/screens/inventory/BookEditScreen.java`

- class `BookEditScreen` L42–696

- method `BookEditScreen#rebuildDisplayCache` L515–577

- method `BookEditScreen#bookKeyPressed` L251–307

- method `BookEditScreen#render` L377–406

- method `BookEditScreen#init` L121–149

- field `BookEditScreen.DisplayCache#EMPTY` L604–611

- field `BookEditScreen#pageEdit` L59–65

### `net/minecraft/client/gui/components/DebugScreenOverlay.java`

- class `DebugScreenOverlay` L79–682

- method `DebugScreenOverlay#getGameInformation` L211–439

- method `DebugScreenOverlay#getSystemInformation` L489–552

- method `DebugScreenOverlay#render` L132–162

- method `DebugScreenOverlay#renderLines` L187–209

- field `DebugScreenOverlay#HEIGHTMAP_NAMES` L84–91

- field `DebugScreenOverlay#COLOR_GREY` L80–80

### `net/minecraft/client/gui/screens/worldselection/WorldSelectionList.java`

- class `WorldSelectionList` L67–652

- method `WorldSelectionList.WorldListEntry#render` L378–465

- method `WorldSelectionList.WorldListEntry#recreateWorld` L577–623

- method `WorldSelectionList.WorldListEntry#editWorld` L538–575

- method `WorldSelectionList.WorldListEntry#validateIconFile` L332–356

- field `WorldSelectionList#DATE_FORMAT` L68–68

- field `WorldSelectionList#ERROR_HIGHLIGHTED_SPRITE` L69–69

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/font/GlyphInfo.java:4` 导入 `net.minecraft.client.gui.font.glyphs.BakedGlyph`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsAvailability.java:15` 导入 `net.minecraft.client.gui.screens.Screen`

- 被引用 [客户端](client.md)：`net/minecraft/client/ClientRecipeBook.java:14` 导入 `net.minecraft.client.gui.screens.recipebook.RecipeCollection`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/gui/Font.java:7` 导入 `com.mojang.blaze3d.font.GlyphInfo`

- 依赖 [客户端](client.md)：`net/minecraft/client/gui/Font.java:12` 导入 `net.minecraft.client.StringSplitter`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/gui/Font.java:16` 导入 `net.minecraft.client.renderer.MultiBufferSource`

- 依赖 [基础设施](base.md)：`net/minecraft/client/gui/Font.java:17` 导入 `net.minecraft.locale.Language`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/gui/Font.java:18` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/gui/Font.java:22` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [工具](util.md)：`net/minecraft/client/gui/Font.java:23` 导入 `net.minecraft.util.FormattedCharSequence`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/gui/Gui.java:28` 导入 `net.minecraft.client.renderer.texture.TextureAtlasSprite`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/gui/Gui.java:29` 导入 `net.minecraft.client.resources.MobEffectTextureManager`

- 依赖 [核心容器](core.md)：`net/minecraft/client/gui/Gui.java:30` 导入 `net.minecraft.core.BlockPos`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/gui/Gui.java:32` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [服务端](server.md)：`net/minecraft/client/gui/Gui.java:38` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [标签](tags.md)：`net/minecraft/client/gui/Gui.java:39` 导入 `net.minecraft.tags.FluidTags`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/gui/Gui.java:44` 导入 `net.minecraft.world.MenuProvider`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/gui/Gui.java:45` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/gui/Gui.java:48` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/client/gui/Gui.java:52` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/gui/Gui.java:53` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/client/gui/Gui.java:55` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界](world-level.md)：`net/minecraft/client/gui/Gui.java:56` 导入 `net.minecraft.world.level.GameType`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/gui/Gui.java:58` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/gui/Gui.java:60` 导入 `net.minecraft.world.phys.BlockHitResult`

- 依赖 [容器](world-inventory.md)：`net/minecraft/client/gui/GuiGraphics.java:49` 导入 `net.minecraft.world.inventory.tooltip.TooltipComponent`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/gui/GuiSpriteManager.java:11` 导入 `net.minecraft.server.packs.metadata.MetadataSectionSerializer`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/gui/MapRenderer.java:18` 导入 `net.minecraft.world.level.material.MapColor`

- 依赖 [声音](sounds.md)：`net/minecraft/client/gui/components/AbstractWidget.java:22` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/gui/components/BossHealthOverlay.java:10` 导入 `net.minecraft.network.protocol.game.ClientboundBossEventPacket`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/gui/components/ChatComponent.java:16` 导入 `net.minecraft.client.multiplayer.chat.ChatListener`

- 依赖 [命令](commands.md)：`net/minecraft/client/gui/components/CommandSuggestions.java:35` 导入 `net.minecraft.commands.Commands`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:42` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:43` 导入 `net.minecraft.network.Connection`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:46` 导入 `net.minecraft.server.level.ChunkResult`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:62` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:65` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:67` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:70` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [模型](client-model.md)：`net/minecraft/client/gui/components/PlayerSkinWidget.java:11` 导入 `net.minecraft.client.model.PlayerModel`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/gui/components/PlayerTabOverlay.java:20` 导入 `net.minecraft.client.renderer.entity.LivingEntityRenderer`

- 依赖 [进度](advancements.md)：`net/minecraft/client/gui/components/toasts/AdvancementToast.java:4` 导入 `net.minecraft.advancements.AdvancementHolder`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/client/gui/components/toasts/RecipeToast.java:9` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:39` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:40` 导入 `net.minecraft.world.level.levelgen.structure.StructureSet`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:19` 导入 `net.minecraft.nbt.NbtException`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:25` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/client/gui/screens/ShareToLanScreen.java:13` 导入 `net.minecraft.server.commands.PublishCommand`

- 依赖 [统计](stats.md)：`net/minecraft/client/gui/screens/achievement/StatsScreen.java:28` 导入 `net.minecraft.stats.Stat`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/gui/screens/inventory/AbstractSignEditScreen.java:17` 导入 `net.minecraft.world.level.block.entity.SignBlockEntity`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:15` 导入 `net.minecraft.client.gui.components.toasts.AdvancementToast`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:39` 导入 `net.minecraft.client.gui.GuiGraphics`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:12` 导入 `net.minecraft.client.gui.Font`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/TextureManager.java:22` 导入 `net.minecraft.client.gui.screens.TitleScreen`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/SplashManager.java:15` 导入 `net.minecraft.client.gui.components.SplashRenderer`

## 排错

点击偏移检查窗口缩放与逻辑坐标。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-gui GuiGraphics
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref GuiGraphics
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/gui/GuiGraphics.java:59"
```

## 包覆盖

- `net.minecraft.client.gui`：8 文件

- `net.minecraft.client.gui.components`：51 文件

- `net.minecraft.client.gui.components.debugchart`：5 文件

- `net.minecraft.client.gui.components.events`：4 文件

- `net.minecraft.client.gui.components.spectator`：2 文件

- `net.minecraft.client.gui.components.tabs`：5 文件

- `net.minecraft.client.gui.components.toasts`：7 文件

- `net.minecraft.client.gui.font`：9 文件

- `net.minecraft.client.gui.font.glyphs`：4 文件

- `net.minecraft.client.gui.font.providers`：8 文件

- `net.minecraft.client.gui.layouts`：12 文件

- `net.minecraft.client.gui.narration`：7 文件

- `net.minecraft.client.gui.navigation`：7 文件

- `net.minecraft.client.gui.screens`：39 文件

- `net.minecraft.client.gui.screens.achievement`：2 文件

- `net.minecraft.client.gui.screens.advancements`：6 文件

- `net.minecraft.client.gui.screens.debug`：2 文件

- `net.minecraft.client.gui.screens.inventory`：43 文件

- `net.minecraft.client.gui.screens.inventory.tooltip`：10 文件

- `net.minecraft.client.gui.screens.multiplayer`：7 文件

- `net.minecraft.client.gui.screens.options`：13 文件

- `net.minecraft.client.gui.screens.options.controls`：4 文件

- `net.minecraft.client.gui.screens.packs`：4 文件

- `net.minecraft.client.gui.screens.recipebook`：14 文件

- `net.minecraft.client.gui.screens.reporting`：9 文件

- `net.minecraft.client.gui.screens.social`：5 文件

- `net.minecraft.client.gui.screens.telemetry`：3 文件

- `net.minecraft.client.gui.screens.worldselection`：14 文件

- `net.minecraft.client.gui.spectator`：7 文件

- `net.minecraft.client.gui.spectator.categories`：4 文件
