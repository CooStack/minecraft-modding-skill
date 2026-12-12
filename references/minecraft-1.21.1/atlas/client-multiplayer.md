# 客户端联机 · 1.21.1

[全局地图](index.md)

## 工作流

从接包追到客户端世界状态应用。

## 关键符号（归档行号）

### `net/minecraft/client/multiplayer/ClientPacketListener.java`

- class `ClientPacketListener` L313–2510

- method `ClientPacketListener#handleRespawn` L1098–1182

- method `ClientPacketListener#handleMovePlayer` L625–696

- method `ClientPacketListener#handleCustomPayload` L1929–2000

- method `ClientPacketListener#handleLogin` L392–460

- field `ClientPacketListener#LOGGER` L314–314

- field `ClientPacketListener#UNSECURE_SERVER_TOAST_TITLE` L315–315

### `net/minecraft/client/multiplayer/ClientLevel.java`

- class `ClientLevel` L95–1082

- method `ClientLevel#doAnimateTick` L381–425

- method `ClientLevel#getSkyColor` L733–777

- method `ClientLevel#trySpawnDripParticles` L427–457

- method `ClientLevel#getCloudColor` L779–808

- field `ClientLevel#tintCaches` L112–125

- field `ClientLevel#LOGGER` L96–96

### `net/minecraft/client/multiplayer/MultiPlayerGameMode.java`

- class `MultiPlayerGameMode` L64–515

- method `MultiPlayerGameMode#continueDestroyBlock` L195–251

- method `MultiPlayerGameMode#startDestroyBlock` L135–180

- method `MultiPlayerGameMode#performUseItemOn` L297–342

- method `MultiPlayerGameMode#handleInventoryMouseClick` L406–443

- field `MultiPlayerGameMode#LOGGER` L65–65

- field `MultiPlayerGameMode#minecraft` L66–66

### `net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java`

- class `ClientCommonPacketListenerImpl` L70–419

- method `ClientCommonPacketListenerImpl.PackConfirmScreen#PackConfirmScreen` L351–401

- method `ClientCommonPacketListenerImpl#handleResourcePackPush` L167–186

- method `ClientCommonPacketListenerImpl#handleTransfer` L247–266

- method `ClientCommonPacketListenerImpl#handleServerLinks` L229–244

- field `ClientCommonPacketListenerImpl#GENERIC_DISCONNECT_MESSAGE` L71–71

- field `ClientCommonPacketListenerImpl#LOGGER` L72–72

### `net/minecraft/client/multiplayer/ClientHandshakePacketListenerImpl.java`

- class `ClientHandshakePacketListenerImpl` L60–271

- method `ClientHandshakePacketListenerImpl#handleHello` L111–147

- method `ClientHandshakePacketListenerImpl#handleGameProfile` L177–206

- method `ClientHandshakePacketListenerImpl#ClientHandshakePacketListenerImpl` L78–97

- method `ClientHandshakePacketListenerImpl#authenticateServer` L155–170

- field `ClientHandshakePacketListenerImpl#LOGGER` L61–61

- field `ClientHandshakePacketListenerImpl#minecraft` L62–62

### `net/minecraft/client/multiplayer/ClientChunkCache.java`

- class `ClientChunkCache` L31–247

- method `ClientChunkCache#replaceWithPacketData` L103–128

- method `ClientChunkCache#updateViewRadius` L139–159

- method `ClientChunkCache.Storage#dumpChunks` L229–245

- method `ClientChunkCache#replaceBiomes` L88–100

- field `ClientChunkCache#LOGGER` L32–32

- field `ClientChunkCache#emptyChunk` L33–33

### `net/minecraft/client/multiplayer/chat/ChatListener.java`

- class `ChatListener` L26–210

- method `ChatListener#showMessageToPlayer` L129–156

- method `ChatListener#handlePlayerChatMessage` L88–102

- method `ChatListener#handleChatMessageError` L104–115

- method `ChatListener#handleSystemMessage` L176–187

- field `ChatListener#CHAT_VALIDATION_ERROR` L27–27

