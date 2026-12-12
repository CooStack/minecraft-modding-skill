# 协议 · 1.21.1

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

- class `ClientboundCommandsPacket` L37–363

- method `ClientboundCommandsPacket#createEntry` L145–182

- method `ClientboundCommandsPacket.NodeResolver#resolve` L322–355

- method `ClientboundCommandsPacket#read` L124–143

- method `ClientboundCommandsPacket#enumerateNodes` L84–102

- field `ClientboundCommandsPacket#STREAM_CODEC` L38–40

- field `ClientboundCommandsPacket#MASK_TYPE` L41–41

### `net/minecraft/network/protocol/game/ClientboundBossEventPacket.java`

- class `ClientboundBossEventPacket` L13–324

- method `ClientboundBossEventPacket#encodeProperties` L86–101

- method `ClientboundBossEventPacket.Handler#add` L167–177

- method `ClientboundBossEventPacket.AddOperation#AddOperation` L135–144

- method `ClientboundBossEventPacket.AddOperation#AddOperation` L125–133

- field `ClientboundBossEventPacket#REMOVE_OPERATION` L22–36

- field `ClientboundBossEventPacket#STREAM_CODEC` L14–16

### `net/minecraft/network/protocol/game/ClientGamePacketListener.java`

- class `ClientGamePacketListener` L7–230

- method `ClientGamePacketListener#protocol` L9–11

- method `ClientGamePacketListener#handleAddEntity` L13–13

- method `ClientGamePacketListener#handleAddExperienceOrb` L15–15

- method `ClientGamePacketListener#handleAddObjective` L17–17

### `net/minecraft/network/protocol/game/GameProtocols.java`

- class `GameProtocols` L31–220

- field `GameProtocols#CLIENTBOUND_TEMPLATE` L93–219

- field `GameProtocols#SERVERBOUND_TEMPLATE` L32–92

### `net/minecraft/network/protocol/game/ClientboundSetPlayerTeamPacket.java`

- class `ClientboundSetPlayerTeamPacket` L17–208

- method `ClientboundSetPlayerTeamPacket#ClientboundSetPlayerTeamPacket` L61–75

- method `ClientboundSetPlayerTeamPacket#write` L77–87

- method `ClientboundSetPlayerTeamPacket.Parameters#Parameters` L150–158

- method `ClientboundSetPlayerTeamPacket.Parameters#Parameters` L160–168

- field `ClientboundSetPlayerTeamPacket#STREAM_CODEC` L18–20

- field `ClientboundSetPlayerTeamPacket#METHOD_ADD` L21–21

### `net/minecraft/network/protocol/game/ClientboundPlayerInfoUpdatePacket.java`

- class `ClientboundPlayerInfoUpdatePacket` L24–197

- method `ClientboundPlayerInfoUpdatePacket#ClientboundPlayerInfoUpdatePacket` L53–68

- method `ClientboundPlayerInfoUpdatePacket#createPlayerInitializing` L41–51

- method `ClientboundPlayerInfoUpdatePacket.Entry#Entry` L162–172

- method `ClientboundPlayerInfoUpdatePacket#write` L70–79

- field `ClientboundPlayerInfoUpdatePacket.Action#ADD_PLAYER` L108–116

- field `ClientboundPlayerInfoUpdatePacket.Action#INITIALIZE_CHAT` L117–120

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/DebugQueryHandler.java:8` 导入 `net.minecraft.network.protocol.game.ServerboundBlockEntityTagQueryPacket`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/BossHealthOverlay.java:10` 导入 `net.minecraft.network.protocol.game.ClientboundBossEventPacket`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientAdvancements.java:17` 导入 `net.minecraft.network.protocol.game.ClientboundUpdateAdvancementsPacket`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/debug/BeeDebugRenderer.java:23` 导入 `net.minecraft.network.protocol.common.custom.BeeDebugPayload`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/server/DownloadedPackSource.java:35` 导入 `net.minecraft.network.protocol.common.ServerboundResourcePackPacket`

- 被引用 [命令](commands.md)：`net/minecraft/commands/Commands.java:47` 导入 `net.minecraft.network.protocol.game.ClientboundCommandsPacket`

- 被引用 [数据生成](data.md)：`net/minecraft/data/info/PacketReport.java:15` 导入 `net.minecraft.network.protocol.PacketType`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:23` 导入 `net.minecraft.network.protocol.PacketFlow`

- 被引用 [网络](network.md)：`net/minecraft/network/ClientboundPacketListener.java:3` 导入 `net.minecraft.network.protocol.PacketFlow`

- 依赖 [网络](network.md)：`net/minecraft/network/protocol/BundleDelimiterPacket.java:3` 导入 `net.minecraft.network.PacketListener`

- 依赖 [资源标识](resources.md)：`net/minecraft/network/protocol/PacketType.java:3` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [基础设施](base.md)：`net/minecraft/network/protocol/PacketUtils.java:5` 导入 `net.minecraft.CrashReport`

- 依赖 [服务端](server.md)：`net/minecraft/network/protocol/PacketUtils.java:9` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/network/protocol/PacketUtils.java:10` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/network/protocol/PacketUtils.java:11` 导入 `net.minecraft.util.thread.BlockableEventLoop`

- 依赖 [文本](network-chat.md)：`net/minecraft/network/protocol/common/ClientboundDisconnectPacket.java:4` 导入 `net.minecraft.network.chat.Component`

- 依赖 [核心容器](core.md)：`net/minecraft/network/protocol/common/ClientboundResourcePackPopPacket.java:5` 导入 `net.minecraft.core.UUIDUtil`

