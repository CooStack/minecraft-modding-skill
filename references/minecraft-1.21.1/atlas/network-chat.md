# 文本 · 1.21.1

[全局地图](index.md)

## 工作流

从文本内容追到样式继承与翻译。

## 关键符号（归档行号）

### `net/minecraft/network/chat/Component.java`

- class `Component` L38–280

- method `Component#visit` L84–99

- method `Component#visit` L102–116

- method `Component#getString` L48–60

- method `Component#toFlatList` L122–132

- field `Component.Serializer#GSON` L224–224

- field `Component.SerializerAdapter#registries` L266–266

### `net/minecraft/network/chat/Style.java`

- class `Style` L16–583

- method `Style#toString` L487–535

- method `Style#applyLegacyFormat` L393–428

- method `Style#applyFormats` L430–463

- method `Style#applyFormat` L361–391

- field `Style.Serializer#MAP_CODEC` L565–579

- field `Style#EMPTY` L17–17

### `net/minecraft/network/chat/HoverEvent.java`

- class `HoverEvent` L35–294

- method `HoverEvent.Action#Action` L97–120

- method `HoverEvent.Action#decode` L103–114

- method `HoverEvent.EntityTooltipInfo#legacyCreate` L176–187

- method `HoverEvent.EntityTooltipInfo#equals` L201–212

- field `HoverEvent.EntityTooltipInfo#CODEC` L152–159

- field `HoverEvent#CODEC` L36–39

### `net/minecraft/network/chat/contents/TranslatableContents.java`

- class `TranslatableContents` L32–259

- method `TranslatableContents#decomposeTemplate` L107–154

- method `TranslatableContents#decompose` L91–105

- method `TranslatableContents#resolve` L198–211

- method `TranslatableContents#equals` L214–227

- field `TranslatableContents#CODEC` L40–47

- field `TranslatableContents#ARG_CODEC` L35–39

### `net/minecraft/network/chat/ComponentSerialization.java`

- class `ComponentSerialization` L39–194

- method `ComponentSerialization#flatCodec` L50–81

- method `ComponentSerialization#createCodec` L105–128

- method `ComponentSerialization#decode` L54–64

- method `ComponentSerialization#createLegacyComponentMatcher` L93–103

- field `ComponentSerialization#TRUSTED_OPTIONAL_STREAM_CODEC` L44–46

- field `ComponentSerialization#CODEC` L40–40

### `net/minecraft/network/chat/FilterMask.java`

- class `FilterMask` L14–168

- method `FilterMask#applyWithFormatting` L91–118

- method `FilterMask#apply` L72–88

- method `FilterMask#equals` L129–138

- method `FilterMask#read` L50–58

- field `FilterMask#FILTERED_STYLE` L18–20

- field `FilterMask#CODEC` L15–15

### `net/minecraft/network/chat/contents/NbtContents.java`

- class `NbtContents` L27–154

- method `NbtContents#resolve` L114–148

- method `NbtContents#equals` L84–98

- method `NbtContents#NbtContents` L50–56

- method `NbtContents#compileNbtPath` L59–65

- field `NbtContents#CODEC` L29–37

- field `NbtContents#LOGGER` L28–28

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/platform/InputConstants.java:17` 导入 `net.minecraft.network.chat.Component`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsAvailability.java:16` 导入 `net.minecraft.network.chat.Component`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:17` 导入 `net.minecraft.network.chat.Component`

- 被引用 [客户端](client.md)：`net/minecraft/client/ComponentCollector.java:6` 导入 `net.minecraft.network.chat.FormattedText`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:18` 导入 `net.minecraft.network.chat.Component`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:39` 导入 `net.minecraft.network.chat.CommonComponents`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:78` 导入 `net.minecraft.network.chat.Component`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:18` 导入 `net.minecraft.network.chat.Component`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:12` 导入 `net.minecraft.network.chat.Component`

