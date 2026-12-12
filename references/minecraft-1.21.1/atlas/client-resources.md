# 客户端资源 · 1.21.1

[全局地图](index.md)

## 工作流

从资源发现追到准备和应用阶段。

## 关键符号（归档行号）

### `net/minecraft/client/resources/model/ModelManager.java`

- class `ModelManager` L44–296

- method `ModelManager#loadModels` L196–240

- method `ModelManager#reload` L94–128

- method `ModelManager#loadBlockStates` L160–194

- method `ModelManager#loadBlockModels` L130–158

- field `ModelManager#VANILLA_ATLASES` L46–65

- field `ModelManager#LOGGER` L45–45

### `net/minecraft/client/resources/server/DownloadedPackSource.java`

- class `DownloadedPackSource` L50–429

- method `DownloadedPackSource#createDownloadNotifier` L101–166

- method `DownloadedPackSource#createDownloader` L168–206

- method `DownloadedPackSource#createPackResponseSender` L335–362

- method `DownloadedPackSource#waitForPackFeedback` L393–417

- field `DownloadedPackSource#LOG_ONLY_FEEDBACK` L57–67

- field `DownloadedPackSource#EMPTY_SOURCE` L54–55

### `net/minecraft/client/resources/server/ServerPackManager.java`

- class `ServerPackManager` L19–396

- method `ServerPackManager#triggerReloadIfNeeded` L231–326

- method `ServerPackManager#updateDownloads` L198–229

- method `ServerPackManager#onFailure` L291–317

- method `ServerPackManager#onDownload` L171–196

- field `ServerPackManager#downloader` L20–20

- field `ServerPackManager#packLoadFeedback` L21–21

### `net/minecraft/client/resources/model/BlockStateModelLoader.java`

- class `BlockStateModelLoader` L47–307

- method `BlockStateModelLoader#loadBlockStateDefinitions` L99–205

- method `BlockStateModelLoader#predicate` L207–243

- method `BlockStateModelLoader#BlockStateModelLoader` L72–85

- method `BlockStateModelLoader#loadAllBlockStates` L87–97

- field `BlockStateModelLoader#STATIC_DEFINITIONS` L57–62

- field `BlockStateModelLoader#ITEM_FRAME_FAKE_DEFINITION` L54–56

### `net/minecraft/client/resources/model/ModelBakery.java`

- class `ModelBakery` L40–279

- method `ModelBakery#ModelBakery` L89–122

- method `ModelBakery#getModel` L140–167

- method `ModelBakery#loadBlockModel` L194–221

- method `ModelBakery#bakeModels` L124–138

- field `ModelBakery#MISSING_MODEL_MESH` L66–71

- field `ModelBakery#DESTROY_STAGES` L50–52

### `net/minecraft/client/resources/SkinManager.java`

- class `SkinManager` L34–172

- method `SkinManager#registerTextures` L84–117

- method `SkinManager#SkinManager` L42–66

- method `SkinManager#load` L50–64

- method `SkinManager.TextureCache#registerTexture` L147–161

- field `SkinManager#LOGGER` L35–35

- field `SkinManager#sessionService` L36–36

### `net/minecraft/client/resources/sounds/SimpleSoundInstance.java`

- class `SimpleSoundInstance` L14–167

- method `SimpleSoundInstance#SimpleSoundInstance` L142–166

- method `SimpleSoundInstance#forUI` L36–51

- method `SimpleSoundInstance#forMusic` L53–68

- method `SimpleSoundInstance#forLocalAmbience` L86–101

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:74` 导入 `net.minecraft.client.resources.sounds.SimpleSoundInstance`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyMapping.java:11` 导入 `net.minecraft.client.resources.language.I18n`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:29` 导入 `net.minecraft.client.resources.MobEffectTextureManager`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:34` 导入 `net.minecraft.client.resources.server.DownloadedPackSource`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:19` 导入 `net.minecraft.client.resources.model.Material`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:29` 导入 `net.minecraft.client.resources.PlayerSkin`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/MissingTextureAtlasSprite.java:7` 导入 `net.minecraft.client.resources.metadata.animation.AnimationFrame`

- 依赖 [基础设施](base.md)：`net/minecraft/client/resources/ClientPackSource.java:11` 导入 `net.minecraft.SharedConstants`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/resources/ClientPackSource.java:12` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/resources/ClientPackSource.java:13` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/resources/ClientPackSource.java:14` 导入 `net.minecraft.server.packs.BuiltInMetadata`

- 依赖 [世界](world-level.md)：`net/minecraft/client/resources/ClientPackSource.java:26` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 依赖 [工具](util.md)：`net/minecraft/client/resources/FoliageColorReloadListener.java:7` 导入 `net.minecraft.util.profiling.ProfilerFiller`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/resources/LegacyStuffWrapper.java:3` 导入 `com.mojang.blaze3d.platform.NativeImage`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/resources/MapDecorationTextureManager.java:3` 导入 `net.minecraft.client.renderer.texture.TextureAtlasSprite`

- 依赖 [核心容器](core.md)：`net/minecraft/client/resources/MobEffectTextureManager.java:6` 导入 `net.minecraft.core.Holder`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/resources/MobEffectTextureManager.java:9` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/resources/PaintingTextureManager.java:6` 导入 `net.minecraft.world.entity.decoration.PaintingVariant`

- 依赖 [客户端](client.md)：`net/minecraft/client/resources/SplashManager.java:13` 导入 `net.minecraft.client.Minecraft`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/resources/SplashManager.java:15` 导入 `net.minecraft.client.gui.components.SplashRenderer`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/resources/model/BakedModel.java:5` 导入 `net.minecraft.client.renderer.block.model.BakedQuad`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/resources/model/BakedModel.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/resources/model/BlockStateModelLoader.java:31` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/resources/model/BlockStateModelLoader.java:35` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/resources/model/Material.java:11` 导入 `net.minecraft.client.renderer.entity.ItemRenderer`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/resources/model/ModelManager.java:38` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [网络](network.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:33` 导入 `net.minecraft.network.Connection`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:35` 导入 `net.minecraft.network.protocol.common.ServerboundResourcePackPacket`

- 依赖 [声音](sounds.md)：`net/minecraft/client/resources/sounds/AbstractSoundInstance.java:6` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/resources/sounds/BiomeAmbientSoundsHandler.java:16` 导入 `net.minecraft.world.level.biome.AmbientAdditionsSettings`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/resources/sounds/RidingMinecartSoundInstance.java:6` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/resources/sounds/SimpleSoundInstance.java:9` 导入 `net.minecraft.world.phys.Vec3`

## 排错

热重载残留检查缓存失效顺序。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-resources ModelManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ModelManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/resources/model/ModelManager.java:44"
```

## 包覆盖

- `net.minecraft.client.resources`：14 文件

- `net.minecraft.client.resources.language`：6 文件

- `net.minecraft.client.resources.metadata`：1 文件

- `net.minecraft.client.resources.metadata.animation`：7 文件

- `net.minecraft.client.resources.metadata.gui`：3 文件

- `net.minecraft.client.resources.metadata.language`：2 文件

- `net.minecraft.client.resources.metadata.texture`：3 文件

- `net.minecraft.client.resources.model`：16 文件

- `net.minecraft.client.resources.server`：6 文件

- `net.minecraft.client.resources.sounds`：23 文件
