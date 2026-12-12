# 基础设施 · 1.21.1

[全局地图](index.md)

## 工作流

从包声明追到外部导入与公开入口。

## 关键符号（归档行号）

### `net/minecraft/SharedConstants.java`

- class `SharedConstants` L11–178

- method `SharedConstants#setVersion` L141–147

- method `SharedConstants#getCurrentVersion` L155–161

- method `SharedConstants#tryDetectVersion` L149–153

- method `SharedConstants#debugVoidTerrain` L167–171

- field `SharedConstants#SNAPSHOT` L13–13

- field `SharedConstants#WORLD_VERSION` L15–15

### `com/mojang/realmsclient/RealmsMainScreen.java`

- class `RealmsMainScreen` L89–1398

- method `RealmsMainScreen#play` L643–704

- method `RealmsMainScreen#initDataFetcher` L373–426

- method `RealmsMainScreen#init` L173–223

- method `RealmsMainScreen#refreshListAndLayout` L459–494

- field `RealmsMainScreen.NotificationButton#NOTIFICATION_ICONS` L1014–1021

- field `RealmsMainScreen.CrossButton#SPRITES` L875–877

### `net/minecraft/Util.java`

- class `Util` L87–1021

- method `Util#makeExecutor` L149–175

- method `Util#blockUntilDone` L864–886

- method `Util#isSymmetrical` L355–374

- method `Util#allOf` L315–333

- field `Util#TICKER` L100–105

- field `Util.OS#WINDOWS` L959–964

### `net/minecraft/gametest/framework/GameTestHelper.java`

- class `GameTestHelper` L64–953

- method `GameTestHelper#findClosestEntity` L141–167

- method `GameTestHelper#assertItemEntityCountIs` L517–537

- method `GameTestHelper#makeMockServerPlayerInLevel` L291–310

- method `GameTestHelper#makeMockPlayer` L269–286

- field `GameTestHelper#testInfo` L65–65

- field `GameTestHelper#finalCheckAdded` L66–66

### `net/minecraft/gametest/framework/TestCommand.java`

- class `TestCommand` L57–719

- method `TestCommand#register` L138–286

- method `TestCommand.Runner#verify` L546–585

- method `TestCommand.Runner#locate` L631–670

- method `TestCommand#showPos` L344–378

- field `TestCommand#STRUCTURE_BLOCK_NEARBY_SEARCH_RADIUS` L58–58

- field `TestCommand#STRUCTURE_BLOCK_FULL_SEARCH_RADIUS` L59–59

### `com/mojang/realmsclient/gui/screens/RealmsConfigureWorldScreen.java`

- class `RealmsConfigureWorldScreen` L32–478

- method `RealmsConfigureWorldScreen#init` L72–174

- method `RealmsConfigureWorldScreen#addSlotButton` L176–207

- method `RealmsConfigureWorldScreen#drawServerStatus` L346–374

- method `RealmsConfigureWorldScreen#fetchServerData` L254–280

- field `RealmsConfigureWorldScreen#EXPIRED_SPRITE` L33–33

- field `RealmsConfigureWorldScreen#EXPIRES_SOON_SPRITE` L34–34

### `com/mojang/realmsclient/client/RealmsClient.java`

- class `RealmsClient` L47–467

- method `RealmsClient#execute` L406–433

- method `RealmsClient#uuidListToJsonArray` L147–157

- method `RealmsClient#clientCompatible` L206–215

- method `RealmsClient.Environment#byName` L456–465

- field `RealmsClient#ENVIRONMENT` L48–51

