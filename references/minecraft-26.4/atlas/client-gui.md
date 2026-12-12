# 界面 · 26.4

[全局地图](index.md)

## 工作流

从布局追到裁剪、绘制和输入分派。

## 关键符号（归档行号）

### `net/minecraft/client/gui/GuiGraphicsExtractor.java`

- class `GuiGraphicsExtractor` L84–1536

- method `GuiGraphicsExtractor#blitNineSlicedSprite` L536–737

- method `GuiGraphicsExtractor#map` L990–1049

- method `GuiGraphicsExtractor#tooltip` L1287–1334

- method `GuiGraphicsExtractor#blitTiledSprite` L776–815

- field `GuiGraphicsExtractor#EXTRA_SPACE_AFTER_FIRST_TOOLTIP_LINE` L85–85

- field `GuiGraphicsExtractor#MOUSE_OFF_SCREEN` L86–86

### `net/minecraft/client/gui/Hud.java`

- class `Hud` L86–1453

- method `Hud#extractItemHotbar` L553–610

- method `Hud#extractHearts` L811–864

- method `Hud#displayScoreboardSidebar` L659–709

- method `Hud#extractEffects` L480–522

- field `Hud.HeartType#CONTAINER` L1334–1343

- field `Hud.HeartType#NORMAL` L1344–1353

### `net/minecraft/client/gui/screens/inventory/CreativeModeInventoryScreen.java`

- class `CreativeModeInventoryScreen` L73–1130

- method `CreativeModeInventoryScreen#slotClicked` L277–413

- method `CreativeModeInventoryScreen#showTab` L593–674

- method `CreativeModeInventoryScreen#init` L154–213

- method `CreativeModeInventoryScreen#extractBackground` L775–807

- field `CreativeModeInventoryScreen#tooltipProvider` L114–143

- field `CreativeModeInventoryScreen#tabManager` L103–113

### `net/minecraft/client/gui/screens/worldselection/CreateWorldScreen.java`

- class `CreateWorldScreen` L88–829

- method `CreateWorldScreen.GameTab#GameTab` L638–705

- method `CreateWorldScreen#applyNewPackConfig` L466–531

- method `CreateWorldScreen.WorldTab#WorldTab` L760–804

- method `CreateWorldScreen#createFromExisting` L193–225

- field `CreateWorldScreen#GROUP_BOTTOM` L89–89

- field `CreateWorldScreen#TAB_COLUMN_WIDTH` L90–90

### `net/minecraft/client/gui/screens/worldselection/WorldSelectionList.java`

- class `WorldSelectionList` L71–780

- method `WorldSelectionList.WorldListEntry#extractContent` L489–566

- method `WorldSelectionList.WorldListEntry#recreateWorld` L689–736

- method `WorldSelectionList.WorldListEntry#WorldListEntry` L410–447

- method `WorldSelectionList.WorldListEntry#editWorld` L654–687

- field `WorldSelectionList#DATE_FORMAT` L72–72

- field `WorldSelectionList#ERROR_HIGHLIGHTED_SPRITE` L73–73

### `net/minecraft/client/gui/components/ChatComponent.java`

- class `ChatComponent` L43–755

- method `ChatComponent#extractRenderState` L128–228

- method `ChatComponent#accept` L173–196

- method `ChatComponent#addMessageToDisplayQueue` L274–293

- method `ChatComponent#deleteMessageOrDelay` L315–334

- field `ChatComponent.ChatMethod#MESSAGE` L510–515

- field `ChatComponent.ChatMethod#COMMAND` L516–521

### `net/minecraft/client/gui/screens/WorldOptionsScreen.java`

- class `WorldOptionsScreen` L40–744

- method `WorldOptionsScreen#multiplayerOptions` L295–352

- method `WorldOptionsScreen#init` L133–176

- method `WorldOptionsScreen#applyChanges` L406–444

- method `WorldOptionsScreen#generalOptions` L182–216

- field `WorldOptionsScreen#GAME_MODE_DISABLED_OPERATOR_TOOLTIP` L51–53

