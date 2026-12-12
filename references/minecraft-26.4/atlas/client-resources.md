# 客户端资源 · 26.4

[全局地图](index.md)

## 工作流

从资源发现追到准备和应用阶段。

## 关键符号（归档行号）

### `net/minecraft/client/resources/model/ModelManager.java`

- class `ModelManager` L56–301

- method `ModelManager#reload` L98–161

- method `ModelManager#loadModels` L202–229

- method `ModelManager#loadBlockModels` L163–186

- method `ModelManager#createBlockStateToModelDispatch` L231–247

- field `ModelManager#LOGGER` L57–57

- field `ModelManager#MODEL_LISTER` L58–58

### `net/minecraft/client/resources/server/DownloadedPackSource.java`

- class `DownloadedPackSource` L47–418

- method `DownloadedPackSource#createDownloadNotifier` L96–161

- method `DownloadedPackSource#createDownloader` L163–197

- method `DownloadedPackSource#createPackResponseSender` L324–351

- method `DownloadedPackSource#waitForPackFeedback` L382–406

- field `DownloadedPackSource#LOG_ONLY_FEEDBACK` L53–63

- field `DownloadedPackSource#SERVER_NAME` L48–48

### `net/minecraft/client/resources/server/ServerPackManager.java`

- class `ServerPackManager` L15–379

- method `ServerPackManager#triggerReloadIfNeeded` L229–318

- method `ServerPackManager#updateDownloads` L199–227

- method `ServerPackManager#onFailure` L284–310

- method `ServerPackManager#onDownload` L172–197

- field `ServerPackManager#downloader` L16–16

- field `ServerPackManager#packLoadFeedback` L17–17

### `net/minecraft/client/resources/model/cuboid/ItemModelGenerator.java`

- class `ItemModelGenerator` L24–350

- method `ItemModelGenerator#bakeSideFaces` L97–183

- method `ItemModelGenerator#addTopAndBottomFaces` L204–240

- method `ItemModelGenerator#bake` L51–81

- method `ItemModelGenerator#addLeftAndRightFaces` L242–262

- field `ItemModelGenerator#GENERATED_ITEM_MODEL_ID` L25–25

- field `ItemModelGenerator#LAYERS` L26–26

### `net/minecraft/client/resources/model/cuboid/FaceBakery.java`

- class `FaceBakery` L22–288

- method `FaceBakery#recalculateWinding` L209–264

- method `FaceBakery#bakeQuad` L75–126

- method `FaceBakery#bakeVertex` L128–168

- method `FaceBakery#bakeQuad` L50–73

- field `FaceBakery#BLOCK_MIDDLE` L23–23

### `net/minecraft/client/resources/model/ModelBakery.java`

- class `ModelBakery` L47–257

- method `ModelBakery#bakeModels` L93–138

- method `ModelBakery.MissingModels#bake` L167–210

- method `ModelBakery#ModelBakery` L75–91

- method `ModelBakery.ModelBakerImpl#getModel` L242–250

- field `ModelBakery#DESTROY_STAGES` L52–54

- field `ModelBakery#DESTROY_STAGES_OIT` L55–57

### `net/minecraft/client/resources/palette/PalettedTextureManager.java`

- class `PalettedTextureManager` L42–251

- method `PalettedTextureManager#allocateSlot` L129–157

- method `PalettedTextureManager#PalettedTextureManager` L52–79

- method `PalettedTextureManager#loadBaseTexture` L81–97

- method `PalettedTextureManager#prepareSlot` L111–127

- field `PalettedTextureManager#LOGGER` L43–43

- field `PalettedTextureManager#textureManager` L44–44

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/vertex/SectionBufferBuilder.java:9` 导入 `net.minecraft.client.resources.model.geometry.BakedQuad`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:74` 导入 `net.minecraft.client.resources.sounds.SimpleSoundInstance`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyMapping.java:14` 导入 `net.minecraft.client.resources.language.I18n`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:52` 导入 `net.minecraft.client.resources.SplashManager`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:37` 导入 `net.minecraft.client.resources.server.DownloadedPackSource`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BreakingItemParticle.java:7` 导入 `net.minecraft.client.resources.model.sprite.Material`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:62` 导入 `net.minecraft.client.resources.model.ModelManager`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/CamelHuskRenderer.java:7` 导入 `net.minecraft.client.resources.model.EquipmentClientInfo`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:12` 导入 `net.minecraft.client.resources.metadata.texture.TextureMetadataSection`

- 依赖 [基础设施](base.md)：`net/minecraft/client/resources/ClientPackSource.java:10` 导入 `net.minecraft.SharedConstants`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/resources/ClientPackSource.java:11` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/resources/ClientPackSource.java:12` 导入 `net.minecraft.resources.Identifier`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/resources/ClientPackSource.java:13` 导入 `net.minecraft.server.packs.PackLocationInfo`

