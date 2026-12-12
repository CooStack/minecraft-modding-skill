# 命令 · 1.21.1

[全局地图](index.md)

## 工作流

从参数树追到解析和执行。

## 关键符号（归档行号）

### `net/minecraft/commands/Commands.java`

- class `Commands` L141–521

- method `Commands#Commands` L151–253

- method `Commands#performCommand` L266–307

- method `Commands#fillUsableCommands` L369–402

- method `Commands#createValidationContext` L447–479

- field `Commands#CURRENT_EXECUTION_CONTEXT` L142–142

- field `Commands#LOGGER` L143–143

### `net/minecraft/commands/arguments/NbtPathArgument.java`

- class `NbtPathArgument` L33–756

- method `NbtPathArgument.NbtPath#insert` L660–699

- method `NbtPathArgument#parseNode` L83–112

- method `NbtPathArgument.AllElementsNode#setTag` L190–217

- method `NbtPathArgument.MatchElementNode#setTag` L392–413

- field `NbtPathArgument.NbtPath#CODEC` L540–547

- field `NbtPathArgument#ERROR_NOTHING_FOUND` L37–39

### `net/minecraft/commands/arguments/selector/EntitySelectorParser.java`

- class `EntitySelectorParser` L34–658

- method `EntitySelectorParser#parseSelector` L207–271

- method `EntitySelectorParser#parseOptions` L297–337

- method `EntitySelectorParser#getSelector` L132–169

- method `EntitySelectorParser#parseNameOrUUID` L273–295

- field `EntitySelectorParser#ERROR_INVALID_NAME_OR_UUID` L48–50

- field `EntitySelectorParser#ERROR_UNKNOWN_SELECTOR_TYPE` L51–53

### `net/minecraft/commands/CommandSourceStack.java`

- class `CommandSourceStack` L46–594

- method `CommandSourceStack#CommandSourceStack` L94–124

- method `CommandSourceStack#CommandSourceStack` L65–92

- method `CommandSourceStack#withLevel` L320–343

- method `CommandSourceStack#withSource` L126–145

- field `CommandSourceStack#ERROR_NOT_PLAYER` L47–47

- field `CommandSourceStack#ERROR_NOT_ENTITY` L48–48

### `net/minecraft/commands/arguments/selector/options/EntitySelectorOptions.java`

- class `EntitySelectorOptions` L55–549

- method `EntitySelectorOptions#bootStrap` L86–517

- method `EntitySelectorOptions#get` L519–531

- method `EntitySelectorOptions#suggestNames` L533–541

- method `EntitySelectorOptions#register` L82–84

- field `EntitySelectorOptions#ERROR_UNKNOWN_OPTION` L57–59

- field `EntitySelectorOptions#ERROR_INAPPLICABLE_OPTION` L60–62

### `net/minecraft/commands/arguments/blocks/BlockStateParser.java`

- class `BlockStateParser` L36–537

- method `BlockStateParser#readProperties` L384–435

- method `BlockStateParser#readVagueProperties` L437–488

- method `BlockStateParser#parse` L147–174

- method `BlockStateParser#suggestVaguePropertyValue` L275–302

- field `BlockStateParser#ERROR_NO_TAGS_ALLOWED` L37–39

- field `BlockStateParser#ERROR_UNKNOWN_BLOCK` L40–42

### `net/minecraft/commands/arguments/item/ItemParser.java`

- class `ItemParser` L39–314

- method `ItemParser.State#readComponents` L159–207

- method `ItemParser#parse` L72–95

- method `ItemParser.State#readComponentType` L209–223

- method `ItemParser#fillSuggestions` L114–126

- field `ItemParser#ERROR_UNKNOWN_ITEM` L40–42

- field `ItemParser#ERROR_UNKNOWN_COMPONENT` L43–45

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`net/minecraft/SharedConstants.java:8` 导入 `net.minecraft.commands.BrigadierExceptions`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:9` 导入 `net.minecraft.commands.CacheableFunction`

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:26` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/CommandSuggestions.java:35` 导入 `net.minecraft.commands.Commands`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:62` 导入 `net.minecraft.commands.CommandBuildContext`

- 依赖 [文本](network-chat.md)：`net/minecraft/commands/BrigadierExceptions.java:7` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/commands/CacheableFunction.java:6` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [服务端](server.md)：`net/minecraft/commands/CacheableFunction.java:7` 导入 `net.minecraft.server.ServerFunctionManager`

- 依赖 [核心容器](core.md)：`net/minecraft/commands/CommandBuildContext.java:5` 导入 `net.minecraft.core.HolderLookup`

- 依赖 [游戏规则](world.md)：`net/minecraft/commands/CommandBuildContext.java:8` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [基础设施](base.md)：`net/minecraft/commands/CommandSourceStack.java:20` 导入 `net.minecraft.ChatFormatting`

- 依赖 [注册表](core-registries.md)：`net/minecraft/commands/CommandSourceStack.java:25` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/commands/CommandSourceStack.java:33` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/commands/CommandSourceStack.java:35` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [工具](util.md)：`net/minecraft/commands/CommandSourceStack.java:36` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/commands/CommandSourceStack.java:38` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [世界](world-level.md)：`net/minecraft/commands/CommandSourceStack.java:40` 导入 `net.minecraft.world.level.GameRules`

