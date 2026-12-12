# 玩家 · 26.4

[全局地图](index.md)

## 工作流

从输入意图追到能力检查和物品栏修改。

## 关键符号（归档行号）

### `net/minecraft/world/entity/player/Player.java`

- class `Player` L130–2084

- method `Player#attack` L961–1017

- method `Player#tick` L243–297

- method `Player#maybeBackOffFromEdge` L890–939

- method `Player#stabAttack` L1223–1271

- field `Player#DATA_SHOULDER_PARROT_LEFT` L142–144

- field `Player#DATA_SHOULDER_PARROT_RIGHT` L145–147

### `net/minecraft/world/entity/player/Inventory.java`

- class `Inventory` L31–536

- method `Inventory#add` L256–303

- method `Inventory#addResource` L205–223

- method `Inventory#removeItem` L349–367

- method `Inventory#placeItemBackInInventory` L309–326

- field `Inventory#EQUIPMENT_SLOT_MAPPING` L39–56

- field `Inventory#POP_TIME_DURATION` L32–32

### `net/minecraft/world/entity/player/StackedContents.java`

- class `StackedContents` L16–413

- method `StackedContents.RecipePicker#tryPick` L150–200

- method `StackedContents.RecipePicker#findNewItemAssignmentPath` L221–261

- method `StackedContents#getResultUpperBound` L79–109

- method `StackedContents.RecipePicker#tryPickAll` L391–411

- field `StackedContents#amounts` L17–17

- field `StackedContents.RecipePicker#ingredients` L122–122

### `net/minecraft/world/entity/player/ProfilePublicKey.java`

- class `ProfilePublicKey` L21–92

- method `ProfilePublicKey#createValidated` L27–33

- method `ProfilePublicKey.Data#signedPayload` L63–69

- method `ProfilePublicKey.Data#equals` L80–84

- method `ProfilePublicKey#createSignatureValidator` L35–37

- field `ProfilePublicKey.Data#STREAM_CODEC` L49–57

- field `ProfilePublicKey.Data#CODEC` L41–48

### `net/minecraft/world/entity/player/PlayerSkin.java`

- class `PlayerSkin` L13–72

- method `PlayerSkin#with` L22–31

- method `PlayerSkin.Patch#create` L61–70

- method `PlayerSkin#insecure` L16–20

- field `PlayerSkin.Patch#STREAM_CODEC` L49–59

- field `PlayerSkin.Patch#MAP_CODEC` L40–48

### `net/minecraft/world/entity/player/Abilities.java`

- class `Abilities` L7–67

- method `Abilities#apply` L43–51

- method `Abilities#getFlyingSpeed` L23–25

- method `Abilities#setFlyingSpeed` L27–29

- method `Abilities#getWalkingSpeed` L31–33

- field `Abilities.Packed#CODEC` L54–65

- field `Abilities#DEFAULT_INVULNERABLE` L8–8

### `net/minecraft/world/entity/player/StackedItemContents.java`

- class `StackedItemContents` L11–65

- method `StackedItemContents#canCraft` L46–52

- method `StackedItemContents#accountStack` L24–29

- method `StackedItemContents#accountSimpleStack` L14–18

- method `StackedItemContents#canCraft` L40–44

- field `StackedItemContents#raw` L12–12

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/InputPredicate.java:6` 导入 `net.minecraft.world.entity.player.Input`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:248` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Hud.java:65` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:28` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/PlayerCloudParticle.java:6` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/GameRenderer.java:83` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:38` 导入 `net.minecraft.world.entity.player.PlayerModelType`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/DefaultPlayerSkin.java:7` 导入 `net.minecraft.world.entity.player.PlayerModelType`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/selector/EntitySelector.java:28` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [核心容器](core.md)：`net/minecraft/core/cauldron/CauldronInteraction.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/BlockTransformer.java:27` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:53` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/LocalChatSession.java:5` 导入 `net.minecraft.world.entity.player.ProfileKeyPair`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/game/ClientboundPlayerAbilitiesPacket.java:7` 导入 `net.minecraft.world.entity.player.Abilities`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:146` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/BossBarCommands.java:31` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ClientInformation.java:5` 导入 `net.minecraft.world.entity.player.ChatVisiblity`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:38` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/CompoundContainer.java:4` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/DamageSource.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/HungerMobEffect.java:5` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/AgeableMob.java:17` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/DefaultAttributes.java:92` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/FollowTemptation.java:16` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/BegGoal.java:8` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [工具](util.md)：`net/minecraft/world/entity/player/Abilities.java:5` 导入 `net.minecraft.util.ExtraCodecs`

