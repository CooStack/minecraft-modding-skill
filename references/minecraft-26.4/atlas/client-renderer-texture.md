# 纹理 · 26.4

[全局地图](index.md)

## 工作流

从资源读取追到纹理上传和释放。

## 关键符号（归档行号）

### `net/minecraft/client/renderer/texture/TextureManager.java`

- class `TextureManager` L24–203

- method `TextureManager#reload` L80–97

- method `TextureManager#dumpTextures` L99–114

- method `TextureManager.Entry#finishReload` L175–187

- method `TextureManager.Entry#scheduleLoad` L156–166

- field `TextureManager#LOGGER` L25–25

- field `TextureManager#byPath` L26–26

### `net/minecraft/client/renderer/texture/SpriteContents.java`

- class `SpriteContents` L45–406

- method `SpriteContents#createAnimatedTexture` L113–165

- method `SpriteContents.AnimatedTexture#createAnimationState` L279–326

- method `SpriteContents#computeTransparency` L224–252

- method `SpriteContents#SpriteContents` L63–84

- field `SpriteContents#LOGGER` L46–46

- field `SpriteContents#UBO_SIZE` L47–47

### `net/minecraft/client/renderer/texture/TextureAtlas.java`

- class `TextureAtlas` L36–310

- method `TextureAtlas#upload` L84–152

- method `TextureAtlas#uploadInitialContents` L154–205

- method `TextureAtlas#clearTextureData` L266–288

- method `TextureAtlas#createTexture` L65–82

- field `TextureAtlas#LOGGER` L37–37

- field `TextureAtlas#LOCATION_BLOCKS` L39–39

### `net/minecraft/client/renderer/texture/Stitcher.java`

- class `Stitcher` L11–229

- method `Stitcher.Region#add` L151–196

- method `Stitcher#expand` L79–115

- method `Stitcher.Region#toString` L209–223

- method `Stitcher#stitch` L48–57

- field `Stitcher#HOLDER_COMPARATOR` L12–14

- field `Stitcher#mipLevel` L15–15

### `net/minecraft/client/renderer/texture/MipmapGenerator.java`

- class `MipmapGenerator` L9–199

- method `MipmapGenerator#generateMipLevels` L91–158

- method `MipmapGenerator#scaleAlphaToCoverage` L50–89

- method `MipmapGenerator#darkenedAlphaBlend` L160–198

- method `MipmapGenerator#alphaTestCoverage` L17–48

- field `MipmapGenerator#ITEM_PREFIX` L10–10

- field `MipmapGenerator#ALPHA_CUTOFF` L11–11

### `net/minecraft/client/renderer/texture/SkinTextureDownloader.java`

- class `SkinTextureDownloader` L24–182

- method `SkinTextureDownloader#downloadSkin` L64–102

- method `SkinTextureDownloader#processLegacySkin` L119–156

- method `SkinTextureDownloader#doNotchTransparencyHack` L158–173

- method `SkinTextureDownloader#downloadAndRegisterSkin` L48–62

- field `SkinTextureDownloader#LOGGER` L25–25

- field `SkinTextureDownloader#SKIN_WIDTH` L26–26

### `net/minecraft/client/renderer/texture/SpriteLoader.java`

- class `SpriteLoader` L32–145

- method `SpriteLoader#stitch` L46–106

- method `SpriteLoader#loadAndStitch` L117–128

- method `SpriteLoader#runSpriteSuppliers` L108–115

- method `SpriteLoader#getStitchedSprites` L130–136

- field `SpriteLoader#LOGGER` L33–33

- field `SpriteLoader#location` L34–34

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/vertex/QuadInstance.java:3` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/util/RealmsTextureManager.java:6` 导入 `net.minecraft.client.renderer.texture.Base64TextureProvider2d`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:149` 导入 `net.minecraft.client.renderer.texture.SkinTextureDownloader`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:47` 导入 `net.minecraft.client.renderer.texture.TextureAtlas`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BreakingItemParticle.java:6` 导入 `net.minecraft.client.renderer.texture.TextureAtlasSprite`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CubeMap.java:19` 导入 `net.minecraft.client.renderer.texture.CubemapTextureProvider`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:9` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:3` 导入 `com.mojang.blaze3d.platform.NativeImage`

- 依赖 [基础设施](base.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:5` 导入 `com.mojang.renderpearl.api.textures.AddressMode`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:12` 导入 `net.minecraft.client.resources.metadata.texture.TextureMetadataSection`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:13` 导入 `net.minecraft.resources.Identifier`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:14` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [工具](util.md)：`net/minecraft/client/renderer/texture/MipmapGenerator.java:7` 导入 `net.minecraft.util.ARGB`

- 依赖 [核心容器](core.md)：`net/minecraft/client/renderer/texture/SkinTextureDownloader.java:17` 导入 `net.minecraft.core.ClientAsset`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/renderer/texture/SpriteContents.java:33` 导入 `net.minecraft.client.renderer.pipeline.RenderPipelines`

- 依赖 [客户端](client.md)：`net/minecraft/client/renderer/texture/SpriteLoader.java:16` 导入 `net.minecraft.client.Minecraft`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/MapTextureManager.java:13` 导入 `net.minecraft.client.renderer.texture.ExternalTextureProvider`

## 排错

黑图检查重载后的句柄与图集坐标。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-renderer-texture TextureManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref TextureManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/renderer/texture/TextureManager.java:24"
```

## 包覆盖

- `net.minecraft.client.renderer.texture`：26 文件

- `net.minecraft.client.renderer.texture.atlas`：5 文件

- `net.minecraft.client.renderer.texture.atlas.sources`：7 文件
