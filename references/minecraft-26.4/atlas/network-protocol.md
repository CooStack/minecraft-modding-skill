# 协议 · 26.4

[全局地图](index.md)

## 工作流

从包类型追到编码和监听器分派。

## 关键符号（归档行号）

### `net/minecraft/network/protocol/Packet.java`

- class `Packet` L9–25

- method `Packet#isSkippable` L14–16

- method `Packet#isTerminal` L18–20

- method `Packet#codec` L22–24

- method `Packet#type` L10–10

### `net/minecraft/network/protocol/game/ClientboundCommandsPacket.java`

- class `ClientboundCommandsPacket` L40–364

- method `ClientboundCommandsPacket#createEntry` L146–196

- method `ClientboundCommandsPacket.NodeResolver#resolve` L325–356

- method `ClientboundCommandsPacket#enumerateNodes` L91–109

- method `ClientboundCommandsPacket#createEntries` L111–124

- field `ClientboundCommandsPacket.ArgumentNodeStubWithSuggestion#STREAM_CODEC` L213–221

- field `ClientboundCommandsPacket.ArgumentNodeStubWithoutSuggestion#STREAM_CODEC` L235–241

### `net/minecraft/network/protocol/game/ClientboundBossEventPacket.java`

- class `ClientboundBossEventPacket` L13–320

- method `ClientboundBossEventPacket#encodeProperties` L82–97

- method `ClientboundBossEventPacket.Handler#add` L163–173

- method `ClientboundBossEventPacket.AddOperation#AddOperation` L131–140

- method `ClientboundBossEventPacket.AddOperation#AddOperation` L121–129

- field `ClientboundBossEventPacket#REMOVE_OPERATION` L22–36

- field `ClientboundBossEventPacket#STREAM_CODEC` L14–16

### `net/minecraft/network/protocol/game/GameProtocols.java`

- class `GameProtocols` L41–309

- method `GameProtocols#dispatchCodec` L290–302

- method `GameProtocols#decode` L45–51

- method `GameProtocols#encode` L53–59

- method `GameProtocols#decode` L294–296

- field `GameProtocols#CLIENTBOUND_TEMPLATE` L141–288

- field `GameProtocols#SERVERBOUND_TEMPLATE` L61–140

### `net/minecraft/network/protocol/game/ClientGamePacketListener.java`

- class `ClientGamePacketListener` L7–264

- method `ClientGamePacketListener#protocol` L9–11

- method `ClientGamePacketListener#handleAddEntity` L13–13

- method `ClientGamePacketListener#handleAddObjective` L15–15

- method `ClientGamePacketListener#handleAnimate` L17–17

### `net/minecraft/network/protocol/game/ServerboundMovePlayerPacket.java`

- class `ServerboundMovePlayerPacket` L9–241

- method `ServerboundMovePlayerPacket#ServerboundMovePlayerPacket` L43–63

- method `ServerboundMovePlayerPacket#packFlags` L22–33

- method `ServerboundMovePlayerPacket.PosRot#read` L159–169

- method `ServerboundMovePlayerPacket.Pos#read` L121–129

- field `ServerboundMovePlayerPacket.Pos#STREAM_CODEC` L109–111

- field `ServerboundMovePlayerPacket.PosRot#STREAM_CODEC` L145–147

### `net/minecraft/network/protocol/game/GamePacketTypes.java`

- class `GamePacketTypes` L8–221

- method `GamePacketTypes#createClientbound` L214–216

- method `GamePacketTypes#createServerbound` L218–220

- field `GamePacketTypes#CLIENTBOUND_SET_BORDER_WARNING_DISTANCE` L94–96

- field `GamePacketTypes#CLIENTBOUND_SET_DEFAULT_SPAWN_POSITION` L100–102

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/DebugQueryHandler.java:7` 导入 `net.minecraft.network.protocol.game.ServerboundBlockEntityTagQueryPacket`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/BundleMouseActions.java:6` 导入 `net.minecraft.network.protocol.game.ServerboundSelectBundleItemPacket`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:17` 导入 `net.minecraft.network.protocol.game.ClientboundUpdateAdvancementsPacket`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/debug/BeeDebugRenderer.java:19` 导入 `net.minecraft.network.protocol.game.DebugEntityNameGenerator`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:34` 导入 `net.minecraft.network.protocol.common.ServerboundResourcePackPacket`

- 被引用 [命令](commands.md)：`net/minecraft/commands/SuggestionBox.java:29` 导入 `net.minecraft.network.protocol.game.ClientboundCommandsPacket`

- 被引用 [数据生成](data.md)：`net/minecraft/data/info/PacketReport.java:13` 导入 `net.minecraft.network.protocol.configuration.ConfigurationProtocols`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:30` 导入 `net.minecraft.network.protocol.PacketFlow`

- 被引用 [网络](network.md)：`net/minecraft/network/ClientboundPacketListener.java:3` 导入 `net.minecraft.network.protocol.PacketFlow`

- 依赖 [网络](network.md)：`net/minecraft/network/protocol/BundleDelimiterPacket.java:3` 导入 `net.minecraft.network.PacketListener`

- 依赖 [资源标识](resources.md)：`net/minecraft/network/protocol/PacketType.java:3` 导入 `net.minecraft.resources.Identifier`

- 依赖 [基础设施](base.md)：`net/minecraft/network/protocol/PacketUtils.java:3` 导入 `net.minecraft.CrashReport`

- 依赖 [服务端](server.md)：`net/minecraft/network/protocol/PacketUtils.java:8` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/network/protocol/PacketUtils.java:9` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/network/protocol/ProtocolInfoBuilder.java:14` 导入 `net.minecraft.util.Unit`

