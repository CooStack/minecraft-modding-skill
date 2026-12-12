# 服务端 · 1.21.1

[全局地图](index.md)

## 工作流

从启动追到每刻任务和关闭保存。

## 关键符号（归档行号）

### `net/minecraft/server/MinecraftServer.java`

- class `MinecraftServer` L170–2062

- method `MinecraftServer#runServer` L663–743

- method `MinecraftServer#createLevels` L356–428

- method `MinecraftServer#configurePackRepository` L1491–1547

- method `MinecraftServer#stopServer` L585–638

- field `MinecraftServer#DEMO_SETTINGS` L187–189

- field `MinecraftServer#onMetricsRecordingFinished` L197–198

### `net/minecraft/server/network/ServerGamePacketListenerImpl.java`

- class `ServerGamePacketListenerImpl` L189–1861

- method `ServerGamePacketListenerImpl#handleMovePlayer` L837–966

- method `ServerGamePacketListenerImpl#handleMoveVehicle` L389–463

- method `ServerGamePacketListenerImpl#handleInteract` L1523–1592

- method `ServerGamePacketListenerImpl#tick` L250–313

- field `ServerGamePacketListenerImpl#LOGGER` L194–194

- field `ServerGamePacketListenerImpl#NO_BLOCK_UPDATES_TO_ACK` L195–195

### `net/minecraft/server/players/PlayerList.java`

- class `PlayerList` L103–891

- method `PlayerList#placeNewPlayer` L139–268

- method `PlayerList#respawn` L439–501

- method `PlayerList#addWorldborderListener` L289–324

- method `PlayerList#canPlayerLogin` L383–411

- field `PlayerList#USERBANLIST_FILE` L104–104

- field `PlayerList#IPBANLIST_FILE` L105–105

### `net/minecraft/server/dedicated/DedicatedServer.java`

- class `DedicatedServer` L63–642

- method `DedicatedServer#initServer` L102–222

- method `DedicatedServer#convertOldUsers` L458–515

- method `DedicatedServer#dumpServerProperties` L262–279

- method `DedicatedServer#onServerExit` L282–298

- field `DedicatedServer#LOGGER` L64–64

- field `DedicatedServer#CONVERSION_RETRY_DELAY_MS` L65–65

### `net/minecraft/server/players/OldUsersConverter.java`

- class `OldUsersConverter` L29–452

- method `OldUsersConverter#convertPlayers` L274–348

- method `OldUsersConverter#convertUserBanlist` L61–114

- method `OldUsersConverter#areOldUserlistsRemoved` L365–409

- method `OldUsersConverter#convertOpsList` L152–194

- field `OldUsersConverter#LOGGER` L30–30

- field `OldUsersConverter#OLD_IPBANLIST` L31–31

### `net/minecraft/server/network/TextFilterClient.java`

- class `TextFilterClient` L37–372

- method `TextFilterClient#createFromConfig` L88–165

- method `TextFilterClient#makeRequest` L260–293

- method `TextFilterClient#requestMessageProcessing` L179–203

- method `TextFilterClient#TextFilterClient` L56–76

- field `TextFilterClient#THREAD_FACTORY` L40–44

- field `TextFilterClient#LOGGER` L38–38

### `net/minecraft/server/Main.java`

- class `Main` L63–347

- method `Main#main` L67–283

- method `Main#forceUpgrade` L312–346

- method `Main#loadOrCreateConfig` L294–310

- method `Main#writePidFile` L285–292

- field `Main#LOGGER` L64–64

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`net/minecraft/Util.java:78` 导入 `net.minecraft.server.Bootstrap`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:15` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:184` 导入 `net.minecraft.server.Bootstrap`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:38` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:64` 导入 `net.minecraft.server.ServerLinks`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/EffectInstance.java:29` 导入 `net.minecraft.server.ChainedJsonException`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CacheableFunction.java:7` 导入 `net.minecraft.server.ServerFunctionManager`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrySynchronization.java:18` 导入 `net.minecraft.server.RegistryLayer`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:32` 导入 `net.minecraft.server.Bootstrap`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DataGenerator.java:13` 导入 `net.minecraft.server.Bootstrap`

- 被引用 [网络](network.md)：`net/minecraft/network/Connection.java:62` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/contents/ScoreContents.java:19` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketUtils.java:9` 导入 `net.minecraft.server.RunningOnDifferentThreadException`

- 依赖 [基础设施](base.md)：`net/minecraft/server/Bootstrap.java:12` 导入 `net.minecraft.SharedConstants`

- 依赖 [命令](commands.md)：`net/minecraft/server/Bootstrap.java:13` 导入 `net.minecraft.commands.Commands`

- 依赖 [核心容器](core.md)：`net/minecraft/server/Bootstrap.java:15` 导入 `net.minecraft.core.cauldron.CauldronInteraction`

- 依赖 [注册表](core-registries.md)：`net/minecraft/server/Bootstrap.java:17` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/Bootstrap.java:19` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/server/Bootstrap.java:20` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/server/Bootstrap.java:21` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/server/Bootstrap.java:22` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [物品](world-item.md)：`net/minecraft/server/Bootstrap.java:24` 导入 `net.minecraft.world.item.CreativeModeTabs`

- 依赖 [世界](world-level.md)：`net/minecraft/server/Bootstrap.java:26` 导入 `net.minecraft.world.level.GameRules`

- 依赖 [方块](world-level-block.md)：`net/minecraft/server/Bootstrap.java:27` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [工具](util.md)：`net/minecraft/server/Eula.java:10` 导入 `net.minecraft.util.CommonLinks`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/server/Main.java:32` 导入 `net.minecraft.nbt.NbtException`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/Main.java:34` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/server/Main.java:39` 导入 `net.minecraft.server.level.progress.LoggerChunkProgressListener`

