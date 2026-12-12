# 声音 · 1.21.1

[全局地图](index.md)

## 工作流

从事件标识追到播放参数和距离。

## 关键符号（归档行号）

### `net/minecraft/sounds/SoundEvent.java`

- class `SoundEvent` L16–69

- method `SoundEvent#getRange` L58–64

- method `SoundEvent#SoundEvent` L48–52

- method `SoundEvent#create` L36–38

- method `SoundEvent#createVariableRangeEvent` L40–42

- field `SoundEvent#DIRECT_CODEC` L17–23

- field `SoundEvent#DIRECT_STREAM_CODEC` L25–27

### `net/minecraft/sounds/SoundEvents.java`

- class `SoundEvents` L10–1648

- method `SoundEvents#register` L1617–1619

- method `SoundEvents#register` L1621–1623

- method `SoundEvents#register` L1625–1627

- method `SoundEvents#registerForHolder` L1629–1631

- field `SoundEvents#ALLAY_AMBIENT_WITH_ITEM` L11–11

- field `SoundEvents#ALLAY_AMBIENT_WITHOUT_ITEM` L12–12

### `net/minecraft/sounds/Music.java`

- class `Music` L8–45

- method `Music#Music` L23–28

- method `Music#getEvent` L30–32

- method `Music#getMinDelay` L34–36

- method `Music#getMaxDelay` L38–40

- field `Music#CODEC` L9–17

- field `Music#event` L18–18

### `net/minecraft/sounds/SoundSource.java`

- class `SoundSource` L3–24

- method `SoundSource#SoundSource` L17–19

- method `SoundSource#getName` L21–23

- field `SoundSource#MASTER` L4–4

- field `SoundSource#MUSIC` L5–5

### `net/minecraft/sounds/Musics.java`

- class `Musics` L5–22

- method `Musics#createGameMusic` L19–21

- field `Musics#ONE_SECOND` L6–6

- field `Musics#THIRTY_SECONDS` L7–7

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:80` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:17` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:201` 导入 `net.minecraft.sounds.Music`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/AbstractWidget.java:22` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:42` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/DripParticle.java:8` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelRenderer.java:84` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/sounds/AbstractSoundInstance.java:6` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:35` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:10` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:33` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [数据生成](data.md)：`net/minecraft/data/worldgen/biome/NetherBiomes.java:12` 导入 `net.minecraft.sounds.Musics`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:15` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/GiveCommand.java:16` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:69` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [服务端](server.md)：`net/minecraft/server/players/PlayerList.java:75` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [核心容器](core.md)：`net/minecraft/sounds/Music.java:6` 导入 `net.minecraft.core.Holder`

- 依赖 [注册表](core-registries.md)：`net/minecraft/sounds/SoundEvent.java:9` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [网络](network.md)：`net/minecraft/sounds/SoundEvent.java:10` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [资源标识](resources.md)：`net/minecraft/sounds/SoundEvent.java:13` 导入 `net.minecraft.resources.RegistryFileCodec`

- 依赖 [基础设施](base.md)：`net/minecraft/sounds/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageEffects.java:4` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:66` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/GoAndGiveItemsToTarget.java:11` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:39` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:23` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/CartographyTableMenu.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AnimalArmorItem.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Explosion.java:18` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/AmbientAdditionsSettings.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:8` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BarrelBlockEntity.java:9` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/properties/BlockSetType.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:11` 导入 `net.minecraft.sounds.SoundEvent`

## 排错

无声检查资源键与衰减范围。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic sounds SoundEvent
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref SoundEvent
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/sounds/SoundEvent.java:16"
```

## 包覆盖

- `net.minecraft.sounds`：6 文件
