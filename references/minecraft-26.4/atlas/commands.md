# 命令 · 26.4

[全局地图](index.md)

## 工作流

从参数树追到解析和执行。

## 关键符号（归档行号）

### `net/minecraft/commands/Commands.java`

- class `Commands` L137–460

- method `Commands#registerVanillaCommands` L156–276

- method `Commands#performCommand` L287–322

- method `Commands#finishParsing` L324–350

- method `Commands#executeCommandInContext` L352–370

- field `Commands#COMMAND_PREFIX` L138–138

- field `Commands#CURRENT_EXECUTION_CONTEXT` L139–139

### `net/minecraft/commands/arguments/NbtPathArgument.java`

- class `NbtPathArgument` L31–757

- method `NbtPathArgument.NbtPath#insert` L661–700

- method `NbtPathArgument#parseNode` L93–122

- method `NbtPathArgument.AllElementsNode#setTag` L192–219

- method `NbtPathArgument#parse` L69–91

- field `NbtPathArgument.NbtPath#CODEC` L542–549

- field `NbtPathArgument#ERROR_NOTHING_FOUND` L37–39

### `net/minecraft/commands/CommandSourceStack.java`

- class `CommandSourceStack` L38–580

- method `CommandSourceStack#CommandSourceStack` L106–134

- method `CommandSourceStack#CommandSourceStack` L79–104

- method `CommandSourceStack#withLevel` L305–327

- method `CommandSourceStack#sendSuccess` L468–488

- field `CommandSourceStack.NamesProvider#FOR_ENTITY` L550–560

- field `CommandSourceStack#ERROR_NOT_PLAYER` L39–39

### `net/minecraft/commands/arguments/selector/EntitySelectorParser.java`

- class `EntitySelectorParser` L35–569

- method `EntitySelectorParser#parseSelector` L184–248

- method `EntitySelectorParser#parseOptions` L274–314

- method `EntitySelectorParser#getSelector` L111–146

- method `EntitySelectorParser#parseNameOrUUID` L250–272

- field `EntitySelectorParser#ERROR_UNKNOWN_SELECTOR_TYPE` L50–52

- field `EntitySelectorParser#ERROR_SELECTORS_NOT_ALLOWED` L53–55

### `net/minecraft/commands/arguments/selector/options/EntitySelectorOptions.java`

- class `EntitySelectorOptions` L55–542

- method `EntitySelectorOptions#bootStrap` L90–498

- method `EntitySelectorOptions#get` L512–523

- method `EntitySelectorOptions#suggestNames` L525–533

- method `EntitySelectorOptions#rollbackAndThrow` L505–510

- field `EntitySelectorOptions#ERROR_UNKNOWN_OPTION` L59–61

- field `EntitySelectorOptions#ERROR_INAPPLICABLE_OPTION` L62–64

### `net/minecraft/commands/arguments/blocks/BlockStateParser.java`

- class `BlockStateParser` L36–541

- method `BlockStateParser#readProperties` L391–442

- method `BlockStateParser#readVagueProperties` L444–495

- method `BlockStateParser#parse` L144–171

- method `BlockStateParser#suggestVaguePropertyValue` L274–301

- field `BlockStateParser#ERROR_NO_TAGS_ALLOWED` L37–39

- field `BlockStateParser#ERROR_UNKNOWN_BLOCK` L40–42

### `net/minecraft/commands/arguments/selector/EntitySelector.java`

- class `EntitySelector` L35–349

- method `EntitySelector#findEntitySuggestions` L135–180

- method `EntitySelector#findEntities` L194–238

- method `EntitySelector#findPlayers` L265–303

- method `EntitySelector#EntitySelector` L74–102

- field `EntitySelector#COMPILABLE_CODEC` L48–59

- field `EntitySelector#ANY_TYPE` L38–47

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`net/minecraft/SharedConstants.java:7` 导入 `net.minecraft.commands.BrigadierExceptions`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:9` 导入 `net.minecraft.commands.CacheableFunction`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:33` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/CommandSuggestions.java:35` 导入 `net.minecraft.commands.Commands`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:39` 导入 `net.minecraft.commands.SuggestionBox`

- 依赖 [注册表](core-registries.md)：`net/minecraft/commands/ArgumentUtils.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [服务端](server.md)：`net/minecraft/commands/ArgumentUtils.java:21` 导入 `net.minecraft.server.permissions.PermissionCheck`

- 依赖 [文本](network-chat.md)：`net/minecraft/commands/BrigadierExceptions.java:7` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/commands/CacheableFunction.java:7` 导入 `net.minecraft.resources.Identifier`

- 依赖 [游戏规则](world.md)：`net/minecraft/commands/CommandBuildContext.java:3` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [基础设施](base.md)：`net/minecraft/commands/CommandSourceStack.java:11` 导入 `net.minecraft.ChatFormatting`

