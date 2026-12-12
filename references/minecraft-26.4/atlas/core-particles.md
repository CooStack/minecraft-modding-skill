# 粒子参数 · 26.4

[全局地图](index.md)

## 工作流

从类型追到参数编码和客户端解码。

## 关键符号（归档行号）

### `net/minecraft/core/particles/ParticleType.java`

- class `ParticleType` L7–21

- method `ParticleType#ParticleType` L10–12

- method `ParticleType#getOverrideLimiter` L14–16

- method `ParticleType#codec` L18–18

- method `ParticleType#streamCodec` L20–20

- field `ParticleType#overrideLimiter` L8–8

### `net/minecraft/core/particles/ParticleTypes.java`

- class `ParticleTypes` L13–206

- method `ParticleTypes#register` L188–205

- method `ParticleTypes#register` L184–186

- method `ParticleTypes#codec` L196–198

- method `ParticleTypes#streamCodec` L201–203

- field `ParticleTypes#BLOCK_MARKER` L16–18

- field `ParticleTypes#GEYSER_BASE` L24–26

### `net/minecraft/core/particles/SpellParticleOption.java`

- class `SpellParticleOption` L12–69

- method `SpellParticleOption#codec` L17–25

- method `SpellParticleOption#streamCodec` L27–31

- method `SpellParticleOption#SpellParticleOption` L33–37

- method `SpellParticleOption#create` L64–68

- field `SpellParticleOption#type` L13–13

- field `SpellParticleOption#color` L14–14

### `net/minecraft/core/particles/ColorParticleOption.java`

- class `ColorParticleOption` L10–55

- method `ColorParticleOption#ColorParticleOption` L22–25

- method `ColorParticleOption#codec` L14–16

- method `ColorParticleOption#streamCodec` L18–20

- method `ColorParticleOption#getType` L28–30

- field `ColorParticleOption#type` L11–11

- field `ColorParticleOption#color` L12–12

### `net/minecraft/core/particles/DustColorTransitionOptions.java`

- class `DustColorTransitionOptions` L12–53

- method `DustColorTransitionOptions#DustColorTransitionOptions` L35–39

- method `DustColorTransitionOptions#getFromColor` L41–43

- method `DustColorTransitionOptions#getToColor` L45–47

- method `DustColorTransitionOptions#getType` L50–52

- field `DustColorTransitionOptions#STREAM_CODEC` L23–31

- field `DustColorTransitionOptions#CODEC` L15–22

### `net/minecraft/core/particles/VibrationParticleOption.java`

- class `VibrationParticleOption` L13–50

- method `VibrationParticleOption#VibrationParticleOption` L33–36

- method `VibrationParticleOption#getType` L39–41

- method `VibrationParticleOption#getDestination` L43–45

- method `VibrationParticleOption#getArrivalInTicks` L47–49

- field `VibrationParticleOption#CODEC` L16–22

- field `VibrationParticleOption#STREAM_CODEC` L23–29

### `net/minecraft/core/particles/BlockParticleOption.java`

- class `BlockParticleOption` L11–39

- method `BlockParticleOption#BlockParticleOption` L26–29

- method `BlockParticleOption#codec` L18–20

- method `BlockParticleOption#streamCodec` L22–24

- method `BlockParticleOption#getType` L32–34

- field `BlockParticleOption#BLOCK_STATE_CODEC` L12–14

- field `BlockParticleOption#type` L15–15

## 跨模块关系（静态导入证据）

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientExplosionTracker.java:7` 导入 `net.minecraft.core.particles.ExplosionParticleInfo`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/AshParticle.java:4` 导入 `net.minecraft.core.particles.SimpleParticleType`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/LocalPlayer.java:40` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelEventHandler.java:14` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ParticleArgument.java:16` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [核心容器](core.md)：`net/minecraft/core/dispenser/ConvertToMudDispenseBehavior.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [注册表](core-registries.md)：`net/minecraft/core/particles/BlockParticleOption.java:5` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/core/particles/BlockParticleOption.java:6` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [方块](world-level-block.md)：`net/minecraft/core/particles/BlockParticleOption.java:8` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/core/particles/BlockParticleOption.java:9` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [工具](util.md)：`net/minecraft/core/particles/BubbleColumnUpParticleOptions.java:8` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [物品](world-item.md)：`net/minecraft/core/particles/ItemParticleOption.java:6` 导入 `net.minecraft.world.item.Item`

- 依赖 [核心容器](core.md)：`net/minecraft/core/particles/ParticleTypes.java:6` 导入 `net.minecraft.core.Registry`

- 依赖 [物理](world-phys.md)：`net/minecraft/core/particles/TrailParticleOption.java:9` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [世界](world-level.md)：`net/minecraft/core/particles/VibrationParticleOption.java:10` 导入 `net.minecraft.world.level.gameevent.EntityPositionSource`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:23` 导入 `net.minecraft.core.particles.ParticleType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/worldgen/DimensionTypes.java:5` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:5` 导入 `net.minecraft.core.particles.ExplosionParticleInfo`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:12` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ParticleCommand.java:17` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:44` 导入 `net.minecraft.core.particles.ExplosionParticleInfo`

- 被引用 [工具](util.md)：`net/minecraft/util/ParticleUtils.java:6` 导入 `net.minecraft.core.particles.BlockParticleOption`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/attribute/AmbientParticle.java:6` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/FreezingMobEffect.java:3` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/warden/SonicBoom.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:5` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:21` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:3` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BoneMealItem.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:6` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:5` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:6` 导入 `net.minecraft.core.particles.ColorParticleOption`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:9` 导入 `net.minecraft.core.particles.ParticleOptions`

## 排错

参数错位检查读取次序与类型对应。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic core-particles ParticleType
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ParticleType
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/core/particles/ParticleType.java:7"
```

## 包覆盖

- `net.minecraft.core.particles`：23 文件
