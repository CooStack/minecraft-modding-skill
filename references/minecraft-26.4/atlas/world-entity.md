# 实体 · 26.4

[全局地图](index.md)

## 工作流

从类型构造追到加入世界、刻更新和移除。

## 关键符号（归档行号）

### `net/minecraft/world/entity/Entity.java`

- class `Entity` L165–4353

- method `Entity#move` L727–806

- method `Entity#saveWithoutId` L2132–2208

- method `Entity#checkInsideBlocks` L1339–1414

- method `Entity#interact` L2342–2416

- field `Entity#DATA_CUSTOM_NAME` L266–268

- field `Entity#LOGGER` L175–175

### `net/minecraft/world/entity/LivingEntity.java`

- class `LivingEntity` L147–4170

- method `LivingEntity#aiStep` L3054–3173

- method `LivingEntity#hurtServer` L1187–1302

- method `LivingEntity#tick` L2772–2887

- method `LivingEntity#baseTick` L404–501

- field `LivingEntity#PLAYER_NOT_WEARING_DISGUISE_ITEM` L215–222

- field `LivingEntity#SPEED_MODIFIER_SPRINTING` L160–162

### `net/minecraft/world/entity/animal/fox/Fox.java`

- class `Fox` L107–1531

- method `Fox#registerGoals` L170–207

- method `Fox#tick` L553–589

- method `Fox.FoxBreedGoal#breed` L869–905

- method `Fox#aiStep` L210–245

- field `Fox#BABY_DIMENSIONS` L131–135

- field `Fox.FoxBehaviorGoal#alertableTargeting` L839–842

### `net/minecraft/world/entity/Mob.java`

- class `Mob` L101–1513

- method `Mob#getEquipmentForSlot` L1008–1069

- method `Mob#serverAiStep` L729–770

- method `Mob#populateDefaultEquipmentSlots` L978–1006

- method `Mob#equipItemIfPossible` L548–575

- field `Mob#EQUIPMENT_POPULATION_ORDER` L108–110

- field `Mob#DATA_MOB_FLAGS_ID` L102–102

### `net/minecraft/world/entity/animal/bee/Bee.java`

- class `Bee` L97–1346

- method `Bee.BeePollinateGoal#tick` L1168–1215

- method `Bee.BeeGrowCropGoal#tick` L959–997

- method `Bee.BeeGoToHiveGoal#tick` L818–846

- method `Bee#doHurtTarget` L225–250

- field `Bee#FLAP_DEGREES_PER_TICK` L98–98

- field `Bee#TICKS_PER_FLAP` L99–99

### `net/minecraft/world/entity/EntityTypes.java`

- class `EntityTypes` L149–1232

- method `EntityTypes#boatFactory` L1213–1215

- method `EntityTypes#chestBoatFactory` L1217–1219

- method `EntityTypes#raftFactory` L1221–1223

- method `EntityTypes#chestRaftFactory` L1225–1227

- field `EntityTypes#PLAYER` L1189–1200

- field `EntityTypes#GHAST` L500–510

### `net/minecraft/world/entity/animal/panda/Panda.java`

- class `Panda` L75–1134

- method `Panda#tick` L337–390

- method `Panda#mobInteract` L612–660

- method `Panda#handleEating` L396–421

- method `Panda#setGeneFromParents` L563–587

- field `Panda#BABY_DIMENSIONS` L83–87

- field `Panda#UNHAPPY_COUNTER` L76–76

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:24` 导入 `net.minecraft.world.entity.item.ItemEntity`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:16` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiGraphicsExtractor.java:69` 导入 `net.minecraft.world.entity.LivingEntity`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AnimationUtils.java:6` 导入 `net.minecraft.world.entity.HumanoidArm`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientDebugSubscriber.java:20` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ItemPickupParticle.java:5` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FirstPersonHandsAndItemsRenderer.java:19` 导入 `net.minecraft.world.entity.HumanoidArm`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:12` 导入 `net.minecraft.world.entity.vehicle.boat.AbstractBoat`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/sounds/BeeAggressiveSoundInstance.java:5` 导入 `net.minecraft.world.entity.animal.bee.Bee`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:29` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [核心容器](core.md)：`net/minecraft/core/Direction.java:22` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:26` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:66` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaAdventureAdvancements.java:79` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestEntityBuilder.java:7` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatType.java:16` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundAddEntityPacket.java:13` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:21` 导入 `net.minecraft.world.entity.EntityReference`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:45` 导入 `net.minecraft.world.entity.SulfurCubeArchetype`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:22` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/AttributeCommand.java:25` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:76` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/SoundEvents.java:14` 导入 `net.minecraft.world.entity.animal.chicken.ChickenSoundVariant`

