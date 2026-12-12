# 粒子 · 1.21.1

[全局地图](index.md)

## 工作流

从提供者选择追到更新队列和渲染。

## 关键符号（归档行号）

### `net/minecraft/client/particle/ParticleEngine.java`

- class `ParticleEngine` L71–607

- method `ParticleEngine#registerProviders` L102–217

- method `ParticleEngine#reload` L246–318

- method `ParticleEngine#destroy` L486–527

- method `ParticleEngine#crack` L529–566

- field `ParticleEngine#RENDER_ORDER` L76–82

- field `ParticleEngine#LOGGER` L72–72

### `net/minecraft/client/particle/DripParticle.java`

- class `DripParticle` L19–479

- method `DripParticle#tick` L45–67

- method `DripParticle#createObsidianTearHangParticle` L302–320

- method `DripParticle#createHoneyHangParticle` L151–168

- method `DripParticle#createObsidianTearFallParticle` L322–339

- field `DripParticle#type` L20–20

- field `DripParticle#isGlowing` L21–21

### `net/minecraft/client/particle/FireworkParticles.java`

- class `FireworkParticles` L23–386

- method `FireworkParticles.Starter#tick` L220–288

- method `FireworkParticles.Starter#createParticleShape` L339–372

- method `FireworkParticles.Starter#Starter` L187–217

- method `FireworkParticles.Starter#createParticle` L295–316

- field `FireworkParticles.Starter#STAR_PARTICLE_COORDS` L174–181

- field `FireworkParticles.Starter#CREEPER_PARTICLE_COORDS` L171–173

### `net/minecraft/client/particle/Particle.java`

- class `Particle` L20–265

- method `Particle#move` L186–218

- method `Particle#tick` L111–133

- method `Particle#toString` L140–158

- method `Particle#Particle` L63–73

- field `Particle#INITIAL_AABB` L21–21

- field `Particle#MAXIMUM_COLLISION_VELOCITY_SQUARED` L22–22

### `net/minecraft/client/particle/GlowParticle.java`

- class `GlowParticle` L11–218

- method `GlowParticle.GlowSquidProvider#createParticle` L90–124

- method `GlowParticle.ScrapeProvider#createParticle` L136–158

- method `GlowParticle.ElectricSparkProvider#createParticle` L62–79

- method `GlowParticle.WaxOffProvider#createParticle` L170–187

- field `GlowParticle#RANDOM` L12–12

- field `GlowParticle#sprites` L13–13

### `net/minecraft/client/particle/FlyTowardsPositionParticle.java`

- class `FlyTowardsPositionParticle` L11–194

- method `FlyTowardsPositionParticle#FlyTowardsPositionParticle` L24–58

- method `FlyTowardsPositionParticle#getLightColor` L72–89

- method `FlyTowardsPositionParticle#tick` L92–108

- method `FlyTowardsPositionParticle.VaultConnectionProvider#createParticle` L176–192

- field `FlyTowardsPositionParticle#xStart` L12–12

- field `FlyTowardsPositionParticle#yStart` L13–13

### `net/minecraft/client/particle/SuspendedTownParticle.java`

- class `SuspendedTownParticle` L9–176

- method `SuspendedTownParticle.DolphinSpeedProvider#createParticle` L84–100

- method `SuspendedTownParticle.ComposterFillProvider#createParticle` L58–73

- method `SuspendedTownParticle.EggCrackProvider#createParticle` L111–125

- method `SuspendedTownParticle.HappyVillagerProvider#createParticle` L136–150

- field `SuspendedTownParticle.ComposterFillProvider#sprite` L52–52

- field `SuspendedTownParticle.DolphinSpeedProvider#sprite` L78–78

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:125` 导入 `net.minecraft.client.particle.ParticleEngine`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:23` 导入 `net.minecraft.client.particle.FireworkParticles`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/particle/AshParticle.java:3` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/particle/AshParticle.java:4` 导入 `net.minecraft.core.particles.SimpleParticleType`

- 依赖 [工具](util.md)：`net/minecraft/client/particle/BaseAshSmokeParticle.java:4` 导入 `net.minecraft.util.Mth`

- 依赖 [客户端](client.md)：`net/minecraft/client/particle/BlockMarker.java:3` 导入 `net.minecraft.client.Minecraft`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/particle/BlockMarker.java:6` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [物品](world-item.md)：`net/minecraft/client/particle/BreakingItemParticle.java:7` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [核心容器](core.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:4` 导入 `net.minecraft.core.BlockPos`

- 依赖 [标签](tags.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:6` 导入 `net.minecraft.tags.FluidTags`

- 依赖 [声音](sounds.md)：`net/minecraft/client/particle/DripParticle.java:8` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/particle/DripParticle.java:12` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/particle/DustColorTransitionParticle.java:3` 导入 `com.mojang.blaze3d.vertex.VertexConsumer`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/particle/FallingDustParticle.java:9` 导入 `net.minecraft.world.level.block.FallingBlock`

- 依赖 [基础设施](base.md)：`net/minecraft/client/particle/FireworkParticles.java:6` 导入 `net.minecraft.Util`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/particle/ItemPickupParticle.java:7` 导入 `net.minecraft.client.renderer.MultiBufferSource`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/particle/ItemPickupParticle.java:9` 导入 `net.minecraft.client.renderer.entity.EntityRenderDispatcher`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/particle/ItemPickupParticle.java:11` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/particle/ItemPickupParticle.java:13` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [模型](client-model.md)：`net/minecraft/client/particle/MobAppearanceParticle.java:8` 导入 `net.minecraft.client.model.GuardianModel`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/particle/MobAppearanceParticle.java:15` 导入 `net.minecraft.client.renderer.texture.OverlayTexture`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/particle/ParticleDescription.java:9` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/particle/ParticleEngine.java:51` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/particle/ParticleEngine.java:54` 导入 `net.minecraft.server.packs.resources.PreparableReloadListener`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/particle/PlayerCloudParticle.java:6` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [世界](world-level.md)：`net/minecraft/client/particle/VibrationSignalParticle.java:9` 导入 `net.minecraft.world.level.gameevent.PositionSource`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:54` 导入 `net.minecraft.client.particle.Particle`

## 排错

批次缺失检查类型分组与粒子寿命。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic client-particle ParticleEngine
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ParticleEngine
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/client/particle/ParticleEngine.java:71"
```

## 包覆盖

- `net.minecraft.client.particle`：73 文件
