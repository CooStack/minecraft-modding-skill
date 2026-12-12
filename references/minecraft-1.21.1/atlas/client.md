# 客户端 · 1.21.1

[全局地图](index.md)

## 工作流

从主循环追到输入采样和帧调度。

## 关键符号（归档行号）

### `net/minecraft/client/Minecraft.java`

- class `Minecraft` L257–2919

- method `Minecraft#Minecraft` L403–629

- method `Minecraft#runTick` L1115–1251

- method `Minecraft#tick` L1736–1861

- method `Minecraft#handleKeybinds` L1871–1981

- field `Minecraft.ChatStatus#DISABLED_BY_PROFILE` L2893–2900

- field `Minecraft.ChatStatus#ENABLED` L2875–2880

### `net/minecraft/client/Options.java`

- class `Options` L80–1627

- method `Options#load` L1260–1374

- method `Options#processOptions` L1173–1258

- method `Options#save` L1395–1460

- method `Options#processDumpedOptions` L1143–1171

- field `Options#graphicsMode` L170–202

- field `Options#keyMappings` L542–571

### `net/minecraft/client/animation/definitions/SnifferAnimation.java`

- class `SnifferAnimation` L11–1150

- field `SnifferAnimation#SNIFFER_DIG` L507–738

- field `SnifferAnimation#SNIFFER_SNIFF_SEARCH` L276–506

### `net/minecraft/client/player/LocalPlayer.java`

- class `LocalPlayer` L95–1137

- method `LocalPlayer#aiStep` L664–829

- method `LocalPlayer#updateAutoJump` L912–1009

- method `LocalPlayer#sendPosition` L233–283

- method `LocalPlayer#handleConfusionTransitionEffect` L843–873

- field `LocalPlayer#LOGGER` L96–96

- field `LocalPlayer#POSITION_REMINDER_INTERVAL` L97–97

### `net/minecraft/client/animation/definitions/WardenAnimation.java`

- class `WardenAnimation` L11–918

- field `WardenAnimation#WARDEN_EMERGE` L12–345

- field `WardenAnimation#WARDEN_DIG` L346–527

### `net/minecraft/client/animation/definitions/ArmadilloAnimation.java`

- class `ArmadilloAnimation` L11–687

- field `ArmadilloAnimation#ARMADILLO_ROLL_OUT` L480–686

- field `ArmadilloAnimation#ARMADILLO_ROLL_UP` L12–180

### `net/minecraft/client/animation/definitions/CamelAnimation.java`

- class `CamelAnimation` L11–659

- field `CamelAnimation#CAMEL_STANDUP` L374–522

- field `CamelAnimation#CAMEL_WALK` L12–143

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/audio/Channel.java:9` 导入 `net.minecraft.client.sounds.AudioStream`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsAvailability.java:13` 导入 `net.minecraft.client.Minecraft`

- 依赖 [工具](util.md)：`net/minecraft/client/AttackIndicatorStatus.java:4` 导入 `net.minecraft.util.ByIdMap`

- 依赖 [核心容器](core.md)：`net/minecraft/client/Camera.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [标签](tags.md)：`net/minecraft/client/Camera.java:6` 导入 `net.minecraft.tags.FluidTags`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/Camera.java:8` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [世界](world-level.md)：`net/minecraft/client/Camera.java:10` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/Camera.java:12` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/Camera.java:13` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/Camera.java:14` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/Camera.java:16` 导入 `net.minecraft.world.phys.HitResult`

- 依赖 [基础设施](base.md)：`net/minecraft/client/ClientBrandRetriever.java:3` 导入 `net.minecraft.obfuscate.DontObfuscate`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/ClientRecipeBook.java:14` 导入 `net.minecraft.client.gui.screens.recipebook.RecipeCollection`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/ClientRecipeBook.java:16` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [统计](stats.md)：`net/minecraft/client/ClientRecipeBook.java:17` 导入 `net.minecraft.stats.RecipeBook`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/client/ClientRecipeBook.java:18` 导入 `net.minecraft.world.item.crafting.AbstractCookingRecipe`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/ComponentCollector.java:6` 导入 `net.minecraft.network.chat.FormattedText`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/DebugQueryHandler.java:5` 导入 `net.minecraft.client.multiplayer.ClientPacketListener`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/DebugQueryHandler.java:7` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/DebugQueryHandler.java:8` 导入 `net.minecraft.network.protocol.game.ServerboundBlockEntityTagQueryPacket`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/GuiMessageTag.java:8` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/client/HotbarManager.java:13` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/KeyMapping.java:5` 导入 `com.mojang.blaze3d.platform.InputConstants`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/KeyMapping.java:11` 导入 `net.minecraft.client.resources.language.I18n`

- 依赖 [命令](commands.md)：`net/minecraft/client/KeyboardHandler.java:26` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/KeyboardHandler.java:41` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [模型](client-model.md)：`net/minecraft/client/Minecraft.java:115` 导入 `net.minecraft.client.model.geom.EntityModelSet`