- 被引用 [统计](stats.md)：`net/minecraft/stats/Stats.java:7` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [标签](tags.md)：`net/minecraft/tags/EntityTypeTags.java:5` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [工具](util.md)：`net/minecraft/util/SpawnUtil.java:8` 导入 `net.minecraft.world.entity.EntitySpawnReason`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/CompoundContainer.java:3` 导入 `net.minecraft.world.entity.ContainerUser`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/CombatRules.java:4` 导入 `net.minecraft.world.entity.LivingEntity`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/AbsorptionMobEffect.java:4` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/AbstractInterpolationHandler.java:3` 导入 `net.minecraft.core.PositionAndRotation`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/AbstractInterpolationHandler.java:4` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/AgeableMob.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/AgeableMob.java:7` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/AgeableMob.java:10` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/AgeableMob.java:11` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/AgeableMob.java:13` 导入 `net.minecraft.tags.EntityTypeTags`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/AgeableMob.java:14` 导入 `net.minecraft.world.DifficultyInstance`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/AgeableMob.java:17` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/AgeableMob.java:19` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/AgeableMob.java:21` 导入 `net.minecraft.world.level.Level`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/entity/AgeableMob.java:23` 导入 `net.minecraft.world.level.storage.ValueInput`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/AreaEffectCloud.java:7` 导入 `net.minecraft.core.component.DataComponentGetter`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/AreaEffectCloud.java:17` 导入 `net.minecraft.util.ARGB`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/AreaEffectCloud.java:19` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/AreaEffectCloud.java:20` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/AreaEffectCloud.java:23` 导入 `net.minecraft.world.level.material.PushReaction`

- 依赖 [进度](advancements.md)：`net/minecraft/world/entity/Bucketable.java:4` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/entity/Bucketable.java:6` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/entity/ContainerUser.java:4` 导入 `net.minecraft.world.level.block.entity.ContainerOpenersCounter`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/ConversionTracker.java:8` 导入 `net.minecraft.world.level.block.LevelEvent`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ConversionType.java:7` 导入 `net.minecraft.world.entity.ai.Brain`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/Display.java:4` 导入 `com.mojang.math.Transformation`

- 依赖 [命令](commands.md)：`net/minecraft/world/entity/Display.java:10` 导入 `net.minecraft.commands.CommandSourceStack`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/entity/Display.java:11` 导入 `net.minecraft.network.chat.Component`

- 依赖 [服务端](server.md)：`net/minecraft/world/entity/Display.java:19` 导入 `net.minecraft.server.permissions.LevelBasedPermissionSet`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/Display.java:31` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/Entity.java:64` 导入 `net.minecraft.network.protocol.Packet`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/Entity.java:73` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/Entity.java:105` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/entity/Entity.java:132` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/entity/Entity.java:143` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/entity/EntityFluidInteraction.java:16` 导入 `net.minecraft.world.level.chunk.ChunkAccess`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/EntityType.java:11` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/entity/EntityType.java:28` 导入 `net.minecraft.util.datafix.fixes.References`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/world/entity/EntityType.java:43` 导入 `net.minecraft.world.level.pathfinder.NodeEvaluator`

- 依赖 [统计](stats.md)：`net/minecraft/world/entity/LivingEntity.java:59` 导入 `net.minecraft.stats.Stats`

- 依赖 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/Mob.java:56` 导入 `net.minecraft.world.entity.ai.goal.Goal`

- 依赖 [数据生成](data.md)：`net/minecraft/world/entity/SulfurCubeArchetypes.java:12` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/entity/SulfurCubeArchetypes.java:34` 导入 `net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/ActivityData.java:10` 导入 `net.minecraft.world.entity.LivingEntity`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AcquirePoi.java:17` 导入 `net.minecraft.world.entity.Mob`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/AvoidEntityGoal.java:5` 导入 `net.minecraft.world.entity.EntitySelector`

- 依赖 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/animal/allay/Allay.java:43` 导入 `net.minecraft.world.entity.ai.behavior.BehaviorUtils`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/entity/animal/chicken/ChickenVariants.java:15` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/entity/animal/equine/AbstractHorse.java:66` 导入 `net.minecraft.world.inventory.AbstractMountInventoryMenu`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/entity/animal/feline/CatVariants.java:16` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:23` 导入 `net.minecraft.world.entity.EntityEquipment`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:8` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:26` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorStandItem.java:10` 导入 `net.minecraft.world.entity.EntitySpawnReason`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:14` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/MobSpawnSettings.java:21` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:16` 导入 `net.minecraft.world.entity.EntityType`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:22` 导入 `net.minecraft.world.entity.ExperienceOrb`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:32` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:34` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/DebugLevelSource.java:19` 导入 `net.minecraft.world.entity.AgeableMob`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/EndSpikeFeature.java:20` 导入 `net.minecraft.world.entity.EntitySpawnReason`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:26` 导入 `net.minecraft.world.entity.MobCategory`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:16` 导入 `net.minecraft.world.entity.Entity`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/AmphibiousNodeEvaluator.java:6` 导入 `net.minecraft.world.entity.Mob`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/ContainerComponentManipulator.java:7` 导入 `net.minecraft.world.entity.SlotAccess`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/EntityHitResult.java:3` 导入 `net.minecraft.world.entity.Entity`