- 依赖 [文本](network-chat.md)：`net/minecraft/network/protocol/common/ClientboundDisconnectPacket.java:4` 导入 `net.minecraft.network.chat.Component`

- 依赖 [核心容器](core.md)：`net/minecraft/network/protocol/common/ClientboundResourcePackPopPacket.java:5` 导入 `net.minecraft.core.UUIDUtil`

- 依赖 [标签](tags.md)：`net/minecraft/network/protocol/common/ClientboundUpdateTagsPacket.java:12` 导入 `net.minecraft.tags.TagNetworkSerialization`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/network/protocol/common/ServerboundCustomClickActionPacket.java:5` 导入 `net.minecraft.nbt.NbtAccounter`

- 依赖 [资源包](server-packs.md)：`net/minecraft/network/protocol/configuration/ClientboundSelectKnownPacks.java:9` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 依赖 [物理](world-phys.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityMotionPacket.java:8` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [注册表](core-registries.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityPacket.java:5` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [实体](world-entity.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityPacket.java:13` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [方块](world-level-block.md)：`net/minecraft/network/protocol/game/ClientboundAddTransientBlockPacket.java:8` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/network/protocol/game/ClientboundAddTransientBlockPacket.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [统计](stats.md)：`net/minecraft/network/protocol/game/ClientboundAwardStatsPacket.java:10` 导入 `net.minecraft.stats.Stat`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/network/protocol/game/ClientboundBlockEntityDataPacket.java:13` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [世界](world-level.md)：`net/minecraft/network/protocol/game/ClientboundBlockUpdatePacket.java:8` 导入 `net.minecraft.world.level.BlockGetter`

- 依赖 [游戏规则](world.md)：`net/minecraft/network/protocol/game/ClientboundBossEventPacket.java:11` 导入 `net.minecraft.world.BossEvent`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/network/protocol/game/ClientboundChunksBiomesPacket.java:12` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [命令](commands.md)：`net/minecraft/network/protocol/game/ClientboundCommandsPacket.java:24` 导入 `net.minecraft.commands.arguments.SerializableArgument`

- 依赖 [物品](world-item.md)：`net/minecraft/network/protocol/game/ClientboundContainerSetContentPacket.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/network/protocol/game/ClientboundDamageEventPacket.java:10` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:5` 导入 `net.minecraft.core.particles.ExplosionParticleInfo`

- 依赖 [声音](sounds.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:13` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkPacketData.java:24` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkWithLightPacket.java:11` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [容器](world-inventory.md)：`net/minecraft/network/protocol/game/ClientboundOpenScreenPacket.java:11` 导入 `net.minecraft.world.inventory.MenuType`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/network/protocol/game/ClientboundPlaceGhostRecipePacket.java:8` 导入 `net.minecraft.world.item.crafting.display.RecipeDisplay`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/network/protocol/game/ClientboundPlayerAbilitiesPacket.java:7` 导入 `net.minecraft.world.entity.player.Abilities`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/network/protocol/game/ClientboundRemoveMobEffectPacket.java:9` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/network/protocol/game/ClientboundSetDefaultSpawnPositionPacket.java:7` 导入 `net.minecraft.world.level.storage.LevelData`

- 依赖 [进度](advancements.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAdvancementsPacket.java:8` 导入 `net.minecraft.advancements.AdvancementHolder`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAttributesPacket.java:14` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:71` 导入 `net.minecraft.network.protocol.PacketType`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugConfigCommand.java:21` 导入 `net.minecraft.network.protocol.common.ClientboundShowDialogPacket`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:14` 导入 `net.minecraft.network.protocol.Packet`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:15` 导入 `net.minecraft.network.protocol.game.ClientboundRecipeBookAddPacket`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugBrainDump.java:20` 导入 `net.minecraft.network.protocol.game.DebugEntityNameGenerator`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/clock/ServerClockManager.java:11` 导入 `net.minecraft.network.protocol.game.ClientboundSetTimePacket`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:64` 导入 `net.minecraft.network.protocol.Packet`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:15` 导入 `net.minecraft.network.protocol.game.ClientboundSetPlayerInventoryPacket`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:9` 导入 `net.minecraft.network.protocol.Packet`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/CraftingMenu.java:5` 导入 `net.minecraft.network.protocol.game.ClientboundContainerSetSlotPacket`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BucketItem.java:7` 导入 `net.minecraft.network.protocol.game.ClientboundLevelParticlesPacket`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:28` 导入 `net.minecraft.network.protocol.Packet`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/PowderSnowBlock.java:7` 导入 `net.minecraft.network.protocol.game.ClientboundLevelParticlesPacket`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:11` 导入 `net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/LevelChunk.java:26` 导入 `net.minecraft.network.protocol.game.ClientboundLevelChunkPacketData`

## 排错

解码失败检查协议阶段与方向。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic network-protocol Packet
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Packet
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/network/protocol/Packet.java:9"
```

## 包覆盖

- `net.minecraft.network.protocol`：13 文件

- `net.minecraft.network.protocol.common`：24 文件

- `net.minecraft.network.protocol.common.custom`：6 文件

- `net.minecraft.network.protocol.configuration`：14 文件

- `net.minecraft.network.protocol.cookie`：6 文件

- `net.minecraft.network.protocol.game`：198 文件

- `net.minecraft.network.protocol.handshake`：6 文件

- `net.minecraft.network.protocol.login`：17 文件

- `net.minecraft.network.protocol.login.custom`：5 文件

- `net.minecraft.network.protocol.ping`：6 文件

- `net.minecraft.network.protocol.status`：8 文件
