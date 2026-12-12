# 抛射物 · 1.21.1

[全局地图](index.md)

## 工作流

从发射者追到轨迹更新与碰撞分派。

## 关键符号（归档行号）

### `net/minecraft/world/entity/projectile/Projectile.java`

- class `Projectile` L31–309

- method `Projectile#onHit` L199–216

- method `Projectile#checkLeftOwner` L119–135

- method `Projectile#hitTargetOrDeflectSelf` L168–184

- method `Projectile#tick` L106–117

- field `Projectile#ownerUUID` L33–33

- field `Projectile#cachedOwner` L35–35

### `net/minecraft/world/entity/projectile/AbstractArrow.java`

- class `AbstractArrow` L52–704

- method `AbstractArrow#tick` L159–292

- method `AbstractArrow#onHitEntity` L338–431

- method `AbstractArrow#readAdditionalSaveData` L534–567

- method `AbstractArrow#AbstractArrow` L79–110

- field `AbstractArrow#ARROW_BASE_DAMAGE` L53–53

- field `AbstractArrow#ID_FLAGS` L54–54

### `net/minecraft/world/entity/projectile/FishingHook.java`

- class `FishingHook` L49–578

- method `FishingHook#tick` L139–238

- method `FishingHook#catchingFish` L282–381

- method `FishingHook#retrieve` L440–487

- method `FishingHook#calculateOpenWater` L383–407

- field `FishingHook#LOGGER` L50–50

- field `FishingHook#syncronizedRandom` L51–51

### `net/minecraft/world/entity/projectile/ShulkerBullet.java`

- class `ShulkerBullet` L34–338

- method `ShulkerBullet#selectNextMoveDirection` L113–185

- method `ShulkerBullet#tick` L200–255

- method `ShulkerBullet#onHitEntity` L278–294

- method `ShulkerBullet#addAdditionalSaveData` L68–82

- field `ShulkerBullet#SPEED` L35–35

- field `ShulkerBullet#finalTarget` L37–37

### `net/minecraft/world/entity/projectile/FireworkRocketEntity.java`

- class `FireworkRocketEntity` L33–320

- method `FireworkRocketEntity#tick` L104–178

- method `FireworkRocketEntity#dealExplosionDamage` L210–245

- method `FireworkRocketEntity#readAdditionalSaveData` L275–292

- method `FireworkRocketEntity#FireworkRocketEntity` L50–63

- field `FireworkRocketEntity#DATA_ID_FIREWORKS_ITEM` L34–36

- field `FireworkRocketEntity#DATA_ATTACHED_TO_TARGET` L37–39

### `net/minecraft/world/entity/projectile/ThrownTrident.java`

- class `ThrownTrident` L27–215

- method `ThrownTrident#tick` L57–90

- method `ThrownTrident#onHitEntity` L108–135

- method `ThrownTrident#hitBlockEnchantmentEffects` L138–150

- method `ThrownTrident#tickDespawn` L199–204

- field `ThrownTrident#ID_LOYALTY` L28–28

- field `ThrownTrident#ID_FOIL` L29–29

### `net/minecraft/world/entity/projectile/AbstractHurtingProjectile.java`

- class `AbstractHurtingProjectile` L21–202

- method `AbstractHurtingProjectile#tick` L72–113

- method `AbstractHurtingProjectile#getAddEntityPacket` L162–179

- method `AbstractHurtingProjectile#shouldRenderAtSqrDistance` L57–65

- method `AbstractHurtingProjectile#AbstractHurtingProjectile` L37–44

- field `AbstractHurtingProjectile#INITAL_ACCELERATION_POWER` L22–22

- field `AbstractHurtingProjectile#DEFLECTION_SCALE` L23–23

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/FishingHookPredicate.java:11` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/WindChargeModel.java:11` 导入 `net.minecraft.world.entity.projectile.windcharge.AbstractWindCharge`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:269` 导入 `net.minecraft.world.entity.projectile.AbstractHurtingProjectile`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:65` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ArrowRenderer.java:10` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 被引用 [核心容器](core.md)：`net/minecraft/core/dispenser/ProjectileDispenseBehavior.java:5` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerEntity.java:38` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:150` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSources.java:11` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/WindChargedMobEffect.java:8` 导入 `net.minecraft.world.entity.projectile.windcharge.AbstractWindCharge`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:83` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:13` 导入 `net.minecraft.world.entity.projectile.FireworkRocketEntity`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RangedBowAttackGoal.java:8` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:79` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 依赖 [进度](advancements.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:8` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:9` 导入 `net.minecraft.core.BlockPos`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:10` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:11` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:12` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:14` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:16` 导入 `net.minecraft.network.protocol.game.ClientboundGameEventPacket`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:17` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:20` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:21` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:23` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:25` 导入 `net.minecraft.tags.EntityTypeTags`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:26` 导入 `net.minecraft.util.Mth`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:28` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:29` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:35` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:36` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:37` 导入 `net.minecraft.world.item.Item`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:41` 导入 `net.minecraft.world.level.ClipContext`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:43` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:44` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:45` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/projectile/Arrow.java:10` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [统计](stats.md)：`net/minecraft/world/entity/projectile/FishingHook.java:21` 导入 `net.minecraft.stats.Stats`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/projectile/FishingHook.java:37` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/entity/projectile/FishingHook.java:38` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/projectile/ProjectileUtil.java:7` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/projectile/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArrowItem.java:7` 导入 `net.minecraft.world.entity.projectile.AbstractArrow`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Explosion.java:31` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:13` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/SculkShriekerBlockEntity.java:33` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:39` 导入 `net.minecraft.world.entity.projectile.Projectile`

## 排错

穿透异常检查命中过滤和所有者。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-entity-projectile Projectile
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Projectile
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/entity/projectile/Projectile.java:31"
```

## 包覆盖

- `net.minecraft.world.entity.projectile`：28 文件

- `net.minecraft.world.entity.projectile.windcharge`：3 文件
