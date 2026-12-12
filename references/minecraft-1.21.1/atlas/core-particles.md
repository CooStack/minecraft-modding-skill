# 粒子参数 · 1.21.1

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

- class `ParticleTypes` L13–169

- method `ParticleTypes#register` L151–168

- method `ParticleTypes#register` L147–149

- method `ParticleTypes#codec` L159–161

- method `ParticleTypes#streamCodec` L164–166

- field `ParticleTypes#BLOCK_MARKER` L16–18

- field `ParticleTypes#DUST` L29–31

### `net/minecraft/core/particles/DustColorTransitionOptions.java`

- class `DustColorTransitionOptions` L13–56

- method `DustColorTransitionOptions#DustColorTransitionOptions` L38–42

- method `DustColorTransitionOptions#getFromColor` L44–46

- method `DustColorTransitionOptions#getToColor` L48–50

- method `DustColorTransitionOptions#getType` L53–55

- field `DustColorTransitionOptions#STREAM_CODEC` L26–34

- field `DustColorTransitionOptions#CODEC` L18–25

### `net/minecraft/core/particles/ColorParticleOption.java`

- class `ColorParticleOption` L10–55

- method `ColorParticleOption#ColorParticleOption` L22–25

- method `ColorParticleOption#codec` L14–16

- method `ColorParticleOption#streamCodec` L18–20

- method `ColorParticleOption#getType` L28–30

- field `ColorParticleOption#type` L11–11

- field `ColorParticleOption#color` L12–12

### `net/minecraft/core/particles/VibrationParticleOption.java`

- class `VibrationParticleOption` L14–55

- method `VibrationParticleOption#VibrationParticleOption` L38–41

- method `VibrationParticleOption#getType` L44–46

- method `VibrationParticleOption#getDestination` L48–50

- method `VibrationParticleOption#getArrivalInTicks` L52–54

- field `VibrationParticleOption#CODEC` L21–27

- field `VibrationParticleOption#STREAM_CODEC` L28–34

### `net/minecraft/core/particles/DustParticleOptions.java`

- class `DustParticleOptions` L13–41

- method `DustParticleOptions#DustParticleOptions` L28–31

- method `DustParticleOptions#getType` L34–36

- method `DustParticleOptions#getColor` L38–40

- field `DustParticleOptions#CODEC` L16–22

- field `DustParticleOptions#STREAM_CODEC` L23–25

### `net/minecraft/core/particles/BlockParticleOption.java`

- class `BlockParticleOption` L12–40

- method `BlockParticleOption#BlockParticleOption` L27–30

- method `BlockParticleOption#codec` L19–21

- method `BlockParticleOption#streamCodec` L23–25

- method `BlockParticleOption#getType` L33–35

- field `BlockParticleOption#BLOCK_STATE_CODEC` L13–15

- field `BlockParticleOption#type` L16–16

## 跨模块关系（静态导入证据）

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:34` 导入 `net.minecraft.core.particles.BlockParticleOption`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/AshParticle.java:4` 导入 `net.minecraft.core.particles.SimpleParticleType`

- 被引用 [客户端](client.md)：`net/minecraft/client/player/LocalPlayer.java:37` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:69` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ParticleArgument.java:17` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [核心容器](core.md)：`net/minecraft/core/dispenser/DispenseItemBehavior.java:10` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [注册表](core-registries.md)：`net/minecraft/core/particles/BlockParticleOption.java:5` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/core/particles/BlockParticleOption.java:6` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [方块](world-level-block.md)：`net/minecraft/core/particles/BlockParticleOption.java:9` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/core/particles/BlockParticleOption.java:10` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [工具](util.md)：`net/minecraft/core/particles/ColorParticleOption.java:7` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [物理](world-phys.md)：`net/minecraft/core/particles/DustColorTransitionOptions.java:10` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [物品](world-item.md)：`net/minecraft/core/particles/ItemParticleOption.java:7` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [核心容器](core.md)：`net/minecraft/core/particles/ParticleTypes.java:6` 导入 `net.minecraft.core.Registry`

- 依赖 [世界](world-level.md)：`net/minecraft/core/particles/VibrationParticleOption.java:11` 导入 `net.minecraft.world.level.gameevent.EntityPositionSource`

- 依赖 [基础设施](base.md)：`net/minecraft/core/particles/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:26` 导入 `net.minecraft.core.particles.ParticleType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/worldgen/biome/NetherBiomes.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:8` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [网络](network.md)：`net/minecraft/network/syncher/EntityDataSerializers.java:15` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/ParticleCommand.java:16` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:46` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [工具](util.md)：`net/minecraft/util/ParticleUtils.java:6` 导入 `net.minecraft.core.particles.BlockParticleOption`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/warden/SonicBoom.java:4` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/RemoveBlockGoal.java:6` 导入 `net.minecraft.core.particles.ItemParticleOption`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:22` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:11` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BoneMealItem.java:7` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseSpawner.java:8` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/AmbientParticleSettings.java:6` 导入 `net.minecraft.core.particles.ParticleOptions`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:7` 导入 `net.minecraft.core.particles.ParticleTypes`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BellBlockEntity.java:6` 导入 `net.minecraft.core.particles.ColorParticleOption`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:9` 导入 `net.minecraft.core.particles.ParticleOptions`

## 排错

参数错位检查读取次序与类型对应。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic core-particles ParticleType
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ParticleType
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/core/particles/ParticleType.java:7"
```

## 包覆盖

- `net.minecraft.core.particles`：15 文件
