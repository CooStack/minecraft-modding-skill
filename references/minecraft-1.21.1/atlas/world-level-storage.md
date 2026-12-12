# 世界存储 · 1.21.1

[全局地图](index.md)

## 工作流

从世界目录追到数据读取和回写。

## 关键符号（归档行号）

### `net/minecraft/world/level/storage/LevelStorageSource.java`

- class `LevelStorageSource` L78–641

- method `LevelStorageSource.LevelStorageAccess#deleteLevel` L520–567

- method `LevelStorageSource#loadLevelSummaries` L175–214

- method `LevelStorageSource.LevelStorageAccess#makeWorldBackup` L587–619

- method `LevelStorageSource#readLevelSummary` L233–259

- field `LevelStorageSource#LOGGER` L79–79

- field `LevelStorageSource#FORMATTER` L80–80

### `net/minecraft/world/level/storage/PrimaryLevelData.java`

- class `PrimaryLevelData` L42–581

- method `PrimaryLevelData#setTagData` L217–276

- method `PrimaryLevelData#PrimaryLevelData` L78–134

- method `PrimaryLevelData#parse` L168–204

- method `PrimaryLevelData#PrimaryLevelData` L136–166

- field `PrimaryLevelData#LOGGER` L43–43

- field `PrimaryLevelData#LEVEL_NAME` L44–44

### `net/minecraft/world/level/storage/LevelSummary.java`

- class `LevelSummary` L17–331

- method `LevelSummary#createInfo` L138–168

- method `LevelSummary#LevelSummary` L29–39

- method `LevelSummary#backupStatus` L107–116

- method `LevelSummary#compareTo` L65–71

- field `LevelSummary#PLAY_WORLD` L18–18

- field `LevelSummary#settings` L19–19

### `net/minecraft/world/level/storage/DerivedLevelData.java`

- class `DerivedLevelData` L14–194

- method `DerivedLevelData#DerivedLevelData` L18–21

- method `DerivedLevelData#fillCrashReportCategory` L190–193

- method `DerivedLevelData#getSpawnPos` L24–26

- method `DerivedLevelData#getSpawnAngle` L29–31

- field `DerivedLevelData#worldData` L15–15

- field `DerivedLevelData#wrapped` L16–16

### `net/minecraft/world/level/storage/DimensionDataStorage.java`

- class `DimensionDataStorage` L26–133

- method `DimensionDataStorage#readTagFromDisk` L84–106

- method `DimensionDataStorage#isGzip` L108–124

- method `DimensionDataStorage#readSavedData` L66–78

- method `DimensionDataStorage#computeIfAbsent` L43–52

- field `DimensionDataStorage#LOGGER` L27–27

- field `DimensionDataStorage#cache` L28–28

### `net/minecraft/world/level/storage/WorldData.java`

- class `WorldData` L19–107

- method `WorldData#getStorageVersionName` L45–54

- method `WorldData#fillCrashReportCategory` L35–43

- method `WorldData#enabledFeatures` L104–106

- method `WorldData#getDataConfiguration` L23–23

- field `WorldData#ANVIL_VERSION_ID` L20–20

- field `WorldData#MCREGION_VERSION_ID` L21–21

### `net/minecraft/world/level/storage/CommandStorage.java`

- class `CommandStorage` L13–94

- method `CommandStorage.Container#load` L57–65

- method `CommandStorage.Container#put` L80–88

- method `CommandStorage.Container#save` L68–73

- method `CommandStorage#newStorage` L22–26

- field `CommandStorage#ID_PREFIX` L14–14

- field `CommandStorage#namespaces` L15–15

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/client/FileDownload.java:25` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:243` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:25` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:84` 导入 `net.minecraft.world.level.storage.WritableLevelData`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:56` 导入 `net.minecraft.world.level.storage.LevelDataAndDimensions`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ReloadCommand.java:13` 导入 `net.minecraft.world.level.storage.WorldData`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:95` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/repository/ServerPacksSource.java:20` 导入 `net.minecraft.world.level.storage.LevelResource`

- 被引用 [工具](util.md)：`net/minecraft/util/worldupdate/WorldUpgrader.java:46` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/npc/WanderingTraderSpawner.java:24` 导入 `net.minecraft.world.level.storage.ServerLevelData`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:73` 导入 `net.minecraft.world.level.storage.LevelData`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/storage/ChunkStorage.java:23` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/WorldDimensions.java:34` 导入 `net.minecraft.world.level.storage.PrimaryLevelData`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/LegacyStructureDataHandler.java:23` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/storage/CommandStorage.java:7` 导入 `net.minecraft.core.HolderLookup`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/storage/CommandStorage.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/storage/CommandStorage.java:9` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/storage/CommandStorage.java:10` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/storage/CommandStorage.java:11` 导入 `net.minecraft.world.level.saveddata.SavedData`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:4` 导入 `net.minecraft.CrashReportCategory`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:6` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:7` 导入 `net.minecraft.world.Difficulty`

- 依赖 [工具](util.md)：`net/minecraft/world/level/storage/DimensionDataStorage.java:21` 导入 `net.minecraft.util.FastBufferedInputStream`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/storage/LevelDataAndDimensions.java:3` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/storage/LevelStorageException.java:3` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源包](server-packs.md)：`net/minecraft/world/level/storage/LevelStorageSource.java:58` 导入 `net.minecraft.server.packs.repository.PackRepository`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/storage/PlayerDataStorage.java:18` 导入 `net.minecraft.world.entity.player.Player`

## 排错

存档不可读先区分会话锁与数据版本。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-storage LevelStorageSource
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref LevelStorageSource
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/storage/LevelStorageSource.java:78"
```

## 包覆盖

- `net.minecraft.world.level.storage`：18 文件
