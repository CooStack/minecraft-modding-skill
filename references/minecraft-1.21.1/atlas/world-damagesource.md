# 伤害 · 1.21.1

[全局地图](index.md)

## 工作流

从伤害类型追到直接来源和责任实体。

## 关键符号（归档行号）

### `net/minecraft/world/damagesource/DamageSource.java`

- class `DamageSource` L15–141

- method `DamageSource#getLocalizedDeathMessage` L75–90

- method `DamageSource#scalesWithDifficulty` L96–102

- method `DamageSource#isCreativePlayer` L104–110

- method `DamageSource#getSourcePosition` L113–119

- field `DamageSource#type` L16–16

- field `DamageSource#causingEntity` L18–18

### `net/minecraft/world/damagesource/DamageSources.java`

- class `DamageSources` L18–268

- method `DamageSources#DamageSources` L45–71

- method `DamageSources#source` L73–75

- method `DamageSources#source` L77–79

- method `DamageSources#source` L81–83

- field `DamageSources#damageTypes` L19–19

- field `DamageSources#inFire` L20–20

### `net/minecraft/world/damagesource/CombatTracker.java`

- class `CombatTracker` L18–160

- method `CombatTracker#getMostSignificantFall` L107–140

- method `CombatTracker#getDeathMessage` L86–104

- method `CombatTracker#getFallMessage` L62–79

- method `CombatTracker#recordDamage` L36–49

- field `CombatTracker#INTENTIONAL_GAME_DESIGN_STYLE` L21–23

- field `CombatTracker#RESET_DAMAGE_STATUS_TIME` L19–19

### `net/minecraft/world/damagesource/DamageTypes.java`

- class `DamageTypes` L8–110

- method `DamageTypes#bootstrap` L57–109

- field `DamageTypes#IN_FIRE` L9–9

- field `DamageTypes#CAMPFIRE` L10–10

### `net/minecraft/world/damagesource/FallLocation.java`

- class `FallLocation` L11–49

- method `FallLocation#blockToFallLocation` L21–33

- method `FallLocation#getCurrentFallLocation` L36–44

- method `FallLocation#languageKey` L46–48

- field `FallLocation#id` L11–11

- field `FallLocation#GENERIC` L12–12

### `net/minecraft/world/damagesource/DamageType.java`

- class `DamageType` L13–42

- method `DamageType#DamageType` L27–29

- method `DamageType#DamageType` L31–33

- method `DamageType#DamageType` L35–37

- method `DamageType#DamageType` L39–41

- field `DamageType#DIRECT_CODEC` L14–23

- field `DamageType#msgId` L13–13

### `net/minecraft/world/damagesource/CombatRules.java`

- class `CombatRules` L9–36

- method `CombatRules#getDamageAfterAbsorb` L16–30

- method `CombatRules#getDamageAfterMagicAbsorb` L32–35

- field `CombatRules#MAX_ARMOR` L10–10

- field `CombatRules#ARMOR_PROTECTION_DIVIDER` L11–11

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/DamagePredicate.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/LocalPlayer.java:57` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/Registries.java:20` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/registries/VanillaRegistries.java:26` 导入 `net.minecraft.world.damagesource.DamageTypes`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundDamageEventPacket.java:10` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:39` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DamageCommand.java:16` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:85` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [标签](tags.md)：`net/minecraft/tags/DamageTypeTags.java:5` 导入 `net.minecraft.world.damagesource.DamageType`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/damagesource/CombatRules.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [工具](util.md)：`net/minecraft/world/damagesource/CombatRules.java:4` 导入 `net.minecraft.util.Mth`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/damagesource/CombatRules.java:5` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [物品](world-item.md)：`net/minecraft/world/damagesource/CombatRules.java:6` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/damagesource/CombatTracker.java:7` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/damagesource/CombatTracker.java:8` 导入 `net.minecraft.network.chat.ClickEvent`

- 依赖 [标签](tags.md)：`net/minecraft/world/damagesource/CombatTracker.java:13` 导入 `net.minecraft.tags.DamageTypeTags`

- 依赖 [声音](sounds.md)：`net/minecraft/world/damagesource/DamageEffects.java:4` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [核心容器](core.md)：`net/minecraft/world/damagesource/DamageSource.java:4` 导入 `net.minecraft.core.Holder`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/damagesource/DamageSource.java:7` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/damagesource/DamageSource.java:11` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/damagesource/DamageSource.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/damagesource/DamageSources.java:6` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/damagesource/DamageSources.java:11` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 依赖 [世界](world-level.md)：`net/minecraft/world/damagesource/DamageSources.java:15` 导入 `net.minecraft.world.level.Explosion`

- 依赖 [网络](network.md)：`net/minecraft/world/damagesource/DamageType.java:8` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [数据生成](data.md)：`net/minecraft/world/damagesource/DamageTypes.java:4` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/damagesource/FallLocation.java:8` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/damagesource/FallLocation.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [基础设施](base.md)：`net/minecraft/world/damagesource/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:79` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/AnimalPanic.java:14` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/PanicGoal.java:10` 导入 `net.minecraft.world.damagesource.DamageType`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/memory/MemoryModuleType.java:16` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:55` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:28` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/Item.java:30` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Explosion.java:23` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AnvilBlock.java:12` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/SculkCatalystBlockEntity.java:17` 导入 `net.minecraft.world.damagesource.DamageSource`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/parameters/LootContextParams.java:4` 导入 `net.minecraft.world.damagesource.DamageSource`

## 排错

归属错误检查间接来源与标签。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-damagesource DamageSource
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref DamageSource
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/damagesource/DamageSource.java:15"
```

## 包覆盖

- `net.minecraft.world.damagesource`：12 文件
