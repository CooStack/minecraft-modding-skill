# 服务端 · 26.4

[全局地图](index.md)

## 工作流

从启动追到每刻任务和关闭保存。

## 关键符号（归档行号）

### `net/minecraft/server/MinecraftServer.java`

- class `MinecraftServer` L190–2301

- method `MinecraftServer#runServer` L705–787

- method `MinecraftServer#tickChildren` L1073–1136

- method `MinecraftServer#createLevels` L416–473

- method `MinecraftServer#configurePackRepository` L1559–1615

- field `MinecraftServer#DEMO_SETTINGS` L209–211

- field `MinecraftServer#LOGGER` L191–191

### `net/minecraft/server/network/ServerGamePacketListenerImpl.java`

- class `ServerGamePacketListenerImpl` L228–2326

- method `ServerGamePacketListenerImpl#handlePlayerPositionChange` L1120–1243

- method `ServerGamePacketListenerImpl#handleMoveVehicle` L455–547

- method `ServerGamePacketListenerImpl#handleUseItemOn` L1413–1480

- method `ServerGamePacketListenerImpl#handlePlayerAction` L1338–1395

- field `ServerGamePacketListenerImpl#LOGGER` L234–234

- field `ServerGamePacketListenerImpl#NO_BLOCK_UPDATES_TO_ACK` L235–235

### `net/minecraft/server/dedicated/DedicatedServer.java`

- class `DedicatedServer` L78–878

- method `DedicatedServer#initServer` L170–281

- method `DedicatedServer#convertOldUsers` L651–708

- method `DedicatedServer#DedicatedServer` L95–131

- method `DedicatedServer#readCodeOfConducts` L133–167

- field `DedicatedServer#LOGGER` L79–79

- field `DedicatedServer#CONVERSION_RETRY_DELAY_MS` L80–80

### `net/minecraft/server/players/PlayerList.java`

- class `PlayerList` L106–868

- method `PlayerList#placeNewPlayer` L146–222

- method `PlayerList#respawn` L389–460

- method `PlayerList#addWorldborderListener` L243–278

- method `PlayerList#remove` L303–336

- field `PlayerList#USERBANLIST_FILE` L107–107

- field `PlayerList#IPBANLIST_FILE` L108–108

### `net/minecraft/server/players/OldUsersConverter.java`

- class `OldUsersConverter` L29–424

- method `OldUsersConverter#convertPlayers` L269–341

- method `OldUsersConverter#convertUserBanlist` L61–113

- method `OldUsersConverter#areOldUserlistsRemoved` L353–397

- method `OldUsersConverter#convertOpsList` L151–192

- field `OldUsersConverter#LOGGER` L30–30

- field `OldUsersConverter#OLD_IPBANLIST` L31–31

### `net/minecraft/server/jsonrpc/IncomingRpcMethods.java`

- class `IncomingRpcMethods` L15–364

- method `IncomingRpcMethods#registerServerSettingsService` L170–351

- method `IncomingRpcMethods#registerAllowListService` L33–57

- method `IncomingRpcMethods#registerBanlistService` L59–83

- method `IncomingRpcMethods#registerIpBanlistService` L85–109

### `net/minecraft/server/PlayerAdvancements.java`

- class `PlayerAdvancements` L49–345

- method `PlayerAdvancements#flushDirty` L238–266

- method `PlayerAdvancements#award` L166–189

- method `PlayerAdvancements#load` L112–127

- method `PlayerAdvancements#revoke` L191–206

- field `PlayerAdvancements.Data#CODEC` L335–336

