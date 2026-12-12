# 战利品 · 1.21.1

[全局地图](index.md)

## 工作流

从上下文参数追到条件、池和函数。

## 关键符号（归档行号）

### `net/minecraft/world/level/storage/loot/LootTable.java`

- class `LootTable` L32–252

- method `LootTable#shuffleAndSplitItems` L166–199

- method `LootTable#fill` L145–164

- method `LootTable#createStackSplitter` L61–77

- method `LootTable#getRandomItemsRaw` L83–96

- field `LootTable#DIRECT_CODEC` L37–45

- field `LootTable#LOGGER` L33–33

### `net/minecraft/world/level/storage/loot/functions/ListOperation.java`

- class `ListOperation` L18–200

- method `ListOperation.ReplaceSection#apply` L135–157

- method `ListOperation.Insert#apply` L79–94

- method `ListOperation#codec` L21–32

- method `ListOperation.StandAlone#codec` L161–169

- field `ListOperation.ReplaceSection#MAP_CODEC` L117–123

- field `ListOperation.Insert#MAP_CODEC` L68–71

### `net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java`

- class `CopyCustomDataFunction` L29–192

- method `CopyCustomDataFunction#run` L60–81

- method `CopyCustomDataFunction.MergeStrategy#merge` L164–175

- method `CopyCustomDataFunction.CopyOperation#apply` L133–141

- method `CopyCustomDataFunction.Builder#copy` L100–107

- field `CopyCustomDataFunction.MergeStrategy#MERGE` L162–176

- field `CopyCustomDataFunction.MergeStrategy#APPEND` L151–161

### `net/minecraft/world/level/storage/loot/functions/ApplyBonusCount.java`

- class `ApplyBonusCount` L27–183

- method `ApplyBonusCount.OreDrops#calculateNewCount` L145–156

- method `ApplyBonusCount#run` L75–84

- method `ApplyBonusCount.BinomialWithBonusCount#calculateNewCount` L115–123

- method `ApplyBonusCount#ApplyBonusCount` L58–62

- field `ApplyBonusCount#FORMULA_TYPE_CODEC` L32–41

- field `ApplyBonusCount#CODEC` L45–54

### `net/minecraft/world/level/storage/loot/functions/SetAttributesFunction.java`

- class `SetAttributesFunction` L31–179

- method `SetAttributesFunction#updateModifiers` L78–95

- method `SetAttributesFunction#run` L62–76

- method `SetAttributesFunction.ModifierBuilder#ModifierBuilder` L163–168

- method `SetAttributesFunction#SetAttributesFunction` L45–49

- field `SetAttributesFunction#CODEC` L32–41

- field `SetAttributesFunction.Modifier#CODEC` L144–153

### `net/minecraft/world/level/storage/loot/LootPool.java`

- class `LootPool` L29–169

- method `LootPool#addRandomItem` L64–95

- method `LootPool#validate` L108–123

- method `LootPool#LootPool` L48–62

- method `LootPool#addRandomItems` L97–106

- field `LootPool#CODEC` L30–39

- field `LootPool#entries` L40–40

### `net/minecraft/world/level/storage/loot/LootContext.java`

- class `LootContext` L21–162

- method `LootContext.Builder#create` L116–123

- method `LootContext.EntityTarget#getByName` L145–152

- method `LootContext.Builder#withOptionalRandomSeed` L99–105

- method `LootContext#LootContext` L27–31

- field `LootContext#params` L22–22

- field `LootContext#random` L23–23

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:21` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceOrIdArgument.java:28` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:115` 导入 `net.minecraft.world.level.storage.loot.entries.LootPoolEntries`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:82` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [服务端](server.md)：`net/minecraft/server/ReloadableServerRegistries.java:33` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ExecuteCommand.java:111` 导入 `net.minecraft.world.level.storage.loot.LootContext`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:16` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityType.java:166` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:23` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:38` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/component/SeededContainerLoot.java:8` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BeehiveBlock.java:52` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BrushableBlockEntity.java:27` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:73` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:17` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:38` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:6` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:7` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:5` 导入 `net.minecraft.core.component.DataComponentType`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:6` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [工具](util.md)：`net/minecraft/world/level/storage/loot/IntRange.java:15` 导入 `net.minecraft.util.Mth`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/storage/loot/LootContext.java:8` 导入 `net.minecraft.core.HolderGetter`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/storage/loot/LootContext.java:10` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/storage/loot/LootContext.java:11` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/storage/loot/LootContext.java:14` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/storage/loot/LootPool.java:12` 导入 `net.minecraft.Util`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/storage/loot/LootTable.java:23` 导入 `net.minecraft.world.Container`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/storage/loot/entries/LootItem.java:12` 导入 `net.minecraft.world.level.ItemLike`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/storage/loot/entries/TagEntry.java:12` 导入 `net.minecraft.tags.TagKey`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/storage/loot/functions/CopyBlockState.java:17` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/storage/loot/functions/CopyBlockState.java:18` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/storage/loot/functions/CopyComponentsFunction.java:18` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:13` 导入 `net.minecraft.commands.arguments.NbtPathArgument`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:15` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:19` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:27` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/storage/loot/functions/FillPlayerHead.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/storage/loot/functions/FilteredFunction.java:7` 导入 `net.minecraft.advancements.critereon.ItemPredicate`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/storage/loot/functions/SetAttributesFunction.java:21` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/storage/loot/functions/SetLoreFunction.java:13` 导入 `net.minecraft.network.chat.Component`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/level/storage/loot/functions/SetStewEffectFunction.java:16` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/storage/loot/functions/SmeltItemFunction.java:10` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/storage/loot/parameters/LootContextParams.java:4` 导入 `net.minecraft.world.damagesource.DamageSource`

## 排错

空掉落先核对参数集与随机源。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-storage-loot LootTable
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref LootTable
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/storage/loot/LootTable.java:32"
```

## 包覆盖

- `net.minecraft.world.level.storage.loot`：12 文件

- `net.minecraft.world.level.storage.loot.entries`：16 文件

- `net.minecraft.world.level.storage.loot.functions`：47 文件

- `net.minecraft.world.level.storage.loot.parameters`：5 文件

- `net.minecraft.world.level.storage.loot.predicates`：25 文件

- `net.minecraft.world.level.storage.loot.providers.nbt`：6 文件

- `net.minecraft.world.level.storage.loot.providers.number`：10 文件

- `net.minecraft.world.level.storage.loot.providers.score`：6 文件
