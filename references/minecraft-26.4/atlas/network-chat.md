# 文本 · 26.4

[全局地图](index.md)

## 工作流

从文本内容追到样式继承与翻译。

## 关键符号（归档行号）

### `net/minecraft/network/chat/Component.java`

- class `Component` L28–186

- method `Component#visitUnbounded` L56–71

- method `Component#visitUnbounded` L74–88

- method `Component#translatableEscape` L106–115

- method `Component#nbt` L133–141

- field `Component#STRING_SIZE_LIMIT` L29–29

### `net/minecraft/network/chat/Style.java`

- class `Style` L15–632

- method `Style#toString` L524–573

- method `Style#applyLegacyFormat` L425–462

- method `Style#applyFormats` L464–499

- method `Style#applyFormat` L391–423

- field `Style.Serializer#MAP_CODEC` L613–628

- field `Style#EMPTY` L16–16

### `net/minecraft/network/chat/contents/TranslatableContents.java`

- class `TranslatableContents` L30–248

- method `TranslatableContents#decomposeTemplate` L102–149

- method `TranslatableContents#decompose` L86–100

- method `TranslatableContents#resolve` L194–207

- method `TranslatableContents#visitUnbounded` L179–191

- field `TranslatableContents#MAP_CODEC` L38–45

- field `TranslatableContents#ARG_CODEC` L33–37

### `net/minecraft/network/chat/ComponentSerialization.java`

- class `ComponentSerialization` L36–185

- method `ComponentSerialization#flatRestrictedCodec` L46–71

- method `ComponentSerialization#createCodec` L94–116

- method `ComponentSerialization#createLegacyComponentMatcher` L83–92

- method `ComponentSerialization.FuzzyCodec#decode` L137–146

- field `ComponentSerialization#TRUSTED_OPTIONAL_STREAM_CODEC` L41–43

- field `ComponentSerialization#CODEC` L37–37

### `net/minecraft/network/chat/ClickEvent.java`

- class `ClickEvent` L19–169

- method `ClickEvent.Action#Action` L40–44

- method `ClickEvent.Action#filterForSerialization` L59–63

- method `ClickEvent.Action#isAllowedFromServer` L46–48

- method `ClickEvent.Action#getSerializedName` L51–53

- field `ClickEvent.Custom#CODEC` L89–95

- field `ClickEvent.ChangePage#CODEC` L67–69

### `net/minecraft/network/chat/ComponentUtils.java`

- class `ComponentUtils` L17–169

- method `ComponentUtils#formatList` L116–138

- method `ComponentUtils#resolve` L58–73

- method `ComponentUtils#formatAndSortList` L88–100

- method `ComponentUtils#mergeStyles` L23–34

- field `ComponentUtils#DEFAULT_SEPARATOR_TEXT` L18–18

- field `ComponentUtils#DEFAULT_SEPARATOR` L19–19

### `net/minecraft/network/chat/FilterMask.java`

- class `FilterMask` L17–164

- method `FilterMask#applyWithFormatting` L73–100

- method `FilterMask#apply` L55–71

- method `FilterMask#equals` L111–120

- method `FilterMask.Type#Type` L144–149

- field `FilterMask.Type#PARTIALLY_FILTERED` L131–136

- field `FilterMask#FILTERED_STYLE` L22–24

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/platform/InputConstants.java:20` 导入 `net.minecraft.network.chat.Component`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsAvailability.java:14` 导入 `net.minecraft.network.chat.Component`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:14` 导入 `net.minecraft.network.chat.Component`

- 被引用 [客户端](client.md)：`net/minecraft/client/AttackIndicatorStatus.java:5` 导入 `net.minecraft.network.chat.Component`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/ActiveTextCollector.java:10` 导入 `net.minecraft.network.chat.Component`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:46` 导入 `net.minecraft.network.chat.CommonComponents`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/OrderedSubmitNodeCollector.java:21` 导入 `net.minecraft.network.chat.Component`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/DisplayRenderer.java:22` 导入 `net.minecraft.network.chat.Component`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:11` 导入 `net.minecraft.network.chat.Component`

