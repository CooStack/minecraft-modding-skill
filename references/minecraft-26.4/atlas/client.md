# 客户端 · 26.4

[全局地图](index.md)

## 工作流

从主循环追到输入采样和帧调度。

## 关键符号（归档行号）

### `net/minecraft/client/Minecraft.java`

- class `Minecraft` L268–3033

- method `Minecraft#Minecraft` L390–755

- method `Minecraft#renderFrame` L1250–1381

- method `Minecraft#fillSystemReport` L2482–2589

- method `Minecraft#handleKeybinds` L1906–2009

- field `Minecraft#instance` L269–269

- field `Minecraft#LOGGER` L270–270

### `net/minecraft/client/data/models/BlockModelGenerators.java`

- class `BlockModelGenerators` L121–4568

- method `BlockModelGenerators#run` L3605–4095

- method `BlockModelGenerators#createCauldrons` L1783–1882

- method `BlockModelGenerators#createChorusPlant` L1949–2030

- method `BlockModelGenerators#createBars` L2492–2556

- field `BlockModelGenerators#TEXTURED_MODELS` L197–230

- field `BlockModelGenerators#SHAPE_CONSUMERS` L231–253

### `net/minecraft/client/Options.java`

- class `Options` L78–2106

- method `Options#load` L1714–1824

- method `Options#processOptions` L1612–1712

- method `Options#save` L1845–1911

- method `Options#processDumpedOptions` L1567–1610

- field `Options#keyMappings` L781–821

- field `Options#debugKeys` L755–780

### `net/minecraft/client/animation/definitions/CopperGolemAnimation.java`

- class `CopperGolemAnimation` L8–1363

- field `CopperGolemAnimation#COPPER_GOLEM_CHEST_INTERACTION_NOITEM_GET` L765–1090

- field `CopperGolemAnimation#COPPER_GOLEM_CHEST_INTERACTION_ITEM_DROP` L167–469

### `net/minecraft/client/player/LocalPlayer.java`

- class `LocalPlayer` L110–1351

- method `LocalPlayer#aiStep` L799–951

- method `LocalPlayer#updateAutoJump` L1054–1150

- method `LocalPlayer#sendPosition` L306–344

- method `LocalPlayer#startRiding` L198–226

- field `LocalPlayer#LOGGER` L111–111

- field `LocalPlayer#POSITION_REMINDER_INTERVAL` L112–112

### `net/minecraft/client/animation/definitions/SnifferAnimation.java`

- class `SnifferAnimation` L8–1147

- field `SnifferAnimation#SNIFFER_DIG` L504–735

- field `SnifferAnimation#SNIFFER_SNIFF_SEARCH` L273–503

### `net/minecraft/client/animation/definitions/BabyAxolotlAnimation.java`

- class `BabyAxolotlAnimation` L8–1058

- field `BabyAxolotlAnimation#BABY_AXOLOTL_PLAY_DEAD` L853–1057

- field `BabyAxolotlAnimation#WALK_FLOOR_UNDERWATER` L709–852

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/audio/Channel.java:8` 导入 `net.minecraft.client.sounds.AudioStream`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsAvailability.java:12` 导入 `net.minecraft.client.Minecraft`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/AttackIndicatorStatus.java:5` 导入 `net.minecraft.network.chat.Component`

- 依赖 [工具](util.md)：`net/minecraft/client/AttackIndicatorStatus.java:6` 导入 `net.minecraft.util.ByIdMap`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/Camera.java:5` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/Camera.java:8` 导入 `net.minecraft.client.renderer.Projection`

- 依赖 [核心容器](core.md)：`net/minecraft/client/Camera.java:11` 导入 `net.minecraft.core.BlockPos`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/Camera.java:14` 导入 `net.minecraft.world.attribute.EnvironmentAttributeProbe`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/Camera.java:15` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/Camera.java:16` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/client/Camera.java:18` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 依赖 [世界](world-level.md)：`net/minecraft/client/Camera.java:21` 导入 `net.minecraft.world.level.ClipContext`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/Camera.java:23` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/Camera.java:24` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/Camera.java:25` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/Camera.java:27` 导入 `net.minecraft.world.phys.HitResult`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/ClientBootstrap.java:4` 导入 `net.minecraft.client.gui.screens.dialog.DialogScreens`

- 依赖 [统计](stats.md)：`net/minecraft/client/ClientRecipeBook.java:17` 导入 `net.minecraft.stats.RecipeBook`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/client/ClientRecipeBook.java:18` 导入 `net.minecraft.world.item.crafting.ExtendedRecipeBookCategory`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/DebugQueryHandler.java:6` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/DebugQueryHandler.java:7` 导入 `net.minecraft.network.protocol.game.ServerboundBlockEntityTagQueryPacket`

- 依赖 [基础设施](base.md)：`net/minecraft/client/GameLoadCookie.java:3` 导入 `com.mojang.realmsclient.client.RealmsClient`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/GameNarrator.java:3` 导入 `com.mojang.blaze3d.platform.MessageBox`