- 依赖 [核心容器](core.md)：`net/minecraft/commands/CommandSourceStack.java:14` 导入 `net.minecraft.core.HolderGetter`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/commands/CommandSourceStack.java:23` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/commands/CommandSourceStack.java:27` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/commands/CommandSourceStack.java:29` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [世界](world-level.md)：`net/minecraft/commands/CommandSourceStack.java:31` 导入 `net.minecraft.world.level.Level`

- 依赖 [物理](world-phys.md)：`net/minecraft/commands/CommandSourceStack.java:34` 导入 `net.minecraft.world.phys.Vec2`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/commands/Commands.java:26` 导入 `net.minecraft.server.commands.AdvancementCommands`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/commands/ParseContext.java:13` 导入 `net.minecraft.world.level.storage.loot.Validatable`

- 依赖 [标签](tags.md)：`net/minecraft/commands/PlaceholderRegistries.java:15` 导入 `net.minecraft.tags.TagKey`

- 依赖 [声音](sounds.md)：`net/minecraft/commands/ServerPlayerSuggestionContext.java:22` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [协议](network-protocol.md)：`net/minecraft/commands/SuggestionBox.java:29` 导入 `net.minecraft.network.protocol.game.ClientboundCommandsPacket`

- 依赖 [网络](network.md)：`net/minecraft/commands/arguments/ArgumentSignatures.java:8` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/commands/arguments/ComponentArgument.java:10` 导入 `net.minecraft.nbt.NbtOps`

- 依赖 [进度](advancements.md)：`net/minecraft/commands/arguments/DoubleArgument.java:9` 导入 `net.minecraft.advancements.predicates.MinMaxBounds`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/commands/arguments/FeatureArgument.java:7` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/commands/arguments/HeightmapTypeArgument.java:8` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [统计](stats.md)：`net/minecraft/commands/arguments/ObjectiveCriteriaArgument.java:17` 导入 `net.minecraft.stats.Stat`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/commands/arguments/ParticleArgument.java:16` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/commands/arguments/ResourceArgument.java:30` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/commands/arguments/ResourceArgument.java:31` 导入 `net.minecraft.world.item.crafting.Recipe`

- 依赖 [物品](world-item.md)：`net/minecraft/commands/arguments/ResourceArgument.java:33` 导入 `net.minecraft.world.item.enchantment.Enchantment`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/commands/arguments/ResourceArgument.java:34` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [容器](world-inventory.md)：`net/minecraft/commands/arguments/SlotArgument.java:15` 导入 `net.minecraft.world.inventory.SlotRange`

- 依赖 [方块](world-level-block.md)：`net/minecraft/commands/arguments/TemplateMirrorArgument.java:5` 导入 `net.minecraft.world.level.block.Mirror`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:13` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:14` 导入 `net.minecraft.world.level.block.state.BlockBehaviour`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:18` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 依赖 [数据组件](core-component.md)：`net/minecraft/commands/arguments/item/ItemInput.java:8` 导入 `net.minecraft.core.component.DataComponentPatch`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/commands/arguments/selector/EntitySelector.java:28` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:10` 导入 `net.minecraft.commands.arguments.SerializableArgument`

- 被引用 [数据生成](data.md)：`net/minecraft/data/info/CommandsReport.java:5` 导入 `net.minecraft.commands.Commands`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:6` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundCommandsPacket.java:24` 导入 `net.minecraft.commands.arguments.SerializableArgument`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:15` 导入 `net.minecraft.commands.Commands`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:20` 导入 `net.minecraft.commands.CommandPermissionLevels`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:32` 导入 `net.minecraft.commands.CommandSource`

- 被引用 [工具](util.md)：`net/minecraft/util/parsing/packrat/Suggestion.java:5` 导入 `net.minecraft.commands.suggestions.SuggestionContext`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:10` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/SlotRanges.java:14` 导入 `net.minecraft.commands.ParserUtils`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/enchantment/effects/RunFunction.java:7` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:10` 导入 `net.minecraft.commands.CommandSource`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/CommandBlockEntity.java:3` 导入 `net.minecraft.commands.CommandSource`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/TemplateStructurePiece.java:6` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:12` 导入 `net.minecraft.commands.arguments.NbtPathArgument`

## 排错

无补全时区分权限谓词与参数解析失败。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic commands Commands
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Commands
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/commands/Commands.java:137"
```

## 包覆盖

- `net.minecraft.commands`：21 文件

- `net.minecraft.commands.arguments`：61 文件

- `net.minecraft.commands.arguments.blocks`：5 文件

- `net.minecraft.commands.arguments.coordinates`：11 文件

- `net.minecraft.commands.arguments.item`：7 文件

- `net.minecraft.commands.arguments.selector`：3 文件

- `net.minecraft.commands.arguments.selector.options`：4 文件

- `net.minecraft.commands.execution`：11 文件

- `net.minecraft.commands.execution.tasks`：7 文件

- `net.minecraft.commands.functions`：8 文件

- `net.minecraft.commands.suggestions`：12 文件
