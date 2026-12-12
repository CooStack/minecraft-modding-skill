# 模型 · 26.4

[全局地图](index.md)

## 工作流

从层定义追到姿态重置与部件绘制。

## 关键符号（归档行号）

### `net/minecraft/client/model/geom/ModelPart.java`

- class `ModelPart` L25–401

- method `ModelPart.Cube#Cube` L239–319

- method `ModelPart.Polygon#Polygon` L343–370

- method `ModelPart.Cube#compile` L321–339

- method `ModelPart#render` L104–120

- field `ModelPart#DEFAULT_SCALE` L26–26

- field `ModelPart#x` L27–27

### `net/minecraft/client/model/geom/LayerDefinitions.java`

- class `LayerDefinitions` L163–576

- method `LayerDefinitions#createRoots` L173–575

- field `LayerDefinitions#FISH_PATTERN_DEFORMATION` L164–164

- field `LayerDefinitions#OUTER_ARMOR_DEFORMATION` L165–165

### `net/minecraft/client/model/HumanoidModel.java`

- class `HumanoidModel` L30–532

- method `HumanoidModel#setupAnim` L221–295

- method `HumanoidModel#createBabyArmorMesh` L174–219

- method `HumanoidModel#setupSwimAnimation` L297–341

- method `HumanoidModel#poseRightArm` L343–386

- field `HumanoidModel#ADULT_ARMOR_PARTS_PER_SLOT` L43–54

- field `HumanoidModel#BABY_ARMOR_PARTS_PER_SLOT` L55–66

### `net/minecraft/client/model/geom/ModelLayers.java`

- class `ModelLayers` L9–334

- method `ModelLayers#register` L314–321

- method `ModelLayers#register` L310–312

- method `ModelLayers#createLocation` L323–325

- method `ModelLayers#registerArmorSet` L327–329

- field `ModelLayers#DEFAULT_LAYER` L10–10

- field `ModelLayers#ALL_MODELS` L11–11

### `net/minecraft/client/model/animal/golem/CopperGolemModel.java`

- class `CopperGolemModel` L23–325

- method `CopperGolemModel#createSittingPoseBodyLayer` L148–207

- method `CopperGolemModel#createRunningPoseBodyLayer` L99–146

- method `CopperGolemModel#createStarPoseBodyLayer` L209–256

- method `CopperGolemModel#createBodyLayer` L55–97

- field `CopperGolemModel#BODY_TRANSLATION` L24–24

- field `CopperGolemModel#MAX_WALK_ANIMATION_SPEED` L25–25

### `net/minecraft/client/model/monster/dragon/EnderDragonModel.java`

- class `EnderDragonModel` L14–289

- method `EnderDragonModel#createBodyLayer` L79–199

- method `EnderDragonModel#setupAnim` L201–271

- method `EnderDragonModel#EnderDragonModel` L47–77

- method `EnderDragonModel#poseLimbs` L273–288

- field `EnderDragonModel#NECK_PART_COUNT` L15–15

- field `EnderDragonModel#TAIL_PART_COUNT` L16–16

### `net/minecraft/client/model/animal/axolotl/AdultAxolotlModel.java`

- class `AdultAxolotlModel` L14–206

- method `AdultAxolotlModel#createBodyLayer` L41–67

- method `AdultAxolotlModel#setupGroundCrawlingAnimation` L108–133

- method `AdultAxolotlModel#setupSwimmingAnimation` L157–178

- method `AdultAxolotlModel#setupLayStillOnGroundAnimation` L86–106

- field `AdultAxolotlModel#SWIMMING_LEG_XROT` L15–15

- field `AdultAxolotlModel#tail` L16–16

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/vertex/VertexConsumer.java:3` 导入 `net.minecraft.client.model.geom.builders.UVPair`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:115` 导入 `net.minecraft.client.model.geom.EntityModelSet`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:29` 导入 `net.minecraft.client.model.Model`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/model/AnimationUtils.java:4` 导入 `net.minecraft.client.renderer.entity.state.UndeadRenderState`

- 依赖 [工具](util.md)：`net/minecraft/client/model/AnimationUtils.java:5` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/model/AnimationUtils.java:6` 导入 `net.minecraft.world.entity.HumanoidArm`

- 依赖 [物品](world-item.md)：`net/minecraft/client/model/AnimationUtils.java:7` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/model/ArmedModel.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/model/EntityModel.java:6` 导入 `net.minecraft.client.renderer.rendertype.RenderType`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/model/EntityModel.java:8` 导入 `net.minecraft.resources.Identifier`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/model/HumanoidModel.java:24` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [客户端](client.md)：`net/minecraft/client/model/ambient/BatModel.java:3` 导入 `net.minecraft.client.animation.KeyframeAnimation`

- 依赖 [基础设施](base.md)：`net/minecraft/client/model/animal/allay/AllayModel.java:4` 导入 `com.mojang.math.Axis`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/model/effects/SpearAnimations.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [核心容器](core.md)：`net/minecraft/client/model/geom/ModelPart.java:15` 导入 `net.minecraft.core.Direction`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/model/monster/guardian/GuardianModel.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ElderGuardianParticle.java:4` 导入 `net.minecraft.client.model.geom.ModelLayers`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:6` 导入 `net.minecraft.client.model.effects.SpearAnimations`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:5` 导入 `net.minecraft.client.model.EntityModel`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/ModelBakery.java:16` 导入 `net.minecraft.client.model.geom.EntityModelSet`

