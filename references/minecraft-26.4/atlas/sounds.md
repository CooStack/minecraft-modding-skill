# 声音 · 26.4

[全局地图](index.md)

## 工作流

从事件标识追到播放参数和距离。

## 关键符号（归档行号）

### `net/minecraft/sounds/SoundEvent.java`

- class `SoundEvent` L15–43

- method `SoundEvent#create` L28–30

- method `SoundEvent#createVariableRangeEvent` L32–34

- method `SoundEvent#createFixedRangeEvent` L36–38

- method `SoundEvent#getRange` L40–42

- field `SoundEvent#DIRECT_CODEC` L16–21

- field `SoundEvent#DIRECT_STREAM_CODEC` L23–25

### `net/minecraft/sounds/SoundEvents.java`

- class `SoundEvents` L28–1696

- method `SoundEvents#registerCatSoundVariants` L1673–1695

- method `SoundEvents#registerWolfSoundVariants` L1594–1614

- method `SoundEvents#registerPigSoundVariants` L1653–1671

- method `SoundEvents#registerChickenSoundVariants` L1616–1633

- field `SoundEvents#BABY_CAT_SOUND_SET` L237–247

- field `SoundEvents#BABY_WOLF_SOUND_SET` L1239–1247

### `net/minecraft/sounds/SoundSource.java`

- class `SoundSource` L3–25

- method `SoundSource#SoundSource` L18–20

- method `SoundSource#getName` L22–24

- field `SoundSource#MASTER` L4–4

- field `SoundSource#MUSIC` L5–5

### `net/minecraft/sounds/Musics.java`

- class `Musics` L5–22

- method `Musics#createGameMusic` L19–21

- field `Musics#ONE_SECOND` L6–6

- field `Musics#THIRTY_SECONDS` L7–7

### `net/minecraft/sounds/Music.java`

- class `Music` L8–18

- field `Music#CODEC` L9–17

- field `Music#sound` L8–8

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/RealmsMainScreen.java:79` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/AdvancementRewards.java:21` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [客户端](client.md)：`net/minecraft/client/GameNarrator.java:11` 导入 `net.minecraft.sounds.SoundSource`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:47` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientLevel.java:67` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/BubbleColumnUpParticle.java:8` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/LevelEventHandler.java:23` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/sounds/AbstractSoundInstance.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [命令](commands.md)：`net/minecraft/commands/ServerPlayerSuggestionContext.java:22` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteractions.java:7` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:20` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:49` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DispenseBehaviors.java:34` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundExplodePacket.java:13` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/GiveCommand.java:18` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:64` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [服务端](server.md)：`net/minecraft/server/players/PlayerList.java:76` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [核心容器](core.md)：`net/minecraft/sounds/Music.java:5` 导入 `net.minecraft.core.Holder`

- 依赖 [工具](util.md)：`net/minecraft/sounds/Music.java:6` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [注册表](core-registries.md)：`net/minecraft/sounds/SoundEvent.java:8` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [网络](network.md)：`net/minecraft/sounds/SoundEvent.java:10` 导入 `net.minecraft.network.RegistryFriendlyByteBuf`

- 依赖 [资源标识](resources.md)：`net/minecraft/sounds/SoundEvent.java:13` 导入 `net.minecraft.resources.Identifier`

- 依赖 [实体](world-entity.md)：`net/minecraft/sounds/SoundEvents.java:14` 导入 `net.minecraft.world.entity.animal.chicken.ChickenSoundVariant`

- 依赖 [方块](world-level-block.md)：`net/minecraft/sounds/SoundEvents.java:24` 导入 `net.minecraft.world.level.block.sounds.BlockSoundCollection`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/attribute/AmbientAdditionsSettings.java:6` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageEffects.java:4` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/InfestedMobEffect.java:6` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:11` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/ChargeAttack.java:8` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/DolphinJumpGoal.java:5` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Player.java:38` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/EvokerFangs.java:6` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/CartographyTableMenu.java:4` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorStandItem.java:6` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/Level.java:33` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:7` 导入 `net.minecraft.sounds.SoundEvents`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BarrelBlockEntity.java:8` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/properties/BlockSetType.java:4` 导入 `net.minecraft.sounds.SoundEvent`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/Fluid.java:14` 导入 `net.minecraft.sounds.SoundEvent`

## 排错

无声检查资源键与衰减范围。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic sounds SoundEvent
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref SoundEvent
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/sounds/SoundEvent.java:15"
```

## 包覆盖

- `net.minecraft.sounds`：6 文件
