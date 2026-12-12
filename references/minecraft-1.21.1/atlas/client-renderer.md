# 渲染 · 1.21.1

[全局地图](index.md)

## 工作流

从帧入口追到世界绘制和后处理。

## 关键符号（归档行号）

### `net/minecraft/client/renderer/GameRenderer.java`

- class `GameRenderer` L87–1673

- method `GameRenderer#reloadShaders` L430–728

- method `GameRenderer#render` L991–1139

- method `GameRenderer#renderLevel` L1215–1269

- method `GameRenderer#createReloadListener` L358–398

- field `GameRenderer#NAUSEA_LOCATION` L88–88

- field `GameRenderer#BLUR_LOCATION` L89–89

### `net/minecraft/client/renderer/LevelRenderer.java`

- class `LevelRenderer` L147–3570

- method `LevelRenderer#levelEvent` L2655–3438

- method `LevelRenderer#renderLevel` L906–1199

- method `LevelRenderer#buildClouds` L1736–1913

- method `LevelRenderer#renderSnowAndRain` L258–418

- field `LevelRenderer#LOGGER` L148–148

- field `LevelRenderer#SECTION_SIZE` L149–149

### `net/minecraft/client/renderer/RenderType.java`

- class `RenderType` L21–1457

- method `RenderType.CompositeState#CompositeState` L1275–1320

- method `RenderType.CompositeRenderType#CompositeRenderType` L1211–1235

- method `RenderType#breezeWind` L894–912

- method `RenderType#energySwirl` L914–932

- field `RenderType#CRUMBLING` L374–393

- field `RenderType#EYES` L254–272

### `net/minecraft/client/renderer/block/ModelBlockRenderer.java`

- class `ModelBlockRenderer` L31–1044

- method `ModelBlockRenderer.AmbientOcclusionFace#calculate` L703–874

- method `ModelBlockRenderer#calculateShape` L227–298

- method `ModelBlockRenderer#putQuadData` L182–225

- method `ModelBlockRenderer#tesselateWithAO` L74–111

- field `ModelBlockRenderer.AdjacencyInfo#DOWN` L387–431

- field `ModelBlockRenderer.AdjacencyInfo#UP` L432–476

### `net/minecraft/client/renderer/RenderStateShard.java`

- class `RenderStateShard` L22–686

- method `RenderStateShard.WriteMaskStateShard#WriteMaskStateShard` L659–679

- method `RenderStateShard.LineStateShard#LineStateShard` L491–506

- method `RenderStateShard.DepthTestStateShard#DepthTestStateShard` L427–440

- method `RenderStateShard.MultiTextureStateShard#MultiTextureStateShard` L518–530

- field `RenderStateShard#TRANSLUCENT_TRANSPARENCY` L76–91

- field `RenderStateShard#GLINT_TRANSPARENCY` L50–62

### `net/minecraft/client/renderer/chunk/SectionRenderDispatcher.java`

- class `SectionRenderDispatcher` L54–666

- method `SectionRenderDispatcher.RenderSection.RebuildTask#doTask` L538–585

- method `SectionRenderDispatcher.RenderSection.ResortTransparencyTask#doTask` L611–652

- method `SectionRenderDispatcher#runTask` L93–125

- method `SectionRenderDispatcher#pollTask` L128–145

- field `SectionRenderDispatcher.CompiledSection#UNCOMPILED` L257–262

- field `SectionRenderDispatcher.CompiledSection#EMPTY` L263–268

### `net/minecraft/client/renderer/ItemInHandRenderer.java`

- class `ItemInHandRenderer` L34–612

- method `ItemInHandRenderer#renderArmWithItem` L382–551

- method `ItemInHandRenderer#tick` L553–583

- method `ItemInHandRenderer#renderPlayerArm` L241–266

- method `ItemInHandRenderer#renderItem` L125–149

- field `ItemInHandRenderer#MAP_BACKGROUND_CHECKERBOARD` L36–38

- field `ItemInHandRenderer#MAP_BACKGROUND` L35–35

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/pipeline/RenderTarget.java:13` 导入 `net.minecraft.client.renderer.ShaderInstance`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:130` 导入 `net.minecraft.client.renderer.BlockEntityWithoutLevelRenderer`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:16` 导入 `net.minecraft.client.renderer.MultiBufferSource`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AgeableHierarchicalModel.java:6` 导入 `net.minecraft.client.renderer.RenderType`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:25` 导入 `net.minecraft.client.renderer.BiomeColors`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ItemPickupParticle.java:7` 导入 `net.minecraft.client.renderer.MultiBufferSource`