- 依赖 [资源包](server-packs.md)：`net/minecraft/server/Main.java:40` 导入 `net.minecraft.server.packs.repository.PackRepository`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/server/Main.java:43` 导入 `net.minecraft.util.datafix.DataFixers`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/Main.java:47` 导入 `net.minecraft.world.flag.FeatureFlags`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/server/Main.java:51` 导入 `net.minecraft.world.level.chunk.storage.RegionFileVersion`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/server/Main.java:53` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/Main.java:56` 导入 `net.minecraft.world.level.storage.LevelDataAndDimensions`

- 依赖 [数据生成](data.md)：`net/minecraft/server/MinecraftServer.java:69` 导入 `net.minecraft.data.worldgen.features.MiscOverworldFeatures`

- 依赖 [协议](network-protocol.md)：`net/minecraft/server/MinecraftServer.java:74` 导入 `net.minecraft.network.protocol.game.ClientboundChangeDifficultyPacket`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/server/MinecraftServer.java:131` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/server/MinecraftServer.java:135` 导入 `net.minecraft.world.item.crafting.RecipeManager`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/server/MinecraftServer.java:145` 导入 `net.minecraft.world.level.biome.BiomeManager`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/server/MinecraftServer.java:156` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplateManager`

- 依赖 [物理](world-phys.md)：`net/minecraft/server/MinecraftServer.java:166` 导入 `net.minecraft.world.phys.Vec2`

- 依赖 [进度](advancements.md)：`net/minecraft/server/PlayerAdvancements.java:28` 导入 `net.minecraft.advancements.Advancement`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/server/ReloadableServerRegistries.java:33` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [标签](tags.md)：`net/minecraft/server/ReloadableServerResources.java:23` 导入 `net.minecraft.tags.TagKey`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/server/ReloadableServerResources.java:29` 导入 `net.minecraft.world.level.block.entity.AbstractFurnaceBlockEntity`

- 依赖 [网络](network.md)：`net/minecraft/server/ServerLinks.java:11` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/server/chase/ChaseClient.java:21` 导入 `net.minecraft.server.commands.ChaseCommand`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/BanIpCommands.java:17` 导入 `net.minecraft.server.players.IpBanList`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:60` 导入 `net.minecraft.server.network.ServerPlayerConnection`

- 依赖 [数据组件](core-component.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:40` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:150` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 依赖 [容器](world-inventory.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:152` 导入 `net.minecraft.world.inventory.AnvilMenu`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:179` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 依赖 [声音](sounds.md)：`net/minecraft/server/players/PlayerList.java:75` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [统计](stats.md)：`net/minecraft/server/players/PlayerList.java:77` 导入 `net.minecraft.stats.ServerStatsCounter`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:29` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagNetworkSerialization.java:20` 导入 `net.minecraft.server.RegistryLayer`

- 被引用 [工具](util.md)：`net/minecraft/util/debugchart/DebugSampleSubscriptionTracker.java:12` 导入 `net.minecraft.server.players.PlayerList`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:61` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AssignProfessionFromJobSite.java:7` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BlockItem.java:11` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:15` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/SignBlockEntity.java:23` 导入 `net.minecraft.server.network.FilteredText`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:4` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:6` 导入 `net.minecraft.server.MinecraftServer`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:10` 导入 `net.minecraft.server.MinecraftServer`

## 排错

卡顿先区分主线程任务与世界刻。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic server MinecraftServer
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref MinecraftServer
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/server/MinecraftServer.java:170"
```

## 包覆盖

- `net.minecraft.server`：26 文件

- `net.minecraft.server.advancements`：2 文件

- `net.minecraft.server.bossevents`：3 文件

- `net.minecraft.server.chase`：3 文件

- `net.minecraft.server.dedicated`：7 文件

- `net.minecraft.server.gui`：4 文件

- `net.minecraft.server.network`：19 文件

- `net.minecraft.server.network.config`：4 文件

- `net.minecraft.server.players`：16 文件

- `net.minecraft.server.rcon`：4 文件

- `net.minecraft.server.rcon.thread`：5 文件
