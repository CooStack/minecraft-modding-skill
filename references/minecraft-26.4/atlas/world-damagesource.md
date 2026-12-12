# 伤害 · 26.4

[全局地图](index.md)

## 工作流

从伤害类型追到直接来源和责任实体。

## 关键符号（归档行号）

### `net/minecraft/world/damagesource/DamageSource.java`

- class `DamageSource` L15–131

- method `DamageSource#getLocalizedDeathMessage` L71–86

- method `DamageSource#DamageSource` L34–41

- method `DamageSource#scalesWithDifficulty` L92–98

- method `DamageSource#getSourcePosition` L104–110

- field `DamageSource#type` L16–16

- field `DamageSource#causingEntity` L17–17

### `net/minecraft/world/damagesource/DamageSources.java`

- class `DamageSources` L17–277

- method `DamageSources#DamageSources` L45–72

- method `DamageSources#source` L74–76

- method `DamageSources#source` L78–80

- method `DamageSources#source` L82–84

- field `DamageSources#damageTypes` L18–18

- field `DamageSources#inFire` L19–19

### `net/minecraft/world/damagesource/CombatTracker.java`

- class `CombatTracker` L19–161

- method `CombatTracker#getMostSignificantFall` L108–141

- method `CombatTracker#getDeathMessage` L88–106

- method `CombatTracker#getFallMessage` L65–82

- method `CombatTracker#recordDamage` L37–50

- field `CombatTracker#INTENTIONAL_GAME_DESIGN_STYLE` L22–24

- field `CombatTracker#RESET_DAMAGE_STATUS_TIME` L20–20

### `net/minecraft/world/damagesource/DamageTypes.java`

- class `DamageTypes` L8–118

- method `DamageTypes#bootstrap` L61–117

- field `DamageTypes#IN_FIRE` L9–9

- field `DamageTypes#CAMPFIRE` L10–10

### `net/minecraft/world/damagesource/DamageType.java`

- class `DamageType` L12–41

- method `DamageType#DamageType` L26–28

- method `DamageType#DamageType` L30–32

- method `DamageType#DamageType` L34–36

- method `DamageType#DamageType` L38–40

- field `DamageType#DIRECT_CODEC` L13–22

- field `DamageType#msgId` L12–12

### `net/minecraft/world/damagesource/CombatRules.java`

- class `CombatRules` L8–37

- method `CombatRules#getDamageAfterAbsorb` L15–31

- method `CombatRules#getDamageAfterMagicAbsorb` L33–36

- field `CombatRules#MAX_ARMOR` L9–9

- field `CombatRules#ARMOR_PROTECTION_DIVIDER` L10–10

### `net/minecraft/world/damagesource/FellFromLocation.java`

- class `FellFromLocation` L10–35

- method `FellFromLocation#getCurrentFellFromLocation` L20–30

- method `FellFromLocation#languageKey` L32–34

- field `FellFromLocation#id` L10–10

- field `FellFromLocation#GENERIC` L11–11

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/DamagePredicate.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:86` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/RemotePlayer.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponents.java:24` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/Registries.java:43` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/AdvancementSubProvider.java:10` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:42` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundDamageEventPacket.java:10` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:44` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DamageCommand.java:17` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:88` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [标签](tags.md)：`net/minecraft/tags/DamageTypeTags.java:5` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugBrainDump.java:24` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/damagesource/CombatRules.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/damagesource/CombatRules.java:4` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [物品](world-item.md)：`net/minecraft/world/damagesource/CombatRules.java:5` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/damagesource/CombatTracker.java:6` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/damagesource/CombatTracker.java:7` 导入 `net.minecraft.network.chat.ClickEvent`

- 依赖 [标签](tags.md)：`net/minecraft/world/damagesource/CombatTracker.java:12` 导入 `net.minecraft.tags.DamageTypeTags`

- 依赖 [工具](util.md)：`net/minecraft/world/damagesource/CombatTracker.java:13` 导入 `net.minecraft.util.CommonLinks`

- 依赖 [声音](sounds.md)：`net/minecraft/world/damagesource/DamageEffects.java:4` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [核心容器](core.md)：`net/minecraft/world/damagesource/DamageSource.java:3` 导入 `net.minecraft.core.Holder`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/damagesource/DamageSource.java:6` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/damagesource/DamageSource.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/damagesource/DamageSource.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/damagesource/DamageSources.java:4` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/damagesource/DamageSources.java:9` 导入 `net.minecraft.world.entity.projectile.FireworkRocketEntity`

- 依赖 [世界](world-level.md)：`net/minecraft/world/damagesource/DamageSources.java:13` 导入 `net.minecraft.world.level.Explosion`

- 依赖 [网络](network.md)：`net/minecraft/world/damagesource/DamageType.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [数据生成](data.md)：`net/minecraft/world/damagesource/DamageTypes.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/damagesource/FellFromLocation.java:7` 导入 `net.minecraft.world.level.block.state.BlockState`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:9` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:19` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:12` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/PanicGoal.java:9` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/memory/MemoryModuleType.java:18` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:58` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:7` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/Item.java:49` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Explosion.java:4` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AnvilBlock.java:11` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/CreakingHeartBlockEntity.java:22` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:31` 导入 `net.minecraft.world.damagesource.FellFromLocation`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/parameters/LootContextParams.java:5` 导入 `net.minecraft.world.damagesource.DamageSource`

## 排错

归属错误检查间接来源与标签。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-damagesource DamageSource
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref DamageSource
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/damagesource/DamageSource.java:15"
```

## 包覆盖

- `net.minecraft.world.damagesource`：12 文件
