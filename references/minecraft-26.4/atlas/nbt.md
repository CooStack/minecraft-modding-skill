# 二进制标签 · 26.4

[全局地图](index.md)

## 工作流

从类型标识追到读写和深度限制。

## 关键符号（归档行号）

### `net/minecraft/nbt/CompoundTag.java`

- class `CompoundTag` L26–536

- method `CompoundTag#parseCompound` L78–126

- method `CompoundTag#accept` L454–488

- method `CompoundTag#loadCompound` L51–65

- method `CompoundTag#skip` L136–148

- field `CompoundTag#TYPE` L40–159

- field `CompoundTag#CODEC` L28–37

### `net/minecraft/nbt/SnbtGrammar.java`

- class `SnbtGrammar` L42–914

- method `SnbtGrammar#createParser` L270–681

- method `SnbtGrammar.IntegerLiteral#create` L823–866

- method `SnbtGrammar#createFloat` L198–240

- method `SnbtGrammar.ArrayPrefix#create` L693–706

- field `SnbtGrammar.ArrayPrefix#BYTE` L684–707

- field `SnbtGrammar.ArrayPrefix#INT` L708–729

### `net/minecraft/nbt/NbtOps.java`

- class `NbtOps` L28–466

- method `NbtOps#getMap` L198–221

- method `NbtOps#mergeToMap` L160–182

- method `NbtOps#mergeToMap` L137–158

- method `NbtOps#createCollector` L295–315

- field `NbtOps#INSTANCE` L29–29

- field `NbtOps.ByteListCollector#values` L318–318

### `net/minecraft/nbt/ListTag.java`

- class `ListTag` L16–437

- method `ListTag#parseList` L60–109

- method `ListTag#accept` L405–436

- method `ListTag#loadList` L30–47

- method `ListTag#identifyRawElementType` L192–205

- field `ListTag#TYPE` L19–142

- field `ListTag#WRAPPER_MARKER` L17–17

### `net/minecraft/nbt/TextComponentTagVisitor.java`

- class `TextComponentTagVisitor` L19–418

- method `TextComponentTagVisitor#visitList` L183–227

- method `TextComponentTagVisitor#visitCompound` L230–269

- method `TextComponentTagVisitor#visitByteArray` L106–124

- method `TextComponentTagVisitor#visitIntArray` L127–145

- field `TextComponentTagVisitor#LOGGER` L20–20

- field `TextComponentTagVisitor#INLINE_LIST_THRESHOLD` L21–21

### `net/minecraft/nbt/NbtUtils.java`

- class `NbtUtils` L37–395

- method `NbtUtils#compareNbt` L62–122

- method `NbtUtils#unpackStructureTemplate` L237–290

- method `NbtUtils#packStructureTemplate` L187–234

- method `NbtUtils#unpackBlockState` L320–355

- field `NbtUtils#YXZ_LISTTAG_INT_COMPARATOR` L38–40

- field `NbtUtils#YXZ_LISTTAG_DOUBLE_COMPARATOR` L41–43

### `net/minecraft/nbt/SnbtPrinterTagVisitor.java`

- class `SnbtPrinterTagVisitor` L14–249

- method `SnbtPrinterTagVisitor#visitCompound` L169–206

- method `SnbtPrinterTagVisitor#visitList` L139–166

- method `SnbtPrinterTagVisitor#getKeys` L216–236

- method `SnbtPrinterTagVisitor#visitLongArray` L122–136

- field `SnbtPrinterTagVisitor#KEY_ORDER` L15–22

- field `SnbtPrinterTagVisitor#NO_INDENTATION` L23–23

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/client/FileDownload.java:32` 导入 `net.minecraft.nbt.NbtException`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/BlockPredicate.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [客户端](client.md)：`net/minecraft/client/DebugQueryHandler.java:6` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:20` 导入 `net.minecraft.nbt.NbtException`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:41` 导入 `net.minecraft.nbt.Tag`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ComponentArgument.java:10` 导入 `net.minecraft.nbt.NbtOps`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrySynchronization.java:12` 导入 `net.minecraft.nbt.Tag`

- 被引用 [数据生成](data.md)：`net/minecraft/data/structures/NbtToSnbt.java:21` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [基础设施](base.md)：`net/minecraft/nbt/CompoundTag.java:21` 导入 `net.minecraft.CrashReport`

- 依赖 [工具](util.md)：`net/minecraft/nbt/NbtIo.java:21` 导入 `net.minecraft.util.DelegateDataOutput`

- 依赖 [核心容器](core.md)：`net/minecraft/nbt/NbtUtils.java:21` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/nbt/NbtUtils.java:23` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [文本](network-chat.md)：`net/minecraft/nbt/NbtUtils.java:25` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/nbt/NbtUtils.java:26` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [方块](world-level-block.md)：`net/minecraft/nbt/NbtUtils.java:27` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/nbt/NbtUtils.java:29` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/nbt/NbtUtils.java:33` 导入 `net.minecraft.world.level.storage.ValueOutput`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:38` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ClickEvent.java:13` 导入 `net.minecraft.nbt.Tag`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/ServerboundCustomClickActionPacket.java:5` 导入 `net.minecraft.nbt.NbtAccounter`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/NetworkRegistryLoadTask.java:17` 导入 `net.minecraft.nbt.NbtOps`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:32` 导入 `net.minecraft.nbt.NbtException`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:25` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:56` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:30` 导入 `net.minecraft.nbt.NbtUtils`

- 被引用 [工具](util.md)：`net/minecraft/util/EncoderCache.java:10` 导入 `net.minecraft.nbt.Tag`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/DataFixTypes.java:12` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Bucketable.java:6` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:22` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:11` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/piston/PistonMovingBlockEntity.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:30` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:9` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:15` 导入 `net.minecraft.nbt.CompoundTag`

## 排错

空值检查标签类型与缺键处理。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic nbt CompoundTag
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref CompoundTag
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/nbt/CompoundTag.java:26"
```

## 包覆盖

- `net.minecraft.nbt`：37 文件

- `net.minecraft.nbt.visitors`：7 文件
