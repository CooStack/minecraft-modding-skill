# 网络 · 26.4

[全局地图](index.md)

## 工作流

从连接建立追到通道处理与发送。

## 关键符号（归档行号）

### `net/minecraft/network/Connection.java`

- class `Connection` L58–645

- method `Connection#exceptionCaught` L106–151

- method `Connection#channelRead0` L153–174

- method `Connection#tick` L350–371

- method `Connection#initiateServerboundConnection` L256–275

- field `Connection#AVERAGE_PACKETS_SMOOTHING` L59–59

- field `Connection#LOGGER` L60–60

### `net/minecraft/network/FriendlyByteBuf.java`

- class `FriendlyByteBuf` L57–1376

- method `FriendlyByteBuf#readVarIntArray` L232–245

- method `FriendlyByteBuf#readEnumSet` L115–127

- method `FriendlyByteBuf#writeEither` L142–152

- method `FriendlyByteBuf#writeNbt` L437–447

- field `FriendlyByteBuf#source` L58–58

- field `FriendlyByteBuf#MAX_STRING_LENGTH` L59–59

### `net/minecraft/network/codec/ByteBufCodecs.java`

- class `ByteBufCodecs` L65–814

- method `ByteBufCodecs#holderSet` L712–747

- method `ByteBufCodecs#lengthPrefixed` L598–629

- method `ByteBufCodecs#x590PublicKeyCodec` L770–799

- method `ByteBufCodecs#holder` L683–710

- field `ByteBufCodecs#GAME_PROFILE_PROPERTIES` L229–254

- field `ByteBufCodecs#RGB_COLOR` L259–269

### `net/minecraft/network/codec/StreamCodec.java`

- class `StreamCodec` L22–770

- method `StreamCodec#composite` L675–744

- method `StreamCodec#composite` L608–673

- method `StreamCodec#composite` L545–606

- method `StreamCodec#composite` L486–543

- field `StreamCodec#inner` L748–748

### `net/minecraft/network/syncher/SynchedEntityData.java`

- class `SynchedEntityData` L16–247

- method `SynchedEntityData#defineId` L29–46

- method `SynchedEntityData#assignValue` L118–135

- method `SynchedEntityData#packDirty` L74–90

- method `SynchedEntityData.Builder#define` L146–162

- field `SynchedEntityData#LOGGER` L17–17

- field `SynchedEntityData#MAX_ID_VALUE` L18–18

### `net/minecraft/network/syncher/EntityDataSerializers.java`

- class `EntityDataSerializers` L52–209

- method `EntityDataSerializers#encode` L75–81

- method `EntityDataSerializers#decode` L83–86

- method `EntityDataSerializers#decode` L108–111

- method `EntityDataSerializers#codec` L65–67

- field `EntityDataSerializers#OPTIONAL_BLOCK_STATE_CODEC` L74–87

- field `EntityDataSerializers#ITEM_STACK` L63–72

### `net/minecraft/network/QueryProperties.java`

- class `QueryProperties` L15–127

- method `QueryProperties#asString` L46–70

- method `QueryProperties#readProperty` L90–103

- method `QueryProperties#asMap` L72–84

- method `QueryProperties#QueryProperties` L21–24

- field `QueryProperties#EMPTY` L16–16

- field `QueryProperties#PROPERTY_SPLITTER` L17–17

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:13` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:183` 导入 `net.minecraft.network.Connection`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/debug/DebugEntryTps.java:7` 导入 `net.minecraft.network.Connection`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:13` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:32` 导入 `net.minecraft.network.Connection`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ArgumentSignatures.java:8` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockBox.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:14` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/BlockParticleOption.java:6` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [数据生成](data.md)：`net/minecraft/data/info/PacketReport.java:12` 导入 `net.minecraft.network.ProtocolInfo`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:27` 导入 `net.minecraft.network.Connection`

- 依赖 [工具](util.md)：`net/minecraft/network/BandwidthDebugMonitor.java:4` 导入 `net.minecraft.util.debugchart.LocalSampleLogger`

- 依赖 [协议](network-protocol.md)：`net/minecraft/network/ClientboundPacketListener.java:3` 导入 `net.minecraft.network.protocol.PacketFlow`

- 依赖 [基础设施](base.md)：`net/minecraft/network/Connection.java:33` 导入 `net.minecraft.SharedConstants`

- 依赖 [文本](network-chat.md)：`net/minecraft/network/Connection.java:34` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端](server.md)：`net/minecraft/network/Connection.java:48` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 依赖 [核心容器](core.md)：`net/minecraft/network/FriendlyByteBuf.java:34` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/network/FriendlyByteBuf.java:37` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/network/FriendlyByteBuf.java:38` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/network/FriendlyByteBuf.java:45` 导入 `net.minecraft.resources.Identifier`

- 依赖 [世界](world-level.md)：`net/minecraft/network/FriendlyByteBuf.java:49` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [数据组件](core-component.md)：`net/minecraft/network/HashedPatchMap.java:9` 导入 `net.minecraft.core.component.DataComponentPatch`

- 依赖 [物品](world-item.md)：`net/minecraft/network/HashedStack.java:9` 导入 `net.minecraft.world.item.Item`

- 依赖 [物理](world-phys.md)：`net/minecraft/network/LpVec3.java:5` 导入 `net.minecraft.world.phys.Vec3`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:11` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [标签](tags.md)：`net/minecraft/network/codec/ByteBufCodecs.java:57` 导入 `net.minecraft.tags.TagKey`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/BundleDelimiterPacket.java:3` 导入 `net.minecraft.network.PacketListener`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:12` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [实体](world-entity.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:21` 导入 `net.minecraft.world.entity.EntityReference`

- 依赖 [方块](world-level-block.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:45` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:47` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/Identifier.java:14` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:65` 导入 `net.minecraft.network.Connection`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugConfigCommand.java:19` 导入 `net.minecraft.network.Connection`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ClientInformation.java:3` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/repository/KnownPack.java:5` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvent.java:10` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBookSettings.java:9` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagKey.java:10` 导入 `net.minecraft.network.codec.StreamCodec`

- 被引用 [工具](util.md)：`net/minecraft/util/Unit.java:6` 导入 `net.minecraft.network.codec.StreamCodec`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Difficulty.java:4` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageType.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:16` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:7` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/ChatVisiblity.java:5` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:4` 导入 `net.minecraft.network.syncher.SynchedEntityData`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:21` 导入 `net.minecraft.network.HashedStack`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:12` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:7` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ChunkPos.java:12` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/Block.java:28` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerPattern.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/properties/TestBlockMode.java:6` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/GlobalPalette.java:5` 导入 `net.minecraft.network.FriendlyByteBuf`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Heightmap.java:12` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:17` 导入 `net.minecraft.network.codec.StreamCodec`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/Node.java:6` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelData.java:11` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/parameters/LootContextParamSets.java:11` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/BlockHitResult.java:6` 导入 `net.minecraft.network.codec.StreamCodec`

## 排错

断线先检查管线顺序与线程切换。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic network Connection
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Connection
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/network/Connection.java:58"
```

## 包覆盖

- `net.minecraft.network`：44 文件

- `net.minecraft.network.codec`：8 文件

- `net.minecraft.network.syncher`：6 文件
