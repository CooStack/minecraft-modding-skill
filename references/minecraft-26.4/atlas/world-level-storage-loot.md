# 战利品 · 26.4

[全局地图](index.md)

## 工作流

从上下文参数追到条件、池和函数。

## 关键符号（归档行号）

### `net/minecraft/world/level/storage/loot/LootTable.java`

- class `LootTable` L33–255

- method `LootTable#shuffleAndSplitItems` L169–202

- method `LootTable#fill` L146–167

- method `LootTable#createStackSplitter` L66–82

- method `LootTable#getRandomItemsRaw` L88–101

- field `LootTable#DIRECT_CODEC` L38–48

- field `LootTable#LOGGER` L34–34

### `net/minecraft/world/level/storage/loot/LootContext.java`

- class `LootContext` L24–208

- method `LootContext.EntityTarget#getByName` L169–176

- method `LootContext.Builder#withOptionalRandomSeed` L122–128

- method `LootContext.Builder#create` L139–144

- method `LootContext#LootContext` L30–34

- field `LootContext#params` L25–25

- field `LootContext#random` L26–26

### `net/minecraft/world/level/storage/loot/providers/number/ints/ContextIntProviders.java`

- class `ContextIntProviders` L29–202

- method `ContextIntProviders#bootstrap` L70–99

- method `ContextIntProviders#compostable` L101–117

- method `ContextIntProviders#cooking` L119–128

- method `ContextIntProviders#createKey` L66–68

- field `ContextIntProviders#DIRECT_CODEC` L30–36

- field `ContextIntProviders#CODEC` L37–37

### `net/minecraft/world/level/storage/loot/parameters/LootContextParamSets.java`

- class `LootContextParamSets` L19–201

- method `LootContextParamSets#validate` L189–200

- method `LootContextParamSets#register` L183–187

- method `LootContextParamSets#register` L178–181

- field `LootContextParamSets#ALL_PARAMS` L23–41

- field `LootContextParamSets#ENTITY` L79–87

### `net/minecraft/world/level/storage/loot/functions/ListOperation.java`

- class `ListOperation` L17–197

- method `ListOperation.ReplaceSection#apply` L133–155

- method `ListOperation.Insert#apply` L77–92

- method `ListOperation#codec` L20–31

- method `ListOperation.Append#apply` L55–62

- field `ListOperation.ReplaceSection#MAP_CODEC` L115–121

- field `ListOperation.Insert#MAP_CODEC` L67–69

### `net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java`

- class `CopyCustomDataFunction` L30–196

- method `CopyCustomDataFunction#run` L63–84

- method `CopyCustomDataFunction.MergeStrategy#merge` L168–179

- method `CopyCustomDataFunction.Builder#copy` L103–111

- method `CopyCustomDataFunction.CopyOperation#apply` L137–145

- field `CopyCustomDataFunction.MergeStrategy#MERGE` L166–180

- field `CopyCustomDataFunction.MergeStrategy#APPEND` L155–165

### `net/minecraft/world/level/storage/loot/LootPool.java`

- class `LootPool` L29–172

- method `LootPool#addRandomItem` L60–91

- method `LootPool#LootPool` L46–58

- method `LootPool#addRandomItems` L93–102

- method `LootPool.Builder#build` L162–170

- field `LootPool#CODEC` L30–39

- field `LootPool#entries` L40–40

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:24` 导入 `net.minecraft.world.level.storage.loot.ValidationContextSource`

- 被引用 [命令](commands.md)：`net/minecraft/commands/ParseContext.java:13` 导入 `net.minecraft.world.level.storage.loot.Validatable`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:41` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:155` 导入 `net.minecraft.world.level.storage.loot.entries.LootPoolEntries`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:103` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:92` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:34` 导入 `net.minecraft.world.level.storage.loot.parameters.LootContextParamSets`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ComputeCommand.java:22` 导入 `net.minecraft.world.level.storage.loot.LootContext`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomizableContainer.java:14` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:143` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:16` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:43` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/Item.java:107` 导入 `net.minecraft.world.level.storage.loot.providers.number.floats.ContextFloatProviders`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BeehiveBlock.java:56` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:43` 导入 `net.minecraft.world.level.storage.loot.providers.number.floats.ResolvableFloat`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:75` 导入 `net.minecraft.world.level.storage.loot.LootParams`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:18` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:34` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:6` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:7` 导入 `net.minecraft.resources.Identifier`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/storage/loot/BuiltInLootTables.java:9` 导入 `net.minecraft.world.level.block.ColorCollection`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:6` 导入 `net.minecraft.core.component.DataComponentType`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:7` 导入 `net.minecraft.world.entity.SlotAccess`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:8` 导入 `net.minecraft.world.item.ItemProvider`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/storage/loot/FloatRangePredicate.java:7` 导入 `net.minecraft.core.Holder`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/storage/loot/LootContext.java:9` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/storage/loot/LootContext.java:10` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/level/storage/loot/LootContext.java:11` 导入 `net.minecraft.util.RandomSource`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/storage/loot/LootContext.java:18` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/storage/loot/LootTable.java:25` 导入 `net.minecraft.world.Container`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/storage/loot/Validatable.java:10` 导入 `net.minecraft.tags.TagKey`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/storage/loot/entries/LootItem.java:10` 导入 `net.minecraft.world.level.ItemLike`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/storage/loot/functions/CopyBlockState.java:19` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:12` 导入 `net.minecraft.commands.arguments.NbtPathArgument`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/storage/loot/functions/CopyCustomDataFunction.java:15` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:18` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:26` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/storage/loot/functions/FillPlayerHead.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [进度](advancements.md)：`net/minecraft/world/level/storage/loot/functions/FilteredFunction.java:6` 导入 `net.minecraft.advancements.predicates.ItemPredicate`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/level/storage/loot/functions/SetAttributesFunction.java:18` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/level/storage/loot/functions/SetLoreFunction.java:13` 导入 `net.minecraft.network.chat.Component`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/level/storage/loot/functions/SetStewEffectFunction.java:15` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/level/storage/loot/functions/SmeltItemFunction.java:10` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [网络](network.md)：`net/minecraft/world/level/storage/loot/parameters/LootContextParamSets.java:11` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/level/storage/loot/parameters/LootContextParams.java:5` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/storage/loot/predicates/LootPredicates.java:13` 导入 `net.minecraft.data.worldgen.BootstrapContext`

## 排错

空掉落先核对参数集与随机源。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-storage-loot LootTable
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref LootTable
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/storage/loot/LootTable.java:33"
```

## 包覆盖

- `net.minecraft.world.level.storage.loot`：17 文件

- `net.minecraft.world.level.storage.loot.entries`：18 文件

- `net.minecraft.world.level.storage.loot.functions`：48 文件

- `net.minecraft.world.level.storage.loot.parameters`：3 文件

- `net.minecraft.world.level.storage.loot.predicates`：26 文件

- `net.minecraft.world.level.storage.loot.providers.nbt`：5 文件

- `net.minecraft.world.level.storage.loot.providers.number`：11 文件

- `net.minecraft.world.level.storage.loot.providers.number.floats`：33 文件

- `net.minecraft.world.level.storage.loot.providers.number.ints`：28 文件

- `net.minecraft.world.level.storage.loot.providers.score`：5 文件