- 依赖 [工具](util.md)：`net/minecraft/client/resources/ClientPackSource.java:24` 导入 `net.minecraft.util.DevUtil`

- 依赖 [世界](world-level.md)：`net/minecraft/client/resources/ClientPackSource.java:25` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 依赖 [核心容器](core.md)：`net/minecraft/client/resources/DefaultPlayerSkin.java:5` 导入 `net.minecraft.core.ClientAsset`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/resources/DefaultPlayerSkin.java:7` 导入 `net.minecraft.world.entity.player.PlayerModelType`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/resources/LegacyStuffWrapper.java:3` 导入 `com.mojang.blaze3d.platform.NativeImage`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/resources/MapTextureManager.java:13` 导入 `net.minecraft.client.renderer.texture.ExternalTextureProvider`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/resources/MapTextureManager.java:17` 导入 `net.minecraft.world.level.material.MapColor`

- 依赖 [服务端](server.md)：`net/minecraft/client/resources/SkinManager.java:27` 导入 `net.minecraft.server.Services`

- 依赖 [客户端](client.md)：`net/minecraft/client/resources/SplashManager.java:8` 导入 `net.minecraft.client.Minecraft`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/resources/SplashManager.java:10` 导入 `net.minecraft.client.gui.components.SplashRenderer`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/resources/WaypointStyleManager.java:14` 导入 `net.minecraft.world.waypoints.WaypointStyleAsset`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/resources/model/BlockStateDefinitions.java:6` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/resources/model/BlockStateDefinitions.java:8` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/resources/model/BlockStateDefinitions.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/resources/model/BlockStateModelLoader.java:16` 导入 `net.minecraft.client.renderer.block.dispatch.BlockStateModel`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/resources/model/ClientItemInfoLoader.java:14` 导入 `net.minecraft.client.multiplayer.ClientRegistryLayer`

- 依赖 [物品](world-item.md)：`net/minecraft/client/resources/model/EquipmentAssetManager.java:13` 导入 `net.minecraft.world.item.equipment.EquipmentAsset`

- 依赖 [模型](client-model.md)：`net/minecraft/client/resources/model/ModelBakery.java:16` 导入 `net.minecraft.client.model.geom.EntityModelSet`

- 依赖 [数据生成](data.md)：`net/minecraft/client/resources/model/ModelManager.java:40` 导入 `net.minecraft.data.AtlasIds`

- 依赖 [网络](network.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:32` 导入 `net.minecraft.network.Connection`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:34` 导入 `net.minecraft.network.protocol.common.ServerboundResourcePackPacket`

- 依赖 [声音](sounds.md)：`net/minecraft/client/resources/sounds/AbstractSoundInstance.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/resources/sounds/BeeAggressiveSoundInstance.java:5` 导入 `net.minecraft.world.entity.animal.bee.Bee`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/resources/sounds/DirectionalSoundInstance.java:7` 导入 `net.minecraft.world.phys.Vec3`

## 排错

热重载残留检查缓存失效顺序。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-resources ModelManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ModelManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/resources/model/ModelManager.java:56"
```

## 包覆盖

- `net.minecraft.client.resources`：13 文件

- `net.minecraft.client.resources.language`：7 文件

- `net.minecraft.client.resources.metadata`：1 文件

- `net.minecraft.client.resources.metadata.animation`：5 文件

- `net.minecraft.client.resources.metadata.gui`：3 文件

- `net.minecraft.client.resources.metadata.language`：2 文件

- `net.minecraft.client.resources.metadata.texture`：3 文件

- `net.minecraft.client.resources.model`：16 文件

- `net.minecraft.client.resources.model.cuboid`：11 文件

- `net.minecraft.client.resources.model.geometry`：5 文件

- `net.minecraft.client.resources.model.sprite`：7 文件

- `net.minecraft.client.resources.palette`：5 文件

- `net.minecraft.client.resources.server`：8 文件

- `net.minecraft.client.resources.sounds`：26 文件
