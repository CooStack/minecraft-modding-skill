# 图形后端 · 26.4

[全局地图](index.md)

## 工作流

从渲染命令追到资源绑定和提交。

## 关键符号（归档行号）

### `com/mojang/blaze3d/systems/RenderSystem.java`

- class `RenderSystem` L44–501

- method `RenderSystem.AutoStorageIndexBuffer#ensureStorage` L448–478

- method `RenderSystem#shutdownRenderer` L220–244

- method `RenderSystem#bindDefaultUniforms` L369–389

- method `RenderSystem#initBackendSystem` L188–207

- field `RenderSystem#sharedSequentialQuad` L53–60

- field `RenderSystem#sharedSequentialLines` L61–68

### `com/mojang/blaze3d/platform/Window.java`

- class `Window` L36–875

- method `Window#Window` L76–145

- method `Window#applyBorderlessFullscreenWindow` L610–673

- method `Window#handleEvent` L201–252

- method `Window#applyExclusiveFullscreen` L553–601

- field `Window#LOGGER` L37–37

- field `Window#MIN_WINDOW_WIDTH` L38–38

### `com/mojang/blaze3d/platform/NativeImage.java`

- class `NativeImage` L40–718

- method `NativeImage#read` L157–195

- method `NativeImage#read` L113–149

- method `NativeImage#computeTransparency` L521–553

- method `NativeImage#copyFromFont` L372–400

- field `NativeImage#OPEN_OPTIONS` L43–45

- field `NativeImage#LOGGER` L41–41

### `com/mojang/blaze3d/platform/InputConstants.java`

- class `InputConstants` L26–606

- method `InputConstants#getKey` L201–215

- method `InputConstants.Key#getNumericKeyValue` L265–279

- method `InputConstants.Key#equals` L282–291

- method `InputConstants#grabMouse` L222–227

- field `InputConstants.Type#KEYBOARD` L305–318

- field `InputConstants#LOGGER` L27–27

### `com/mojang/blaze3d/pipeline/RenderPipeline.java`

- class `RenderPipeline` L28–409

- method `RenderPipeline.Builder#withSnippet` L279–337

- method `RenderPipeline.Builder#build` L355–392

- method `RenderPipeline#RenderPipeline` L41–65

- method `RenderPipeline.Builder#buildSnippet` L339–353

- field `RenderPipeline#location` L29–29

- field `RenderPipeline#shaders` L30–30

### `com/mojang/blaze3d/platform/NativeLibrariesBootstrap.java`

- class `NativeLibrariesBootstrap` L55–372

- method `NativeLibrariesBootstrap#loadLibraries` L59–112

- method `NativeLibrariesBootstrap#createAndCheckDirectory` L129–157

- method `NativeLibrariesBootstrap#loadLWJGLLibrary` L198–226

- method `NativeLibrariesBootstrap#listLibrariesDirectory` L228–253

- field `NativeLibrariesBootstrap#LOGGER` L56–56

- field `NativeLibrariesBootstrap#HEX_FORMAT` L57–57

### `com/mojang/blaze3d/vertex/TlsfAllocator.java`

- class `TlsfAllocator` L9–357

- method `TlsfAllocator#allocate` L137–173

- method `TlsfAllocator#printAllocatorStatistics` L246–268

- method `TlsfAllocator#mergeBlockWithPrevious` L175–196

- method `TlsfAllocator#removeFreeBlock` L95–115

- field `TlsfAllocator#SECOND_LEVEL_BIN_LOG2` L10–10

- field `TlsfAllocator#SECOND_LEVEL_BIN_COUNT` L11–11

## 跨模块关系（静态导入证据）

- 依赖 [工具](util.md)：`com/mojang/blaze3d/Blaze3D.java:6` 导入 `net.minecraft.util.TimeUtil`

- 依赖 [基础设施](base.md)：`com/mojang/blaze3d/TracyFrameCapture.java:6` 导入 `com.mojang.renderpearl.api.GpuFormat`