- field `PlayerAdvancements#LOGGER` L50–50

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/platform/ClientShutdownWatchdog.java:9` 导入 `net.minecraft.server.dedicated.ServerWatchdog`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:16` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:45` 导入 `net.minecraft.server.permissions.Permissions`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:45` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:75` 导入 `net.minecraft.server.ServerLinks`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/PlayerSkinRenderCache.java:18` 导入 `net.minecraft.server.players.ProfileResolver`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/SkinManager.java:27` 导入 `net.minecraft.server.Services`

- 被引用 [命令](commands.md)：`net/minecraft/commands/ArgumentUtils.java:21` 导入 `net.minecraft.server.permissions.PermissionCheck`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrySynchronization.java:18` 导入 `net.minecraft.server.RegistryLayer`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/predicates/WritableBookPredicate.java:11` 导入 `net.minecraft.server.network.Filterable`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:32` 导入 `net.minecraft.server.dialog.Dialog`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DataGenerator.java:13` 导入 `net.minecraft.server.Bootstrap`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestBatchFactory.java:13` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [网络](network.md)：`net/minecraft/network/Connection.java:48` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ClickEvent.java:15` 导入 `net.minecraft.server.dialog.Dialog`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketUtils.java:8` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:39` 导入 `net.minecraft.server.dialog.Dialog`

- 依赖 [基础设施](base.md)：`net/minecraft/server/Bootstrap.java:12` 导入 `net.minecraft.SharedConstants`

- 依赖 [命令](commands.md)：`net/minecraft/server/Bootstrap.java:15` 导入 `net.minecraft.commands.Commands`

- 依赖 [核心容器](core.md)：`net/minecraft/server/Bootstrap.java:17` 导入 `net.minecraft.core.cauldron.CauldronInteractions`

- 依赖 [注册表](core-registries.md)：`net/minecraft/server/Bootstrap.java:18` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [工具](util.md)：`net/minecraft/server/Bootstrap.java:20` 导入 `net.minecraft.util.DevUtil`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/server/Bootstrap.java:21` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/server/Bootstrap.java:22` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/server/Bootstrap.java:24` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/Bootstrap.java:26` 导入 `net.minecraft.world.flag.FeatureFlags`

- 依赖 [物品](world-item.md)：`net/minecraft/server/Bootstrap.java:27` 导入 `net.minecraft.world.item.CreativeModeTabs`

- 依赖 [方块](world-level-block.md)：`net/minecraft/server/Bootstrap.java:29` 导入 `net.minecraft.world.level.block.FireBlock`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/server/Bootstrap.java:30` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 依赖 [世界](world-level.md)：`net/minecraft/server/Bootstrap.java:31` 导入 `net.minecraft.world.level.gamerules.GameRule`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/server/Bootstrap.java:34` 导入 `net.minecraft.world.level.storage.loot.parameters.LootContextParamSets`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/server/Main.java:32` 导入 `net.minecraft.nbt.NbtException`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/Main.java:34` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源包](server-packs.md)：`net/minecraft/server/Main.java:41` 导入 `net.minecraft.server.packs.repository.PackRepository`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/server/Main.java:45` 导入 `net.minecraft.util.datafix.DataFixers`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/server/Main.java:53` 导入 `net.minecraft.world.level.chunk.storage.RegionFileVersion`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/server/Main.java:55` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/Main.java:59` 导入 `net.minecraft.world.level.storage.LevelDataAndDimensions`

- 依赖 [数据生成](data.md)：`net/minecraft/server/MinecraftServer.java:62` 导入 `net.minecraft.data.worldgen.features.MiscOverworldFeatures`

- 依赖 [网络](network.md)：`net/minecraft/server/MinecraftServer.java:65` 导入 `net.minecraft.network.Connection`

- 依赖 [协议](network-protocol.md)：`net/minecraft/server/MinecraftServer.java:71` 导入 `net.minecraft.network.protocol.PacketType`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/MinecraftServer.java:78` 导入 `net.minecraft.resources.Identifier`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/server/MinecraftServer.java:81` 导入 `net.minecraft.server.level.ChunkLoadCounter`

- 依赖 [标签](tags.md)：`net/minecraft/server/MinecraftServer.java:109` 导入 `net.minecraft.tags.TagLoader`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/server/MinecraftServer.java:146` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/server/MinecraftServer.java:149` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/server/MinecraftServer.java:172` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplateManager`

- 依赖 [物理](world-phys.md)：`net/minecraft/server/MinecraftServer.java:184` 导入 `net.minecraft.world.phys.Vec2`

- 依赖 [进度](advancements.md)：`net/minecraft/server/PlayerAdvancements.java:27` 导入 `net.minecraft.advancements.Advancement`

- 依赖 [数据组件](core-component.md)：`net/minecraft/server/ReloadableServerResources.java:12` 导入 `net.minecraft.core.component.DataComponentInitializers`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/server/chase/ChaseClient.java:19` 导入 `net.minecraft.server.commands.ChaseCommand`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/BanIpCommands.java:18` 导入 `net.minecraft.server.players.IpBanList`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:64` 导入 `net.minecraft.server.network.ServerPlayerConnection`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:179` 导入 `net.minecraft.world.entity.projectile.arrow.AbstractArrow`

- 依赖 [容器](world-inventory.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:181` 导入 `net.minecraft.world.inventory.AnvilMenu`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:205` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:217` 导入 `net.minecraft.world.level.material.Fluids`

