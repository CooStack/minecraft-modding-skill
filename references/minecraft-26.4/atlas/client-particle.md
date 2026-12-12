# 粒子 · 26.4

[全局地图](index.md)

## 工作流

从提供者选择追到更新队列和渲染。

## 关键符号（归档行号）

### `net/minecraft/client/particle/ParticleEngine.java`

- class `ParticleEngine` L23–167

- method `ParticleEngine#tick` L79–106

- method `ParticleEngine#countParticles` L137–151

- method `ParticleEngine#createParticle` L48–58

- method `ParticleEngine#add` L67–77

- field `ParticleEngine#RENDER_ORDER` L24–26

- field `ParticleEngine#level` L27–27

### `net/minecraft/client/particle/DripParticle.java`

- class `DripParticle` L19–664

- method `DripParticle#tick` L45–67

- method `DripParticle.ObsidianTearHangProvider#createParticle` L543–562

- method `DripParticle.HoneyHangProvider#createParticle` L360–378

- method `DripParticle.ObsidianTearFallProvider#createParticle` L515–533

- field `DripParticle#type` L20–20

- field `DripParticle#isGlowing` L21–21

### `net/minecraft/client/particle/FireworkParticles.java`

- class `FireworkParticles` L21–390

- method `FireworkParticles.Starter#tick` L217–284

- method `FireworkParticles.Starter#createParticleShape` L337–376

- method `FireworkParticles.Starter#Starter` L182–214

- method `FireworkParticles.Starter#createParticle` L291–312

- field `FireworkParticles.Starter#STAR_PARTICLE_COORDS` L168–175

- field `FireworkParticles.Starter#CREEPER_PARTICLE_COORDS` L165–167

### `net/minecraft/client/particle/ParticleResources.java`

- class `ParticleResources` L47–352

- method `ParticleResources#bootstrap` L73–202

- method `ParticleResources#reload` L230–300

- method `ParticleResources#buildProviderLookup` L55–67

- method `ParticleResources#loadParticleDescription` L302–314

- field `ParticleResources#LOGGER` L48–48

- field `ParticleResources#PARTICLE_LISTER` L49–49

### `net/minecraft/client/particle/SingleQuadParticle.java`

- class `SingleQuadParticle` L21–253

- method `SingleQuadParticle#extractRotatedQuad` L77–102

- method `SingleQuadParticle#toString` L158–176

- method `SingleQuadParticle#SingleQuadParticle` L38–51

- method `SingleQuadParticle.Layer#bySprite` L217–226

- field `SingleQuadParticle.Layer#OPAQUE_TERRAIN` L186–190

- field `SingleQuadParticle.Layer#TRANSLUCENT_TERRAIN` L191–195

### `net/minecraft/client/particle/Particle.java`

- class `Particle` L16–224

- method `Particle#move` L146–178

- method `Particle#tick` L91–113

- method `Particle#Particle` L53–63

- method `Particle#setSize` L126–135

- field `Particle#INITIAL_AABB` L17–17

- field `Particle#MAXIMUM_COLLISION_VELOCITY_SQUARED` L18–18

### `net/minecraft/client/particle/GlowParticle.java`

- class `GlowParticle` L8–195

- method `GlowParticle.GlowSquidProvider#createParticle` L75–101

- method `GlowParticle.ScrapeProvider#createParticle` L112–135

- method `GlowParticle.ElectricSparkProvider#createParticle` L47–65

- method `GlowParticle.WaxOffProvider#createParticle` L146–164

- field `GlowParticle#sprites` L9–9

- field `GlowParticle.ElectricSparkProvider#SPEED_FACTOR` L40–40

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:127` 导入 `net.minecraft.client.particle.ParticleEngine`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:36` 导入 `net.minecraft.client.particle.FireworkParticles`

