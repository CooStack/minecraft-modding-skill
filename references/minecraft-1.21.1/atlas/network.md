# 网络 · 1.21.1

[全局地图](index.md)

## 工作流

从连接建立追到通道处理与发送。

## 关键符号（归档行号）

### `net/minecraft/network/Connection.java`

- class `Connection` L70–642

- method `Connection#exceptionCaught` L131–170

- method `Connection#connect` L472–496

- method `Connection#setupCompression` L589–611

- method `Connection#channelRead0` L172–193

- field `Connection#NETWORK_WORKER_GROUP` L77–79

- field `Connection#NETWORK_EPOLL_WORKER_GROUP` L80–82

### `net/minecraft/network/FriendlyByteBuf.java`

- class `FriendlyByteBuf` L70–1592

- method `FriendlyByteBuf#readLongArray` L338–353

- method `FriendlyByteBuf#readMap` L162–175

- method `FriendlyByteBuf#readVarIntArray` L305–318

- method `FriendlyByteBuf#readBlockHitResult` L619–632

- field `FriendlyByteBuf#DEFAULT_NBT_QUOTA` L71–71

- field `FriendlyByteBuf#source` L72–72

### `net/minecraft/network/codec/ByteBufCodecs.java`

- class `ByteBufCodecs` L43–554

- method `ByteBufCodecs#holderSet` L518–553

- method `ByteBufCodecs#holder` L489–516

- method `ByteBufCodecs#map` L398–423

- method `ByteBufCodecs#collection` L355–378

- field `ByteBufCodecs#GAME_PROFILE_PROPERTIES` L167–197

- field `ByteBufCodecs#GAME_PROFILE` L198–212

### `net/minecraft/network/codec/StreamCodec.java`

- class `StreamCodec` L14–306

- method `StreamCodec#composite` L243–280

- method `StreamCodec#composite` L208–241

- method `StreamCodec#composite` L177–206

- method `StreamCodec#composite` L150–175

- field `StreamCodec#inner` L284–284

### `net/minecraft/network/syncher/SynchedEntityData.java`

- class `SynchedEntityData` L16–245

- method `SynchedEntityData#defineId` L29–46

- method `SynchedEntityData#assignValue` L120–137

- method `SynchedEntityData#packDirty` L75–91

- method `SynchedEntityData#getNonDefaultValues` L94–108

- field `SynchedEntityData#LOGGER` L17–17

- field `SynchedEntityData#MAX_ID_VALUE` L18–18

### `net/minecraft/network/syncher/EntityDataSerializers.java`

- class `EntityDataSerializers` L39–176

- method `EntityDataSerializers#encode` L62–68

- method `EntityDataSerializers#decode` L70–73

- method `EntityDataSerializers#decode` L105–108

- method `EntityDataSerializers#codec` L52–54

- field `EntityDataSerializers#OPTIONAL_BLOCK_STATE_CODEC` L61–74

- field `EntityDataSerializers#ITEM_STACK` L50–59

### `net/minecraft/network/UnconfiguredPipelineHandler.java`

- class `UnconfiguredPipelineHandler` L15–107

- method `UnconfiguredPipelineHandler.Outbound#write` L76–93

- method `UnconfiguredPipelineHandler.Inbound#write` L47–59

- method `UnconfiguredPipelineHandler.Inbound#channelRead` L37–44

- method `UnconfiguredPipelineHandler#setupInboundHandler` L20–25

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:15` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:174` 导入 `net.minecraft.network.Connection`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/DebugScreenOverlay.java:43` 导入 `net.minecraft.network.Connection`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:15` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:33` 导入 `net.minecraft.network.Connection`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ArgumentSignatures.java:7` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockBox.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponentPatch.java:16` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:6` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [数据生成](data.md)：`net/minecraft/data/info/PacketReport.java:13` 导入 `net.minecraft.network.ConnectionProtocol`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:22` 导入 `net.minecraft.network.Connection`

- 依赖 [工具](util.md)：`net/minecraft/network/BandwidthDebugMonitor.java:4` 导入 `net.minecraft.util.debugchart.LocalSampleLogger`

- 依赖 [协议](network-protocol.md)：`net/minecraft/network/ClientboundPacketListener.java:3` 导入 `net.minecraft.network.protocol.PacketFlow`

- 依赖 [基础设施](base.md)：`net/minecraft/network/Connection.java:46` 导入 `net.minecraft.SharedConstants`

- 依赖 [文本](network-chat.md)：`net/minecraft/network/Connection.java:48` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端](server.md)：`net/minecraft/network/Connection.java:62` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 依赖 [核心容器](core.md)：`net/minecraft/network/FriendlyByteBuf.java:44` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/network/FriendlyByteBuf.java:49` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/network/FriendlyByteBuf.java:50` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/network/FriendlyByteBuf.java:57` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [世界](world-level.md)：`net/minecraft/network/FriendlyByteBuf.java:63` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [物理](world-phys.md)：`net/minecraft/network/FriendlyByteBuf.java:65` 导入 `net.minecraft.world.phys.BlockHitResult`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:13` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [标签](tags.md)：`net/minecraft/network/codec/ByteBufCodecs.java:39` 导入 `net.minecraft.tags.TagKey`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/BundleDelimiterPacket.java:3` 导入 `net.minecraft.network.PacketListener`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:15` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [实体](world-entity.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:25` 导入 `net.minecraft.world.entity.Pose`

- 依赖 [物品](world-item.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:33` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [方块](world-level-block.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:34` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:35` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/ResourceKey.java:10` 导入 `net.minecraft.network.codec.StreamCodec`

- 被引用 [服务端](server.md)：`net/minecraft/server/ServerLinks.java:11` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugConfigCommand.java:15` 导入 `net.minecraft.network.Connection`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ClientInformation.java:3` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/repository/KnownPack.java:5` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvent.java:10` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBookSettings.java:10` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagNetworkSerialization.java:17` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [工具](util.md)：`net/minecraft/util/Crypt.java:26` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageType.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:18` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:6` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:33` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:17` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/food/FoodProperties.java:9` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:15` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/CraftingBookCategory.java:6` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerPattern.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/GlobalPalette.java:6` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/dimension/DimensionType.java:15` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/Node.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

## 排错

断线先检查管线顺序与线程切换。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic network Connection
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Connection
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/network/Connection.java:70"
```

## 包覆盖

- `net.minecraft.network`：35 文件

- `net.minecraft.network.codec`：7 文件

- `net.minecraft.network.syncher`：6 文件
