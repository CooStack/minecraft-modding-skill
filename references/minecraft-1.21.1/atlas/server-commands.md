# 服务端命令 · 1.21.1

[全局地图](index.md)

## 工作流

从子命令注册追到上下文重定向。

## 关键符号（归档行号）

### `net/minecraft/server/commands/ExecuteCommand.java`

- class `ExecuteCommand` L123–1204

- method `ExecuteCommand#addConditionals` L509–805

- method `ExecuteCommand#register` L143–311

- method `ExecuteCommand#wrapStores` L313–465

- method `ExecuteCommand#scheduleFunctionConditionsAndTest` L1098–1155

- field `ExecuteCommand#SUGGEST_PREDICATE` L138–141

- field `ExecuteCommand#ERROR_AREA_TOO_LARGE` L125–127

### `net/minecraft/server/commands/ScoreboardCommand.java`

- class `ScoreboardCommand` L49–934

- method `ScoreboardCommand#register` L69–393

- method `ScoreboardCommand#setScoreNumberFormat` L663–709

- method `ScoreboardCommand#setScoreDisplay` L618–661

- method `ScoreboardCommand#performOperation` L473–511

- field `ScoreboardCommand#ERROR_OBJECTIVE_ALREADY_EXISTS` L50–52

- field `ScoreboardCommand#ERROR_DISPLAY_SLOT_ALREADY_EMPTY` L53–55

### `net/minecraft/server/commands/TeamCommand.java`

- class `TeamCommand` L27–553

- method `TeamCommand#register` L62–331

- method `TeamCommand#joinTeam` L353–371

- method `TeamCommand#setFriendlySight` L414–431

- method `TeamCommand#setFriendlyFire` L433–448

- field `TeamCommand#ERROR_TEAM_ALREADY_EXISTS` L28–30

- field `TeamCommand#ERROR_TEAM_ALREADY_EMPTY` L31–33

### `net/minecraft/server/commands/LootCommand.java`

- class `LootCommand` L48–530

- method `LootCommand#register` L60–180

- method `LootCommand#addTargets` L182–279

- method `LootCommand#distributeToContainer` L305–328

- method `LootCommand#blockReplace` L330–352

- field `LootCommand#SUGGEST_LOOT_TABLE` L49–52

- field `LootCommand#ERROR_NO_HELD_ITEMS` L53–55

### `net/minecraft/server/commands/ItemCommands.java`

- class `ItemCommands` L46–517

- method `ItemCommands#register` L70–331

- method `ItemCommands#modifyEntityItem` L350–381

- method `ItemCommands#setEntityItem` L408–435

- method `ItemCommands#modifyBlockItem` L333–348

- field `ItemCommands#SUGGEST_MODIFIER` L65–68

- field `ItemCommands#ERROR_TARGET_NOT_A_CONTAINER` L47–49

### `net/minecraft/server/commands/AdvancementCommands.java`

- class `AdvancementCommands` L27–504

- method `AdvancementCommands#register` L37–270

- method `AdvancementCommands#perform` L272–333

- method `AdvancementCommands#performCriterion` L335–387

- method `AdvancementCommands#getAdvancements` L389–411

- field `AdvancementCommands.Action#GRANT` L421–440

- field `AdvancementCommands.Action#REVOKE` L441–460

### `net/minecraft/server/commands/data/DataCommands.java`

- class `DataCommands` L35–475

- method `DataCommands#register` L63–188

- method `DataCommands#decorateModification` L209–322

- method `DataCommands#getData` L398–417

- method `DataCommands#manipulateData` L359–373

- field `DataCommands#ERROR_GET_NOT_NUMBER` L37–39

- field `DataCommands#ERROR_GET_NON_EXISTENT` L40–42

## 跨模块关系（静态导入证据）

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/ShareToLanScreen.java:13` 导入 `net.minecraft.server.commands.PublishCommand`

- 被引用 [命令](commands.md)：`net/minecraft/commands/Commands.java:50` 导入 `net.minecraft.server.commands.AdvancementCommands`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:25` 导入 `net.minecraft.server.commands.FillBiomeCommand`

