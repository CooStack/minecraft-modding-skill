# 渲染 · 26.4

[全局地图](index.md)

## 工作流

从帧入口追到世界绘制和后处理。

## 关键符号（归档行号）

### `net/minecraft/client/renderer/GameRenderer.java`

- class `GameRenderer` L98–834

- method `GameRenderer#render` L461–510

- method `GameRenderer#render3dHud` L666–713

- method `GameRenderer#GameRenderer` L140–178

- method `GameRenderer#renderItemInHand` L373–411

- field `GameRenderer#BLUR_POST_CHAIN_ID` L99–99

- field `GameRenderer#END_OF_FRAME_POST_EFFECT` L100–100

### `net/minecraft/client/renderer/LevelRenderer.java`

- class `LevelRenderer` L102–1470

- method `LevelRenderer#render` L171–321

- method `LevelRenderer#addMainPass` L444–555

- method `LevelRenderer#extractSectionDrawGroups` L817–908

- method `LevelRenderer#executeOit` L678–758

- field `LevelRenderer#OIT_NUMBER_OF_DEPTH_BINS` L103–103

- field `LevelRenderer#OIT_TRANSMITTANCE_TARGET_COUNT` L104–104

### `net/minecraft/client/renderer/pipeline/RenderPipelines.java`

- class `RenderPipelines` L43–1248

- method `RenderPipelines#dynamicPipelinesToPrecompile` L357–448

- method `RenderPipelines#entity` L658–733

- method `RenderPipelines#sky` L1077–1150

- method `RenderPipelines#terrain` L560–622

- field `RenderPipelines#GLINT` L120–136

- field `RenderPipelines#LEASH` L106–119

### `net/minecraft/client/renderer/rendertype/RenderTypes.java`

- class `RenderTypes` L22–866

- method `RenderTypes#energySwirl` L750–761

- method `RenderTypes#breezeWind` L738–748

- method `RenderTypes#solidMovingBlock` L610–612

- method `RenderTypes#cutoutMovingBlock` L614–616

- field `RenderTypes#ARMOR_CUTOUT_NO_CULL_GLINT` L87–103

- field `RenderTypes#WOLF_ARMOR_CRACKS` L134–150

### `net/minecraft/client/renderer/LevelEventHandler.java`

- class `LevelEventHandler` L53–729

- method `LevelEventHandler#levelEvent` L83–632

- method `LevelEventHandler#potionSplashParticles` L694–728

- method `LevelEventHandler#globalLevelEvent` L63–81

- method `LevelEventHandler#shootParticles` L647–663

- field `LevelEventHandler#minecraft` L54–54

- field `LevelEventHandler#level` L55–55

### `net/minecraft/client/renderer/block/BlockModelLighter.java`

- class `BlockModelLighter` L16–728

- method `BlockModelLighter#prepareQuadAmbientOcclusion` L34–203

- method `BlockModelLighter#prepareQuadShape` L225–280

- method `BlockModelLighter.Cache#getShadeBrightness` L685–704

- method `BlockModelLighter#prepareQuadFlat` L205–223

- field `BlockModelLighter.AdjacencyInfo#DOWN` L296–340

- field `BlockModelLighter.AdjacencyInfo#UP` L341–385

### `net/minecraft/client/renderer/extract/LevelExtractor.java`

- class `LevelExtractor` L87–666

- method `LevelExtractor#extract` L112–245

- method `LevelExtractor#extractPlayerState` L433–483

- method `LevelExtractor#extractVisibleBlockEntities` L319–368

- method `LevelExtractor#extractVisibleEntities` L265–293

- field `LevelExtractor#CHUNK_VISIBILITY_THRESHOLD` L88–88

- field `LevelExtractor#minecraft` L89–89

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/TracyFrameCapture.java:15` 导入 `net.minecraft.client.renderer.RenderPassLayouts`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:73` 导入 `net.minecraft.client.renderer.PlayerSkinRenderCache`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:8` 导入 `net.minecraft.client.renderer.Projection`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/ActiveTextCollector.java:9` 导入 `net.minecraft.client.renderer.state.gui.GuiTextRenderState`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/EntityModel.java:6` 导入 `net.minecraft.client.renderer.rendertype.RenderType`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:40` 导入 `net.minecraft.client.renderer.BiomeColors`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BreakingItemParticle.java:5` 导入 `net.minecraft.client.renderer.item.ItemStackRenderState`

- 依赖 [基础设施](base.md)：`net/minecraft/client/renderer/BindGroupLayouts.java:3` 导入 `com.mojang.renderpearl.api.GpuFormat`

- 依赖 [核心容器](core.md)：`net/minecraft/client/renderer/BiomeColors.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/client/renderer/BiomeColors.java:5` 导入 `net.minecraft.world.level.ColorResolver`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/renderer/BiomeColors.java:6` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/renderer/CloudRenderer.java:3` 导入 `com.mojang.blaze3d.buffers.Std140Builder`

- 依赖 [客户端](client.md)：`net/minecraft/client/renderer/CloudRenderer.java:17` 导入 `net.minecraft.client.CloudStatus`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/renderer/CloudRenderer.java:20` 导入 `net.minecraft.resources.Identifier`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/renderer/CloudRenderer.java:21` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [工具](util.md)：`net/minecraft/client/renderer/CloudRenderer.java:23` 导入 `net.minecraft.util.ARGB`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/renderer/CloudRenderer.java:26` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/CubeMap.java:19` 导入 `net.minecraft.client.renderer.texture.CubemapTextureProvider`

- 依赖 [模型](client-model.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:6` 导入 `net.minecraft.client.model.effects.SpearAnimations`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:7` 导入 `net.minecraft.client.renderer.entity.player.AvatarRenderer`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:15` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:18` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:19` 导入 `net.minecraft.world.entity.HumanoidArm`

