# 世界存储 · 26.4

[全局地图](index.md)

## 工作流

从世界目录追到数据读取和回写。

## 关键符号（归档行号）

### `net/minecraft/world/level/storage/LevelStorageSource.java`

- class `LevelStorageSource` L90–724

- method `LevelStorageSource.LevelStorageAccess#deleteLevel` L604–651

- method `LevelStorageSource#loadLevelSummaries` L233–271

- method `LevelStorageSource.LevelStorageAccess#makeWorldBackup` L671–703

- method `LevelStorageSource#getLevelDataAndDimensions` L141–168

- field `LevelStorageSource#LOGGER` L91–91

- field `LevelStorageSource#TAG_DATA` L92–92

### `net/minecraft/world/level/storage/TagValueInput.java`

- class `TagValueInput` L29–457

- method `TagValueInput.TypedListWrapper#iterator` L402–427

- method `TagValueInput.TypedListWrapper#computeNext` L405–425

- method `TagValueInput.ListWrapper#iterator` L339–358

- method `TagValueInput#read` L49–63

- field `TagValueInput#problemReporter` L30–30

- field `TagValueInput#context` L31–31

### `net/minecraft/world/level/storage/PrimaryLevelData.java`

- class `PrimaryLevelData` L30–356

- method `PrimaryLevelData#PrimaryLevelData` L49–75

- method `PrimaryLevelData#setTagData` L129–153

- method `PrimaryLevelData#parse` L94–116

- method `PrimaryLevelData#PrimaryLevelData` L77–92

- field `PrimaryLevelData#LOGGER` L31–31

- field `PrimaryLevelData#LEVEL_NAME` L32–32

### `net/minecraft/world/level/storage/LevelSummary.java`

- class `LevelSummary` L17–351

- method `LevelSummary#createInfo` L153–187

- method `LevelSummary#LevelSummary` L30–48

- method `LevelSummary#backupStatus` L120–131

- method `LevelSummary#compareTo` L78–84

- field `LevelSummary#PLAY_WORLD` L18–18

- field `LevelSummary#UPGRADE_AND_PLAY_WORLD` L19–19

### `net/minecraft/world/level/storage/TagValueOutput.java`

- class `TagValueOutput` L16–244

- method `TagValueOutput#store` L36–48

- method `TagValueOutput#store` L58–70

- method `TagValueOutput.TypedListWrapper#add` L225–237

- method `TagValueOutput.TypedListWrapper#TypedListWrapper` L216–222

- field `TagValueOutput#problemReporter` L17–17

- field `TagValueOutput#ops` L18–18

### `net/minecraft/world/level/storage/SavedDataStorage.java`

- class `SavedDataStorage` L41–231

- method `SavedDataStorage#scheduleSave` L147–187

- method `SavedDataStorage#readTagFromDisk` L110–127

- method `SavedDataStorage#readSavedData` L87–103

- method `SavedDataStorage#isGzip` L129–145

- field `SavedDataStorage#LOGGER` L42–42

- field `SavedDataStorage#LEGACY_DATA_VERSION` L43–43

### `net/minecraft/world/level/storage/ValueInputContextHelper.java`

- class `ValueInputContextHelper` L13–179

- method `ValueInputContextHelper#ValueInputContextHelper` L155–158

- method `ValueInputContextHelper#isEmpty` L18–20

- method `ValueInputContextHelper#stream` L23–25

- method `ValueInputContextHelper#iterator` L28–30

- field `ValueInputContextHelper#empty` L48–153

- field `ValueInputContextHelper#emptyChildList` L16–31

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/client/FileDownload.java:36` 导入 `net.minecraft.world.level.storage.LevelResource`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/NbtPredicate.java:19` 导入 `net.minecraft.world.level.storage.TagValueOutput`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:56` 导入 `net.minecraft.world.level.storage.TagValueOutput`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:26` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:129` 导入 `net.minecraft.world.level.storage.LevelData`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:18` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:33` 导入 `net.minecraft.world.level.storage.ValueOutput`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundSetDefaultSpawnPositionPacket.java:7` 导入 `net.minecraft.world.level.storage.LevelData`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:59` 导入 `net.minecraft.world.level.storage.LevelDataAndDimensions`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:36` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:103` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/repository/ServerPacksSource.java:18` 导入 `net.minecraft.world.level.storage.LevelResource`

- 被引用 [工具](util.md)：`net/minecraft/util/filefix/FileFixerUpper.java:43` 导入 `net.minecraft.world.level.storage.LevelResource`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/ContainerHelper.java:7` 导入 `net.minecraft.world.level.storage.ValueInput`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:23` 导入 `net.minecraft.world.level.storage.ValueInput`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:28` 导入 `net.minecraft.world.level.storage.ValueInput`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:17` 导入 `net.minecraft.world.level.storage.ValueInput`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/PlayerEnderChestContainer.java:9` 导入 `net.minecraft.world.level.storage.ValueInput`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:20` 导入 `net.minecraft.world.level.storage.TagValueOutput`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:19` 导入 `net.minecraft.world.level.storage.ValueInput`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/EndPortalBlock.java:25` 导入 `net.minecraft.world.level.storage.LevelData`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:41` 导入 `net.minecraft.world.level.storage.ValueInput`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/LevelChunk.java:61` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/WorldDimensions.java:35` 导入 `net.minecraft.world.level.storage.PrimaryLevelData`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java:60` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/storage/CommandStorage.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/storage/CommandStorage.java:9` 导入 `net.minecraft.resources.Identifier`

- 依赖 [工具](util.md)：`net/minecraft/world/level/storage/CommandStorage.java:10` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/storage/CommandStorage.java:11` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/storage/CommandStorage.java:12` 导入 `net.minecraft.world.level.saveddata.SavedData`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/storage/DataVersion.java:3` 导入 `net.minecraft.SharedConstants`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:4` 导入 `net.minecraft.world.Difficulty`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/storage/LevelData.java:9` 导入 `net.minecraft.core.BlockPos`

- 依赖 [网络](network.md)：`net/minecraft/world/level/storage/LevelData.java:11` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/storage/LevelDataAndDimensions.java:3` 导入 `net.minecraft.world.level.levelgen.WorldDimensions`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/storage/LevelStorageException.java:3` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/storage/LevelStorageSource.java:61` 导入 `net.minecraft.server.WorldLoader`

- 依赖 [资源包](server-packs.md)：`net/minecraft/world/level/storage/LevelStorageSource.java:62` 导入 `net.minecraft.server.packs.repository.PackRepository`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/storage/PlayerDataStorage.java:19` 导入 `net.minecraft.world.entity.player.Player`

## 排错

存档不可读先区分会话锁与数据版本。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-storage LevelStorageSource
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref LevelStorageSource
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/storage/LevelStorageSource.java:90"
```

## 包覆盖

- `net.minecraft.world.level.storage`：23 文件
