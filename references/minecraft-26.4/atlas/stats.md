# 统计 · 26.4

[全局地图](index.md)

## 工作流

从统计类型追到值绑定和计数更新。

## 关键符号（归档行号）

### `net/minecraft/stats/Stat.java`

- class `Stat` L13–61

- method `Stat#Stat` L20–25

- method `Stat#buildName` L27–29

- method `Stat#locationToKey` L31–33

- method `Stat#getType` L35–37

- field `Stat#STREAM_CODEC` L14–15

- field `Stat#formatter` L16–16

### `net/minecraft/stats/ServerRecipeBook.java`

- class `ServerRecipeBook` L26–159

- method `ServerRecipeBook#addRecipes` L60–79

- method `ServerRecipeBook#removeRecipes` L81–97

- method `ServerRecipeBook#loadRecipes` L99–109

- method `ServerRecipeBook#sendInitialRecipeBook` L111–120

- field `ServerRecipeBook.Packed#CODEC` L150–157

- field `ServerRecipeBook#RECIPE_BOOK_TAG` L27–27

### `net/minecraft/stats/RecipeBookSettings.java`

- class `RecipeBookSettings` L14–153

- method `RecipeBookSettings#updateSettings` L71–85

- method `RecipeBookSettings#RecipeBookSettings` L49–59

- method `RecipeBookSettings.TypeSettings#codec` L143–151

- method `RecipeBookSettings#RecipeBookSettings` L40–47

- field `RecipeBookSettings#STREAM_CODEC` L15–25

- field `RecipeBookSettings#MAP_CODEC` L26–34

### `net/minecraft/stats/ServerStatsCounter.java`

- class `ServerStatsCounter` L41–128

- method `ServerStatsCounter#ServerStatsCounter` L64–76

- method `ServerStatsCounter#save` L78–88

- method `ServerStatsCounter#parse` L96–105

- method `ServerStatsCounter#sendStats` L118–127

- field `ServerStatsCounter#STATS_CODEC` L44–51

- field `ServerStatsCounter#GSON` L42–42

### `net/minecraft/stats/Stats.java`

- class `Stats` L11–111

- method `Stats#makeCustomStat` L100–105

- method `Stats#makeRegistryStatType` L107–110

- field `Stats#BLOCK_MINED` L12–12

- field `Stats#ITEM_CRAFTED` L13–13

### `net/minecraft/stats/StatType.java`

- class `StatType` L12–52

- method `StatType#StatType` L18–22

- method `StatType#streamCodec` L24–26

- method `StatType#contains` L28–30

- method `StatType#get` L32–34

- field `StatType#registry` L13–13

- field `StatType#map` L14–14

### `net/minecraft/stats/StatFormatter.java`

- class `StatFormatter` L8–39

- method `StatFormatter#format` L38–38

- field `StatFormatter#TIME` L21–36

- field `StatFormatter#DISTANCE` L12–20

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/entity/PlayerPredicate.java:35` 导入 `net.minecraft.stats.ServerRecipeBook`

- 被引用 [客户端](client.md)：`net/minecraft/client/ClientRecipeBook.java:17` 导入 `net.minecraft.stats.RecipeBook`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/achievement/StatsScreen.java:39` 导入 `net.minecraft.stats.Stat`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:253` 导入 `net.minecraft.stats.Stat`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ObjectiveCriteriaArgument.java:17` 导入 `net.minecraft.stats.Stat`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:10` 导入 `net.minecraft.stats.Stats`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:51` 导入 `net.minecraft.stats.StatType`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundAwardStatsPacket.java:10` 导入 `net.minecraft.stats.Stat`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:103` 导入 `net.minecraft.stats.ServerRecipeBook`

- 被引用 [服务端](server.md)：`net/minecraft/server/players/PlayerList.java:78` 导入 `net.minecraft.stats.ServerStatsCounter`

- 依赖 [容器](world-inventory.md)：`net/minecraft/stats/RecipeBook.java:3` 导入 `net.minecraft.world.inventory.RecipeBookType`

- 依赖 [网络](network.md)：`net/minecraft/stats/RecipeBookSettings.java:9` 导入 `net.minecraft.network.FriendlyByteBuf`

- 依赖 [进度](advancements.md)：`net/minecraft/stats/ServerRecipeBook.java:14` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [协议](network-protocol.md)：`net/minecraft/stats/ServerRecipeBook.java:15` 导入 `net.minecraft.network.protocol.game.ClientboundRecipeBookAddPacket`

- 依赖 [资源标识](resources.md)：`net/minecraft/stats/ServerRecipeBook.java:18` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/stats/ServerRecipeBook.java:19` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/stats/ServerRecipeBook.java:20` 导入 `net.minecraft.world.item.crafting.Recipe`

- 依赖 [基础设施](base.md)：`net/minecraft/stats/ServerStatsCounter.java:28` 导入 `net.minecraft.SharedConstants`

- 依赖 [注册表](core-registries.md)：`net/minecraft/stats/ServerStatsCounter.java:29` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/stats/ServerStatsCounter.java:30` 导入 `net.minecraft.nbt.NbtUtils`

- 依赖 [服务端](server.md)：`net/minecraft/stats/ServerStatsCounter.java:32` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [工具](util.md)：`net/minecraft/stats/ServerStatsCounter.java:34` 导入 `net.minecraft.util.FileUtil`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/stats/ServerStatsCounter.java:37` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/stats/ServerStatsCounter.java:38` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [游戏规则](world.md)：`net/minecraft/stats/Stat.java:10` 导入 `net.minecraft.world.scores.criteria.ObjectiveCriteria`

- 依赖 [核心容器](core.md)：`net/minecraft/stats/StatType.java:6` 导入 `net.minecraft.core.Registry`

- 依赖 [文本](network-chat.md)：`net/minecraft/stats/StatType.java:8` 导入 `net.minecraft.network.chat.Component`

- 依赖 [实体](world-entity.md)：`net/minecraft/stats/Stats.java:7` 导入 `net.minecraft.world.entity.EntityType`

- 依赖 [物品](world-item.md)：`net/minecraft/stats/Stats.java:8` 导入 `net.minecraft.world.item.Item`

- 依赖 [方块](world-level-block.md)：`net/minecraft/stats/Stats.java:9` 导入 `net.minecraft.world.level.block.Block`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/LivingEntity.java:59` 导入 `net.minecraft.stats.Stats`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:41` 导入 `net.minecraft.stats.Stat`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:19` 导入 `net.minecraft.stats.Stats`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/EnchantmentMenu.java:16` 导入 `net.minecraft.stats.Stats`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BoatItem.java:5` 导入 `net.minecraft.stats.Stats`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:10` 导入 `net.minecraft.stats.Stats`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/vault/VaultBlockEntity.java:22` 导入 `net.minecraft.stats.Stats`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PhantomSpawner.java:6` 导入 `net.minecraft.stats.ServerStatsCounter`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/scores/criteria/ObjectiveCriteria.java:14` 导入 `net.minecraft.stats.StatType`

## 排错

重复计数检查触发侧与身份键。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic stats Stat
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Stat
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/stats/Stat.java:13"
```

## 包覆盖

- `net.minecraft.stats`：10 文件
