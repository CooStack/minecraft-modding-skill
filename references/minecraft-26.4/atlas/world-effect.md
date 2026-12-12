# 状态效果 · 26.4

[全局地图](index.md)

## 工作流

从叠加判定追到周期执行与移除。

## 关键符号（归档行号）

### `net/minecraft/world/effect/MobEffectInstance.java`

- class `MobEffectInstance` L25–459

- method `MobEffectInstance#update` L132–175

- method `MobEffectInstance#tickServer` L223–240

- method `MobEffectInstance#toString` L290–307

- method `MobEffectInstance#MobEffectInstance` L70–86

- field `MobEffectInstance.Details#STREAM_CODEC` L430–446

- field `MobEffectInstance.Details#MAP_CODEC` L416–429

### `net/minecraft/world/effect/MobEffect.java`

- class `MobEffect` L39–209

- method `MobEffect#addAttributeModifiers` L171–179

- method `MobEffect#MobEffect` L54–61

- method `MobEffect#removeAttributeModifiers` L162–169

- method `MobEffect#onEffectAdded` L98–104

- field `MobEffect#CODEC` L40–40

- field `MobEffect#STREAM_CODEC` L41–41

### `net/minecraft/world/effect/MobEffects.java`

- class `MobEffects` L14–140

- method `MobEffects#register` L137–139

- field `MobEffects#INVISIBILITY` L63–72

- field `MobEffects#SPEED` L16–22

### `net/minecraft/world/effect/MobEffectUtil.java`

- class `MobEffectUtil` L15–73

- method `MobEffectUtil#addEffectToPlayersAround` L51–72

- method `MobEffectUtil#getDigSpeedAmplification` L29–41

- method `MobEffectUtil#formatDuration` L16–23

- method `MobEffectUtil#hasDigSpeed` L25–27

### `net/minecraft/world/effect/OozingMobEffect.java`

- class `OozingMobEffect` L18–72

- method `OozingMobEffect#onMobRemoved` L39–49

- method `OozingMobEffect#numberOfSlimesToSpawn` L29–36

- method `OozingMobEffect#spawnSlimeOffspring` L51–58

- method `OozingMobEffect.NearbySlimes#closeTo` L64–70

- field `OozingMobEffect#RADIUS_TO_CHECK_SLIMES` L19–19

- field `OozingMobEffect#SLIME_SIZE` L20–20

### `net/minecraft/world/effect/MobEffectIds.java`

- class `MobEffectIds` L7–53

- method `MobEffectIds#createKey` L50–52

- field `MobEffectIds#SPEED` L8–8

- field `MobEffectIds#SLOWNESS` L9–9

### `net/minecraft/world/effect/WeavingMobEffect.java`

- class `WeavingMobEffect` L17–53

- method `WeavingMobEffect#spawnCobwebsRandomlyAround` L32–52

- method `WeavingMobEffect#onMobRemoved` L26–30

- method `WeavingMobEffect#WeavingMobEffect` L20–23

- field `WeavingMobEffect#maxCobwebs` L18–18

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/MobEffectsPredicate.java:15` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [客户端](client.md)：`net/minecraft/client/Camera.java:15` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:56` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:269` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:76` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/predicates/PotionsPredicate.java:18` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:64` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:42` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:43` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundRemoveMobEffectPacket.java:9` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:21` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/EffectCommands.java:25` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:125` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/effect/AbsorptionMobEffect.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/effect/AbsorptionMobEffect.java:4` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/effect/BadOmenMobEffect.java:5` 导入 `net.minecraft.world.Difficulty`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/effect/FreezingMobEffect.java:3` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/effect/HungerMobEffect.java:5` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [声音](sounds.md)：`net/minecraft/world/effect/InfestedMobEffect.java:6` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [工具](util.md)：`net/minecraft/world/effect/InfestedMobEffect.java:7` 导入 `net.minecraft.util.Mth`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/effect/InfestedMobEffect.java:9` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/effect/InfestedMobEffect.java:14` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [核心容器](core.md)：`net/minecraft/world/effect/MobEffect.java:10` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/effect/MobEffect.java:14` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/world/effect/MobEffect.java:16` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/effect/MobEffect.java:17` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/effect/MobEffect.java:20` 导入 `net.minecraft.resources.Identifier`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/effect/MobEffect.java:29` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [基础设施](base.md)：`net/minecraft/world/effect/MobEffectCategory.java:3` 导入 `net.minecraft.ChatFormatting`

- 依赖 [世界](world-level.md)：`net/minecraft/world/effect/OozingMobEffect.java:15` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/effect/WeavingMobEffect.java:14` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/effect/WindChargedMobEffect.java:9` 导入 `net.minecraft.world.entity.projectile.hurtingprojectile.windcharge.AbstractWindCharge`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:20` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/ChargeAttack.java:10` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:59` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/ShulkerBullet.java:17` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/BeaconMenu.java:10` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/alchemy/Potion.java:11` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/Blocks.java:26` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:31` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SetStewEffectFunction.java:15` 导入 `net.minecraft.world.effect.MobEffect`

## 排错

持续时间异常检查隐藏效果链。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-effect MobEffectInstance
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref MobEffectInstance
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/effect/MobEffectInstance.java:25"
```

## 包覆盖

- `net.minecraft.world.effect`：22 文件