- field `RealmsClient#LOGGER` L52–52

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/audio/Library.java:13` 导入 `net.minecraft.SharedConstants`

- 依赖 [核心容器](core.md)：`com/mojang/math/OctahedralGroup.java:12` 导入 `net.minecraft.core.Direction`

- 依赖 [工具](util.md)：`com/mojang/math/OctahedralGroup.java:14` 导入 `net.minecraft.util.StringRepresentable`

- 依赖 [客户端](client.md)：`com/mojang/realmsclient/RealmsAvailability.java:13` 导入 `net.minecraft.client.Minecraft`

- 依赖 [界面](client-gui.md)：`com/mojang/realmsclient/RealmsAvailability.java:15` 导入 `net.minecraft.client.gui.screens.Screen`

- 依赖 [文本](network-chat.md)：`com/mojang/realmsclient/RealmsAvailability.java:16` 导入 `net.minecraft.network.chat.Component`

- 依赖 [客户端资源](client-resources.md)：`com/mojang/realmsclient/RealmsMainScreen.java:74` 导入 `net.minecraft.client.resources.sounds.SimpleSoundInstance`

- 依赖 [资源标识](resources.md)：`com/mojang/realmsclient/RealmsMainScreen.java:79` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [声音](sounds.md)：`com/mojang/realmsclient/RealmsMainScreen.java:80` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [二进制标签](nbt.md)：`com/mojang/realmsclient/client/FileDownload.java:23` 导入 `net.minecraft.nbt.NbtException`

- 依赖 [世界存储](world-level-storage.md)：`com/mojang/realmsclient/client/FileDownload.java:25` 导入 `net.minecraft.world.level.storage.LevelStorageSource`

- 依赖 [世界](world-level.md)：`com/mojang/realmsclient/client/FileDownload.java:26` 导入 `net.minecraft.world.level.validation.ContentValidationException`

- 依赖 [客户端联机](client-multiplayer.md)：`com/mojang/realmsclient/dto/RealmsServer.java:21` 导入 `net.minecraft.client.multiplayer.ServerData`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`com/mojang/realmsclient/gui/RealmsWorldSlotButton.java:3` 导入 `com.mojang.blaze3d.systems.RenderSystem`

- 依赖 [资源包](server-packs.md)：`com/mojang/realmsclient/gui/screens/AddRealmPopupScreen.java:19` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [游戏规则](world.md)：`com/mojang/realmsclient/gui/screens/RealmsSlotOptionsScreen.java:19` 导入 `net.minecraft.world.Difficulty`

- 依赖 [世界生成](world-level-levelgen.md)：`com/mojang/realmsclient/util/LevelType.java:5` 导入 `net.minecraft.world.level.levelgen.presets.WorldPreset`

- 依赖 [纹理](client-renderer-texture.md)：`com/mojang/realmsclient/util/RealmsTextureManager.java:12` 导入 `net.minecraft.client.renderer.texture.DynamicTexture`

- 依赖 [方块](world-level-block.md)：`net/minecraft/BlockUtil.java:12` 导入 `net.minecraft.world.level.block.Block`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/BlockUtil.java:13` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [命令](commands.md)：`net/minecraft/SharedConstants.java:8` 导入 `net.minecraft.commands.BrigadierExceptions`

- 依赖 [服务端](server.md)：`net/minecraft/Util.java:78` 导入 `net.minecraft.server.Bootstrap`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/Util.java:83` 导入 `net.minecraft.util.datafix.DataFixers`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:12` 导入 `net.minecraft.ChatFormatting`

- 被引用 [客户端](client.md)：`net/minecraft/client/ClientBrandRetriever.java:3` 导入 `net.minecraft.obfuscate.DontObfuscate`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:17` 导入 `net.minecraft.locale.Language`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/AllayModel.java:4` 导入 `com.mojang.math.Axis`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/AccountProfileKeyPairManager.java:26` 导入 `net.minecraft.SharedConstants`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/FireworkParticles.java:6` 导入 `net.minecraft.Util`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/DimensionSpecialEffects.java:6` 导入 `net.minecraft.Util`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/ArmorStandRenderer.java:4` 导入 `com.mojang.math.Axis`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/HttpTexture.java:15` 导入 `net.minecraft.Util`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:11` 导入 `net.minecraft.SharedConstants`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:20` 导入 `net.minecraft.ChatFormatting`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockMath.java:5` 导入 `com.mojang.math.Transformation`

- 被引用 [数据组件](core-component.md)：`net/minecraft/core/component/DataComponentType.java:8` 导入 `net.minecraft.Util`

- 被引用 [粒子参数](core-particles.md)：`net/minecraft/core/particles/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:9` 导入 `net.minecraft.Util`

- 被引用 [数据生成](data.md)：`net/minecraft/data/CachedOutput.java:7` 导入 `net.minecraft.FileUtil`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/gametest/framework/GameTestBatch.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [注册表](core-registries.md)：`net/minecraft/gametest/framework/GameTestHelper.java:20` 导入 `net.minecraft.core.registries.BuiltInRegistries`

- 依赖 [网络](network.md)：`net/minecraft/gametest/framework/GameTestHelper.java:22` 导入 `net.minecraft.network.Connection`

- 依赖 [协议](network-protocol.md)：`net/minecraft/gametest/framework/GameTestHelper.java:23` 导入 `net.minecraft.network.protocol.PacketFlow`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/gametest/framework/GameTestHelper.java:25` 导入 `net.minecraft.server.commands.FillBiomeCommand`

- 依赖 [标签](tags.md)：`net/minecraft/gametest/framework/GameTestHelper.java:29` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/gametest/framework/GameTestHelper.java:32` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [实体](world-entity.md)：`net/minecraft/gametest/framework/GameTestHelper.java:34` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/gametest/framework/GameTestHelper.java:40` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [物品](world-item.md)：`net/minecraft/gametest/framework/GameTestHelper.java:41` 导入 `net.minecraft.world.item.Item`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/gametest/framework/GameTestHelper.java:45` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/gametest/framework/GameTestHelper.java:52` 导入 `net.minecraft.world.level.block.entity.BaseContainerBlockEntity`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/gametest/framework/GameTestHelper.java:57` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/gametest/framework/GameTestHelper.java:59` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [物理](world-phys.md)：`net/minecraft/gametest/framework/GameTestHelper.java:60` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [数据组件](core-component.md)：`net/minecraft/gametest/framework/ReportGameListener.java:9` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [数据生成](data.md)：`net/minecraft/gametest/framework/TestCommand.java:31` 导入 `net.minecraft.data.CachedOutput`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/CompoundTag.java:18` 导入 `net.minecraft.CrashReport`

