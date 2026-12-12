# 物品 · 1.21.1

[全局地图](index.md)

## 工作流

从物品栈组件追到使用结果与数量变更。

## 关键符号（归档行号）

### `net/minecraft/world/item/ItemStack.java`

- class `ItemStack` L95–1036

- method `ItemStack#getTooltipLines` L726–789

- method `ItemStack#addModifierTooltip` L809–863

- method `ItemStack#hurtAndBreak` L429–452

- method `ItemStack#validatedStreamCodec` L202–218

- field `ItemStack#OPTIONAL_STREAM_CODEC` L131–154

- field `ItemStack#STREAM_CODEC` L155–172

### `net/minecraft/world/item/Items.java`

- class `Items` L37–2127

- method `Items#registerBlock` L2094–2102

- method `Items#registerItem` L2120–2126

- method `Items#registerBlock` L2086–2088

- method `Items#registerBlock` L2090–2092

- field `Items#MACE` L1546–1555

- field `Items#ENCHANTED_BOOK` L1596–1605

### `net/minecraft/world/item/CreativeModeTabs.java`

- class `CreativeModeTabs` L45–1970

- method `CreativeModeTabs#bootstrap` L72–1825

- method `CreativeModeTabs#generatePresetPaintings` L1916–1938

- method `CreativeModeTabs#generateInstrumentTypes` L1872–1885

- method `CreativeModeTabs#validate` L1827–1838

- field `CreativeModeTabs#PAINTING_COMPARATOR` L62–64

- field `CreativeModeTabs#INVENTORY_BACKGROUND` L46–46

### `net/minecraft/world/item/enchantment/Enchantments.java`

- class `Enchantments` L79–1237

- method `Enchantments#bootstrap` L123–1228

- method `Enchantments#register` L1230–1232

- method `Enchantments#key` L1234–1236

- field `Enchantments#PROTECTION` L80–80

- field `Enchantments#FIRE_PROTECTION` L81–81

### `net/minecraft/world/item/enchantment/Enchantment.java`

- class `Enchantment` L61–620

- method `Enchantment#runLocationChangedEffects` L460–492

- method `Enchantment#doPostAttack` L285–303

- method `Enchantment#modifyDamageFilteredValue` L387–401

- method `Enchantment#definition` L85–98

- field `Enchantment.EnchantmentDefinition#CODEC` L604–618

- field `Enchantment#DIRECT_CODEC` L63–73

### `net/minecraft/world/item/enchantment/EnchantmentHelper.java`

- class `EnchantmentHelper` L49–609

- method `EnchantmentHelper#processEquipmentDropChance` L328–360

- method `EnchantmentHelper#selectEnchantment` L529–559

- method `EnchantmentHelper#doPostAttackEffectsWithItemSource` L215–233

- method `EnchantmentHelper#getRandomItemWith` L465–483

### `net/minecraft/world/item/Item.java`

- class `Item` L59–483

- method `Item.TooltipContext#of` L463–481

- method `Item.TooltipContext#of` L444–461

- method `Item#use` L140–153

- method `Item#mineBlock` L195–206

- field `Item.TooltipContext#EMPTY` L417–434

- field `Item#LOGGER` L60–60

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:25` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:233` 导入 `net.minecraft.world.item.BlockItem`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:55` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AnimationUtils.java:8` 导入 `net.minecraft.world.item.CrossbowItem`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:54` 导入 `net.minecraft.world.item.BlockItem`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BreakingItemParticle.java:7` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:25` 导入 `net.minecraft.world.item.BlockItem`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/FireworkEntityRenderer.java:10` 导入 `net.minecraft.world.item.ItemDisplayContext`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:31` 导入 `net.minecraft.world.item.enchantment.Enchantment`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:18` 导入 `net.minecraft.world.item.Item`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:19` 导入 `net.minecraft.world.item.AdventureModePredicate`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/ItemParticleOption.java:7` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:55` 导入 `net.minecraft.world.item.ArmorMaterial`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:60` 导入 `net.minecraft.world.item.Item`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:41` 导入 `net.minecraft.world.item.Item`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/HoverEvent.java:32` 导入 `net.minecraft.world.item.Item`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundContainerSetContentPacket.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:33` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:42` 导入 `net.minecraft.world.item.JukeboxSong`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:24` 导入 `net.minecraft.world.item.CreativeModeTabs`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ClearInventoryCommands.java:18` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/DemoMode.java:10` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stats.java:8` 导入 `net.minecraft.world.item.Item`

- 被引用 [标签](tags.md)：`net/minecraft/tags/EnchantmentTags.java:5` 导入 `net.minecraft.world.item.enchantment.Enchantment`

