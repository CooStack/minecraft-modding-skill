# 客户端联机 · 26.4

[全局地图](index.md)

## 工作流

从接包追到客户端世界状态应用。

## 关键符号（归档行号）

### `net/minecraft/client/multiplayer/ClientPacketListener.java`

- class `ClientPacketListener` L338–2810

- method `ClientPacketListener#handleRespawn` L1210–1292

- method `ClientPacketListener#handleGameEvent` L1490–1554

- method `ClientPacketListener#handleLogin` L448–510

- method `ClientPacketListener#handleTakeItemEntity` L922–973

- field `ClientPacketListener#LOGGER` L339–339

- field `ClientPacketListener#UNSECURE_SERVER_TOAST_TITLE` L340–340

### `net/minecraft/client/multiplayer/ClientLevel.java`

- class `ClientLevel` L142–1351

- method `ClientLevel#tickWeatherEffects` L338–396

- method `ClientLevel#doAnimateTick` L578–623

- method `ClientLevel#tick` L296–336

- method `ClientLevel#addBreakingParticles` L1135–1169

- field `ClientLevel#tintCaches` L164–169

- field `ClientLevel#LOGGER` L143–143

### `net/minecraft/client/multiplayer/MultiPlayerGameMode.java`

- class `MultiPlayerGameMode` L70–589

- method `MultiPlayerGameMode#startDestroyBlock` L151–210

- method `MultiPlayerGameMode#continueDestroyBlock` L229–281

- method `MultiPlayerGameMode#performUseItemOn` L327–376

- method `MultiPlayerGameMode#handleContainerInput` L455–493

- field `MultiPlayerGameMode#LOGGER` L71–71

- field `MultiPlayerGameMode#DEFAULT_DESTROY_COOLDOWN_TICKS` L72–72

### `net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java`

- class `ClientCommonPacketListenerImpl` L81–515

- method `ClientCommonPacketListenerImpl.PackConfirmScreen#PackConfirmScreen` L452–498

- method `ClientCommonPacketListenerImpl#showDialog` L278–305

- method `ClientCommonPacketListenerImpl#handleTransfer` L324–343

- method `ClientCommonPacketListenerImpl#handleResourcePackPush` L182–198

- field `ClientCommonPacketListenerImpl#GENERIC_DISCONNECT_MESSAGE` L82–82

- field `ClientCommonPacketListenerImpl#LOGGER` L83–83

### `net/minecraft/client/multiplayer/ClientChunkCache.java`

- class `ClientChunkCache` L28–347

- method `ClientChunkCache#replaceWithPacketData` L96–116

- method `ClientChunkCache#updateViewRadius` L127–147

- method `ClientChunkCache.Storage#onChunkAdded` L278–294

- method `ClientChunkCache.Storage#dumpChunks` L329–345

- field `ClientChunkCache#LOGGER` L29–29

- field `ClientChunkCache#emptyChunk` L30–30

### `net/minecraft/client/multiplayer/ClientHandshakePacketListenerImpl.java`

- class `ClientHandshakePacketListenerImpl` L66–330

- method `ClientHandshakePacketListenerImpl#handleKey` L123–157

- method `ClientHandshakePacketListenerImpl#handleLoginFinished` L184–217

- method `ClientHandshakePacketListenerImpl#ClientHandshakePacketListenerImpl` L86–109

- method `ClientHandshakePacketListenerImpl#applyInboundConnectionOptions` L273–289

- field `ClientHandshakePacketListenerImpl#LOGGER` L67–67

- field `ClientHandshakePacketListenerImpl#minecraft` L68–68

### `net/minecraft/client/multiplayer/ClientDebugSubscriber.java`

- class `ClientDebugSubscriber` L25–301

- method `ClientDebugSubscriber#createDebugValueAccess` L113–164

- method `ClientDebugSubscriber#requestedSubscriptions` L42–64

- method `ClientDebugSubscriber#tick` L71–83

- method `ClientDebugSubscriber#forEachEvent` L151–162

- field `ClientDebugSubscriber#connection` L26–26