- 依赖 [物理](world-phys.md)：`net/minecraft/commands/CommandSourceStack.java:43` 导入 `net.minecraft.world.phys.Vec2`

- 依赖 [数据生成](data.md)：`net/minecraft/commands/Commands.java:38` 导入 `net.minecraft.data.registries.VanillaRegistries`

- 依赖 [协议](network-protocol.md)：`net/minecraft/commands/Commands.java:47` 导入 `net.minecraft.network.protocol.game.ClientboundCommandsPacket`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/commands/Commands.java:50` 导入 `net.minecraft.server.commands.AdvancementCommands`

- 依赖 [标签](tags.md)：`net/minecraft/commands/Commands.java:136` 导入 `net.minecraft.tags.TagKey`

- 依赖 [网络](network.md)：`net/minecraft/commands/arguments/ArgumentSignatures.java:7` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/commands/arguments/CompoundTagArgument.java:9` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/commands/arguments/HeightmapTypeArgument.java:9` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [统计](stats.md)：`net/minecraft/commands/arguments/ObjectiveCriteriaArgument.java:19` 导入 `net.minecraft.stats.Stat`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/commands/arguments/ParticleArgument.java:17` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [进度](advancements.md)：`net/minecraft/commands/arguments/RangeArgument.java:9` 导入 `net.minecraft.advancements.critereon.MinMaxBounds`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/commands/arguments/ResourceArgument.java:28` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/commands/arguments/ResourceArgument.java:30` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [物品](world-item.md)：`net/minecraft/commands/arguments/ResourceArgument.java:31` 导入 `net.minecraft.world.item.enchantment.Enchantment`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/commands/arguments/ResourceArgument.java:32` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/commands/arguments/ResourceArgument.java:33` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/commands/arguments/ResourceLocationArgument.java:14` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/commands/arguments/ResourceOrIdArgument.java:28` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [容器](world-inventory.md)：`net/minecraft/commands/arguments/SlotArgument.java:17` 导入 `net.minecraft.world.inventory.SlotRange`

- 依赖 [方块](world-level-block.md)：`net/minecraft/commands/arguments/TemplateMirrorArgument.java:5` 导入 `net.minecraft.world.level.block.Mirror`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:11` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/commands/arguments/blocks/BlockInput.java:12` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [数据组件](core-component.md)：`net/minecraft/commands/arguments/item/ItemInput.java:12` 导入 `net.minecraft.core.component.DataComponentPatch`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:16` 导入 `net.minecraft.commands.synchronization.ArgumentTypeInfo`

- 被引用 [数据生成](data.md)：`net/minecraft/data/info/CommandsReport.java:6` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:7` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundCommandsPacket.java:25` 导入 `net.minecraft.commands.CommandBuildContext`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:13` 导入 `net.minecraft.commands.Commands`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:19` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:22` 导入 `net.minecraft.commands.arguments.EntityAnchorArgument`

- 被引用 [工具](util.md)：`net/minecraft/util/parsing/packrat/commands/Grammar.java:12` 导入 `net.minecraft.commands.SharedSuggestionProvider`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:13` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/WrittenBookItem.java:6` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:9` 导入 `net.minecraft.commands.CommandSource`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/CommandBlockEntity.java:3` 导入 `net.minecraft.commands.CommandSourceStack`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/TemplateStructurePiece.java:6` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:13` 导入 `net.minecraft.commands.arguments.NbtPathArgument`

## 排错

无补全时区分权限谓词与参数解析失败。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic commands Commands
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Commands
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/commands/Commands.java:141"
```

## 包覆盖

- `net.minecraft.commands`：13 文件

- `net.minecraft.commands.arguments`：38 文件

- `net.minecraft.commands.arguments.blocks`：5 文件

- `net.minecraft.commands.arguments.coordinates`：11 文件

- `net.minecraft.commands.arguments.item`：7 文件

- `net.minecraft.commands.arguments.selector`：3 文件

- `net.minecraft.commands.arguments.selector.options`：2 文件

- `net.minecraft.commands.execution`：11 文件

- `net.minecraft.commands.execution.tasks`：7 文件

- `net.minecraft.commands.functions`：7 文件

- `net.minecraft.commands.synchronization`：6 文件

- `net.minecraft.commands.synchronization.brigadier`：6 文件