- 依赖 [客户端联机](client-multiplayer.md)：`net/minecraft/client/particle/AshParticle.java:3` 导入 `net.minecraft.client.multiplayer.ClientLevel`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/client/particle/AshParticle.java:4` 导入 `net.minecraft.core.particles.SimpleParticleType`

- 依赖 [工具](util.md)：`net/minecraft/client/particle/AshParticle.java:5` 导入 `net.minecraft.util.RandomSource`

- 依赖 [客户端](client.md)：`net/minecraft/client/particle/BlockMarker.java:3` 导入 `net.minecraft.client.Minecraft`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/client/particle/BlockMarker.java:7` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [渲染](client-renderer.md)：`net/minecraft/client/particle/BreakingItemParticle.java:5` 导入 `net.minecraft.client.renderer.item.ItemStackRenderState`

- 依赖 [纹理](client-renderer-texture.md)：`net/minecraft/client/particle/BreakingItemParticle.java:6` 导入 `net.minecraft.client.renderer.texture.TextureAtlasSprite`

- 依赖 [客户端资源](client-resources.md)：`net/minecraft/client/particle/BreakingItemParticle.java:7` 导入 `net.minecraft.client.resources.model.sprite.Material`

- 依赖 [数据生成](data.md)：`net/minecraft/client/particle/BreakingItemParticle.java:11` 导入 `net.minecraft.data.AtlasIds`

- 依赖 [物品](world-item.md)：`net/minecraft/client/particle/BreakingItemParticle.java:13` 导入 `net.minecraft.world.item.ItemDisplayContext`

- 依赖 [核心容器](core.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:5` 导入 `net.minecraft.core.BlockPos`

- 依赖 [声音](sounds.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:8` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [标签](tags.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:10` 导入 `net.minecraft.tags.FluidTags`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/client/particle/DripParticle.java:15` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [模型](client-model.md)：`net/minecraft/client/particle/ElderGuardianParticle.java:4` 导入 `net.minecraft.client.model.geom.ModelLayers`

- 依赖 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/particle/ElderGuardianParticle.java:7` 导入 `net.minecraft.client.renderer.entity.ElderGuardianRenderer`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`net/minecraft/client/particle/ElderGuardianParticleGroup.java:3` 导入 `com.mojang.blaze3d.vertex.PoseStack`

- 依赖 [基础设施](base.md)：`net/minecraft/client/particle/ElderGuardianParticleGroup.java:4` 导入 `com.mojang.math.Axis`

- 依赖 [方块](world-level-block.md)：`net/minecraft/client/particle/FallingDustParticle.java:9` 导入 `net.minecraft.world.level.block.FallingBlock`

- 依赖 [实体](world-entity.md)：`net/minecraft/client/particle/ItemPickupParticle.java:5` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [物理](world-phys.md)：`net/minecraft/client/particle/ItemPickupParticle.java:6` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [世界](world-level.md)：`net/minecraft/client/particle/NoxiousGasCloudParticle.java:8` 导入 `net.minecraft.world.level.Level`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/client/particle/NoxiousGasCloudParticle.java:9` 导入 `net.minecraft.world.level.block.entity.PotentSulfurBlockEntity`

- 依赖 [资源标识](resources.md)：`net/minecraft/client/particle/ParticleDescription.java:8` 导入 `net.minecraft.resources.Identifier`

- 依赖 [注册表](core-registries.md)：`net/minecraft/client/particle/ParticleResources.java:31` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [资源包](server-packs.md)：`net/minecraft/client/particle/ParticleResources.java:36` 导入 `net.minecraft.server.packs.resources.PreparableReloadListener`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/client/particle/PlayerCloudParticle.java:6` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/feature/QuadParticleFeatureRenderer.java:16` 导入 `net.minecraft.client.particle.SingleQuadParticle`

## 排错

批次缺失检查类型分组与粒子寿命。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic client-particle ParticleEngine
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ParticleEngine
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/client/particle/ParticleEngine.java:23"
```

## 包覆盖

- `net.minecraft.client.particle`：89 文件