- 被引用 [工具](util.md)：`net/minecraft/util/GsonHelper.java:30` 导入 `net.minecraft.world.item.Item`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/CompoundContainer.java:4` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatRules.java:6` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:25` 导入 `net.minecraft.world.item.alchemy.PotionContents`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/BehaviorUtils.java:22` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:9` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/sensing/TemptingSensor.java:17` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:20` 导入 `net.minecraft.world.item.Item`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:37` 导入 `net.minecraft.world.item.Item`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:30` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [基础设施](base.md)：`net/minecraft/world/item/AdventureModePredicate.java:11` 导入 `net.minecraft.ChatFormatting`

- 依赖 [进度](advancements.md)：`net/minecraft/world/item/AdventureModePredicate.java:12` 导入 `net.minecraft.advancements.critereon.BlockPredicate`

- 依赖 [核心容器](core.md)：`net/minecraft/world/item/AdventureModePredicate.java:13` 导入 `net.minecraft.core.Holder`

- 依赖 [网络](network.md)：`net/minecraft/world/item/AdventureModePredicate.java:15` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/item/AdventureModePredicate.java:16` 导入 `net.minecraft.network.chat.Component`

- 依赖 [工具](util.md)：`net/minecraft/world/item/AdventureModePredicate.java:19` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/item/AdventureModePredicate.java:20` 导入 `net.minecraft.world.level.block.state.pattern.BlockInWorld`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/item/AirItem.java:5` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/item/AnimalArmorItem.java:6` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [声音](sounds.md)：`net/minecraft/world/item/AnimalArmorItem.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/item/ArmorItem.java:15` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/item/ArmorItem.java:17` 导入 `net.minecraft.world.entity.EntitySelector`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/item/ArmorItem.java:22` 导入 `net.minecraft.world.entity.ai.attributes.AttributeModifier`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/item/ArmorItem.java:24` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [世界](world-level.md)：`net/minecraft/world/item/ArmorItem.java:26` 导入 `net.minecraft.world.level.Level`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/item/ArmorItem.java:28` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/item/ArmorMaterial.java:8` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/item/ArmorMaterial.java:11` 导入 `net.minecraft.world.item.crafting.Ingredient`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/item/ArmorStandItem.java:6` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/item/ArrowItem.java:7` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 依赖 [标签](tags.md)：`net/minecraft/world/item/AxeItem.java:12` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/item/BannerItem.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/item/BannerItem.java:10` 导入 `net.minecraft.world.level.block.entity.BannerPatternLayers`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/item/BlockItem.java:9` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [服务端](server.md)：`net/minecraft/world/item/BlockItem.java:11` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [统计](stats.md)：`net/minecraft/world/item/BoatItem.java:6` 导入 `net.minecraft.stats.Stats`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/item/BoneMealItem.java:7` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/item/BoneMealItem.java:18` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/item/BucketItem.java:25` 导入 `net.minecraft.world.level.material.FlowingFluid`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/item/BundleItem.java:18` 导入 `net.minecraft.world.inventory.ClickAction`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/item/ComplexItem.java:4` 导入 `net.minecraft.network.protocol.Packet`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/item/HoneyBottleItem.java:10` 导入 `net.minecraft.world.effect.MobEffects`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/item/Item.java:30` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [数据生成](data.md)：`net/minecraft/world/item/JukeboxSongs.java:6` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/item/MapItem.java:31` 导入 `net.minecraft.world.level.chunk.LevelChunk`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/item/MapItem.java:32` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [命令](commands.md)：`net/minecraft/world/item/WrittenBookItem.java:6` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/item/component/SeededContainerLoot.java:8` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/AbstractCookingRecipe.java:5` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/item/enchantment/Enchantments.java:62` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Explosion.java:32` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBannerBlock.java:5` 导入 `net.minecraft.world.item.DyeColor`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:34` 导入 `net.minecraft.world.item.Item`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:44` 导入 `net.minecraft.world.item.DyeColor`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/flat/FlatLevelGeneratorPreset.java:10` 导入 `net.minecraft.world.item.Item`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:15` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/EmptyFluid.java:5` 导入 `net.minecraft.world.item.Item`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:6` 导入 `net.minecraft.world.item.ItemStack`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:5` 导入 `net.minecraft.world.item.Item`

## 排错

属性丢失时比较复制前后的组件补丁。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-item ItemStack
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ItemStack
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/item/ItemStack.java:95"
```

## 包覆盖

- `net.minecraft.world.item`：121 文件

- `net.minecraft.world.item.alchemy`：5 文件

- `net.minecraft.world.item.armortrim`：6 文件

- `net.minecraft.world.item.component`：26 文件

- `net.minecraft.world.item.context`：4 文件

- `net.minecraft.world.item.enchantment`：12 文件

- `net.minecraft.world.item.enchantment.effects`：23 文件

- `net.minecraft.world.item.enchantment.providers`：8 文件

- `net.minecraft.world.item.trading`：5 文件