- 依赖 [声音](sounds.md)：`net/minecraft/client/GameNarrator.java:11` 导入 `net.minecraft.sounds.SoundSource`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/GraphicsPreset.java:7` 导入 `net.minecraft.server.level.ParticleStatus`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/client/HotbarManager.java:13` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/KeyMapping.java:14` 导入 `net.minecraft.client.resources.language.I18n`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/KeyMapping.java:16` 导入 `net.minecraft.resources.Identifier`

- 依赖 [命令](commands.md)：`net/minecraft/client/KeyboardHandler.java:33` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/KeyboardHandler.java:35` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/client/KeyboardHandler.java:43` 导入 `net.minecraft.server.commands.GameModeCommand`

- 依赖 [服务端](server.md)：`net/minecraft/client/KeyboardHandler.java:45` 导入 `net.minecraft.server.permissions.Permissions`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/KeyboardHandler.java:53` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/client/KeyboardHandler.java:55` 导入 `net.minecraft.world.level.levelgen.feature.FeatureCountTracker`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/client/KeyboardHandler.java:56` 导入 `net.minecraft.world.level.storage.TagValueOutput`

- 依赖 [模型](client-model.md)：`net/minecraft/client/Minecraft.java:115` 导入 `net.minecraft.client.model.geom.EntityModelSet`

- 依赖 [粒子](client-particle.md)：`net/minecraft/client/Minecraft.java:127` 导入 `net.minecraft.client.particle.ParticleEngine`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/Minecraft.java:144` 导入 `net.minecraft.client.renderer.entity.EntityRenderDispatcher`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/Minecraft.java:149` 导入 `net.minecraft.client.renderer.texture.SkinTextureDownloader`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/Minecraft.java:178` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [网络](network.md)：`net/minecraft/client/Minecraft.java:183` 导入 `net.minecraft.network.Connection`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/Minecraft.java:203` 导入 `net.minecraft.server.packs.PackResources`

- 依赖 [标签](tags.md)：`net/minecraft/client/Minecraft.java:217` 导入 `net.minecraft.tags.DialogTags`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/Minecraft.java:248` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 依赖 [物品](world-item.md)：`net/minecraft/client/Minecraft.java:249` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/SectionUpdateTracker.java:7` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [数据生成](data.md)：`net/minecraft/client/data/AtlasProvider.java:19` 导入 `net.minecraft.data.AtlasIds`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/BundleMouseActions.java:3` 导入 `net.minecraft.client.Minecraft`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/ambient/BatModel.java:3` 导入 `net.minecraft.client.animation.KeyframeAnimation`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:14` 导入 `net.minecraft.client.Minecraft`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BlockMarker.java:3` 导入 `net.minecraft.client.Minecraft`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/player/LocalPlayer.java:40` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/player/LocalPlayer.java:78` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 依赖 [容器](world-inventory.md)：`net/minecraft/client/player/LocalPlayer.java:82` 导入 `net.minecraft.world.inventory.ClickAction`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/client/player/RemotePlayer.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CloudRenderer.java:17` 导入 `net.minecraft.client.CloudStatus`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:8` 导入 `net.minecraft.client.Camera`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/SpriteLoader.java:16` 导入 `net.minecraft.client.Minecraft`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/SplashManager.java:8` 导入 `net.minecraft.client.Minecraft`

- 依赖 [进度](advancements.md)：`net/minecraft/client/telemetry/WorldSessionTelemetryManager.java:5` 导入 `net.minecraft.advancements.AdvancementHolder`

## 排错

卡帧先区分逻辑刻与绘制耗时。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client Minecraft
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Minecraft
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/Minecraft.java:268"
```

## 包覆盖

- `net.minecraft.client`：41 文件

- `net.minecraft.client.animation`：6 文件

- `net.minecraft.client.animation.definitions`：17 文件

- `net.minecraft.client.color`：2 文件

- `net.minecraft.client.color.block`：5 文件

- `net.minecraft.client.color.item`：10 文件

- `net.minecraft.client.core.registries`：3 文件

- `net.minecraft.client.data`：3 文件

- `net.minecraft.client.data.models`：8 文件

- `net.minecraft.client.data.models.blockstates`：7 文件

- `net.minecraft.client.data.models.model`：10 文件

- `net.minecraft.client.entity`：4 文件

- `net.minecraft.client.input`：8 文件

- `net.minecraft.client.main`：4 文件

- `net.minecraft.client.player`：9 文件

- `net.minecraft.client.player.inventory`：2 文件

- `net.minecraft.client.profiling`：2 文件

- `net.minecraft.client.quickplay`：3 文件

- `net.minecraft.client.searchtree`：8 文件

- `net.minecraft.client.server`：6 文件

- `net.minecraft.client.sounds`：17 文件

- `net.minecraft.client.telemetry`：11 文件

- `net.minecraft.client.telemetry.events`：7 文件

- `net.minecraft.client.tutorial`：10 文件

- `net.minecraft.client.waypoints`：2 文件
