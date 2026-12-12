# 图形后端 · 1.21.1

[全局地图](index.md)

## 工作流

从渲染命令追到资源绑定和提交。

## 关键符号（归档行号）

### `com/mojang/blaze3d/systems/RenderSystem.java`

- class `RenderSystem` L45–935

- method `RenderSystem.AutoStorageIndexBuffer#ensureStorage` L890–914

- method `RenderSystem#maxSupportedTextureSize` L512–531

- method `RenderSystem#runAsFancy` L687–698

- method `RenderSystem#setProjectionMatrix` L749–760

- field `RenderSystem#sharedSequentialQuad` L56–63

- field `RenderSystem#sharedSequentialLines` L64–71

### `com/mojang/blaze3d/platform/GlStateManager.java`

- class `GlStateManager` L32–948

- method `GlStateManager#glShaderSource` L144–165

- method `GlStateManager#_upload` L588–608

- method `GlStateManager#upload` L571–586

- method `GlStateManager#_deleteTextures` L531–543

- field `GlStateManager#TEXTURES` L43–45

- field `GlStateManager#ON_LINUX` L33–33

### `com/mojang/blaze3d/platform/NativeImage.java`

- class `NativeImage` L41–895

- method `NativeImage#blendPixel` L350–390

- method `NativeImage#_upload` L443–479

- method `NativeImage#read` L136–165

- method `NativeImage#copyFromFont` L516–544

- field `NativeImage#OPEN_OPTIONS` L43–45

- field `NativeImage#LOGGER` L42–42

### `com/mojang/blaze3d/shaders/Uniform.java`

- class `Uniform` L18–554

- method `Uniform#setMat4x4` L410–446

- method `Uniform#setMat3x4` L332–360

- method `Uniform#setMat4x3` L379–407

- method `Uniform#setSafe` L175–194

- field `Uniform#LOGGER` L19–19

- field `Uniform#UT_INT1` L20–20

### `com/mojang/blaze3d/platform/InputConstants.java`

- class `InputConstants` L30–483

- method `InputConstants#getKey` L165–183

- method `InputConstants.Type#getOrCreate` L339–349

- method `InputConstants.Key#equals` L283–292

- method `InputConstants#setupMouseCallbacks` L194–201

- field `InputConstants.Type#KEYSYM` L307–314

- field `InputConstants.Type#SCANCODE` L315–318

### `com/mojang/blaze3d/platform/Window.java`

- class `Window` L33–475

- method `Window#Window` L62–113

- method `Window#setIcon` L150–186

- method `Window#setMode` L314–350

- method `Window#calculateScale` L376–394

- field `Window#LOGGER` L34–34

- field `Window#BASE_WIDTH` L35–35

### `com/mojang/blaze3d/audio/Library.java`

- class `Library` L30–336

- method `Library#init` L73–114

- method `Library#getChannelCount` L128–157

- method `Library#openDeviceOrFallback` L192–211

- method `Library.CountingChannelPool#acquire` L287–302

- field `Library#EMPTY` L39–64

- field `Library#LOGGER` L31–31

## 跨模块关系（静态导入证据）

- 依赖 [客户端](client.md)：`com/mojang/blaze3d/audio/Channel.java:9` 导入 `net.minecraft.client.sounds.AudioStream`

- 依赖 [物理](world-phys.md)：`com/mojang/blaze3d/audio/Channel.java:10` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [基础设施](base.md)：`com/mojang/blaze3d/audio/Library.java:13` 导入 `net.minecraft.SharedConstants`

- 依赖 [工具](util.md)：`com/mojang/blaze3d/audio/Library.java:14` 导入 `net.minecraft.util.Mth`

- 依赖 [界面](client-gui.md)：`com/mojang/blaze3d/font/GlyphInfo.java:4` 导入 `net.minecraft.client.gui.font.glyphs.BakedGlyph`

- 依赖 [资源包](server-packs.md)：`com/mojang/blaze3d/font/SpaceProvider.java:16` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [渲染](client-renderer.md)：`com/mojang/blaze3d/pipeline/RenderTarget.java:13` 导入 `net.minecraft.client.renderer.ShaderInstance`

- 依赖 [文本](network-chat.md)：`com/mojang/blaze3d/platform/InputConstants.java:17` 导入 `net.minecraft.network.chat.Component`

- 依赖 [纹理](client-renderer-texture.md)：`com/mojang/blaze3d/systems/RenderSystem.java:29` 导入 `net.minecraft.client.renderer.texture.AbstractTexture`

- 依赖 [资源标识](resources.md)：`com/mojang/blaze3d/systems/RenderSystem.java:31` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [核心容器](core.md)：`com/mojang/blaze3d/vertex/SheetedDecalTextureGenerator.java:3` 导入 `net.minecraft.core.Direction`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/gui/RealmsWorldSlotButton.java:3` 导入 `com.mojang.blaze3d.systems.RenderSystem`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyMapping.java:5` 导入 `com.mojang.blaze3d.platform.InputConstants`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:7` 导入 `com.mojang.blaze3d.font.GlyphInfo`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AgeableHierarchicalModel.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:5` 导入 `com.mojang.blaze3d.systems.RenderSystem`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/DustColorTransitionParticle.java:3` 导入 `com.mojang.blaze3d.vertex.VertexConsumer`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractHorseRenderer.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/AbstractTexture.java:3` 导入 `com.mojang.blaze3d.platform.GlStateManager`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/LegacyStuffWrapper.java:3` 导入 `com.mojang.blaze3d.platform.NativeImage`

## 排错

后端差异先核对上下文能力与资源生命周期。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic com-mojang-blaze3d RenderSystem
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref RenderSystem
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "com/mojang/blaze3d/systems/RenderSystem.java:45"
```

## 包覆盖

- `com.mojang.blaze3d`：5 文件

- `com.mojang.blaze3d.audio`：7 文件

- `com.mojang.blaze3d.font`：6 文件

- `com.mojang.blaze3d.pipeline`：6 文件

- `com.mojang.blaze3d.platform`：21 文件

- `com.mojang.blaze3d.preprocessor`：2 文件

- `com.mojang.blaze3d.shaders`：10 文件

- `com.mojang.blaze3d.systems`：3 文件

- `com.mojang.blaze3d.vertex`：15 文件
