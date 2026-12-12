# 物品 · 26.4

[全局地图](index.md)

## 工作流

从物品栈组件追到使用结果与数量变更。

## 关键符号（归档行号）

### `net/minecraft/world/item/ItemStack.java`

- class `ItemStack` L102–1157

- method `ItemStack#addDetailsToTooltip` L883–960

- method `ItemStack#validateComponents` L272–307

- method `ItemStack#matchesIgnoringComponents` L654–688

- method `ItemStack#createOptionalStreamCodec` L171–196

- field `ItemStack#STREAM_CODEC` L128–145

- field `ItemStack#MAP_CODEC` L110–120

### `net/minecraft/world/item/Items.java`

- class `Items` L73–3085

- method `Items#registerBlock` L3023–3031

- method `Items#registerBlock` L3033–3041

- method `Items#registerItem` L3077–3084

- method `Items#registerBoat` L3003–3009

- field `Items#SHIELD` L2474–2496

- field `Items#ELYTRA` L1533–1549

### `net/minecraft/world/item/trading/VillagerTrades.java`

- class `VillagerTrades` L56–1869

- method `VillagerTrades#bootstrap` L383–1346

- method `VillagerTrades#registerBasicExplorerMapTrades` L1626–1713

- method `VillagerTrades#registerCartographerBannerTrades` L1550–1616

- method `VillagerTrades#createBasicExplorerMapTrades` L1715–1736

- field `VillagerTrades#CARTOGRAPHER_2_EMERALD_AND_COMPASS_VILLAGE_TAIGA_MAP` L147–149

- field `VillagerTrades#CARTOGRAPHER_2_EMERALD_AND_COMPASS_EXPLORER_SWAMP_MAP` L150–152

### `net/minecraft/world/item/CreativeModeTabs.java`

- class `CreativeModeTabs` L45–1853

- method `CreativeModeTabs#bootstrap` L71–1695

- method `CreativeModeTabs#generateInstrumentTypes` L1752–1765

- method `CreativeModeTabs#copperBlockFamilies` L1809–1821

- method `CreativeModeTabs#validate` L1703–1714

- field `CreativeModeTabs#PAINTING_COMPARATOR` L62–64

- field `CreativeModeTabs#INVENTORY_BACKGROUND` L46–46

### `net/minecraft/world/item/enchantment/Enchantments.java`

- class `Enchantments` L88–1274

- method `Enchantments#bootstrap` L133–1265

- method `Enchantments#register` L1267–1269

- method `Enchantments#key` L1271–1273

- field `Enchantments#PROTECTION` L89–89

- field `Enchantments#FIRE_PROTECTION` L90–90

### `net/minecraft/world/item/trading/TradeRebalanceVillagerTrades.java`

- class `TradeRebalanceVillagerTrades` L19–892

- method `TradeRebalanceVillagerTrades#bootstrap` L215–818

- method `TradeRebalanceVillagerTrades#createLibrarianLevel5EnchantmentTrade` L859–878

- method `TradeRebalanceVillagerTrades#createLibrarianLevel1EnchantmentTrade` L820–831

- method `TradeRebalanceVillagerTrades#createLibrarianLevel2EnchantmentTrade` L833–844

- field `TradeRebalanceVillagerTrades#LIBRARIAN_1_EMERALD_AND_BOOK_DESERT_ENCHANTED_BOOK` L20–22

- field `TradeRebalanceVillagerTrades#LIBRARIAN_1_EMERALD_AND_BOOK_JUNGLE_ENCHANTED_BOOK` L23–25

### `net/minecraft/world/item/Item.java`

- class `Item` L114–827

- method `Item.Properties#spear` L516–574

- method `Item#use` L204–227

- method `Item.TooltipContext#of` L779–801

- method `Item.TooltipContext#of` L803–825

- field `Item.TooltipContext#EMPTY` L749–769

- field `Item#CODEC_WITH_BOUND_COMPONENTS` L119–123

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:82` 导入 `net.minecraft.world.item.component.ResolvableProfile`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:22` 导入 `net.minecraft.world.item.Item`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:249` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/BundleMouseActions.java:10` 导入 `net.minecraft.world.item.BundleItem`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AnimationUtils.java:7` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:93` 导入 `net.minecraft.world.item.BlockItem`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BreakingItemParticle.java:13` 导入 `net.minecraft.world.item.ItemDisplayContext`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:21` 导入 `net.minecraft.world.item.CrossbowItem`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractSkeletonRenderer.java:10` 导入 `net.minecraft.world.item.Items`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/model/EquipmentAssetManager.java:13` 导入 `net.minecraft.world.item.equipment.EquipmentAsset`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:33` 导入 `net.minecraft.world.item.enchantment.Enchantment`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:11` 导入 `net.minecraft.world.item.Item`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:28` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/ItemParticleOption.java:6` 导入 `net.minecraft.world.item.Item`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:80` 导入 `net.minecraft.world.item.CreativeModeTab`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DispenseBehaviors.java:38` 导入 `net.minecraft.world.item.component.BlockTransformers`

- 被引用 [网络](network.md)：`net/minecraft/network/HashedStack.java:9` 导入 `net.minecraft.world.item.Item`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/FontDescription.java:6` 导入 `net.minecraft.world.item.component.ResolvableProfile`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundContainerSetContentPacket.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:59` 导入 `net.minecraft.world.item.Instrument`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:27` 导入 `net.minecraft.world.item.CreativeModeTabs`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ClearInventoryCommands.java:19` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/DemoMode.java:10` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stats.java:8` 导入 `net.minecraft.world.item.Item`