## 排错

幽灵实体先核对跟踪范围与移除原因。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-entity Entity
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Entity
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/entity/Entity.java:165"
```

## 包覆盖

- `net.minecraft.world.entity`：86 文件

- `net.minecraft.world.entity.ambient`：3 文件

- `net.minecraft.world.entity.animal`：5 文件

- `net.minecraft.world.entity.animal.allay`：3 文件

- `net.minecraft.world.entity.animal.armadillo`：3 文件

- `net.minecraft.world.entity.animal.axolotl`：5 文件

- `net.minecraft.world.entity.animal.bee`：2 文件

- `net.minecraft.world.entity.animal.camel`：4 文件

- `net.minecraft.world.entity.animal.chicken`：6 文件

- `net.minecraft.world.entity.animal.cow`：8 文件

- `net.minecraft.world.entity.animal.dolphin`：2 文件

- `net.minecraft.world.entity.animal.equine`：13 文件

- `net.minecraft.world.entity.animal.feline`：7 文件

- `net.minecraft.world.entity.animal.fish`：8 文件

- `net.minecraft.world.entity.animal.fox`：2 文件

- `net.minecraft.world.entity.animal.frog`：8 文件

- `net.minecraft.world.entity.animal.goat`：3 文件

- `net.minecraft.world.entity.animal.golem`：9 文件

- `net.minecraft.world.entity.animal.happyghast`：3 文件

- `net.minecraft.world.entity.animal.nautilus`：8 文件

- `net.minecraft.world.entity.animal.panda`：2 文件

- `net.minecraft.world.entity.animal.parrot`：3 文件

- `net.minecraft.world.entity.animal.pig`：6 文件

- `net.minecraft.world.entity.animal.polarbear`：2 文件

- `net.minecraft.world.entity.animal.rabbit`：2 文件

- `net.minecraft.world.entity.animal.sheep`：3 文件

- `net.minecraft.world.entity.animal.sniffer`：3 文件

- `net.minecraft.world.entity.animal.squid`：3 文件

- `net.minecraft.world.entity.animal.turtle`：2 文件

- `net.minecraft.world.entity.animal.wolf`：6 文件

- `net.minecraft.world.entity.boss.enderdragon`：5 文件

- `net.minecraft.world.entity.boss.enderdragon.phases`：17 文件

- `net.minecraft.world.entity.boss.wither`：2 文件

- `net.minecraft.world.entity.decoration`：9 文件

- `net.minecraft.world.entity.decoration.painting`：4 文件

- `net.minecraft.world.entity.item`：4 文件

- `net.minecraft.world.entity.monster`：22 文件

- `net.minecraft.world.entity.monster.breeze`：8 文件

- `net.minecraft.world.entity.monster.creaking`：3 文件

- `net.minecraft.world.entity.monster.cubemob`：5 文件

- `net.minecraft.world.entity.monster.hoglin`：4 文件

- `net.minecraft.world.entity.monster.illager`：7 文件

- `net.minecraft.world.entity.monster.piglin`：13 文件

- `net.minecraft.world.entity.monster.skeleton`：7 文件

- `net.minecraft.world.entity.monster.spider`：3 文件

- `net.minecraft.world.entity.monster.warden`：6 文件

- `net.minecraft.world.entity.monster.zombie`：8 文件

- `net.minecraft.world.entity.npc`：5 文件

- `net.minecraft.world.entity.npc.villager`：7 文件

- `net.minecraft.world.entity.npc.wanderingtrader`：3 文件

- `net.minecraft.world.entity.raid`：4 文件

- `net.minecraft.world.entity.schedule`：2 文件

- `net.minecraft.world.entity.variant`：11 文件

- `net.minecraft.world.entity.vehicle`：4 文件

- `net.minecraft.world.entity.vehicle.boat`：7 文件

- `net.minecraft.world.entity.vehicle.minecart`：13 文件