- field `ChatListener#minecraft` L28–28

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/dto/RealmsServer.java:21` 导入 `net.minecraft.client.multiplayer.ServerData`

- 被引用 [客户端](client.md)：`net/minecraft/client/DebugQueryHandler.java:5` 导入 `net.minecraft.client.multiplayer.ClientPacketListener`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/ChatComponent.java:16` 导入 `net.minecraft.client.multiplayer.chat.ChatListener`

- 依赖 [基础设施](base.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:26` 导入 `net.minecraft.SharedConstants`

- 依赖 [工具](util.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:28` 导入 `net.minecraft.util.Crypt`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:30` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 依赖 [进度](advancements.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:9` 导入 `net.minecraft.advancements.AdvancementHolder`

- 依赖 [客户端](client.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:14` 导入 `net.minecraft.client.Minecraft`

- 依赖 [界面](client-gui.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:15` 导入 `net.minecraft.client.gui.components.toasts.AdvancementToast`

- 依赖 [协议](network-protocol.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:17` 导入 `net.minecraft.network.protocol.game.ClientboundUpdateAdvancementsPacket`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:19` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [核心容器](core.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:12` 导入 `net.minecraft.core.SectionPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:13` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [网络](network.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:15` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [世界](world-level.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:17` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:20` 导入 `net.minecraft.world.level.biome.Biomes`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:21` 导入 `net.minecraft.world.level.chunk.ChunkSource`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:25` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:5` 导入 `com.mojang.blaze3d.systems.RenderSystem`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:34` 导入 `net.minecraft.client.resources.server.DownloadedPackSource`

- 依赖 [文本](network-chat.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:39` 导入 `net.minecraft.network.chat.CommonComponents`

- 依赖 [服务端](server.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:64` 导入 `net.minecraft.server.ServerLinks`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:27` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 依赖 [游戏规则](world.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:30` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [粒子](client-particle.md)：`net/minecraft/client/multiplayer/ClientLevel.java:23` 导入 `net.minecraft.client.particle.FireworkParticles`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:25` 导入 `net.minecraft.client.renderer.BiomeColors`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/multiplayer/ClientLevel.java:34` 导入 `net.minecraft.core.particles.BlockParticleOption`

- 依赖 [声音](sounds.md)：`net/minecraft/client/multiplayer/ClientLevel.java:42` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [标签](tags.md)：`net/minecraft/client/multiplayer/ClientLevel.java:44` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/multiplayer/ClientLevel.java:51` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [物品](world-item.md)：`net/minecraft/client/multiplayer/ClientLevel.java:54` 导入 `net.minecraft.world.item.BlockItem`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/client/multiplayer/ClientLevel.java:60` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/multiplayer/ClientLevel.java:71` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/multiplayer/ClientLevel.java:72` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/multiplayer/ClientLevel.java:80` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/client/multiplayer/ClientLevel.java:84` 导入 `net.minecraft.world.level.storage.WritableLevelData`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/multiplayer/ClientLevel.java:85` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [命令](commands.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:62` 导入 `net.minecraft.commands.CommandBuildContext`

- 依赖 [统计](stats.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:239` 导入 `net.minecraft.stats.Stat`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:249` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:257` 导入 `net.minecraft.world.entity.ai.attributes.AttributeInstance`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:269` 导入 `net.minecraft.world.entity.projectile.AbstractHurtingProjectile`

- 依赖 [容器](world-inventory.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:273` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:288` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/AshParticle.java:3` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FogRenderer.java:10` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ItemRenderer.java:14` 导入 `net.minecraft.client.multiplayer.ClientLevel`

## 排错

瞬移回滚核对预测确认序号。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-multiplayer ClientPacketListener
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ClientPacketListener
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/multiplayer/ClientPacketListener.java:313"
```

## 包覆盖

- `net.minecraft.client.multiplayer`：28 文件

- `net.minecraft.client.multiplayer.chat`：6 文件

- `net.minecraft.client.multiplayer.chat.report`：12 文件

- `net.minecraft.client.multiplayer.prediction`：3 文件

- `net.minecraft.client.multiplayer.resolver`：7 文件