- field `WorldOptionsScreen#ALLOW_COMMANDS_DISABLED_HARDCORE_TOOLTIP` L57–59

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/audio/Library.java:9` 导入 `net.minecraft.client.gui.components.debug.DebugFact`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsAvailability.java:13` 导入 `net.minecraft.client.gui.screens.Screen`

- 被引用 [客户端](client.md)：`net/minecraft/client/ClientBootstrap.java:4` 导入 `net.minecraft.client.gui.screens.dialog.DialogScreens`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/gui/ActiveTextCollector.java:9` 导入 `net.minecraft.client.renderer.state.gui.GuiTextRenderState`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/gui/ActiveTextCollector.java:10` 导入 `net.minecraft.network.chat.Component`

- 依赖 [工具](util.md)：`net/minecraft/client/gui/ActiveTextCollector.java:12` 导入 `net.minecraft.util.ARGB`

- 依赖 [客户端](client.md)：`net/minecraft/client/gui/BundleMouseActions.java:3` 导入 `net.minecraft.client.Minecraft`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/gui/BundleMouseActions.java:5` 导入 `net.minecraft.client.multiplayer.ClientPacketListener`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/gui/BundleMouseActions.java:6` 导入 `net.minecraft.network.protocol.game.ServerboundSelectBundleItemPacket`

- 依赖 [标签](tags.md)：`net/minecraft/client/gui/BundleMouseActions.java:7` 导入 `net.minecraft.tags.ItemTags`

- 依赖 [容器](world-inventory.md)：`net/minecraft/client/gui/BundleMouseActions.java:8` 导入 `net.minecraft.world.inventory.ContainerInput`

