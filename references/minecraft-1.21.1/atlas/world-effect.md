# 状态效果 · 1.21.1

[全局地图](index.md)

## 工作流

从叠加判定追到周期执行与移除。

## 关键符号（归档行号）

### `net/minecraft/world/effect/MobEffectInstance.java`

- class `MobEffectInstance` L28–438

- method `MobEffectInstance#update` L129–172

- method `MobEffectInstance#tick` L214–231

- method `MobEffectInstance#toString` L262–279

- method `MobEffectInstance#equals` L286–299

- field `MobEffectInstance.Details#STREAM_CODEC` L414–430

- field `MobEffectInstance.Details#MAP_CODEC` L400–413

### `net/minecraft/world/effect/MobEffect.java`

- class `MobEffect` L38–189

- method `MobEffect#addAttributeModifiers` L151–159

- method `MobEffect#MobEffect` L52–59

- method `MobEffect#removeAttributeModifiers` L142–149

- method `MobEffect#onEffectAdded` L86–92

- field `MobEffect#CODEC` L39–39

- field `MobEffect#STREAM_CODEC` L40–40

### `net/minecraft/world/effect/MobEffects.java`

- class `MobEffects` L14–138

- method `MobEffects#register` L131–133

- method `MobEffects#bootstrap` L135–137

- field `MobEffects#DIG_SLOWDOWN` L37–46

- field `MobEffects#MOVEMENT_SPEED` L16–22

### `net/minecraft/world/effect/OozingMobEffect.java`

- class `OozingMobEffect` L17–67

- method `OozingMobEffect#onMobRemoved` L33–44

- method `OozingMobEffect#spawnSlimeOffspring` L46–53

- method `OozingMobEffect.NearbySlimes#closeTo` L59–65

- method `OozingMobEffect#OozingMobEffect` L22–25

- field `OozingMobEffect#RADIUS_TO_CHECK_SLIMES` L18–18

- field `OozingMobEffect#SLIME_SIZE` L19–19

### `net/minecraft/world/effect/MobEffectUtil.java`

- class `MobEffectUtil` L15–64

- method `MobEffectUtil#addEffectToPlayersAround` L47–63

- method `MobEffectUtil#getDigSpeedAmplification` L29–41

- method `MobEffectUtil#formatDuration` L16–23

- method `MobEffectUtil#hasDigSpeed` L25–27

### `net/minecraft/world/effect/WeavingMobEffect.java`

- class `WeavingMobEffect` L17–54

- method `WeavingMobEffect#spawnCobwebsRandomlyAround` L33–53

- method `WeavingMobEffect#onMobRemoved` L26–31

- method `WeavingMobEffect#WeavingMobEffect` L20–23

- field `WeavingMobEffect#maxCobwebs` L18–18

### `net/minecraft/world/effect/InfestedMobEffect.java`

- class `InfestedMobEffect` L16–50

- method `InfestedMobEffect#spawnSilverfish` L37–49

- method `InfestedMobEffect#onMobHurt` L27–35

- method `InfestedMobEffect#InfestedMobEffect` L20–24

- field `InfestedMobEffect#chanceToSpawn` L17–17

- field `InfestedMobEffect#spawnedCount` L18–18

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/MobEffectsPredicate.java:12` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:45` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:249` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/LocalPlayer.java:58` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/FogRenderer.java:17` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/MobEffectTextureManager.java:9` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:28` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:39` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [数据生成](data.md)：`net/minecraft/data/advancements/packs/VanillaNetherAdvancements.java:44` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:32` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundRemoveMobEffectPacket.java:10` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:20` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/EffectCommands.java:20` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerPlayer.java:97` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/effect/AbsorptionMobEffect.java:3` 导入 `net.minecraft.world.entity.LivingEntity`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/effect/BadOmenMobEffect.java:3` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/effect/BadOmenMobEffect.java:5` 导入 `net.minecraft.world.Difficulty`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/effect/HungerMobEffect.java:4` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/effect/InfestedMobEffect.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [声音](sounds.md)：`net/minecraft/world/effect/InfestedMobEffect.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [工具](util.md)：`net/minecraft/world/effect/InfestedMobEffect.java:6` 导入 `net.minecraft.util.Mth`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/effect/InfestedMobEffect.java:8` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [世界](world-level.md)：`net/minecraft/world/effect/InfestedMobEffect.java:12` 导入 `net.minecraft.world.level.Level`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/effect/InfestedMobEffect.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [基础设施](base.md)：`net/minecraft/world/effect/MobEffect.java:11` 导入 `net.minecraft.Util`

- 依赖 [核心容器](core.md)：`net/minecraft/world/effect/MobEffect.java:12` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/effect/MobEffect.java:16` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/world/effect/MobEffect.java:18` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/effect/MobEffect.java:19` 导入 `net.minecraft.network.chat.Component`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/effect/MobEffect.java:22` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/effect/MobEffect.java:29` 导入 `net.minecraft.world.entity.ai.attributes.Attribute`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/effect/MobEffectInstance.java:15` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/effect/WeavingMobEffect.java:15` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/effect/WindChargedMobEffect.java:8` 导入 `net.minecraft.world.entity.projectile.windcharge.AbstractWindCharge`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AreaEffectCloud.java:24` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/GiveGiftToHero.java:14` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:56` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/Arrow.java:10` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/food/FoodProperties.java:13` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/BeaconMenu.java:10` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/HoneyBottleItem.java:10` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/Blocks.java:19` 导入 `net.minecraft.world.effect.MobEffects`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BeaconBlockEntity.java:32` 导入 `net.minecraft.world.effect.MobEffect`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/SetStewEffectFunction.java:16` 导入 `net.minecraft.world.effect.MobEffect`

## 排错

持续时间异常检查隐藏效果链。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-effect MobEffectInstance
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref MobEffectInstance
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/effect/MobEffectInstance.java:28"
```

## 包覆盖

- `net.minecraft.world.effect`：20 文件