## 排错

动画串帧检查共享部件的复位时机。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-model ModelPart
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ModelPart
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/model/geom/ModelPart.java:25"
```

## 包覆盖

- `net.minecraft.client.model`：11 文件

- `net.minecraft.client.model.ambient`：2 文件

- `net.minecraft.client.model.animal`：1 文件

- `net.minecraft.client.model.animal.allay`：2 文件

- `net.minecraft.client.model.animal.armadillo`：4 文件

- `net.minecraft.client.model.animal.axolotl`：3 文件

- `net.minecraft.client.model.animal.bee`：5 文件

- `net.minecraft.client.model.animal.camel`：5 文件

- `net.minecraft.client.model.animal.chicken`：5 文件

- `net.minecraft.client.model.animal.cow`：5 文件

- `net.minecraft.client.model.animal.dolphin`：3 文件

- `net.minecraft.client.model.animal.equine`：7 文件

- `net.minecraft.client.model.animal.feline`：8 文件

- `net.minecraft.client.model.animal.fish`：8 文件

- `net.minecraft.client.model.animal.fox`：4 文件

- `net.minecraft.client.model.animal.frog`：3 文件

- `net.minecraft.client.model.animal.ghast`：3 文件

- `net.minecraft.client.model.animal.goat`：3 文件

- `net.minecraft.client.model.animal.golem`：4 文件

- `net.minecraft.client.model.animal.llama`：4 文件

- `net.minecraft.client.model.animal.nautilus`：4 文件

- `net.minecraft.client.model.animal.panda`：3 文件

- `net.minecraft.client.model.animal.parrot`：2 文件

- `net.minecraft.client.model.animal.pig`：4 文件

- `net.minecraft.client.model.animal.polarbear`：3 文件

- `net.minecraft.client.model.animal.rabbit`：4 文件

- `net.minecraft.client.model.animal.sheep`：4 文件

- `net.minecraft.client.model.animal.sniffer`：3 文件

- `net.minecraft.client.model.animal.squid`：3 文件

- `net.minecraft.client.model.animal.turtle`：4 文件

- `net.minecraft.client.model.animal.wolf`：4 文件

- `net.minecraft.client.model.effects`：4 文件

- `net.minecraft.client.model.geom`：8 文件

- `net.minecraft.client.model.geom.builders`：10 文件

- `net.minecraft.client.model.monster.blaze`：2 文件

- `net.minecraft.client.model.monster.breeze`：2 文件

- `net.minecraft.client.model.monster.creaking`：2 文件

- `net.minecraft.client.model.monster.creeper`：2 文件

- `net.minecraft.client.model.monster.dragon`：2 文件

- `net.minecraft.client.model.monster.enderman`：2 文件

- `net.minecraft.client.model.monster.endermite`：2 文件

- `net.minecraft.client.model.monster.ghast`：2 文件

- `net.minecraft.client.model.monster.guardian`：3 文件

- `net.minecraft.client.model.monster.hoglin`：3 文件

- `net.minecraft.client.model.monster.illager`：2 文件

- `net.minecraft.client.model.monster.nautilus`：2 文件

- `net.minecraft.client.model.monster.phantom`：2 文件

- `net.minecraft.client.model.monster.piglin`：8 文件

- `net.minecraft.client.model.monster.ravager`：2 文件

- `net.minecraft.client.model.monster.shulker`：2 文件

- `net.minecraft.client.model.monster.silverfish`：2 文件

- `net.minecraft.client.model.monster.skeleton`：3 文件

- `net.minecraft.client.model.monster.slime`：5 文件

- `net.minecraft.client.model.monster.spider`：2 文件

- `net.minecraft.client.model.monster.strider`：4 文件

- `net.minecraft.client.model.monster.vex`：2 文件

- `net.minecraft.client.model.monster.warden`：2 文件

- `net.minecraft.client.model.monster.witch`：2 文件

- `net.minecraft.client.model.monster.wither`：2 文件

- `net.minecraft.client.model.monster.zombie`：10 文件

- `net.minecraft.client.model.npc`：3 文件

- `net.minecraft.client.model.object.armorstand`：3 文件

- `net.minecraft.client.model.object.banner`：3 文件

- `net.minecraft.client.model.object.bell`：2 文件

- `net.minecraft.client.model.object.boat`：4 文件

- `net.minecraft.client.model.object.book`：2 文件

- `net.minecraft.client.model.object.cart`：2 文件

- `net.minecraft.client.model.object.chest`：2 文件

- `net.minecraft.client.model.object.crystal`：2 文件

- `net.minecraft.client.model.object.cushion`：2 文件

- `net.minecraft.client.model.object.equipment`：3 文件

- `net.minecraft.client.model.object.leash`：2 文件

- `net.minecraft.client.model.object.projectile`：5 文件

- `net.minecraft.client.model.object.skull`：5 文件

- `net.minecraft.client.model.object.statue`：2 文件

- `net.minecraft.client.model.player`：4 文件
