# 实体渲染 · 26.4

[全局地图](index.md)

## 工作流

从实体类型追到渲染器选择与姿态变换。

## 关键符号（归档行号）

### `net/minecraft/client/renderer/entity/EntityRenderDispatcher.java`

- class `EntityRenderDispatcher` L44–226

- method `EntityRenderDispatcher#submit` L148–191

- method `EntityRenderDispatcher#EntityRenderDispatcher` L66–90

- method `EntityRenderDispatcher#onResourceManagerReload` L208–225

- method `EntityRenderDispatcher#extractEntity` L129–142

- field `EntityRenderDispatcher#renderers` L45–45

- field `EntityRenderDispatcher#playerRenderers` L46–46

### `net/minecraft/client/renderer/entity/EntityRenderer.java`

- class `EntityRenderer` L34–350

- method `EntityRenderer#extractRenderState` L161–243

- method `EntityRenderer#extractShadow` L282–316

- method `EntityRenderer#shouldRender` L61–88

- method `EntityRenderer#extractNameTags` L249–268

- field `EntityRenderer#SHADOW_POWER_FALLOFF_Y` L35–35

- field `EntityRenderer#MAX_SHADOW_RADIUS` L36–36

### `net/minecraft/client/renderer/entity/LivingEntityRenderer.java`

- class `LivingEntityRenderer` L38–321

- method `LivingEntityRenderer#extractRenderState` L240–298

- method `LivingEntityRenderer#submit` L72–108

- method `LivingEntityRenderer#setupRotations` L153–183

- method `LivingEntityRenderer#shouldShowName` L196–225

- field `LivingEntityRenderer#EYE_BED_OFFSET` L41–41

- field `LivingEntityRenderer#model` L42–42

### `net/minecraft/client/renderer/entity/EntityRenderers.java`

- class `EntityRenderers` L29–317

- method `EntityRenderers#bootstrap` L32–258

- method `EntityRenderers#createEntityRenderers` L270–286

- method `EntityRenderers#collectMissingEntityRenderers` L302–316

- method `EntityRenderers#createAvatarRenderers` L288–296

- field `EntityRenderers#LOGGER` L30–30

### `net/minecraft/client/renderer/entity/player/AvatarRenderer.java`

- class `AvatarRenderer` L44–295

- method `AvatarRenderer#getArmPose` L88–133

- method `AvatarRenderer#extractRenderState` L157–186

- method `AvatarRenderer#setupRotations` L258–282

- method `AvatarRenderer#AvatarRenderer` L45–65

### `net/minecraft/client/renderer/entity/DisplayRenderer.java`

- class `DisplayRenderer` L30–276

- method `DisplayRenderer.TextDisplayRenderer#submitInner` L228–274

- method `DisplayRenderer#submit` L74–86

- method `DisplayRenderer.TextDisplayRenderer#splitLines` L214–226

- method `DisplayRenderer.ItemDisplayRenderer#submitInner` L182–193

- field `DisplayRenderer#BLOCK_DISPLAY_CONTEXT` L31–31

- field `DisplayRenderer#entityRenderDispatcher` L32–32

### `net/minecraft/client/renderer/entity/EnderDragonRenderer.java`

- class `EnderDragonRenderer` L28–228

- method `EnderDragonRenderer#submitCrystalBeams` L136–197

- method `EnderDragonRenderer#submit` L45–89

- method `EnderDragonRenderer#submitRays` L91–134

- method `EnderDragonRenderer#extractRenderState` L203–223

- field `EnderDragonRenderer#CRYSTAL_BEAM_LOCATION` L29–29

- field `EnderDragonRenderer#DRAGON_EXPLODING_LOCATION` L30–30

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:144` 导入 `net.minecraft.client.renderer.entity.EntityRenderDispatcher`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:33` 导入 `net.minecraft.client.renderer.entity.state.EntityRenderState`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AnimationUtils.java:4` 导入 `net.minecraft.client.renderer.entity.state.UndeadRenderState`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:61` 导入 `net.minecraft.client.renderer.entity.state.EntityRenderState`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ElderGuardianParticle.java:7` 导入 `net.minecraft.client.renderer.entity.ElderGuardianRenderer`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:7` 导入 `net.minecraft.client.renderer.entity.player.AvatarRenderer`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 依赖 [基础设施](base.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:4` 导入 `com.mojang.math.Axis`

- 依赖 [模型](client-model.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:5` 导入 `net.minecraft.client.model.EntityModel`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:6` 导入 `net.minecraft.client.renderer.SubmitNodeCollector`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:9` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:10` 导入 `net.minecraft.resources.Identifier`

- 依赖 [工具](util.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:11` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:12` 导入 `net.minecraft.world.entity.vehicle.boat.AbstractBoat`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/renderer/entity/AbstractMinecartRenderer.java:20` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [物品](world-item.md)：`net/minecraft/client/renderer/entity/AbstractSkeletonRenderer.java:10` 导入 `net.minecraft.world.item.Items`

- 依赖 [核心容器](core.md)：`net/minecraft/client/renderer/entity/AllayRenderer.java:8` 导入 `net.minecraft.core.BlockPos`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/renderer/entity/ArrowRenderer.java:12` 导入 `net.minecraft.world.entity.projectile.arrow.AbstractArrow`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/renderer/entity/CamelHuskRenderer.java:7` 导入 `net.minecraft.client.resources.model.EquipmentClientInfo`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/renderer/entity/CopperGolemRenderer.java:15` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/renderer/entity/CopperGolemRenderer.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [客户端](client.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:8` 导入 `net.minecraft.client.Camera`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:10` 导入 `net.minecraft.client.gui.Font`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:22` 导入 `net.minecraft.network.chat.Component`

- 依赖 [世界](world-level.md)：`net/minecraft/client/renderer/entity/EnderDragonRenderer.java:22` 导入 `net.minecraft.world.level.dimension.end.EnderDragonFight`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/client/renderer/entity/EnderDragonRenderer.java:23` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:32` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:38` 导入 `net.minecraft.world.entity.player.PlayerModelType`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/renderer/entity/EntityRenderer.java:15` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/renderer/entity/EntityRenderer.java:26` 导入 `net.minecraft.world.level.block.RenderShape`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/renderer/entity/EntityRenderer.java:28` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/renderer/entity/EntityRenderers.java:19` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/renderer/entity/FallingBlockRenderer.java:4` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 依赖 [标签](tags.md)：`net/minecraft/client/renderer/entity/HumanoidMobRenderer.java:11` 导入 `net.minecraft.tags.ItemTags`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/client/renderer/entity/LivingEntityRenderer.java:28` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/renderer/entity/LivingEntityRenderer.java:35` 导入 `net.minecraft.world.scores.Team`

- 依赖 [数据生成](data.md)：`net/minecraft/client/renderer/entity/PaintingRenderer.java:16` 导入 `net.minecraft.data.AtlasIds`

## 排错

错位检查插值与相机原点。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-renderer-entity EntityRenderDispatcher
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref EntityRenderDispatcher
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:44"
```

## 包覆盖

- `net.minecraft.client.renderer.entity`：137 文件

- `net.minecraft.client.renderer.entity.layers`：52 文件

- `net.minecraft.client.renderer.entity.player`：2 文件

- `net.minecraft.client.renderer.entity.state`：103 文件