- 依赖 [核心容器](core.md)：`net/minecraft/client/renderer/BiomeColors.java:3` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/client/renderer/BiomeColors.java:4` 导入 `net.minecraft.world.level.BlockAndTintGetter`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/renderer/BiomeColors.java:6` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 依赖 [客户端](client.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:9` 导入 `net.minecraft.client.Minecraft`

- 依赖 [模型](client-model.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:10` 导入 `net.minecraft.client.model.ShieldModel`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:18` 导入 `net.minecraft.client.renderer.entity.ItemRenderer`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:19` 导入 `net.minecraft.client.resources.model.Material`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:22` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:23` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [物品](world-item.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:25` 导入 `net.minecraft.world.item.BlockItem`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:32` 导入 `net.minecraft.world.level.block.AbstractBannerBlock`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:39` 导入 `net.minecraft.world.level.block.entity.BannerBlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:49` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/CubeMap.java:13` 导入 `net.minecraft.client.renderer.texture.TextureManager`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/renderer/CubeMap.java:14` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [基础设施](base.md)：`net/minecraft/client/renderer/DimensionSpecialEffects.java:6` 导入 `net.minecraft.Util`

- 依赖 [工具](util.md)：`net/minecraft/client/renderer/DimensionSpecialEffects.java:8` 导入 `net.minecraft.util.Mth`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/renderer/DimensionSpecialEffects.java:11` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [服务端](server.md)：`net/minecraft/client/renderer/EffectInstance.java:29` 导入 `net.minecraft.server.ChainedJsonException`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/renderer/FogRenderer.java:10` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 依赖 [标签](tags.md)：`net/minecraft/client/renderer/FogRenderer.java:14` 导入 `net.minecraft.tags.BiomeTags`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/renderer/FogRenderer.java:17` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/renderer/FogRenderer.java:20` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/renderer/FogRenderer.java:24` 导入 `net.minecraft.world.level.material.FogType`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/renderer/GameRenderer.java:39` 导入 `net.minecraft.client.gui.GuiGraphics`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/renderer/GameRenderer.java:47` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/renderer/GameRenderer.java:64` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/renderer/GameRenderer.java:65` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/renderer/ItemInHandRenderer.java:18` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [粒子](client-particle.md)：`net/minecraft/client/renderer/LevelRenderer.java:54` 导入 `net.minecraft.client.particle.Particle`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/renderer/LevelRenderer.java:69` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/renderer/LevelRenderer.java:77` 导入 `net.minecraft.nbt.NbtOps`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/renderer/LevelRenderer.java:78` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/renderer/LevelRenderer.java:80` 导入 `net.minecraft.server.level.BlockDestructionProgress`

- 依赖 [声音](sounds.md)：`net/minecraft/client/renderer/LevelRenderer.java:84` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/client/renderer/LevelRenderer.java:125` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/client/renderer/LevelRenderer.java:126` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/renderer/chunk/RenderChunk.java:15` 导入 `net.minecraft.world.level.chunk.EmptyLevelChunk`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/renderer/debug/BeeDebugRenderer.java:23` 导入 `net.minecraft.network.protocol.common.custom.BeeDebugPayload`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/client/renderer/debug/PathfindingRenderer.java:13` 导入 `net.minecraft.world.level.pathfinder.Node`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/client/renderer/debug/StructureRenderer.java:18` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ArmorStandRenderer.java:9` 导入 `net.minecraft.client.renderer.RenderType`

- 依赖 [数据生成](data.md)：`net/minecraft/client/renderer/item/ItemProperties.java:8` 导入 `net.minecraft.data.models.ItemModelGenerators`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/TextureAtlasSprite.java:5` 导入 `net.minecraft.client.renderer.SpriteCoordinateExpander`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/BakedModel.java:5` 导入 `net.minecraft.client.renderer.block.model.BakedQuad`

## 排错

缺画面先核对目标绑定、深度状态与提交时机。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-renderer GameRenderer
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref GameRenderer
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/renderer/GameRenderer.java:87"
```

## 包覆盖

- `net.minecraft.client.renderer`：34 文件

- `net.minecraft.client.renderer.block`：5 文件

- `net.minecraft.client.renderer.block.model`：16 文件

- `net.minecraft.client.renderer.block.model.multipart`：7 文件

- `net.minecraft.client.renderer.blockentity`：28 文件

- `net.minecraft.client.renderer.chunk`：8 文件

- `net.minecraft.client.renderer.culling`：2 文件

- `net.minecraft.client.renderer.debug`：23 文件

- `net.minecraft.client.renderer.item`：5 文件
