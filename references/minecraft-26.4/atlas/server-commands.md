# 服务端命令 · 26.4

[全局地图](index.md)

## 工作流

从子命令注册追到上下文重定向。

## 关键符号（归档行号）

### `net/minecraft/server/commands/ExecuteCommand.java`

- class `ExecuteCommand` L127–1177

- method `ExecuteCommand#addConditionals` L508–798

- method `ExecuteCommand#register` L144–308

- method `ExecuteCommand#wrapStores` L310–456

- method `ExecuteCommand#checkRegions` L940–1002

- field `ExecuteCommand#ERROR_AREA_TOO_LARGE` L130–132

- field `ExecuteCommand#ERROR_CONDITIONAL_FAILED` L133–135

### `net/minecraft/server/commands/ScoreboardCommand.java`

- class `ScoreboardCommand` L53–855

- method `ScoreboardCommand#register` L166–490

- method `ScoreboardCommand#suggestTriggers` L520–546

- method `ScoreboardCommand#performOperation` L564–587

- method `ScoreboardCommand#setDisplayAutoUpdate` L773–794

- field `ScoreboardCommand#RESPONSE_ENABLE` L72–80

- field `ScoreboardCommand#RESPONSE_SCORE_RESET` L85–92

### `net/minecraft/server/commands/TeamCommand.java`

- class `TeamCommand` L29–556

- method `TeamCommand#register` L72–350

- method `TeamCommand#setFriendlySight` L410–425

- method `TeamCommand#setFriendlyFire` L427–441

- method `TeamCommand#listMembers` L513–527

- field `TeamCommand#RESPONSE_LEAVE` L63–66

- field `TeamCommand#RESPONSE_JOIN` L67–70

### `net/minecraft/server/commands/LootCommand.java`

- class `LootCommand` L50–498

- method `LootCommand#register` L71–181

- method `LootCommand#addTargets` L183–274

- method `LootCommand#dropKillLoot` L426–450

- method `LootCommand#distributeToContainer` L289–312

- field `LootCommand#RESPONSE_WITH_LOOT_TABLE` L64–69

- field `LootCommand#RESPONSE_WITHOUT_LOOT_TABLE` L60–63

### `net/minecraft/server/commands/AdvancementCommands.java`

- class `AdvancementCommands` L33–474

- method `AdvancementCommands#register` L44–226

- method `AdvancementCommands.Action#Action` L372–433

- method `AdvancementCommands#perform` L237–263

- method `AdvancementCommands#performCriterion` L265–289

- field `AdvancementCommands.Action#GRANT` L324–343

- field `AdvancementCommands.Action#REVOKE` L344–363

### `net/minecraft/server/commands/data/DataCommands.java`

- class `DataCommands` L47–437

- method `DataCommands#decorateModification` L192–297

- method `DataCommands#register` L71–171

- method `DataCommands#manipulateData` L334–351

- method `DataCommands#mergeData` L407–421

- field `DataCommands#ERROR_GET_NOT_NUMBER` L49–51

- field `DataCommands#ERROR_GET_NON_EXISTENT` L52–54

### `net/minecraft/server/commands/BossBarCommands.java`

- class `BossBarCommands` L33–431

- method `BossBarCommands#register` L68–254

- method `BossBarCommands#setPlayers` L364–385

- method `BossBarCommands#setVisible` L294–311

- method `BossBarCommands#getPlayers` L276–292

- field `BossBarCommands#ERROR_ALREADY_EXISTS` L34–36

- field `BossBarCommands#ERROR_DOESNT_EXIST` L37–39

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/KeyboardHandler.java:43` 导入 `net.minecraft.server.commands.GameModeCommand`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/debug/GameModeSwitcherScreen.java:21` 导入 `net.minecraft.server.commands.GameModeCommand`