- field `ClientDebugSubscriber#debugScreenOverlay` L27–27

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/dto/RealmsServer.java:18` 导入 `net.minecraft.client.multiplayer.ServerData`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:5` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/BundleMouseActions.java:5` 导入 `net.minecraft.client.multiplayer.ClientPacketListener`

- 依赖 [工具](util.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:23` 导入 `net.minecraft.util.DevUtil`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:28` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 依赖 [进度](advancements.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:9` 导入 `net.minecraft.advancements.AdvancementHolder`

- 依赖 [客户端](client.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:14` 导入 `net.minecraft.client.Minecraft`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:15` 导入 `net.minecraft.client.gui.components.toasts.AdvancementToast`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:17` 导入 `net.minecraft.network.protocol.game.ClientboundUpdateAdvancementsPacket`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:19` 导入 `net.minecraft.resources.Identifier`

- 依赖 [核心容器](core.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:11` 导入 `net.minecraft.core.SectionPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:12` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [网络](network.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:13` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [世界](world-level.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:15` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:18` 导入 `net.minecraft.world.level.biome.Biomes`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:19` 导入 `net.minecraft.world.level.chunk.ChunkSource`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:24` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:5` 导入 `com.mojang.blaze3d.systems.RenderSystem`

- 依赖 [基础设施](base.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:21` 导入 `net.minecraft.ChatFormatting`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:37` 导入 `net.minecraft.client.resources.server.DownloadedPackSource`

- 依赖 [命令](commands.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:39` 导入 `net.minecraft.commands.SuggestionBox`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:41` 导入 `net.minecraft.nbt.Tag`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:46` 导入 `net.minecraft.network.chat.CommonComponents`

- 依赖 [服务端](server.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:75` 导入 `net.minecraft.server.ServerLinks`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:36` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:39` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/multiplayer/ClientDebugSubscriber.java:20` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/multiplayer/ClientExplosionTracker.java:7` 导入 `net.minecraft.core.particles.ExplosionParticleInfo`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/client/multiplayer/ClientExplosionTracker.java:8` 导入 `net.minecraft.server.level.ParticleStatus`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/multiplayer/ClientExplosionTracker.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [粒子](client-particle.md)：`net/minecraft/client/multiplayer/ClientLevel.java:36` 导入 `net.minecraft.client.particle.FireworkParticles`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:40` 导入 `net.minecraft.client.renderer.BiomeColors`

- 依赖 [声音](sounds.md)：`net/minecraft/client/multiplayer/ClientLevel.java:67` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [标签](tags.md)：`net/minecraft/client/multiplayer/ClientLevel.java:70` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/client/multiplayer/ClientLevel.java:86` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [物品](world-item.md)：`net/minecraft/client/multiplayer/ClientLevel.java:93` 导入 `net.minecraft.world.item.BlockItem`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/client/multiplayer/ClientLevel.java:98` 导入 `net.minecraft.world.item.crafting.RecipeAccess`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/multiplayer/ClientLevel.java:108` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/multiplayer/ClientLevel.java:113` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/multiplayer/ClientLevel.java:115` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/client/multiplayer/ClientLevel.java:124` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/multiplayer/ClientLevel.java:125` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/client/multiplayer/ClientLevel.java:129` 导入 `net.minecraft.world.level.storage.LevelData`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:61` 导入 `net.minecraft.client.renderer.entity.state.EntityRenderState`

- 依赖 [数据组件](core-component.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:79` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [统计](stats.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:253` 导入 `net.minecraft.stats.Stat`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:269` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:282` 导入 `net.minecraft.world.entity.ai.attributes.AttributeInstance`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:296` 导入 `net.minecraft.world.entity.projectile.hurtingprojectile.AbstractHurtingProjectile`

- 依赖 [容器](world-inventory.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:301` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/AshParticle.java:3` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:49` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/FallingBlockRenderer.java:4` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/ClientItemInfoLoader.java:14` 导入 `net.minecraft.client.multiplayer.ClientRegistryLayer`

## 排错

瞬移回滚核对预测确认序号。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-multiplayer ClientPacketListener
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ClientPacketListener
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/multiplayer/ClientPacketListener.java:338"
```

## 包覆盖

- `net.minecraft.client.multiplayer`：30 文件

- `net.minecraft.client.multiplayer.chat`：11 文件

- `net.minecraft.client.multiplayer.chat.report`：12 文件

- `net.minecraft.client.multiplayer.prediction`：3 文件

- `net.minecraft.client.multiplayer.resolver`：7 文件
