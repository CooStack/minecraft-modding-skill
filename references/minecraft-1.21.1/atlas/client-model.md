# 模型 · 1.21.1

[全局地图](index.md)

## 工作流

从层定义追到姿态重置与部件绘制。

## 关键符号（归档行号）

### `net/minecraft/client/model/geom/ModelPart.java`

- class `ModelPart` L19–436

- method `ModelPart.Cube#Cube` L205–345

- method `ModelPart.Polygon#Polygon` L375–407

- method `ModelPart.Cube#compile` L347–367

- method `ModelPart#render` L110–126

- field `ModelPart#DEFAULT_SCALE` L20–20

- field `ModelPart#x` L21–21

### `net/minecraft/client/model/HumanoidModel.java`

- class `HumanoidModel` L22–471

- method `HumanoidModel#setupAnim` L118–268

- method `HumanoidModel#poseRightArm` L270–310

- method `HumanoidModel#poseLeftArm` L312–352

- method `HumanoidModel#createMesh` L62–101

- field `HumanoidModel#OVERLAY_SCALE` L23–23

- field `HumanoidModel#HAT_OVERLAY_SCALE` L24–24

### `net/minecraft/client/model/geom/LayerDefinitions.java`

- class `LayerDefinitions` L114–340

- method `LayerDefinitions#createRoots` L119–339

- field `LayerDefinitions#FISH_PATTERN_DEFORMATION` L115–115

- field `LayerDefinitions#OUTER_ARMOR_DEFORMATION` L116–116

### `net/minecraft/client/model/HorseModel.java`

- class `HorseModel` L16–294

- method `HorseModel#createBodyMesh` L72–174

- method `HorseModel#prepareMobModel` L211–293

- method `HorseModel#HorseModel` L48–70

- method `HorseModel#setupAnim` L176–189

- field `HorseModel#DEG_125` L17–17

- field `HorseModel#DEG_60` L18–18

### `net/minecraft/client/model/geom/builders/CubeListBuilder.java`

- class `CubeListBuilder` L13–280

- method `CubeListBuilder#addBox` L35–68

- method `CubeListBuilder#addBox` L215–246

- method `CubeListBuilder#addBox` L70–94

- method `CubeListBuilder#addBox` L119–142

- field `CubeListBuilder#ALL_VISIBLE` L14–14

- field `CubeListBuilder#cubes` L15–15

### `net/minecraft/client/model/AxolotlModel.java`

- class `AxolotlModel` L20–279

- method `AxolotlModel#createBodyLayer` L47–75

- method `AxolotlModel#setupInitialAnimationValues` L138–166

- method `AxolotlModel#setupAnim` L87–114

- method `AxolotlModel#setupLayStillOnGroundAnimation` L180–199

- field `AxolotlModel#SWIMMING_LEG_XROT` L21–21

- field `AxolotlModel#tail` L22–22

### `net/minecraft/client/model/geom/ModelLayers.java`

- class `ModelLayers` L13–242

- method `ModelLayers#register` L194–201

- method `ModelLayers#register` L190–192

- method `ModelLayers#createLocation` L203–205

- method `ModelLayers#registerInnerArmor` L207–209

- field `ModelLayers#DEFAULT_LAYER` L14–14

- field `ModelLayers#ALL_MODELS` L15–15

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:115` 导入 `net.minecraft.client.model.geom.EntityModelSet`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/PlayerSkinWidget.java:11` 导入 `net.minecraft.client.model.PlayerModel`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/model/AbstractZombieModel.java:4` 导入 `net.minecraft.world.entity.monster.Monster`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/model/AgeableHierarchicalModel.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/model/AgeableHierarchicalModel.java:6` 导入 `net.minecraft.client.renderer.RenderType`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/model/AgeableHierarchicalModel.java:7` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [基础设施](base.md)：`net/minecraft/client/model/AllayModel.java:4` 导入 `com.mojang.math.Axis`

- 依赖 [工具](util.md)：`net/minecraft/client/model/AllayModel.java:13` 导入 `net.minecraft.util.Mth`

- 依赖 [物品](world-item.md)：`net/minecraft/client/model/AnimationUtils.java:8` 导入 `net.minecraft.world.item.CrossbowItem`

- 依赖 [客户端](client.md)：`net/minecraft/client/model/ArmadilloModel.java:3` 导入 `net.minecraft.client.animation.definitions.ArmadilloAnimation`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/model/DrownedModel.java:11` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/model/ElytraModel.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/model/WindChargeModel.java:11` 导入 `net.minecraft.world.entity.projectile.windcharge.AbstractWindCharge`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/model/geom/EntityModelSet.java:6` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/model/geom/LayerDefinitions.java:104` 导入 `net.minecraft.client.renderer.entity.EndCrystalRenderer`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/model/geom/LayerDefinitions.java:109` 导入 `net.minecraft.world.level.block.state.properties.WoodType`

- 依赖 [核心容器](core.md)：`net/minecraft/client/model/geom/ModelPart.java:10` 导入 `net.minecraft.core.Direction`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/MobAppearanceParticle.java:8` 导入 `net.minecraft.client.model.GuardianModel`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:10` 导入 `net.minecraft.client.model.ShieldModel`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractHorseRenderer.java:4` 导入 `net.minecraft.client.model.HorseModel`

## 排错

动画串帧检查共享部件的复位时机。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-model ModelPart
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ModelPart
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/model/geom/ModelPart.java:19"
```

## 包覆盖

- `net.minecraft.client.model`：106 文件

- `net.minecraft.client.model.dragon`：2 文件

- `net.minecraft.client.model.geom`：8 文件

- `net.minecraft.client.model.geom.builders`：9 文件
