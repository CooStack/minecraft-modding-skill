# 实体渲染 · 1.21.1

[全局地图](index.md)

## 工作流

从实体类型追到渲染器选择与姿态变换。

## 关键符号（归档行号）

### `net/minecraft/client/renderer/entity/EntityRenderDispatcher.java`

- class `EntityRenderDispatcher` L59–478

- method `EntityRenderDispatcher#renderHitbox` L220–289

- method `EntityRenderDispatcher#render` L139–192

- method `EntityRenderDispatcher#renderBlockShadow` L389–438

- method `EntityRenderDispatcher#renderFlame` L306–345

- field `EntityRenderDispatcher#SHADOW_RENDER_TYPE` L60–60

- field `EntityRenderDispatcher#MAX_SHADOW_RADIUS` L61–61

### `net/minecraft/client/renderer/entity/EnderDragonRenderer.java`

- class `EnderDragonRenderer` L29–487

- method `EnderDragonRenderer.DragonModel#renderToBuffer` L350–459

- method `EnderDragonRenderer#createBodyLayer` L199–290

- method `EnderDragonRenderer#renderCrystalBeams` L141–193

- method `EnderDragonRenderer#render` L47–94

- field `EnderDragonRenderer#CRYSTAL_BEAM_LOCATION` L30–30

- field `EnderDragonRenderer#DRAGON_EXPLODING_LOCATION` L31–31

### `net/minecraft/client/renderer/entity/LivingEntityRenderer.java`

- class `LivingEntityRenderer` L31–276

- method `LivingEntityRenderer#render` L52–137

- method `LivingEntityRenderer#shouldShowName` L229–260

- method `LivingEntityRenderer#setupRotations` L178–208

- method `LivingEntityRenderer#sleepDirectionToRotation` L159–172

- field `LivingEntityRenderer#LOGGER` L32–32

- field `LivingEntityRenderer#EYE_BED_OFFSET` L33–33

### `net/minecraft/client/renderer/entity/ItemRenderer.java`

- class `ItemRenderer` L48–260

- method `ItemRenderer#render` L102–158

- method `ItemRenderer#renderQuadList` L192–208

- method `ItemRenderer#renderStatic` L238–254

- method `ItemRenderer#ItemRenderer` L70–83

- field `ItemRenderer#SPYGLASS_IN_HAND_MODEL` L61–63

- field `ItemRenderer#ENCHANTED_GLINT_ENTITY` L49–49

### `net/minecraft/client/renderer/entity/DisplayRenderer.java`

- class `DisplayRenderer` L29–253

- method `DisplayRenderer.TextDisplayRenderer#renderInner` L191–251

- method `DisplayRenderer.ItemDisplayRenderer#renderInner` L140–160

- method `DisplayRenderer#render` L41–60

- method `DisplayRenderer#calculateOrientation` L62–77

- field `DisplayRenderer#entityRenderDispatcher` L30–30

- field `DisplayRenderer.BlockDisplayRenderer#blockRenderer` L102–102

### `net/minecraft/client/renderer/entity/player/PlayerRenderer.java`

- class `PlayerRenderer` L47–243

- method `PlayerRenderer#getArmPose` L109–149

- method `PlayerRenderer#setupRotations` L211–242

- method `PlayerRenderer#setModelProperties` L78–107

- method `PlayerRenderer#renderNameTag` L160–185

### `net/minecraft/client/renderer/entity/EntityRenderers.java`

- class `EntityRenderers` L22–214

- method `EntityRenderers#validateRegistrations` L57–68

- method `EntityRenderers#createEntityRenderers` L33–43

- method `EntityRenderers#createPlayerRenderers` L45–55

- method `EntityRenderers#register` L29–31

- field `EntityRenderers#PLAYER_PROVIDERS` L25–27

- field `EntityRenderers#LOGGER` L23–23

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:141` 导入 `net.minecraft.client.renderer.entity.EntityRenderDispatcher`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/PlayerTabOverlay.java:20` 导入 `net.minecraft.client.renderer.entity.LivingEntityRenderer`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/geom/LayerDefinitions.java:104` 导入 `net.minecraft.client.renderer.entity.EndCrystalRenderer`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ItemPickupParticle.java:9` 导入 `net.minecraft.client.renderer.entity.EntityRenderDispatcher`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:18` 导入 `net.minecraft.client.renderer.entity.ItemRenderer`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/renderer/entity/AbstractHorseRenderer.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 依赖 [模型](client-model.md)：`net/minecraft/client/renderer/entity/AbstractHorseRenderer.java:4` 导入 `net.minecraft.client.model.HorseModel`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/renderer/entity/AbstractHorseRenderer.java:5` 导入 `net.minecraft.world.entity.animal.horse.AbstractHorse`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/renderer/entity/AbstractZombieRenderer.java:5` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [核心容器](core.md)：`net/minecraft/client/renderer/entity/AllayRenderer.java:6` 导入 `net.minecraft.core.BlockPos`

- 依赖 [基础设施](base.md)：`net/minecraft/client/renderer/entity/ArmorStandRenderer.java:4` 导入 `com.mojang.math.Axis`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/renderer/entity/ArmorStandRenderer.java:9` 导入 `net.minecraft.client.renderer.RenderType`

- 依赖 [工具](util.md)：`net/minecraft/client/renderer/entity/ArmorStandRenderer.java:15` 导入 `net.minecraft.util.Mth`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/entity/ArrowRenderer.java:8` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/renderer/entity/ArrowRenderer.java:10` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/renderer/entity/CatRenderer.java:12` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/renderer/entity/CatRenderer.java:13` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [客户端](client.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:10` 导入 `net.minecraft.client.Camera`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:12` 导入 `net.minecraft.client.gui.Font`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:18` 导入 `net.minecraft.network.chat.Component`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/renderer/entity/EndermanRenderer.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:29` 导入 `net.minecraft.client.resources.PlayerSkin`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:34` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:35` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [世界](world-level.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:45` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:47` 导入 `net.minecraft.world.level.block.RenderShape`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:49` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/renderer/entity/EntityRenderers.java:13` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [物品](world-item.md)：`net/minecraft/client/renderer/entity/FireworkEntityRenderer.java:10` 导入 `net.minecraft.world.item.ItemDisplayContext`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/renderer/entity/ItemFrameRenderer.java:15` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/renderer/entity/ItemRenderer.java:14` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 依赖 [标签](tags.md)：`net/minecraft/client/renderer/entity/ItemRenderer.java:31` 导入 `net.minecraft.tags.ItemTags`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/renderer/entity/LivingEntityRenderer.java:25` 导入 `net.minecraft.world.scores.Team`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/renderer/entity/layers/ParrotOnShoulderLayer.java:13` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/Material.java:11` 导入 `net.minecraft.client.renderer.entity.ItemRenderer`

## 排错

错位检查插值与相机原点。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-renderer-entity EntityRenderDispatcher
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref EntityRenderDispatcher
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:59"
```

## 包覆盖

- `net.minecraft.client.renderer.entity`：119 文件

- `net.minecraft.client.renderer.entity.layers`：48 文件

- `net.minecraft.client.renderer.entity.player`：2 文件