- 被引用 [服务端](server.md)：`net/minecraft/server/chase/ChaseClient.java:21` 导入 `net.minecraft.server.commands.ChaseCommand`

- 依赖 [进度](advancements.md)：`net/minecraft/server/commands/AdvancementCommands.java:14` 导入 `net.minecraft.advancements.Advancement`

- 依赖 [命令](commands.md)：`net/minecraft/server/commands/AdvancementCommands.java:19` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/commands/AdvancementCommands.java:24` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/server/commands/AdvancementCommands.java:25` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [核心容器](core.md)：`net/minecraft/server/commands/AttributeCommand.java:16` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/server/commands/AttributeCommand.java:17` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/commands/AttributeCommand.java:19` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [实体](world-entity.md)：`net/minecraft/server/commands/AttributeCommand.java:20` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/server/commands/AttributeCommand.java:22` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [服务端](server.md)：`net/minecraft/server/commands/BanIpCommands.java:17` 导入 `net.minecraft.server.players.IpBanList`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/commands/BossBarCommands.java:27` 导入 `net.minecraft.world.BossEvent`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/server/commands/BossBarCommands.java:28` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [世界](world-level.md)：`net/minecraft/server/commands/ChaseCommand.java:18` 导入 `net.minecraft.world.level.Level`

- 依赖 [物品](world-item.md)：`net/minecraft/server/commands/ClearInventoryCommands.java:18` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [数据组件](core-component.md)：`net/minecraft/server/commands/CloneCommands.java:21` 导入 `net.minecraft.core.component.DataComponentMap`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/server/commands/CloneCommands.java:22` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [方块](world-level-block.md)：`net/minecraft/server/commands/CloneCommands.java:27` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/server/commands/CloneCommands.java:28` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/server/commands/CloneCommands.java:29` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/server/commands/CloneCommands.java:31` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/server/commands/DamageCommand.java:16` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [资源包](server-packs.md)：`net/minecraft/server/commands/DataPackCommand.java:20` 导入 `net.minecraft.server.packs.repository.Pack`

- 依赖 [基础设施](base.md)：`net/minecraft/server/commands/DebugCommand.java:18` 导入 `net.minecraft.Util`

- 依赖 [工具](util.md)：`net/minecraft/server/commands/DebugCommand.java:37` 导入 `net.minecraft.util.TimeUtil`

- 依赖 [网络](network.md)：`net/minecraft/server/commands/DebugConfigCommand.java:15` 导入 `net.minecraft.network.Connection`

- 依赖 [协议](network-protocol.md)：`net/minecraft/server/commands/DebugPathCommand.java:12` 导入 `net.minecraft.network.protocol.game.DebugPackets`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/server/commands/DebugPathCommand.java:16` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/server/commands/EffectCommands.java:20` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [容器](world-inventory.md)：`net/minecraft/server/commands/ExecuteCommand.java:102` 导入 `net.minecraft.world.inventory.SlotRange`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/server/commands/ExecuteCommand.java:109` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/server/commands/ExecuteCommand.java:111` 导入 `net.minecraft.world.level.storage.loot.LootContext`

- 依赖 [物理](world-phys.md)：`net/minecraft/server/commands/ExecuteCommand.java:116` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/server/commands/FillBiomeCommand.java:29` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [声音](sounds.md)：`net/minecraft/server/commands/GiveCommand.java:16` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [标签](tags.md)：`net/minecraft/server/commands/LocateCommand.java:31` 导入 `net.minecraft.tags.TagKey`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/server/commands/ParticleCommand.java:16` 导入 `net.minecraft.core.particles.ParticleOptions`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/server/commands/PlaceCommand.java:34` 导入 `net.minecraft.world.level.levelgen.feature.ConfiguredFeature`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/server/commands/RecipeCommand.java:16` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/commands/ReloadCommand.java:13` 导入 `net.minecraft.world.level.storage.WorldData`

## 排错

结果错误检查执行者和维度切换。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic server-commands ExecuteCommand
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ExecuteCommand
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/server/commands/ExecuteCommand.java:123"
```

## 包覆盖

- `net.minecraft.server.commands`：86 文件

- `net.minecraft.server.commands.data`：6 文件