- 依赖 [物品](world-item.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:21` 导入 `net.minecraft.world.item.CrossbowItem`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/renderer/GameRenderer.java:41` 导入 `net.minecraft.client.gui.GuiPipeline`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/renderer/GameRenderer.java:49` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/renderer/GameRenderer.java:62` 导入 `net.minecraft.client.resources.model.ModelManager`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/renderer/GameRenderer.java:76` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/renderer/GameRenderer.java:83` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/renderer/GameRenderer.java:86` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/renderer/LevelEventHandler.java:14` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/renderer/LevelEventHandler.java:22` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [声音](sounds.md)：`net/minecraft/client/renderer/LevelEventHandler.java:23` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/renderer/LevelEventHandler.java:38` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/renderer/LevelEventHandler.java:45` 导入 `net.minecraft.world.level.block.entity.trialspawner.TrialSpawner`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/renderer/LevelRenderer.java:93` 导入 `net.minecraft.world.level.material.FogType`

- 依赖 [数据生成](data.md)：`net/minecraft/client/renderer/MapRenderer.java:13` 导入 `net.minecraft.data.AtlasIds`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/client/renderer/Octree.java:8` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/renderer/OrderedSubmitNodeCollector.java:21` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端](server.md)：`net/minecraft/client/renderer/PlayerSkinRenderCache.java:18` 导入 `net.minecraft.server.players.ProfileResolver`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/renderer/SectionOcclusionGraph.java:35` 导入 `net.minecraft.server.level.ChunkTrackingView`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/client/renderer/WeatherEffectRenderer.java:33` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/client/renderer/block/BlockAndTintGetter.java:10` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/renderer/chunk/RenderRegionCache.java:8` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/renderer/debug/BeeDebugRenderer.java:19` 导入 `net.minecraft.network.protocol.game.DebugEntityNameGenerator`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/renderer/debug/DebugRenderer.java:13` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/client/renderer/debug/PathfindingRenderer.java:13` 导入 `net.minecraft.world.level.pathfinder.Node`

- 依赖 [标签](tags.md)：`net/minecraft/client/renderer/debug/WaterDebugRenderer.java:9` 导入 `net.minecraft.tags.FluidTags`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:6` 导入 `net.minecraft.client.renderer.SubmitNodeCollector`

- 依赖 [粒子](client-particle.md)：`net/minecraft/client/renderer/feature/QuadParticleFeatureRenderer.java:16` 导入 `net.minecraft.client.particle.SingleQuadParticle`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/SpriteContents.java:33` 导入 `net.minecraft.client.renderer.pipeline.RenderPipelines`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BlockStateModelLoader.java:16` 导入 `net.minecraft.client.renderer.block.dispatch.BlockStateModel`

## 排错

缺画面先核对目标绑定、深度状态与提交时机。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-renderer GameRenderer
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref GameRenderer
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/renderer/GameRenderer.java:98"
```

## 包覆盖

- `net.minecraft.client.renderer`：56 文件

- `net.minecraft.client.renderer.block`：16 文件

- `net.minecraft.client.renderer.block.dispatch`：11 文件

- `net.minecraft.client.renderer.block.dispatch.multipart`：6 文件

- `net.minecraft.client.renderer.block.model`：8 文件

- `net.minecraft.client.renderer.block.model.properties`：1 文件

- `net.minecraft.client.renderer.block.model.properties.conditional`：3 文件

- `net.minecraft.client.renderer.block.model.properties.select`：3 文件

- `net.minecraft.client.renderer.blockentity`：33 文件

- `net.minecraft.client.renderer.blockentity.state`：27 文件

- `net.minecraft.client.renderer.chunk`：15 文件

- `net.minecraft.client.renderer.culling`：2 文件

- `net.minecraft.client.renderer.debug`：29 文件

- `net.minecraft.client.renderer.extract`：3 文件

- `net.minecraft.client.renderer.feature`：19 文件

- `net.minecraft.client.renderer.feature.phase`：4 文件

- `net.minecraft.client.renderer.feature.submit`：4 文件

- `net.minecraft.client.renderer.fog`：3 文件

- `net.minecraft.client.renderer.fog.environment`：9 文件

- `net.minecraft.client.renderer.gizmos`：2 文件

- `net.minecraft.client.renderer.item`：17 文件

- `net.minecraft.client.renderer.item.properties`：1 文件

- `net.minecraft.client.renderer.item.properties.conditional`：17 文件

- `net.minecraft.client.renderer.item.properties.numeric`：15 文件

- `net.minecraft.client.renderer.item.properties.select`：13 文件

- `net.minecraft.client.renderer.oit`：2 文件

- `net.minecraft.client.renderer.pipeline`：2 文件

- `net.minecraft.client.renderer.pipeline.variant`：12 文件

- `net.minecraft.client.renderer.rendertype`：7 文件

- `net.minecraft.client.renderer.special`：17 文件

- `net.minecraft.client.renderer.state`：6 文件

- `net.minecraft.client.renderer.state.gui`：11 文件

- `net.minecraft.client.renderer.state.gui.pip`：8 文件

- `net.minecraft.client.renderer.state.level`：17 文件