- 依赖 [标签](tags.md)：`net/minecraft/network/protocol/common/ClientboundUpdateTagsPacket.java:10` 导入 `net.minecraft.tags.TagNetworkSerialization`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/network/protocol/common/custom/BeeDebugPayload.java:13` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [物理](world-phys.md)：`net/minecraft/network/protocol/common/custom/BeeDebugPayload.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [注册表](core-registries.md)：`net/minecraft/network/protocol/common/custom/GameEventDebugPayload.java:3` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [世界](world-level.md)：`net/minecraft/network/protocol/common/custom/GameEventDebugPayload.java:7` 导入 `net.minecraft.world.level.gameevent.GameEvent`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/network/protocol/common/custom/StructuresDebugPayload.java:9` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [资源包](server-packs.md)：`net/minecraft/network/protocol/configuration/ClientboundSelectKnownPacks.java:9` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 依赖 [实体](world-entity.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityPacket.java:13` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [统计](stats.md)：`net/minecraft/network/protocol/game/ClientboundAwardStatsPacket.java:10` 导入 `net.minecraft.stats.Stat`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/network/protocol/game/ClientboundBlockEntityDataPacket.java:7` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/network/protocol/game/ClientboundBlockEntityDataPacket.java:13` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块](world-level-block.md)：`net/minecraft/network/protocol/game/ClientboundBlockEventPacket.java:10` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/network/protocol/game/ClientboundBlockUpdatePacket.java:11` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [游戏规则](world.md)：`net/minecraft/network/protocol/game/ClientboundBossEventPacket.java:11` 导入 `net.minecraft.world.BossEvent`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/network/protocol/game/ClientboundChunksBiomesPacket.java:11` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [命令](commands.md)：`net/minecraft/network/protocol/game/ClientboundCommandsPacket.java:25` 导入 `net.minecraft.commands.CommandBuildContext`

- 依赖 [物品](world-item.md)：`net/minecraft/network/protocol/game/ClientboundContainerSetContentPacket.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/network/protocol/game/ClientboundDamageEventPacket.java:10` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:8` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [声音](sounds.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:15` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkPacketData.java:23` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [光照](world-level-lighting.md)：`net/minecraft/network/protocol/game/ClientboundLevelChunkWithLightPacket.java:11` 导入 `net.minecraft.world.level.lighting.LevelLightEngine`

- 依赖 [容器](world-inventory.md)：`net/minecraft/network/protocol/game/ClientboundOpenScreenPacket.java:11` 导入 `net.minecraft.world.inventory.MenuType`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/network/protocol/game/ClientboundPlaceGhostRecipePacket.java:8` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/network/protocol/game/ClientboundPlayerAbilitiesPacket.java:7` 导入 `net.minecraft.world.entity.player.Abilities`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/network/protocol/game/ClientboundRemoveMobEffectPacket.java:10` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [进度](advancements.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAdvancementsPacket.java:8` 导入 `net.minecraft.advancements.AdvancementHolder`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/network/protocol/game/ClientboundUpdateAttributesPacket.java:15` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/network/protocol/game/DebugPackets.java:28` 导入 `net.minecraft.world.entity.ai.behavior.BlockPosTracker`

- 依赖 [目标](world-entity-ai-goal.md)：`net/minecraft/network/protocol/game/DebugPackets.java:30` 导入 `net.minecraft.world.entity.ai.goal.GoalSelector`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:74` 导入 `net.minecraft.network.protocol.game.ClientboundChangeDifficultyPacket`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugPathCommand.java:12` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:16` 导入 `net.minecraft.network.protocol.Packet`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerRecipeBook.java:15` 导入 `net.minecraft.network.protocol.game.ClientboundRecipePacket`

- 被引用 [工具](util.md)：`net/minecraft/util/debugchart/DebugSampleSubscriptionTracker.java:10` 导入 `net.minecraft.network.protocol.game.ClientboundDebugSamplePacket`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:52` 导入 `net.minecraft.network.protocol.Packet`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:16` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/navigation/FlyingPathNavigation.java:4` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:14` 导入 `net.minecraft.network.protocol.game.ClientboundContainerSetSlotPacket`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:16` 导入 `net.minecraft.network.protocol.game.ClientboundGameEventPacket`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/CraftingMenu.java:6` 导入 `net.minecraft.network.protocol.game.ClientboundContainerSetSlotPacket`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ComplexItem.java:4` 导入 `net.minecraft.network.protocol.Packet`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/GameRules.java:24` 导入 `net.minecraft.network.protocol.game.ClientboundEntityEventPacket`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:12` 导入 `net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:24` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkGenerator.java:40` 导入 `net.minecraft.network.protocol.game.DebugPackets`

## 排错

解码失败检查协议阶段与方向。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic network-protocol Packet
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Packet
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/network/protocol/Packet.java:9"
```

## 包覆盖

- `net.minecraft.network.protocol`：10 文件

- `net.minecraft.network.protocol.common`：20 文件

- `net.minecraft.network.protocol.common.custom`：22 文件

- `net.minecraft.network.protocol.configuration`：12 文件

- `net.minecraft.network.protocol.cookie`：6 文件

- `net.minecraft.network.protocol.game`：170 文件

- `net.minecraft.network.protocol.handshake`：6 文件

- `net.minecraft.network.protocol.login`：14 文件

- `net.minecraft.network.protocol.login.custom`：5 文件

- `net.minecraft.network.protocol.ping`：6 文件

- `net.minecraft.network.protocol.status`：8 文件