- 依赖 [渲染](client-renderer.md)：`com/mojang/blaze3d/TracyFrameCapture.java:15` 导入 `net.minecraft.client.renderer.RenderPassLayouts`

- 依赖 [客户端](client.md)：`com/mojang/blaze3d/audio/Channel.java:8` 导入 `net.minecraft.client.sounds.AudioStream`

- 依赖 [物理](world-phys.md)：`com/mojang/blaze3d/audio/Channel.java:9` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [界面](client-gui.md)：`com/mojang/blaze3d/audio/Library.java:9` 导入 `net.minecraft.client.gui.components.debug.DebugFact`

- 依赖 [资源标识](resources.md)：`com/mojang/blaze3d/pipeline/GlslCompiler.java:13` 导入 `net.minecraft.resources.Identifier`

- 依赖 [服务端](server.md)：`com/mojang/blaze3d/platform/ClientShutdownWatchdog.java:9` 导入 `net.minecraft.server.dedicated.ServerWatchdog`

- 依赖 [资源包](server-packs.md)：`com/mojang/blaze3d/platform/IconSet.java:7` 导入 `net.minecraft.server.packs.PackMetadataResources`

- 依赖 [文本](network-chat.md)：`com/mojang/blaze3d/platform/InputConstants.java:20` 导入 `net.minecraft.network.chat.Component`

- 依赖 [世界](world-level.md)：`com/mojang/blaze3d/platform/Lighting.java:10` 导入 `net.minecraft.world.level.CardinalLighting`

- 依赖 [纹理](client-renderer-texture.md)：`com/mojang/blaze3d/vertex/QuadInstance.java:3` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 依赖 [客户端资源](client-resources.md)：`com/mojang/blaze3d/vertex/SectionBufferBuilder.java:9` 导入 `net.minecraft.client.resources.model.geometry.BakedQuad`

- 依赖 [核心容器](core.md)：`com/mojang/blaze3d/vertex/SheetedDecalTextureGenerator.java:3` 导入 `net.minecraft.core.Direction`

- 依赖 [模型](client-model.md)：`com/mojang/blaze3d/vertex/VertexConsumer.java:3` 导入 `net.minecraft.client.model.geom.builders.UVPair`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:4` 导入 `com.mojang.blaze3d.Blaze3D`

- 被引用 [客户端](client.md)：`net/minecraft/client/GameNarrator.java:3` 导入 `com.mojang.blaze3d.platform.MessageBox`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:6` 导入 `com.mojang.blaze3d.font.GlyphInfo`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/ArmedModel.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:5` 导入 `com.mojang.blaze3d.systems.RenderSystem`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ElderGuardianParticleGroup.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CloudRenderer.java:3` 导入 `com.mojang.blaze3d.buffers.Std140Builder`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:3` 导入 `com.mojang.blaze3d.platform.NativeImage`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/LegacyStuffWrapper.java:3` 导入 `com.mojang.blaze3d.platform.NativeImage`

## 排错

后端差异先核对上下文能力与资源生命周期。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic com-mojang-blaze3d RenderSystem
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref RenderSystem
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "com/mojang/blaze3d/systems/RenderSystem.java:44"
```

## 包覆盖

- `com.mojang.blaze3d`：5 文件

- `com.mojang.blaze3d.audio`：12 文件

- `com.mojang.blaze3d.buffers`：3 文件

- `com.mojang.blaze3d.font`：7 文件

- `com.mojang.blaze3d.framegraph`：3 文件

- `com.mojang.blaze3d.pipeline`：9 文件

- `com.mojang.blaze3d.platform`：23 文件

- `com.mojang.blaze3d.platform.cursor`：3 文件

- `com.mojang.blaze3d.resource`：6 文件

- `com.mojang.blaze3d.systems`：4 文件

- `com.mojang.blaze3d.vertex`：18 文件
