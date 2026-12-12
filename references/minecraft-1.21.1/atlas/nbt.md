# 二进制标签 · 1.21.1

[全局地图](index.md)

## 工作流

从类型标识追到读写和深度限制。

## 关键符号（归档行号）

### `net/minecraft/nbt/CompoundTag.java`

- class `CompoundTag` L22–579

- method `CompoundTag#parseCompound` L79–127

- method `CompoundTag#accept` L544–578

- method `CompoundTag#merge` L516–532

- method `CompoundTag#getList` L434–449

- field `CompoundTag#TYPE` L35–160

- field `CompoundTag#CODEC` L23–32

### `net/minecraft/nbt/NbtUtils.java`

- class `NbtUtils` L42–601

- method `NbtUtils#prettyPrint` L236–413

- method `NbtUtils#compareNbt` L64–118

- method `NbtUtils#unpackStructureTemplate` L490–542

- method `NbtUtils#packStructureTemplate` L439–487

- field `NbtUtils#YXZ_LISTTAG_INT_COMPARATOR` L43–45

- field `NbtUtils#YXZ_LISTTAG_DOUBLE_COMPARATOR` L46–48

### `net/minecraft/nbt/NbtOps.java`

- class `NbtOps` L27–572

- method `NbtOps#createCollector` L301–333

- method `NbtOps#getMap` L177–199

- method `NbtOps#mergeToMap` L143–161

- method `NbtOps#convertTo` L38–55

- field `NbtOps#INSTANCE` L28–28

- field `NbtOps#WRAPPER_MARKER` L29–29

### `net/minecraft/nbt/ListTag.java`

- class `ListTag` L12–426

- method `ListTag#parseList` L61–110

- method `ListTag#accept` L395–425

- method `ListTag#loadList` L28–45

- method `ListTag#write` L148–161

- field `ListTag#TYPE` L14–134

- field `ListTag#SELF_SIZE_IN_BYTES` L13–13

### `net/minecraft/nbt/TagParser.java`

- class `TagParser` L17–291

- method `TagParser#type` L97–138

- method `TagParser#readListTag` L188–221

- method `TagParser#readArray` L243–274

- method `TagParser#readStruct` L160–186

- field `TagParser#AS_CODEC` L43–49

- field `TagParser#ERROR_INSERT_MIXED_LIST` L21–23

### `net/minecraft/nbt/TextComponentTagVisitor.java`

- class `TextComponentTagVisitor` L19–277

- method `TextComponentTagVisitor#visitList` L161–204

- method `TextComponentTagVisitor#visitCompound` L207–243

- method `TextComponentTagVisitor#visitByteArray` L102–119

- method `TextComponentTagVisitor#visitLongArray` L141–158

- field `TextComponentTagVisitor#LOGGER` L20–20

- field `TextComponentTagVisitor#INLINE_LIST_THRESHOLD` L21–21

### `net/minecraft/nbt/SnbtPrinterTagVisitor.java`

- class `SnbtPrinterTagVisitor` L17–249

- method `SnbtPrinterTagVisitor#visitCompound` L169–206

- method `SnbtPrinterTagVisitor#visitList` L139–166

- method `SnbtPrinterTagVisitor#getKeys` L216–236

- method `SnbtPrinterTagVisitor#visitLongArray` L122–136

- field `SnbtPrinterTagVisitor#KEY_ORDER` L18–22

- field `SnbtPrinterTagVisitor#NO_INDENTATION` L23–23

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/client/FileDownload.java:23` 导入 `net.minecraft.nbt.NbtException`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/BlockPredicate.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [客户端](client.md)：`net/minecraft/client/DebugQueryHandler.java:7` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/RecoverWorldDataScreen.java:19` 导入 `net.minecraft.nbt.NbtException`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientChunkCache.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:77` 导入 `net.minecraft.nbt.NbtOps`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/layers/ParrotOnShoulderLayer.java:13` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/CompoundTagArgument.java:9` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrySynchronization.java:12` 导入 `net.minecraft.nbt.Tag`

- 被引用 [数据生成](data.md)：`net/minecraft/data/structures/NbtToSnbt.java:22` 导入 `net.minecraft.nbt.NbtAccounter`

- 依赖 [基础设施](base.md)：`net/minecraft/nbt/CompoundTag.java:18` 导入 `net.minecraft.CrashReport`

- 依赖 [工具](util.md)：`net/minecraft/nbt/DoubleTag.java:6` 导入 `net.minecraft.util.Mth`

- 依赖 [核心容器](core.md)：`net/minecraft/nbt/NbtUtils.java:24` 导入 `net.minecraft.core.BlockPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/nbt/NbtUtils.java:28` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [文本](network-chat.md)：`net/minecraft/nbt/NbtUtils.java:30` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/nbt/NbtUtils.java:31` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [方块](world-level-block.md)：`net/minecraft/nbt/NbtUtils.java:33` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/nbt/NbtUtils.java:35` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/nbt/NbtUtils.java:39` 导入 `net.minecraft.world.level.material.FluidState`

- 被引用 [网络](network.md)：`net/minecraft/network/FriendlyByteBuf.java:50` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/HoverEvent.java:24` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundBlockEntityDataPacket.java:7` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:32` 导入 `net.minecraft.nbt.NbtOps`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:32` 导入 `net.minecraft.nbt.NbtException`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:22` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:54` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBookSettings.java:9` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [工具](util.md)：`net/minecraft/util/EncoderCache.java:10` 导入 `net.minecraft.nbt.Tag`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/DataFixTypes.java:12` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/ContainerHelper.java:7` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffectInstance.java:15` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:5` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/AttributeInstance.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Abilities.java:3` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/PlayerEnderChestContainer.java:5` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BlockItem.java:9` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:12` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/SculkSpreader.java:27` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:19` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:32` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/BelowZeroRetrogen.java:17` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/LegacyStructureDataHandler.java:17` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:8` 导入 `net.minecraft.nbt.CompoundTag`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:15` 导入 `net.minecraft.nbt.CompoundTag`

## 排错

空值检查标签类型与缺键处理。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic nbt CompoundTag
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref CompoundTag
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/nbt/CompoundTag.java:22"
```

## 包覆盖

- `net.minecraft.nbt`：33 文件

- `net.minecraft.nbt.visitors`：7 文件