- 被引用 [标签](tags.md)：`net/minecraft/tags/BlockItemTagId.java:5` 导入 `net.minecraft.world.item.Item`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/CompoundContainer.java:5` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatRules.java:5` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:19` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/BehaviorUtils.java:21` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/sensing/TemptingSensor.java:19` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:26` 导入 `net.minecraft.world.item.Item`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:15` 导入 `net.minecraft.world.item.enchantment.EnchantmentHelper`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:31` 导入 `net.minecraft.world.item.BundleItem`

- 依赖 [基础设施](base.md)：`net/minecraft/world/item/AdventureModePredicate.java:8` 导入 `net.minecraft.ChatFormatting`

- 依赖 [进度](advancements.md)：`net/minecraft/world/item/AdventureModePredicate.java:9` 导入 `net.minecraft.advancements.predicates.BlockPredicate`

- 依赖 [核心容器](core.md)：`net/minecraft/world/item/AdventureModePredicate.java:10` 导入 `net.minecraft.core.HolderGetter`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/item/AdventureModePredicate.java:11` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [网络](network.md)：`net/minecraft/world/item/AdventureModePredicate.java:12` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/item/AdventureModePredicate.java:13` 导入 `net.minecraft.network.chat.Component`

- 依赖 [工具](util.md)：`net/minecraft/world/item/AdventureModePredicate.java:16` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/item/AdventureModePredicate.java:18` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/item/AdventureModePredicate.java:19` 导入 `net.minecraft.world.level.block.state.pattern.BlockInWorld`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/item/AdventureModePredicate.java:20` 导入 `net.minecraft.world.level.storage.TagValueOutput`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/item/AirItem.java:3` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/item/ArmorStandItem.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/world/item/ArmorStandItem.java:6` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/item/ArmorStandItem.java:9` 导入 `net.minecraft.world.InteractionResult`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/item/ArmorStandItem.java:10` 导入 `net.minecraft.world.entity.EntitySpawnReason`

- 依赖 [世界](world-level.md)：`net/minecraft/world/item/ArmorStandItem.java:17` 导入 `net.minecraft.world.level.Level`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/item/ArmorStandItem.java:19` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/item/ArrowItem.java:6` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/item/BannerItem.java:4` 导入 `net.minecraft.world.level.block.AbstractBannerBlock`

- 依赖 [服务端](server.md)：`net/minecraft/world/item/BlockItem.java:9` 导入 `net.minecraft.server.permissions.Permissions`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/item/BlockItem.java:14` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [统计](stats.md)：`net/minecraft/world/item/BoatItem.java:5` 导入 `net.minecraft.stats.Stats`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/item/BoneMealItem.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/item/BoneMealItem.java:7` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [标签](tags.md)：`net/minecraft/world/item/BoneMealItem.java:9` 导入 `net.minecraft.tags.BiomeTags`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/item/BoneMealItem.java:17` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/item/BucketItem.java:7` 导入 `net.minecraft.network.protocol.game.ClientboundLevelParticlesPacket`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/item/BucketItem.java:28` 导入 `net.minecraft.world.level.material.FlowingFluid`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/item/BundleItem.java:20` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/item/CreativeModeTab.java:8` 导入 `net.minecraft.resources.Identifier`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/item/DyeColor.java:15` 导入 `net.minecraft.world.item.crafting.CraftingInput`

- 依赖 [数据生成](data.md)：`net/minecraft/world/item/HoneycombItem.java:16` 导入 `net.minecraft.data.recipes.RecipeCategory`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/item/Item.java:49` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/item/Item.java:58` 导入 `net.minecraft.world.entity.ai.attributes.AttributeModifier`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/item/Item.java:107` 导入 `net.minecraft.world.level.storage.loot.providers.number.floats.ContextFloatProviders`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/item/MapItem.java:27` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/item/MapItem.java:28` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/item/alchemy/Potion.java:11` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/item/component/BlockTransformers.java:24` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.CopyPropertiesProvider`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:10` 导入 `net.minecraft.world.item.Item`

- 依赖 [命令](commands.md)：`net/minecraft/world/item/enchantment/effects/RunFunction.java:7` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/item/trading/VillagerTrades.java:37` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:22` 导入 `net.minecraft.world.item.component.TypedEntityData`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:4` 导入 `net.minecraft.world.item.DyeColor`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:28` 导入 `net.minecraft.world.item.Item`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:42` 导入 `net.minecraft.world.item.Item`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/flat/FlatLevelGeneratorPreset.java:8` 导入 `net.minecraft.world.item.Item`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:16` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:18` 导入 `net.minecraft.world.item.Item`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:8` 导入 `net.minecraft.world.item.ItemProvider`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:8` 导入 `net.minecraft.world.item.Item`

## 排错

属性丢失时比较复制前后的组件补丁。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-item ItemStack
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ItemStack
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/item/ItemStack.java:102"
```

## 包覆盖

- `net.minecraft.world.item`：99 文件

- `net.minecraft.world.item.alchemy`：5 文件

- `net.minecraft.world.item.component`：53 文件

- `net.minecraft.world.item.consume_effects`：7 文件

- `net.minecraft.world.item.context`：4 文件

- `net.minecraft.world.item.enchantment`：14 文件

- `net.minecraft.world.item.enchantment.effects`：26 文件

- `net.minecraft.world.item.enchantment.providers`：7 文件

- `net.minecraft.world.item.equipment`：8 文件

- `net.minecraft.world.item.equipment.trim`：6 文件

- `net.minecraft.world.item.slot`：15 文件

- `net.minecraft.world.item.trading`：11 文件
