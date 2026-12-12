# 玩家 · 1.21.1

[全局地图](index.md)

## 工作流

从输入意图追到能力检查和物品栏修改。

## 关键符号（归档行号）

### `net/minecraft/world/entity/player/Player.java`

- class `Player` L116–2205

- method `Player#attack` L1134–1316

- method `Player#tick` L247–321

- method `Player#aiStep` L511–571

- method `Player#maybeBackOffFromEdge` L1065–1112

- field `Player#POSES` L137–150

- field `Player#STANDING_DIMENSIONS` L134–136

### `net/minecraft/world/entity/player/Inventory.java`

- class `Inventory` L24–560

- method `Inventory#add` L230–277

- method `Inventory#save` L373–399

- method `Inventory#isEmpty` L426–446

- method `Inventory#setPickedItem` L69–88

- field `Inventory#POP_TIME_DURATION` L25–25

- field `Inventory#INVENTORY_SIZE` L26–26

### `net/minecraft/world/entity/player/StackedContents.java`

- class `StackedContents` L22–313

- method `StackedContents.RecipePicker#tryPick` L119–166

- method `StackedContents.RecipePicker#dfs` L186–229

- method `StackedContents.RecipePicker#tryPickAll` L273–293

- method `StackedContents.RecipePicker#RecipePicker` L99–117

- field `StackedContents#EMPTY` L23–23

- field `StackedContents#contents` L24–24

### `net/minecraft/world/entity/player/ProfilePublicKey.java`

- class `ProfilePublicKey` L20–97

- method `ProfilePublicKey.Data#signedPayload` L63–72

- method `ProfilePublicKey#createValidated` L26–32

- method `ProfilePublicKey.Data#equals` L83–89

- method `ProfilePublicKey.Data#write` L53–57

- field `ProfilePublicKey.Data#CODEC` L40–47

- field `ProfilePublicKey#data` L20–20

### `net/minecraft/world/entity/player/Abilities.java`

- class `Abilities` L5–59

- method `Abilities#loadSaveData` L26–42

- method `Abilities#addSaveData` L14–24

- method `Abilities#getFlyingSpeed` L44–46

- method `Abilities#setFlyingSpeed` L48–50

- field `Abilities#invulnerable` L6–6

- field `Abilities#flying` L7–7

### `net/minecraft/world/entity/player/PlayerModelPart.java`

- class `PlayerModelPart` L5–41

- method `PlayerModelPart#PlayerModelPart` L19–24

- method `PlayerModelPart#getMask` L26–28

- method `PlayerModelPart#getBit` L30–32

- method `PlayerModelPart#getId` L34–36

- field `PlayerModelPart#CAPE` L6–6

- field `PlayerModelPart#JACKET` L7–7

### `net/minecraft/world/entity/player/ChatVisiblity.java`

- class `ChatVisiblity` L7–34

- method `ChatVisiblity#ChatVisiblity` L16–19

- method `ChatVisiblity#getId` L22–24

- method `ChatVisiblity#getKey` L27–29

- method `ChatVisiblity#byId` L31–33

- field `ChatVisiblity#FULL` L8–8

- field `ChatVisiblity#SYSTEM` L9–9

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/EntityFlagsPredicate.java:9` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:231` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:53` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:30` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/PlayerCloudParticle.java:6` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:64` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/CatRenderer.java:12` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/sounds/RidingMinecartSoundInstance.java:6` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:17` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:40` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/LocalChatSession.java:5` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundPlayerAbilitiesPacket.java:7` 导入 `net.minecraft.world.entity.player.Abilities`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:131` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/BossBarCommands.java:28` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ClientInformation.java:5` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:32` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/CompoundContainer.java:3` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:11` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/HungerMobEffect.java:4` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Entity.java:82` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/DefaultAttributes.java:84` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/FollowTemptation.java:16` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:8` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/entity/player/Abilities.java:3` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/player/ChatVisiblity.java:4` 导入 `net.minecraft.util.ByIdMap`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/player/Inventory.java:6` 导入 `net.minecraft.CrashReport`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/player/Inventory.java:9` 导入 `net.minecraft.core.NonNullList`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/player/Inventory.java:10` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/entity/player/Inventory.java:13` 导入 `net.minecraft.network.chat.Component`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/player/Inventory.java:14` 导入 `net.minecraft.network.protocol.game.ClientboundContainerSetSlotPacket`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/player/Inventory.java:15` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/player/Inventory.java:16` 导入 `net.minecraft.tags.TagKey`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/player/Inventory.java:17` 导入 `net.minecraft.world.Container`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/player/Inventory.java:20` 导入 `net.minecraft.world.item.Item`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/player/Inventory.java:22` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [进度](advancements.md)：`net/minecraft/world/entity/player/Player.java:18` 导入 `net.minecraft.advancements.CriteriaTriggers`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/player/Player.java:22` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/player/Player.java:33` 导入 `net.minecraft.network.syncher.EntityDataAccessor`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/player/Player.java:36` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/player/Player.java:39` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [统计](stats.md)：`net/minecraft/world/entity/player/Player.java:42` 导入 `net.minecraft.stats.Stat`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/player/Player.java:55` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/player/Player.java:56` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/player/Player.java:59` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/player/Player.java:71` 导入 `net.minecraft.world.entity.ai.attributes.AttributeSupplier`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/player/Player.java:79` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/entity/player/Player.java:84` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/entity/player/Player.java:94` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/player/Player.java:98` 导入 `net.minecraft.world.level.BaseCommandBlock`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/entity/player/Player.java:102` 导入 `net.minecraft.world.level.block.entity.CommandBlockEntity`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/player/Player.java:109` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/entity/player/StackedContents.java:15` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/AbstractArrow.java:36` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:27` 导入 `net.minecraft.world.entity.player.Inventory`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/ArmorItem.java:24` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/CraftingInput.java:5` 导入 `net.minecraft.world.entity.player.StackedContents`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:19` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractCandleBlock.java:12` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:29` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:38` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:11` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java:35` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/PlayerDataStorage.java:18` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/FillPlayerHead.java:10` 导入 `net.minecraft.world.entity.player.Player`

## 排错

状态回滚先核对服务端授权。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-entity-player Player
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Player
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/entity/player/Player.java:116"
```

## 包覆盖

- `net.minecraft.world.entity.player`：9 文件
