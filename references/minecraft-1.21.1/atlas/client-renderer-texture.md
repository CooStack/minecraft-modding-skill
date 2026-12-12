# 纹理 · 1.21.1

[全局地图](index.md)

## 工作流

从资源读取追到纹理上传和释放。

## 关键符号（归档行号）

### `net/minecraft/client/renderer/texture/TextureManager.java`

- class `TextureManager` L32–230

- method `TextureManager#reload` L174–202

- method `TextureManager#loadTexture` L90–107

- method `TextureManager#_dumpAllSheets` L212–229

- method `TextureManager#register` L62–74

- field `TextureManager#LOGGER` L33–33

- field `TextureManager#INTENTIONAL_MISSING_TEXTURE` L34–34

### `net/minecraft/client/renderer/texture/SpriteContents.java`

- class `SpriteContents` L27–338

- method `SpriteContents#createAnimatedTexture` L78–119

- method `SpriteContents.InterpolationData#uploadInterpolatedFrame` L249–275

- method `SpriteContents#increaseMipLevel` L49–71

- method `SpriteContents.Ticker#tickAndUpload` L311–329

- field `SpriteContents#LOGGER` L28–28

- field `SpriteContents#name` L29–29

### `net/minecraft/client/renderer/texture/Stitcher.java`

- class `Stitcher` L14–235

- method `Stitcher.Region#add` L156–201

- method `Stitcher#expand` L76–112

- method `Stitcher.Region#toString` L214–228

- method `Stitcher#stitch` L45–54

- field `Stitcher#HOLDER_COMPARATOR` L15–17

- field `Stitcher#mipLevel` L18–18

### `net/minecraft/client/renderer/texture/HttpTexture.java`

- class `HttpTexture` L25–214

- method `HttpTexture#load` L69–131

- method `HttpTexture#processLegacySkin` L150–188

- method `HttpTexture#doNotchTransparencyHack` L190–205

- method `HttpTexture#loadCallback` L48–61

- field `HttpTexture#LOGGER` L26–26

- field `HttpTexture#SKIN_WIDTH` L27–27

### `net/minecraft/client/renderer/texture/TextureAtlas.java`

- class `TextureAtlas` L27–176

- method `TextureAtlas#upload` L53–90

- method `TextureAtlas#dumpSpriteNames` L99–120

- method `TextureAtlas#getSprite` L139–146

- method `TextureAtlas#clearTextureData` L148–155

- field `TextureAtlas#LOGGER` L28–28

- field `TextureAtlas#LOCATION_BLOCKS` L30–30

### `net/minecraft/client/renderer/texture/atlas/sources/PalettedPermutations.java`

- class `PalettedPermutations` L38–167

- method `PalettedPermutations#createPaletteMapping` L85–111

- method `PalettedPermutations#run` L59–83

- method `PalettedPermutations#loadPaletteEntryFromImage` L113–134

- method `PalettedPermutations.PalettedSpriteSupplier#apply` L145–160

- field `PalettedPermutations#CODEC` L40–47

- field `PalettedPermutations#LOGGER` L39–39

### `net/minecraft/client/renderer/texture/SpriteLoader.java`

- class `SpriteLoader` L31–161

- method `SpriteLoader#stitch` L50–112

- method `SpriteLoader#loadAndStitch` L127–136

- method `SpriteLoader#getStitchedSprites` L138–146

- method `SpriteLoader#runSpriteSuppliers` L114–121

- field `SpriteLoader#DEFAULT_METADATA_SECTIONS` L32–32

- field `SpriteLoader#LOGGER` L33–33

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/systems/RenderSystem.java:29` 导入 `net.minecraft.client.renderer.texture.AbstractTexture`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/util/RealmsTextureManager.java:12` 导入 `net.minecraft.client.renderer.texture.DynamicTexture`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:144` 导入 `net.minecraft.client.renderer.texture.TextureAtlas`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:28` 导入 `net.minecraft.client.renderer.texture.TextureAtlasSprite`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/MobAppearanceParticle.java:15` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CubeMap.java:13` 导入 `net.minecraft.client.renderer.texture.TextureManager`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ArrowRenderer.java:8` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/renderer/texture/AbstractTexture.java:3` 导入 `com.mojang.blaze3d.platform.GlStateManager`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/renderer/texture/AbstractTexture.java:8` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/renderer/texture/AbstractTexture.java:9` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [基础设施](base.md)：`net/minecraft/client/renderer/texture/HttpTexture.java:15` 导入 `net.minecraft.Util`

- 依赖 [客户端](client.md)：`net/minecraft/client/renderer/texture/HttpTexture.java:16` 导入 `net.minecraft.client.Minecraft`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/renderer/texture/MissingTextureAtlasSprite.java:7` 导入 `net.minecraft.client.resources.metadata.animation.AnimationFrame`

- 依赖 [工具](util.md)：`net/minecraft/client/renderer/texture/SpriteLoader.java:25` 导入 `net.minecraft.util.Mth`

- 依赖 [容器](world-inventory.md)：`net/minecraft/client/renderer/texture/TextureAtlas.java:21` 导入 `net.minecraft.world.inventory.InventoryMenu`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/renderer/texture/TextureAtlasSprite.java:5` 导入 `net.minecraft.client.renderer.SpriteCoordinateExpander`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/renderer/texture/TextureManager.java:22` 导入 `net.minecraft.client.gui.screens.TitleScreen`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/MapDecorationTextureManager.java:3` 导入 `net.minecraft.client.renderer.texture.TextureAtlasSprite`

## 排错

黑图检查重载后的句柄与图集坐标。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-renderer-texture TextureManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref TextureManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/renderer/texture/TextureManager.java:32"
```

## 包覆盖

- `net.minecraft.client.renderer.texture`：19 文件

- `net.minecraft.client.renderer.texture.atlas`：6 文件

- `net.minecraft.client.renderer.texture.atlas.sources`：7 文件