- 被引用 [网络](network.md)：`net/minecraft/network/Connection.java:46` 导入 `net.minecraft.SharedConstants`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:9` 导入 `net.minecraft.ChatFormatting`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketUtils.java:5` 导入 `net.minecraft.CrashReport`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/recipebook/PlaceRecipe.java:5` 导入 `net.minecraft.world.item.crafting.RecipeHolder`

- 依赖 [容器](world-inventory.md)：`net/minecraft/recipebook/ServerPlaceRecipe.java:12` 导入 `net.minecraft.world.inventory.RecipeBookMenu`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:24` 导入 `net.minecraft.Util`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:12` 导入 `net.minecraft.SharedConstants`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DebugCommand.java:18` 导入 `net.minecraft.Util`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkHolder.java:13` 导入 `net.minecraft.Util`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/DownloadQueue.java:24` 导入 `net.minecraft.FileUtil`

- 被引用 [声音](sounds.md)：`net/minecraft/sounds/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [统计](stats.md)：`net/minecraft/stats/RecipeBookSettings.java:8` 导入 `net.minecraft.Util`

- 被引用 [标签](tags.md)：`net/minecraft/tags/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [工具](util.md)：`net/minecraft/util/ClassInstanceMultiMap.java:14` 导入 `net.minecraft.Util`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/DataFixTypes.java:11` 导入 `net.minecraft.SharedConstants`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/BossEvent.java:4` 导入 `net.minecraft.ChatFormatting`

- 被引用 [伤害](world-damagesource.md)：`net/minecraft/world/damagesource/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffect.java:11` 导入 `net.minecraft.Util`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:5` 导入 `com.mojang.math.Transformation`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:4` 导入 `net.minecraft.ChatFormatting`

- 被引用 [行为](world-entity-ai-behavior.md)：`net/minecraft/world/entity/ai/behavior/CelebrateVillagersSurvivedRaid.java:7` 导入 `net.minecraft.Util`

- 被引用 [目标](world-entity-ai-goal.md)：`net/minecraft/world/entity/ai/goal/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:6` 导入 `net.minecraft.CrashReport`

- 被引用 [抛射物](world-entity-projectile.md)：`net/minecraft/world/entity/projectile/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:17` 导入 `net.minecraft.CrashReport`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:11` 导入 `net.minecraft.ChatFormatting`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/FireworkStarRecipe.java:8` 导入 `net.minecraft.Util`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:6` 导入 `net.minecraft.CrashReport`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/Biome.java:11` 导入 `net.minecraft.Util`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BeehiveBlock.java:6` 导入 `net.minecraft.Util`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/AbstractFurnaceBlockEntity.java:10` 导入 `net.minecraft.SharedConstants`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:22` 导入 `net.minecraft.CrashReport`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Beardifier.java:7` 导入 `net.minecraft.Util`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BonusChestFeature.java:6` 导入 `net.minecraft.Util`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:12` 导入 `net.minecraft.SharedConstants`

- 被引用 [光照](world-level-lighting.md)：`net/minecraft/world/level/lighting/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [寻路](world-level-pathfinder.md)：`net/minecraft/world/level/pathfinder/package-info.java:7` 导入 `net.minecraft.FieldsAreNonnullByDefault`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/DerivedLevelData.java:4` 导入 `net.minecraft.CrashReportCategory`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/LootPool.java:12` 导入 `net.minecraft.Util`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/Vec3.java:6` 导入 `net.minecraft.Util`

## 排错

版本不符先核验源码摘要和依赖命名空间。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic base SharedConstants
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref SharedConstants
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/SharedConstants.java:11"
```

## 包覆盖

- `com.mojang.math`：11 文件

- `com.mojang.realmsclient`：4 文件

- `com.mojang.realmsclient.client`：9 文件

- `com.mojang.realmsclient.dto`：29 文件

- `com.mojang.realmsclient.exception`：5 文件

- `com.mojang.realmsclient.gui`：6 文件

- `com.mojang.realmsclient.gui.screens`：29 文件

- `com.mojang.realmsclient.gui.task`：3 文件

- `com.mojang.realmsclient.util`：9 文件

- `com.mojang.realmsclient.util.task`：15 文件

- `mcp.client`：1 文件

- `net.minecraft`：21 文件

- `net.minecraft.gametest.framework`：37 文件

- `net.minecraft.locale`：2 文件

- `net.minecraft.obfuscate`：2 文件

- `net.minecraft.realms`：7 文件

- `net.minecraft.recipebook`：3 文件

- `net.minecraft.references`：2 文件
