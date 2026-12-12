# 抛射物 · 26.4

[全局地图](index.md)

## 工作流

从发射者追到轨迹更新与碰撞分派。

## 关键符号（归档行号）

### `net/minecraft/world/entity/projectile/Projectile.java`

- class `Projectile` L45–499

- method `Projectile#hitTargetOrDeflectSelf` L305–332

- method `Projectile#onHit` L370–387

- method `Projectile#addBubbleParticles` L204–220

- method `Projectile#spawnProjectileFromRotation` L236–251

- field `Projectile#DEFAULT_LEFT_OWNER` L46–46

- field `Projectile#DEFAULT_HAS_BEEN_SHOT` L47–47

### `net/minecraft/world/entity/projectile/arrow/AbstractArrow.java`

- class `AbstractArrow` L53–744

- method `AbstractArrow#tick` L172–270

- method `AbstractArrow#onHitEntity` L404–491

- method `AbstractArrow#AbstractArrow` L84–113

- method `AbstractArrow#stepMoveAndHit` L277–305

- field `AbstractArrow#ARROW_BASE_DAMAGE` L54–54

- field `AbstractArrow#SHAKE_TIME` L55–55

### `net/minecraft/world/entity/projectile/FishingHook.java`

- class `FishingHook` L55–576

- method `FishingHook#tick` L152–249

- method `FishingHook#catchingFish` L295–378

- method `FishingHook#retrieve` L437–483

- method `FishingHook#FishingHook` L85–110

- field `FishingHook#LOGGER` L56–56

- field `FishingHook#synchronizedRandom` L57–57

### `net/minecraft/world/entity/projectile/ShulkerBullet.java`

- class `ShulkerBullet` L36–340

- method `ShulkerBullet#selectNextMoveDirection` L102–174

- method `ShulkerBullet#tick` L189–248

- method `ShulkerBullet#onHitEntity` L276–292

- method `ShulkerBullet#addAdditionalSaveData` L66–77

- field `ShulkerBullet#SPEED` L37–37

- field `ShulkerBullet#finalTarget` L38–38

### `net/minecraft/world/entity/projectile/FireworkRocketEntity.java`

- class `FireworkRocketEntity` L38–319

- method `FireworkRocketEntity#tick` L113–188

- method `FireworkRocketEntity#dealExplosionDamage` L220–255

- method `FireworkRocketEntity#FireworkRocketEntity` L57–70

- method `FireworkRocketEntity#onHitBlock` L206–214

- field `FireworkRocketEntity#DATA_ID_FIREWORKS_ITEM` L39–41

- field `FireworkRocketEntity#DATA_ATTACHED_TO_TARGET` L42–44

### `net/minecraft/world/entity/projectile/ProjectileUtil.java`

- class `ProjectileUtil` L28–285

- method `ProjectileUtil#getManyEntityHitResult` L201–245

- method `ProjectileUtil#getEntityHitResult` L109–145

- method `ProjectileUtil#getEntityHitResult` L157–184

- method `ProjectileUtil#rotateTowardsMovement` L247–273

- field `ProjectileUtil#DEFAULT_ENTITY_HIT_RESULT_MARGIN` L29–29

### `net/minecraft/world/entity/projectile/throwableitemprojectile/ThrownEnderpearl.java`

- class `ThrownEnderpearl` L34–239

- method `ThrownEnderpearl#onHit` L86–151

- method `ThrownEnderpearl#tick` L162–190

- method `ThrownEnderpearl#teleport` L197–204

- method `ThrownEnderpearl#isAllowedToTeleportOwner` L153–159

- field `ThrownEnderpearl#ticketTimer` L35–35

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/entity/FishingHookPredicate.java:8` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientPacketListener.java:296` 导入 `net.minecraft.world.entity.projectile.hurtingprojectile.AbstractHurtingProjectile`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/LocalPlayer.java:78` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/debug/DebugRenderer.java:13` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ArrowRenderer.java:12` 导入 `net.minecraft.world.entity.projectile.arrow.AbstractArrow`

- 被引用 [核心容器](core.md)：`net/minecraft/core/dispenser/ShootProjectileDispenseBehavior.java:19` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerEntity.java:43` 导入 `net.minecraft.world.entity.projectile.arrow.AbstractArrow`

- 被引用 [服务端](server.md)：`net/minecraft/server/network/ServerGamePacketListenerImpl.java:179` 导入 `net.minecraft.world.entity.projectile.arrow.AbstractArrow`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSources.java:9` 导入 `net.minecraft.world.entity.projectile.FireworkRocketEntity`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/WindChargedMobEffect.java:9` 导入 `net.minecraft.world.entity.projectile.hurtingprojectile.windcharge.AbstractWindCharge`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:105` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:12` 导入 `net.minecraft.world.entity.projectile.FireworkRocketEntity`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RangedBowAttackGoal.java:8` 导入 `net.minecraft.world.entity.projectile.ProjectileUtil`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:86` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:3` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:4` 导入 `net.minecraft.network.syncher.SynchedEntityData`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:6` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:7` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:8` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:15` 导入 `net.minecraft.world.item.enchantment.EnchantmentHelper`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:16` 导入 `net.minecraft.world.level.Level`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:17` 导入 `net.minecraft.world.level.storage.ValueInput`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/projectile/EyeOfEnder.java:9` 导入 `net.minecraft.util.Mth`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/projectile/EyeOfEnder.java:20` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/projectile/FireworkRocketEntity.java:6` 导入 `net.minecraft.core.BlockPos`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/projectile/FireworkRocketEntity.java:7` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [进度](advancements.md)：`net/minecraft/world/entity/projectile/FishingHook.java:6` 导入 `net.minecraft.advancements.triggers.CriteriaTriggers`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/projectile/FishingHook.java:9` 导入 `net.minecraft.network.protocol.Packet`

- 依赖 [统计](stats.md)：`net/minecraft/world/entity/projectile/FishingHook.java:19` 导入 `net.minecraft.stats.Stats`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/projectile/FishingHook.java:20` 导入 `net.minecraft.tags.FluidTags`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/entity/projectile/FishingHook.java:33` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/projectile/FishingHook.java:37` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/projectile/FishingHook.java:38` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/projectile/FishingHook.java:39` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/entity/projectile/FishingHook.java:43` 导入 `net.minecraft.world.level.storage.loot.BuiltInLootTables`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/projectile/ProjectileUtil.java:10` 导入 `net.minecraft.world.InteractionHand`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/projectile/ShulkerBullet.java:17` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/projectile/arrow/AbstractArrow.java:14` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/projectile/arrow/AbstractArrow.java:33` 导入 `net.minecraft.world.entity.ai.attributes.Attributes`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArrowItem.java:6` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Explosion.java:8` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:12` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/SculkShriekerBlockEntity.java:28` 导入 `net.minecraft.world.entity.projectile.Projectile`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:37` 导入 `net.minecraft.world.entity.projectile.Projectile`

## 排错

穿透异常检查命中过滤和所有者。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-entity-projectile Projectile
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Projectile
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/entity/projectile/Projectile.java:45"
```

## 包覆盖

- `net.minecraft.world.entity.projectile`：12 文件

- `net.minecraft.world.entity.projectile.arrow`：5 文件

- `net.minecraft.world.entity.projectile.hurtingprojectile`：7 文件

- `net.minecraft.world.entity.projectile.hurtingprojectile.windcharge`：4 文件

- `net.minecraft.world.entity.projectile.throwableitemprojectile`：11 文件
