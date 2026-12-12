# 实体 · 1.21.1

[全局地图](index.md)

## 工作流

从类型构造追到加入世界、刻更新和移除。

## 关键符号（归档行号）

### `net/minecraft/world/entity/Entity.java`

- class `Entity` L131–3553

- method `Entity#move` L601–732

- method `Entity#saveWithoutId` L1649–1730

- method `Entity#load` L1732–1810

- method `Entity#updateFluidHeightAndDoFluidPushing` L3113–3178

- field `Entity#DATA_CUSTOM_NAME` L212–214

- field `Entity#LOGGER` L132–132

### `net/minecraft/world/entity/LivingEntity.java`

- class `LivingEntity` L135–3552

- method `LivingEntity#hurt` L1083–1225

- method `LivingEntity#aiStep` L2586–2713

- method `LivingEntity#tick` L2319–2445

- method `LivingEntity#travel` L2091–2216

- field `LivingEntity#SPEED_MODIFIER_SPRINTING` L140–142

- field `LivingEntity#DATA_EFFECT_PARTICLES` L164–166

### `net/minecraft/world/entity/npc/VillagerTrades.java`

- class `VillagerTrades` L66–1862

- method `VillagerTrades.EnchantBookForEmeralds#getOffer` L1519–1547

- method `VillagerTrades.DyedArmorForEmeralds#getOffer` L1419–1437

- method `VillagerTrades.TreasureMapForEmeralds#getOffer` L1822–1840

- method `VillagerTrades.ItemsAndEmeraldsToItems#ItemsAndEmeraldsToItems` L1627–1643

- field `VillagerTrades#TRADES` L81–661

- field `VillagerTrades#EXPERIMENTAL_TRADES` L763–1251

### `net/minecraft/world/entity/Mob.java`

- class `Mob` L89–1507

- method `Mob#addAdditionalSaveData` L371–428

- method `Mob#readAdditionalSaveData` L431–487

- method `Mob#getEquipmentForSlot` L1051–1104

- method `Mob#canReplaceCurrentItem` L616–665

- field `Mob#DATA_MOB_FLAGS_ID` L90–90

- field `Mob#MOB_FLAG_NO_AI` L91–91

### `net/minecraft/world/entity/animal/Fox.java`

- class `Fox` L95–1505

- method `Fox#registerGoals` L143–185

- method `Fox.FoxBreedGoal#breed` L842–879

- method `Fox#aiStep` L193–228

- method `Fox#tick` L520–555

- field `Fox.FoxBehaviorGoal#alertableTargeting` L812–815

- field `Fox#TRUSTED_TARGET_SELECTOR` L108–110

### `net/minecraft/world/entity/EntityType.java`

- class `EntityType` L173–1342

- method `EntityType#create` L937–970

- method `EntityType#EntityType` L849–875

- method `EntityType#loadEntitiesRecursive` L1114–1140

- method `EntityType.Builder#build` L1317–1336

- field `EntityType#PLAYER` L803–813

- field `EntityType#GHAST` L381–390

### `net/minecraft/world/entity/animal/Bee.java`

- class `Bee` L89–1284

- method `Bee.BeePollinateGoal#tick` L1165–1208

- method `Bee.BeeGrowCropGoal#tick` L939–974

- method `Bee#doHurtTarget` L215–243

- method `Bee.BeeGoToHiveGoal#tick` L790–818

- field `Bee.BeePollinateGoal#VALID_POLLINATION_BLOCKS` L1056–1064

- field `Bee#FLAP_DEGREES_PER_TICK` L90–90

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:19` 导入 `net.minecraft.world.entity.item.ItemEntity`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:8` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:48` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AbstractZombieModel.java:4` 导入 `net.minecraft.world.entity.monster.Monster`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:51` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ItemPickupParticle.java:11` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FogRenderer.java:20` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractHorseRenderer.java:5` 导入 `net.minecraft.world.entity.animal.horse.AbstractHorse`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/PaintingTextureManager.java:6` 导入 `net.minecraft.world.entity.decoration.PaintingVariant`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:38` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [核心容器](core.md)：`net/minecraft/core/Direction.java:23` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:41` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:65` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:34` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:18` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityPacket.java:13` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:25` 导入 `net.minecraft.world.entity.Pose`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:40` 导入 `net.minecraft.world.entity.animal.WolfVariant`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:21` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:20` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:68` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stats.java:7` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [标签](tags.md)：`net/minecraft/tags/CatVariantTags.java:5` 导入 `net.minecraft.world.entity.animal.CatVariant`

- 被引用 [工具](util.md)：`net/minecraft/util/SpawnUtil.java:7` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/Containers.java:5` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatRules.java:5` 导入 `net.minecraft.world.entity.LivingEntity`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/AbsorptionMobEffect.java:3` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/AgeableMob.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/entity/AgeableMob.java:5` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/AgeableMob.java:6` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/AgeableMob.java:9` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/AgeableMob.java:10` 导入 `net.minecraft.world.DifficultyInstance`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/AgeableMob.java:12` 导入 `net.minecraft.world.level.Level`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/AnimationState.java:4` 导入 `net.minecraft.util.Mth`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/AreaEffectCloud.java:20` 导入 `net.minecraft.resources.RegistryOps`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/AreaEffectCloud.java:24` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/AreaEffectCloud.java:25` 导入 `net.minecraft.world.item.alchemy.PotionContents`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/AreaEffectCloud.java:27` 导入 `net.minecraft.world.level.material.PushReaction`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/Display.java:5` 导入 `com.mojang.math.Transformation`

- 依赖 [命令](commands.md)：`net/minecraft/world/entity/Display.java:13` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/Display.java:14` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/entity/Display.java:19` 导入 `net.minecraft.network.chat.Component`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/Display.java:33` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/Display.java:34` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/Display.java:36` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [进度](advancements.md)：`net/minecraft/world/entity/Entity.java:32` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/Entity.java:36` 导入 `net.minecraft.core.BlockPos`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/Entity.java:52` 导入 `net.minecraft.network.protocol.Packet`