- 依赖 [声音](sounds.md)：`net/minecraft/server/players/PlayerList.java:76` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [统计](stats.md)：`net/minecraft/server/players/PlayerList.java:78` 导入 `net.minecraft.stats.ServerStatsCounter`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:32` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [标签](tags.md)：`net/minecraft/tags/DialogTags.java:5` 导入 `net.minecraft.server.dialog.Dialog`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/ServerDebugSubscribers.java:9` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/clock/ServerClockManager.java:14` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:19` 导入 `net.minecraft.server.permissions.LevelBasedPermissionSet`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:7` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:32` 导入 `net.minecraft.server.dialog.Dialog`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BlockItem.java:9` 导入 `net.minecraft.server.permissions.Permissions`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:31` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/CommandBlockEntity.java:11` 导入 `net.minecraft.server.permissions.LevelBasedPermissionSet`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:4` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelStorageSource.java:61` 导入 `net.minecraft.server.WorldLoader`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:9` 导入 `net.minecraft.server.MinecraftServer`

## 排错

卡顿先区分主线程任务与世界刻。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic server MinecraftServer
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref MinecraftServer
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/server/MinecraftServer.java:190"
```

## 包覆盖

- `net.minecraft.server`：26 文件

- `net.minecraft.server.advancements`：2 文件

- `net.minecraft.server.bossevents`：3 文件

- `net.minecraft.server.chase`：3 文件

- `net.minecraft.server.dedicated`：7 文件

- `net.minecraft.server.dialog`：16 文件

- `net.minecraft.server.dialog.action`：7 文件

- `net.minecraft.server.dialog.body`：5 文件

- `net.minecraft.server.dialog.input`：7 文件

- `net.minecraft.server.gui`：4 文件

- `net.minecraft.server.jsonrpc`：14 文件

- `net.minecraft.server.jsonrpc.api`：8 文件

- `net.minecraft.server.jsonrpc.dataprovider`：2 文件

- `net.minecraft.server.jsonrpc.internalapi`：18 文件

- `net.minecraft.server.jsonrpc.methods`：17 文件

- `net.minecraft.server.jsonrpc.security`：4 文件

- `net.minecraft.server.jsonrpc.websocket`：3 文件

- `net.minecraft.server.network`：24 文件

- `net.minecraft.server.network.config`：6 文件

- `net.minecraft.server.notifications`：5 文件

- `net.minecraft.server.permissions`：12 文件

- `net.minecraft.server.players`：19 文件

- `net.minecraft.server.rcon`：4 文件

- `net.minecraft.server.rcon.thread`：5 文件

- `net.minecraft.server.waypoints`：2 文件