- 依赖 [粒子](client-particle.md)：`net/minecraft/client/Minecraft.java:125` 导入 `net.minecraft.client.particle.ParticleEngine`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/Minecraft.java:130` 导入 `net.minecraft.client.renderer.BlockEntityWithoutLevelRenderer`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/Minecraft.java:141` 导入 `net.minecraft.client.renderer.entity.EntityRenderDispatcher`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/Minecraft.java:144` 导入 `net.minecraft.client.renderer.texture.TextureAtlas`

- 依赖 [网络](network.md)：`net/minecraft/client/Minecraft.java:174` 导入 `net.minecraft.network.Connection`

- 依赖 [服务端](server.md)：`net/minecraft/client/Minecraft.java:184` 导入 `net.minecraft.server.Bootstrap`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/Minecraft.java:188` 导入 `net.minecraft.server.level.progress.ProcessorChunkProgressListener`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/Minecraft.java:190` 导入 `net.minecraft.server.packs.PackResources`

- 依赖 [声音](sounds.md)：`net/minecraft/client/Minecraft.java:201` 导入 `net.minecraft.sounds.Music`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/Minecraft.java:226` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/Minecraft.java:231` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 依赖 [物品](world-item.md)：`net/minecraft/client/Minecraft.java:233` 导入 `net.minecraft.world.item.BlockItem`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/Minecraft.java:237` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/client/Minecraft.java:243` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 依赖 [容器](world-inventory.md)：`net/minecraft/client/RecipeBookCategories.java:7` 导入 `net.minecraft.world.inventory.RecipeBookType`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/color/item/ItemColors.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:12` 导入 `net.minecraft.client.StringSplitter`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/ArmadilloModel.java:3` 导入 `net.minecraft.client.animation.definitions.ArmadilloAnimation`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:14` 导入 `net.minecraft.client.Minecraft`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BlockMarker.java:3` 导入 `net.minecraft.client.Minecraft`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/client/player/AbstractClientPlayer.java:11` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/player/LocalPlayer.java:37` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/client/player/LocalPlayer.java:57` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/player/LocalPlayer.java:58` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:9` 导入 `net.minecraft.client.Minecraft`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:10` 导入 `net.minecraft.client.Camera`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/HttpTexture.java:16` 导入 `net.minecraft.client.Minecraft`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/SplashManager.java:13` 导入 `net.minecraft.client.Minecraft`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/server/IntegratedServer.java:32` 导入 `net.minecraft.world.level.chunk.storage.RegionStorageInfo`

- 依赖 [进度](advancements.md)：`net/minecraft/client/telemetry/WorldSessionTelemetryManager.java:6` 导入 `net.minecraft.advancements.AdvancementHolder`

## 排错

卡帧先区分逻辑刻与绘制耗时。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client Minecraft
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Minecraft
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/Minecraft.java:257"
```

## 包覆盖

- `net.minecraft.client`：33 文件

- `net.minecraft.client.animation`：5 文件

- `net.minecraft.client.animation.definitions`：8 文件

- `net.minecraft.client.color.block`：4 文件

- `net.minecraft.client.color.item`：3 文件

- `net.minecraft.client.main`：4 文件

- `net.minecraft.client.player`：6 文件

- `net.minecraft.client.player.inventory`：2 文件

- `net.minecraft.client.profiling`：2 文件

- `net.minecraft.client.quickplay`：3 文件

- `net.minecraft.client.searchtree`：8 文件

- `net.minecraft.client.server`：6 文件

- `net.minecraft.client.sounds`：16 文件

- `net.minecraft.client.telemetry`：11 文件

- `net.minecraft.client.telemetry.events`：7 文件

- `net.minecraft.client.tutorial`：11 文件