- 被引用 [命令](commands.md)：`net/minecraft/commands/BrigadierExceptions.java:7` 导入 `net.minecraft.network.chat.Component`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:9` 导入 `net.minecraft.network.chat.Component`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:28` 导入 `net.minecraft.network.chat.numbers.NumberFormatType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:56` 导入 `net.minecraft.network.chat.Component`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:30` 导入 `net.minecraft.network.chat.Component`

- 被引用 [网络](network.md)：`net/minecraft/network/Connection.java:48` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/network/chat/ChatDecorator.java:4` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [命令](commands.md)：`net/minecraft/network/chat/ChatType.java:7` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [核心容器](core.md)：`net/minecraft/network/chat/ChatType.java:8` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/network/chat/ChatType.java:11` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [数据生成](data.md)：`net/minecraft/network/chat/ChatType.java:12` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [网络](network.md)：`net/minecraft/network/chat/ChatType.java:13` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [资源标识](resources.md)：`net/minecraft/network/chat/ChatType.java:16` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [实体](world-entity.md)：`net/minecraft/network/chat/ChatType.java:18` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [基础设施](base.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:9` 导入 `net.minecraft.ChatFormatting`

- 依赖 [工具](util.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:13` 导入 `net.minecraft.util.ByIdMap`

- 依赖 [世界](world-level.md)：`net/minecraft/network/chat/Component.java:36` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [数据组件](core-component.md)：`net/minecraft/network/chat/HoverEvent.java:22` 导入 `net.minecraft.core.component.DataComponentPatch`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/network/chat/HoverEvent.java:24` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [物品](world-item.md)：`net/minecraft/network/chat/HoverEvent.java:32` 导入 `net.minecraft.world.item.Item`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/network/chat/LocalChatSession.java:5` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/network/chat/contents/BlockDataSource.java:17` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [进度](advancements.md)：`net/minecraft/network/chat/contents/EntityDataSource.java:12` 导入 `net.minecraft.advancements.critereon.NbtPredicate`

- 依赖 [服务端](server.md)：`net/minecraft/network/chat/contents/ScoreContents.java:19` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [游戏规则](world.md)：`net/minecraft/network/chat/contents/ScoreContents.java:21` 导入 `net.minecraft.world.scores.Objective`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/ClientboundDisconnectPacket.java:4` 导入 `net.minecraft.network.chat.Component`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:34` 导入 `net.minecraft.network.chat.ChatType`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:34` 导入 `net.minecraft.network.chat.Component`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:24` 导入 `net.minecraft.network.chat.Component`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/DemoMode.java:5` 导入 `net.minecraft.network.chat.Component`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/PackLocationInfo.java:6` 导入 `net.minecraft.network.chat.Component`

- 被引用 [统计](stats.md)：`net/minecraft/stats/StatType.java:8` 导入 `net.minecraft.network.chat.Component`

- 被引用 [工具](util.md)：`net/minecraft/util/FormattedCharSequence.java:6` 导入 `net.minecraft.network.chat.Style`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/BossEvent.java:5` 导入 `net.minecraft.network.chat.Component`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatTracker.java:8` 导入 `net.minecraft.network.chat.ClickEvent`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:19` 导入 `net.minecraft.network.chat.Component`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:19` 导入 `net.minecraft.network.chat.Component`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:13` 导入 `net.minecraft.network.chat.Component`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AnvilMenu.java:9` 导入 `net.minecraft.network.chat.Component`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:16` 导入 `net.minecraft.network.chat.Component`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:13` 导入 `net.minecraft.network.chat.CommonComponents`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AnvilBlock.java:7` 导入 `net.minecraft.network.chat.Component`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:11` 导入 `net.minecraft.network.chat.Component`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/properties/StructureMode.java:3` 导入 `net.minecraft.network.chat.Component`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelStorageException.java:3` 导入 `net.minecraft.network.chat.Component`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SetLoreFunction.java:13` 导入 `net.minecraft.network.chat.Component`

## 排错

文本缺失先检查翻译键与参数数量。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic network-chat Component
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Component
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/network/chat/Component.java:38"
```

## 包覆盖

- `net.minecraft.network.chat`：33 文件

- `net.minecraft.network.chat.contents`：13 文件

- `net.minecraft.network.chat.numbers`：7 文件