- 依赖 [文本](network-chat.md)：`net/minecraft/world/entity/player/ChatVisiblity.java:4` 导入 `net.minecraft.network.chat.Component`

- 依赖 [网络](network.md)：`net/minecraft/world/entity/player/ChatVisiblity.java:5` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [基础设施](base.md)：`net/minecraft/world/entity/player/Inventory.java:8` 导入 `net.minecraft.CrashReport`

- 依赖 [核心容器](core.md)：`net/minecraft/world/entity/player/Inventory.java:11` 导入 `net.minecraft.core.Holder`

- 依赖 [数据组件](core-component.md)：`net/minecraft/world/entity/player/Inventory.java:13` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [协议](network-protocol.md)：`net/minecraft/world/entity/player/Inventory.java:15` 导入 `net.minecraft.network.protocol.game.ClientboundSetPlayerInventoryPacket`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/entity/player/Inventory.java:16` 导入 `net.minecraft.server.level.ServerPlayer`

- 依赖 [标签](tags.md)：`net/minecraft/world/entity/player/Inventory.java:17` 导入 `net.minecraft.tags.TagKey`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/entity/player/Inventory.java:19` 导入 `net.minecraft.world.Container`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/entity/player/Inventory.java:23` 导入 `net.minecraft.world.entity.EntityEquipment`

- 依赖 [物品](world-item.md)：`net/minecraft/world/entity/player/Inventory.java:26` 导入 `net.minecraft.world.item.Item`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/entity/player/Inventory.java:28` 导入 `net.minecraft.world.level.storage.ValueInput`

- 依赖 [粒子参数](core-particles.md)：`net/minecraft/world/entity/player/Player.java:21` 导入 `net.minecraft.core.particles.ParticleTypes`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/entity/player/Player.java:22` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/entity/player/Player.java:31` 导入 `net.minecraft.resources.Identifier`

- 依赖 [服务端](server.md)：`net/minecraft/world/entity/player/Player.java:32` 导入 `net.minecraft.server.dialog.Dialog`

- 依赖 [声音](sounds.md)：`net/minecraft/world/entity/player/Player.java:38` 导入 `net.minecraft.sounds.SoundEvent`

- 依赖 [统计](stats.md)：`net/minecraft/world/entity/player/Player.java:41` 导入 `net.minecraft.stats.Stat`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/world/entity/player/Player.java:58` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/world/entity/player/Player.java:59` 导入 `net.minecraft.world.effect.MobEffectInstance`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/player/Player.java:79` 导入 `net.minecraft.world.entity.ai.attributes.AttributeSupplier`

- 依赖 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/player/Player.java:86` 导入 `net.minecraft.world.entity.projectile.FishingHook`

- 依赖 [容器](world-inventory.md)：`net/minecraft/world/entity/player/Player.java:91` 导入 `net.minecraft.world.inventory.AbstractContainerMenu`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/world/entity/player/Player.java:102` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [世界](world-level.md)：`net/minecraft/world/entity/player/Player.java:107` 导入 `net.minecraft.world.level.GameType`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/entity/player/Player.java:109` 导入 `net.minecraft.world.level.block.AbstractBedBlock`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/entity/player/Player.java:110` 导入 `net.minecraft.world.level.block.entity.CommandBlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/entity/player/Player.java:118` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/entity/player/Player.java:122` 导入 `net.minecraft.world.level.material.Fluid`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/entity/player/Player.java:125` 导入 `net.minecraft.world.phys.AABB`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/FishingHook.java:33` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:28` 导入 `net.minecraft.world.entity.player.Inventory`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/BlockItem.java:14` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/CraftingInput.java:5` 导入 `net.minecraft.world.entity.player.StackedItemContents`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/EntityGetter.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/AbstractBedBlock.java:19` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:23` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/BlockBehaviour.java:36` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/PatrolSpawner.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java:43` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/PlayerDataStorage.java:19` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/FillPlayerHead.java:10` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/CollisionContext.java:6` 导入 `net.minecraft.world.entity.player.Player`

## 排错

状态回滚先核对服务端授权。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-entity-player Player
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Player
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/entity/player/Player.java:130"
```

## 包覆盖

- `net.minecraft.world.entity.player`：14 文件