- 依赖 [服务端](server.md)：`net/minecraft/world/entity/Entity.java:61` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/Entity.java:66` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/Entity.java:69` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/Entity.java:79` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/Entity.java:82` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/Entity.java:83` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/Entity.java:111` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/EntityType.java:19` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/entity/EntityType.java:32` 导入 `net.minecraft.util.datafix.fixes.References`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/EntityType.java:165` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/entity/EntityType.java:166` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [统计](stats.md)：`net/minecraft/world/entity/LivingEntity.java:63` 导入 `net.minecraft.stats.Stats`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/LivingEntity.java:81` 导入 `net.minecraft.world.entity.ai.Brain`

- 依赖 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/Mob.java:50` 导入 `net.minecraft.world.entity.ai.goal.Goal`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/Brain.java:32` 导入 `net.minecraft.world.entity.LivingEntity`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:19` 导入 `net.minecraft.world.entity.Mob`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:6` 导入 `net.minecraft.world.entity.EntitySelector`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/entity/animal/Bee.java:78` 导入 `net.minecraft.world.level.block.entity.BeehiveBlockEntity`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/entity/animal/Fox.java:85` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/entity/animal/Sheep.java:52` 导入 `net.minecraft.world.item.crafting.CraftingInput`

- 依赖 [数据生成](data.md)：`net/minecraft/world/entity/animal/WolfVariants.java:8` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/animal/allay/Allay.java:45` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/entity/boss/enderdragon/EnderDragon.java:46` 导入 `net.minecraft.world.level.levelgen.feature.EndPodiumFeature`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/entity/npc/VillagerTrades.java:60` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/entity/npc/WanderingTraderSpawner.java:24` 导入 `net.minecraft.world.level.storage.ServerLevelData`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:59` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:29` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/entity/vehicle/AbstractMinecartContainer.java:16` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:26` 导入 `net.minecraft.world.entity.SlotAccess`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorItem.java:17` 导入 `net.minecraft.world.entity.EntitySelector`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:18` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/MobSpawnSettings.java:24` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCauldronBlock.java:10` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:28` 导入 `net.minecraft.world.entity.ExperienceOrb`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:36` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:34` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:8` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/MonsterRoomFeature.java:12` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:24` 导入 `net.minecraft.world.entity.MobCategory`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:7` 导入 `net.minecraft.world.entity.Mob`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootContext.java:14` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/EntityHitResult.java:3` 导入 `net.minecraft.world.entity.Entity`

## 排错

幽灵实体先核对跟踪范围与移除原因。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-entity Entity
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Entity
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/entity/Entity.java:131"
```

## 包覆盖

- `net.minecraft.world.entity`：58 文件

- `net.minecraft.world.entity.ambient`：3 文件

- `net.minecraft.world.entity.animal`：36 文件

- `net.minecraft.world.entity.animal.allay`：3 文件

- `net.minecraft.world.entity.animal.armadillo`：3 文件

- `net.minecraft.world.entity.animal.axolotl`：5 文件

- `net.minecraft.world.entity.animal.camel`：3 文件

- `net.minecraft.world.entity.animal.frog`：6 文件

- `net.minecraft.world.entity.animal.goat`：3 文件

- `net.minecraft.world.entity.animal.horse`：13 文件

- `net.minecraft.world.entity.animal.sniffer`：3 文件

- `net.minecraft.world.entity.boss`：2 文件

- `net.minecraft.world.entity.boss.enderdragon`：3 文件

- `net.minecraft.world.entity.boss.enderdragon.phases`：17 文件

- `net.minecraft.world.entity.boss.wither`：2 文件

- `net.minecraft.world.entity.decoration`：10 文件

- `net.minecraft.world.entity.item`：4 文件

- `net.minecraft.world.entity.monster`：42 文件

- `net.minecraft.world.entity.monster.breeze`：8 文件

- `net.minecraft.world.entity.monster.hoglin`：4 文件

- `net.minecraft.world.entity.monster.piglin`：13 文件

- `net.minecraft.world.entity.monster.warden`：6 文件

- `net.minecraft.world.entity.npc`：14 文件

- `net.minecraft.world.entity.raid`：4 文件

- `net.minecraft.world.entity.schedule`：6 文件

- `net.minecraft.world.entity.vehicle`：15 文件