- 被引用 [命令](commands.md)：`net/minecraft/commands/Commands.java:26` 导入 `net.minecraft.server.commands.AdvancementCommands`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:32` 导入 `net.minecraft.server.commands.FillBiomeCommand`

- 被引用 [服务端](server.md)：`net/minecraft/server/chase/ChaseClient.java:19` 导入 `net.minecraft.server.commands.ChaseCommand`

- 依赖 [进度](advancements.md)：`net/minecraft/server/commands/AdvancementCommands.java:15` 导入 `net.minecraft.advancements.Advancement`

- 依赖 [命令](commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:20` 导入 `net.minecraft.commands.CommandPermissionLevels`

- 依赖 [核心容器](core.md)：`net/minecraft/server/commands/AdvancementCommands.java:28` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/server/commands/AdvancementCommands.java:29` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/commands/AdvancementCommands.java:30` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/server/commands/AdvancementCommands.java:31` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/commands/AttributeCommand.java:24` 导入 `net.minecraft.resources.Identifier`

- 依赖 [实体](world-entity.md)：`net/minecraft/server/commands/AttributeCommand.java:25` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/server/commands/AttributeCommand.java:27` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [服务端](server.md)：`net/minecraft/server/commands/BanIpCommands.java:18` 导入 `net.minecraft.server.players.IpBanList`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/commands/BossBarCommands.java:30` 导入 `net.minecraft.world.BossEvent`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/server/commands/BossBarCommands.java:31` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [世界](world-level.md)：`net/minecraft/server/commands/ChaseCommand.java:18` 导入 `net.minecraft.world.level.Level`

- 依赖 [物品](world-item.md)：`net/minecraft/server/commands/ClearInventoryCommands.java:19` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [数据组件](core-component.md)：`net/minecraft/server/commands/CloneCommands.java:24` 导入 `net.minecraft.core.component.DataComponentMap`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/server/commands/CloneCommands.java:25` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [工具](util.md)：`net/minecraft/server/commands/CloneCommands.java:28` 导入 `net.minecraft.util.ArrayListDeque`

- 依赖 [方块](world-level-block.md)：`net/minecraft/server/commands/CloneCommands.java:30` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/server/commands/CloneCommands.java:31` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/server/commands/CloneCommands.java:32` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/server/commands/CloneCommands.java:35` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/commands/CloneCommands.java:36` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/server/commands/ComputeCommand.java:22` 导入 `net.minecraft.world.level.storage.loot.LootContext`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/server/commands/DamageCommand.java:17` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [基础设施](base.md)：`net/minecraft/server/commands/DataPackCommand.java:29` 导入 `net.minecraft.SharedConstants`

- 依赖 [资源包](server-packs.md)：`net/minecraft/server/commands/DataPackCommand.java:39` 导入 `net.minecraft.server.packs.PackType`

- 依赖 [网络](network.md)：`net/minecraft/server/commands/DebugConfigCommand.java:19` 导入 `net.minecraft.network.Connection`

- 依赖 [协议](network-protocol.md)：`net/minecraft/server/commands/DebugConfigCommand.java:21` 导入 `net.minecraft.network.protocol.common.ClientboundShowDialogPacket`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/server/commands/DebugPathCommand.java:16` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/server/commands/EffectCommands.java:25` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [物理](world-phys.md)：`net/minecraft/server/commands/EnvironmentAttributeCommand.java:21` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/server/commands/ExecuteCommand.java:110` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/server/commands/FillBiomeCommand.java:29` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [声音](sounds.md)：`net/minecraft/server/commands/GiveCommand.java:18` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/server/commands/ParticleCommand.java:17` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/server/commands/PlaceCommand.java:37` 导入 `net.minecraft.world.level.levelgen.RandomState`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/server/commands/PlaceCommand.java:39` 导入 `net.minecraft.world.level.levelgen.feature.Feature`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/server/commands/RecipeCommand.java:21` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [标签](tags.md)：`net/minecraft/server/commands/SpreadPlayersCommand.java:27` 导入 `net.minecraft.tags.BlockTags`

## 排错

结果错误检查执行者和维度切换。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic server-commands ExecuteCommand
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ExecuteCommand
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/server/commands/ExecuteCommand.java:127"
```

## 包覆盖

- `net.minecraft.server.commands`：101 文件

- `net.minecraft.server.commands.data`：6 文件

- `net.minecraft.server.commands.item`：5 文件