- 被引用 [命令](commands.md)：`net/minecraft/commands/BrigadierExceptions.java:7` 导入 `net.minecraft.network.chat.Component`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:13` 导入 `net.minecraft.network.chat.Component`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:29` 导入 `net.minecraft.network.chat.numbers.NumberFormatType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:55` 导入 `net.minecraft.network.chat.Component`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/NbtUtils.java:25` 导入 `net.minecraft.network.chat.Component`

- 被引用 [网络](network.md)：`net/minecraft/network/Connection.java:34` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/network/chat/ChatDecorator.java:3` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [命令](commands.md)：`net/minecraft/network/chat/ChatType.java:6` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [核心容器](core.md)：`net/minecraft/network/chat/ChatType.java:7` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/network/chat/ChatType.java:9` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [数据生成](data.md)：`net/minecraft/network/chat/ChatType.java:10` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [网络](network.md)：`net/minecraft/network/chat/ChatType.java:11` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [资源标识](resources.md)：`net/minecraft/network/chat/ChatType.java:14` 导入 `net.minecraft.resources.Identifier`

- 依赖 [实体](world-entity.md)：`net/minecraft/network/chat/ChatType.java:16` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [基础设施](base.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:7` 导入 `net.minecraft.ChatFormatting`

- 依赖 [工具](util.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:11` 导入 `net.minecraft.util.StringRepresentable`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/network/chat/ClickEvent.java:13` 导入 `net.minecraft.nbt.Tag`

- 依赖 [服务端](server.md)：`net/minecraft/network/chat/ClickEvent.java:15` 导入 `net.minecraft.server.dialog.Dialog`

- 依赖 [世界](world-level.md)：`net/minecraft/network/chat/Component.java:25` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [物品](world-item.md)：`net/minecraft/network/chat/FontDescription.java:6` 导入 `net.minecraft.world.item.component.ResolvableProfile`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/network/chat/LocalChatSession.java:5` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 依赖 [游戏规则](world.md)：`net/minecraft/network/chat/contents/ScoreContents.java:21` 导入 `net.minecraft.world.scores.Objective`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/network/chat/contents/data/BlockDataSource.java:16` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [进度](advancements.md)：`net/minecraft/network/chat/contents/data/EntityDataSource.java:8` 导入 `net.minecraft.advancements.predicates.NbtPredicate`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/ClientboundDisconnectPacket.java:4` 导入 `net.minecraft.network.chat.Component`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/Identifier.java:13` 导入 `net.minecraft.network.chat.Component`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:34` 导入 `net.minecraft.network.chat.Component`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:30` 导入 `net.minecraft.network.chat.Component`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/DemoMode.java:5` 导入 `net.minecraft.network.chat.Component`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/PackLocationInfo.java:6` 导入 `net.minecraft.network.chat.Component`

- 被引用 [统计](stats.md)：`net/minecraft/stats/StatType.java:8` 导入 `net.minecraft.network.chat.Component`

- 被引用 [工具](util.md)：`net/minecraft/util/CompilableString.java:10` 导入 `net.minecraft.network.chat.Component`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/BossEvent.java:6` 导入 `net.minecraft.network.chat.Component`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatTracker.java:7` 导入 `net.minecraft.network.chat.ClickEvent`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:17` 导入 `net.minecraft.network.chat.Component`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:11` 导入 `net.minecraft.network.chat.Component`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/ChatVisiblity.java:4` 导入 `net.minecraft.network.chat.Component`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractFurnaceMenu.java:5` 导入 `net.minecraft.network.chat.Component`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:13` 导入 `net.minecraft.network.chat.Component`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:12` 导入 `net.minecraft.network.chat.CommonComponents`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:8` 导入 `net.minecraft.network.chat.Component`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerBlockEntity.java:9` 导入 `net.minecraft.network.chat.Component`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/properties/StructureMode.java:4` 导入 `net.minecraft.network.chat.Component`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelStorageException.java:3` 导入 `net.minecraft.network.chat.Component`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SetLoreFunction.java:13` 导入 `net.minecraft.network.chat.Component`

## 排错

文本缺失先检查翻译键与参数数量。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic network-chat Component
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Component
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/network/chat/Component.java:28"
```

## 包覆盖

- `net.minecraft.network.chat`：35 文件

- `net.minecraft.network.chat.contents`：10 文件

- `net.minecraft.network.chat.contents.data`：6 文件

- `net.minecraft.network.chat.contents.objects`：5 文件

- `net.minecraft.network.chat.numbers`：7 文件