- 依赖 [物品](world-item.md)：`net/minecraft/client/gui/BundleMouseActions.java:10` 导入 `net.minecraft.world.item.BundleItem`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/gui/Font.java:6` 导入 `com.mojang.blaze3d.font.GlyphInfo`

- 依赖 [基础设施](base.md)：`net/minecraft/client/gui/Font.java:15` 导入 `net.minecraft.locale.Language`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/gui/Gui.java:52` 导入 `net.minecraft.client.resources.SplashManager`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/gui/Gui.java:56` 导入 `net.minecraft.server.packs.resources.ReloadableResourceManager`

- 依赖 [模型](client-model.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:29` 导入 `net.minecraft.client.model.Model`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:33` 导入 `net.minecraft.client.renderer.entity.state.EntityRenderState`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:47` 导入 `net.minecraft.client.renderer.texture.TextureAtlas`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:56` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [数据生成](data.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:57` 导入 `net.minecraft.data.AtlasIds`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:63` 导入 `net.minecraft.resources.Identifier`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:69` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [世界](world-level.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:75` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:76` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 依赖 [核心容器](core.md)：`net/minecraft/client/gui/Hud.java:36` 导入 `net.minecraft.core.BlockPos`

- 依赖 [服务端](server.md)：`net/minecraft/client/gui/Hud.java:45` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [声音](sounds.md)：`net/minecraft/client/gui/Hud.java:47` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/gui/Hud.java:55` 导入 `net.minecraft.world.MenuProvider`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/gui/Hud.java:56` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/client/gui/Hud.java:64` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/gui/Hud.java:65` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/gui/Hud.java:72` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/gui/Hud.java:73` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/gui/Hud.java:75` 导入 `net.minecraft.world.phys.BlockHitResult`

- 依赖 [命令](commands.md)：`net/minecraft/client/gui/components/CommandSuggestions.java:35` 导入 `net.minecraft.commands.Commands`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:39` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:48` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/gui/components/debug/DebugEntryBiome.java:10` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/client/gui/components/debug/DebugEntryChunkGeneration.java:14` 导入 `net.minecraft.world.level.levelgen.RandomState`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/client/gui/components/debug/DebugEntryLight.java:10` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/gui/components/debug/DebugEntryLookingAt.java:16` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [网络](network.md)：`net/minecraft/client/gui/components/debug/DebugEntryTps.java:7` 导入 `net.minecraft.network.Connection`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/client/gui/components/debug/DebugScreenEntryList.java:26` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [进度](advancements.md)：`net/minecraft/client/gui/components/toasts/AdvancementToast.java:5` 导入 `net.minecraft.advancements.AdvancementHolder`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/client/gui/components/toasts/RecipeToast.java:12` 导入 `net.minecraft.world.item.crafting.display.RecipeDisplay`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/gui/screens/CreateBuffetWorldScreen.java:20` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:39` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:40` 导入 `net.minecraft.world.level.levelgen.structure.StructureSet`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:20` 导入 `net.minecraft.nbt.NbtException`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:26` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 依赖 [统计](stats.md)：`net/minecraft/client/gui/screens/achievement/StatsScreen.java:39` 导入 `net.minecraft.stats.Stat`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/client/gui/screens/debug/GameModeSwitcherScreen.java:21` 导入 `net.minecraft.server.commands.GameModeCommand`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:15` 导入 `net.minecraft.client.gui.components.toasts.AdvancementToast`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:41` 导入 `net.minecraft.client.gui.GuiPipeline`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:10` 导入 `net.minecraft.client.gui.Font`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/SplashManager.java:10` 导入 `net.minecraft.client.gui.components.SplashRenderer`

## 排错

点击偏移检查窗口缩放与逻辑坐标。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-gui GuiGraphicsExtractor
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref GuiGraphicsExtractor
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/gui/GuiGraphicsExtractor.java:84"
```

## 包覆盖

- `net.minecraft.client.gui`：12 文件

- `net.minecraft.client.gui.components`：66 文件

- `net.minecraft.client.gui.components.debug`：49 文件

- `net.minecraft.client.gui.components.debugchart`：7 文件

- `net.minecraft.client.gui.components.events`：4 文件

- `net.minecraft.client.gui.components.inventory`：6 文件

- `net.minecraft.client.gui.components.spectator`：2 文件

- `net.minecraft.client.gui.components.tabs`：7 文件

- `net.minecraft.client.gui.components.toasts`：9 文件

- `net.minecraft.client.gui.contextualbar`：5 文件

- `net.minecraft.client.gui.font`：16 文件

- `net.minecraft.client.gui.font.glyphs`：6 文件

- `net.minecraft.client.gui.font.providers`：8 文件

- `net.minecraft.client.gui.layouts`：12 文件

- `net.minecraft.client.gui.narration`：9 文件

- `net.minecraft.client.gui.navigation`：6 文件

- `net.minecraft.client.gui.render`：5 文件

- `net.minecraft.client.gui.render.pip`：8 文件

- `net.minecraft.client.gui.screens`：39 文件

- `net.minecraft.client.gui.screens.achievement`：2 文件

- `net.minecraft.client.gui.screens.advancements`：6 文件

- `net.minecraft.client.gui.screens.debug`：4 文件

- `net.minecraft.client.gui.screens.dialog`：11 文件

- `net.minecraft.client.gui.screens.dialog.body`：3 文件

- `net.minecraft.client.gui.screens.dialog.input`：3 文件

- `net.minecraft.client.gui.screens.friends`：18 文件

- `net.minecraft.client.gui.screens.inventory`：50 文件

- `net.minecraft.client.gui.screens.inventory.tooltip`：10 文件

- `net.minecraft.client.gui.screens.multiplayer`：8 文件

- `net.minecraft.client.gui.screens.options`：16 文件

- `net.minecraft.client.gui.screens.options.controls`：4 文件

- `net.minecraft.client.gui.screens.packs`：4 文件

- `net.minecraft.client.gui.screens.recipebook`：12 文件

- `net.minecraft.client.gui.screens.reporting`：11 文件

- `net.minecraft.client.gui.screens.social`：12 文件

- `net.minecraft.client.gui.screens.telemetry`：3 文件

- `net.minecraft.client.gui.screens.worldselection`：20 文件

- `net.minecraft.client.gui.spectator`：7 文件

- `net.minecraft.client.gui.spectator.categories`：4 文件
