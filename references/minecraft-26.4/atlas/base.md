# 基础设施 · 26.4

[全局地图](index.md)

## 工作流

从包声明追到外部导入与公开入口。

## 关键符号（归档行号）

### `net/minecraft/SharedConstants.java`

- class `SharedConstants` L12–221

- method `SharedConstants#debugFlag` L154–165

- method `SharedConstants#debugIntValue` L167–178

- method `SharedConstants#debugVoidTerrain` L206–214

- method `SharedConstants#setVersion` L180–186

- field `SharedConstants#SNAPSHOT` L14–14

- field `SharedConstants#WORLD_VERSION` L16–16

### `com/mojang/realmsclient/RealmsMainScreen.java`

- class `RealmsMainScreen` L88–1323

- method `RealmsMainScreen#play` L600–663

- method `RealmsMainScreen#initDataFetcher` L352–404

- method `RealmsMainScreen.ServerEntry#extractOnlinePlayers` L1224–1267

- method `RealmsMainScreen.NotificationMessageEntry#NotificationMessageEntry` L979–1014

- field `RealmsMainScreen.CrossButton#SPRITES` L796–798

- field `RealmsMainScreen#INFO_SPRITE` L89–89

### `net/minecraft/gametest/framework/GameTestHelper.java`

- class `GameTestHelper` L84–1225

- method `GameTestHelper#makeMockPlayer` L365–383

- method `GameTestHelper#findClosestEntity` L238–255

- method `GameTestHelper#makeMockServerPlayer` L385–401

- method `GameTestHelper#assertItemEntityCountIs` L706–721

- field `GameTestHelper#testInfo` L85–85

- field `GameTestHelper#finalCheckAdded` L86–86

### `com/mojang/renderpearl/backend/vulkan/VulkanCommandEncoder.java`

- class `VulkanCommandEncoder` L49–949

- method `VulkanCommandEncoder#createRenderPass` L340–415

- method `VulkanCommandEncoder#submitRenderPass` L418–466

- method `VulkanCommandEncoder#copyBufferToTexture` L700–748

- method `VulkanCommandEncoder#awaitSubmitCompletion` L834–880

- field `VulkanCommandEncoder#LOGGER` L50–50

- field `VulkanCommandEncoder#MAX_SUBMITS_IN_FLIGHT` L51–51

### `net/minecraft/gametest/framework/TestCommand.java`

- class `TestCommand` L71–853

- method `TestCommand#register` L368–532

- method `TestCommand#locate` L252–304

- method `TestCommand#outputPlayerCoordinates` L737–778

- method `TestCommand#verify` L163–200

- field `TestCommand#TEST_INSTANCE_COULD_NOT_BE_FOUND` L84–86

- field `TestCommand#NO_STRUCTURES_TO_EXPORT` L87–89

### `net/minecraft/references/BlockItemIds.java`

- class `BlockItemIds` L6–843

- method `BlockItemIds#createSimpleColored` L836–838

- method `BlockItemIds#createSimpleCopper` L840–842

- field `BlockItemIds#COPPER_BLOCK` L817–820

- field `BlockItemIds#COPPER_BLOCK_SPECIAL_NAMES` L814–816

### `com/mojang/renderpearl/backend/opengl/GlCommandEncoder.java`

- method `#copyBufferToTexture` L332–383

- method `#copyTextureToTexture` L409–458

- method `#createRenderPass` L127–175

- method `#awaitSubmit` L87–119

- field `#LOGGER` L39–39

- field `#MAX_SUBMITS_IN_FLIGHT` L40–40

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/TracyFrameCapture.java:6` 导入 `com.mojang.renderpearl.api.GpuFormat`

- 依赖 [核心容器](core.md)：`com/mojang/math/OctahedralGroup.java:6` 导入 `net.minecraft.core.Direction`

- 依赖 [工具](util.md)：`com/mojang/math/OctahedralGroup.java:8` 导入 `net.minecraft.util.StringRepresentable`

- 依赖 [客户端](client.md)：`com/mojang/realmsclient/RealmsAvailability.java:12` 导入 `net.minecraft.client.Minecraft`

- 依赖 [界面](client-gui.md)：`com/mojang/realmsclient/RealmsAvailability.java:13` 导入 `net.minecraft.client.gui.screens.Screen`

- 依赖 [文本](network-chat.md)：`com/mojang/realmsclient/RealmsAvailability.java:14` 导入 `net.minecraft.network.chat.Component`

- 依赖 [图形后端](com-mojang-blaze3d.md)：`com/mojang/realmsclient/RealmsMainScreen.java:4` 导入 `com.mojang.blaze3d.Blaze3D`

- 依赖 [渲染](client-renderer.md)：`com/mojang/realmsclient/RealmsMainScreen.java:73` 导入 `net.minecraft.client.renderer.PlayerSkinRenderCache`

- 依赖 [客户端资源](client-resources.md)：`com/mojang/realmsclient/RealmsMainScreen.java:74` 导入 `net.minecraft.client.resources.sounds.SimpleSoundInstance`

- 依赖 [资源标识](resources.md)：`com/mojang/realmsclient/RealmsMainScreen.java:78` 导入 `net.minecraft.resources.Identifier`

- 依赖 [声音](sounds.md)：`com/mojang/realmsclient/RealmsMainScreen.java:79` 导入 `net.minecraft.sounds.SoundEvents`

- 依赖 [物品](world-item.md)：`com/mojang/realmsclient/RealmsMainScreen.java:82` 导入 `net.minecraft.world.item.component.ResolvableProfile`

- 依赖 [世界](world-level.md)：`com/mojang/realmsclient/RealmsMainScreen.java:83` 导入 `net.minecraft.world.level.GameType`

- 依赖 [二进制标签](nbt.md)：`com/mojang/realmsclient/client/FileDownload.java:32` 导入 `net.minecraft.nbt.NbtException`

- 依赖 [世界存储](world-level-storage.md)：`com/mojang/realmsclient/client/FileDownload.java:36` 导入 `net.minecraft.world.level.storage.LevelResource`

- 依赖 [客户端联机](client-multiplayer.md)：`com/mojang/realmsclient/dto/RealmsServer.java:18` 导入 `net.minecraft.client.multiplayer.ServerData`

- 依赖 [游戏规则](world.md)：`com/mojang/realmsclient/dto/RealmsWorldOptions.java:6` 导入 `net.minecraft.world.Difficulty`

- 依赖 [纹理](client-renderer-texture.md)：`com/mojang/realmsclient/util/RealmsTextureManager.java:6` 导入 `net.minecraft.client.renderer.texture.Base64TextureProvider2d`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/CrashReportUtil.java:7` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [资源包](server-packs.md)：`net/minecraft/DetectedVersion.java:13` 导入 `net.minecraft.server.packs.metadata.pack.PackFormat`

- 依赖 [命令](commands.md)：`net/minecraft/SharedConstants.java:7` 导入 `net.minecraft.commands.BrigadierExceptions`

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/Advancement.java:9` 导入 `net.minecraft.ChatFormatting`

- 被引用 [客户端](client.md)：`net/minecraft/client/GameLoadCookie.java:3` 导入 `com.mojang.realmsclient.client.RealmsClient`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Font.java:15` 导入 `net.minecraft.locale.Language`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/animal/allay/AllayModel.java:4` 导入 `com.mojang.math.Axis`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientCommonPacketListenerImpl.java:21` 导入 `net.minecraft.ChatFormatting`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ElderGuardianParticleGroup.java:4` 导入 `com.mojang.math.Axis`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BindGroupLayouts.java:3` 导入 `com.mojang.renderpearl.api.GpuFormat`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/AbstractBoatRenderer.java:4` 导入 `com.mojang.math.Axis`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:5` 导入 `com.mojang.renderpearl.api.textures.AddressMode`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:10` 导入 `net.minecraft.SharedConstants`

- 被引用 [命令](commands.md)：`net/minecraft/commands/CommandSourceStack.java:11` 导入 `net.minecraft.ChatFormatting`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockMath.java:3` 导入 `com.mojang.math.MatrixUtil`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:25` 导入 `net.minecraft.gametest.framework.BuiltinTestFunctions`

- 被引用 [数据生成](data.md)：`net/minecraft/data/DataGenerator.java:12` 导入 `net.minecraft.WorldVersion`

- 依赖 [方块](world-level-block.md)：`net/minecraft/gametest/framework/BlockBasedTestInstance.java:12` 导入 `net.minecraft.world.level.block.Blocks`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/gametest/framework/BlockBasedTestInstance.java:14` 导入 `net.minecraft.world.level.block.entity.TestBlockEntity`

- 依赖 [注册表](core-registries.md)：`net/minecraft/gametest/framework/BuiltinTestFunctions.java:6` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [服务端](server.md)：`net/minecraft/gametest/framework/GameTestBatchFactory.java:13` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/gametest/framework/GameTestBatchFactory.java:14` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [实体](world-entity.md)：`net/minecraft/gametest/framework/GameTestEntityBuilder.java:7` 导入 `net.minecraft.world.entity.Entity`

- 依赖 [物理](world-phys.md)：`net/minecraft/gametest/framework/GameTestEntityBuilder.java:12` 导入 `net.minecraft.world.phys.Vec3`

- 依赖 [数据生成](data.md)：`net/minecraft/gametest/framework/GameTestEnvironments.java:5` 导入 `net.minecraft.data.worldgen.BootstrapContext`

- 依赖 [数据组件](core-component.md)：`net/minecraft/gametest/framework/GameTestHelper.java:23` 导入 `net.minecraft.core.component.DataComponents`

- 依赖 [网络](network.md)：`net/minecraft/gametest/framework/GameTestHelper.java:27` 导入 `net.minecraft.network.Connection`

- 依赖 [协议](network-protocol.md)：`net/minecraft/gametest/framework/GameTestHelper.java:30` 导入 `net.minecraft.network.protocol.PacketFlow`

- 依赖 [服务端命令](server-commands.md)：`net/minecraft/gametest/framework/GameTestHelper.java:32` 导入 `net.minecraft.server.commands.FillBiomeCommand`

- 依赖 [标签](tags.md)：`net/minecraft/gametest/framework/GameTestHelper.java:37` 导入 `net.minecraft.tags.BlockTags`

- 依赖 [伤害](world-damagesource.md)：`net/minecraft/gametest/framework/GameTestHelper.java:42` 导入 `net.minecraft.world.damagesource.DamageSource`

- 依赖 [状态效果](world-effect.md)：`net/minecraft/gametest/framework/GameTestHelper.java:43` 导入 `net.minecraft.world.effect.MobEffect`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/gametest/framework/GameTestHelper.java:53` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/gametest/framework/GameTestHelper.java:62` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/gametest/framework/GameTestHelper.java:75` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/gametest/framework/GameTestHelper.java:76` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [寻路](world-level-pathfinder.md)：`net/minecraft/gametest/framework/GameTestHelper.java:78` 导入 `net.minecraft.world.level.pathfinder.Path`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/gametest/framework/GameTestServer.java:53` 导入 `net.minecraft.util.datafix.DataFixers`

- 依赖 [实体智能](world-entity-ai.md)：`net/minecraft/gametest/framework/StructureUtils.java:17` 导入 `net.minecraft.world.entity.ai.village.poi.PoiManager`

- 被引用 [二进制标签](nbt.md)：`net/minecraft/nbt/CompoundTag.java:21` 导入 `net.minecraft.CrashReport`

- 被引用 [网络](network.md)：`net/minecraft/network/Connection.java:33` 导入 `net.minecraft.SharedConstants`

- 被引用 [文本](network-chat.md)：`net/minecraft/network/chat/ChatTypeDecoration.java:7` 导入 `net.minecraft.ChatFormatting`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/PacketUtils.java:3` 导入 `net.minecraft.CrashReport`

- 依赖 [配方](world-item-crafting.md)：`net/minecraft/recipebook/PlaceRecipeHelper.java:5` 导入 `net.minecraft.world.item.crafting.Recipe`

- 依赖 [容器](world-inventory.md)：`net/minecraft/recipebook/ServerPlaceRecipe.java:10` 导入 `net.minecraft.world.inventory.RecipeBookMenu`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/Identifier.java:12` 导入 `net.minecraft.IdentifierException`

- 被引用 [服务端](server.md)：`net/minecraft/server/Bootstrap.java:12` 导入 `net.minecraft.SharedConstants`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DataPackCommand.java:29` 导入 `net.minecraft.SharedConstants`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:48` 导入 `net.minecraft.CrashReport`

- 被引用 [资源包](server-packs.md)：`net/minecraft/server/packs/PackLocationInfo.java:5` 导入 `net.minecraft.ChatFormatting`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:28` 导入 `net.minecraft.SharedConstants`

- 被引用 [工具](util.md)：`net/minecraft/util/DelegateDataOutput.java:5` 导入 `net.minecraft.SuppressForbidden`

- 被引用 [数据迁移](util-datafix.md)：`net/minecraft/util/datafix/DataFixTypes.java:11` 导入 `net.minecraft.SharedConstants`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/BossEvent.java:5` 导入 `net.minecraft.ChatFormatting`

- 被引用 [状态效果](world-effect.md)：`net/minecraft/world/effect/MobEffectCategory.java:3` 导入 `net.minecraft.ChatFormatting`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/Display.java:4` 导入 `com.mojang.math.Transformation`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/attributes/Attribute.java:4` 导入 `net.minecraft.ChatFormatting`

- 被引用 [玩家](world-entity-player.md)：`net/minecraft/world/entity/player/Inventory.java:8` 导入 `net.minecraft.CrashReport`

- 被引用 [容器](world-inventory.md)：`net/minecraft/world/inventory/AbstractContainerMenu.java:16` 导入 `net.minecraft.CrashReport`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/AdventureModePredicate.java:8` 导入 `net.minecraft.ChatFormatting`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/BaseCommandBlock.java:7` 导入 `net.minecraft.CrashReport`

- 被引用 [群系](world-level-biome.md)：`net/minecraft/world/level/biome/BiomeSource.java:15` 导入 `net.minecraft.SharedConstants`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/BedBlock.java:3` 导入 `com.mojang.math.OctahedralGroup`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BannerPatternLayers.java:10` 导入 `net.minecraft.ChatFormatting`

- 被引用 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/block/state/SolidDebugger.java:9` 导入 `net.minecraft.SharedConstants`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:22` 导入 `net.minecraft.CrashReport`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Aquifer.java:8` 导入 `net.minecraft.SharedConstants`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/LargeSpeleothemFeature.java:7` 导入 `net.minecraft.SharedConstants`

- 被引用 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/placement/FeaturePlacer.java:8` 导入 `net.minecraft.SharedConstants`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/JigsawReplacementProcessor.java:6` 导入 `net.minecraft.SharedConstants`

- 被引用 [流体材质](world-level-material.md)：`net/minecraft/world/level/material/FlowingFluid.java:12` 导入 `net.minecraft.SharedConstants`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/DataVersion.java:3` 导入 `net.minecraft.SharedConstants`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/shapes/DiscreteVoxelShape.java:3` 导入 `com.mojang.math.OctahedralGroup`

## 排错

版本不符先核验源码摘要和依赖命名空间。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic base SharedConstants
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref SharedConstants
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/SharedConstants.java:12"
```

## 包覆盖

- `com.mojang.math`：10 文件

- `com.mojang.realmsclient`：4 文件

- `com.mojang.realmsclient.client`：9 文件

- `com.mojang.realmsclient.client.worldupload`：20 文件

- `com.mojang.realmsclient.dto`：46 文件

- `com.mojang.realmsclient.exception`：5 文件

- `com.mojang.realmsclient.gui`：6 文件

- `com.mojang.realmsclient.gui.screens`：22 文件

- `com.mojang.realmsclient.gui.screens.configuration`：15 文件

- `com.mojang.realmsclient.gui.task`：3 文件

- `com.mojang.realmsclient.util`：7 文件

- `com.mojang.realmsclient.util.task`：13 文件

- `com.mojang.renderpearl`：1 文件

- `com.mojang.renderpearl.api`：2 文件

- `com.mojang.renderpearl.api.buffers`：4 文件

- `com.mojang.renderpearl.api.commands`：7 文件

- `com.mojang.renderpearl.api.device`：14 文件

- `com.mojang.renderpearl.api.pipeline`：18 文件

- `com.mojang.renderpearl.api.textures`：6 文件

- `com.mojang.renderpearl.backend`：1 文件

- `com.mojang.renderpearl.backend.api`：6 文件

- `com.mojang.renderpearl.backend.common`：4 文件

- `com.mojang.renderpearl.backend.opengl`：30 文件

- `com.mojang.renderpearl.backend.util`：2 文件

- `com.mojang.renderpearl.backend.vulkan`：26 文件

- `com.mojang.renderpearl.backend.vulkan.checkpoints`：6 文件

- `com.mojang.renderpearl.backend.vulkan.init`：4 文件

- `com.mojang.renderpearl.frontend`：7 文件

- `com.mojang.renderpearl.frontend.shaders`：4 文件

- `com.mojang.renderpearl.util`：6 文件

- `com.mojang.renderpearl.util.dx`：7 文件

- `com.mojang.renderpearl.util.dx.d3d12`：13 文件

- `com.mojang.renderpearl.util.dx.dxgi`：8 文件

- `net.minecraft`：20 文件

- `net.minecraft.gametest`：2 文件

- `net.minecraft.gametest.framework`：46 文件

- `net.minecraft.gizmos`：15 文件

- `net.minecraft.locale`：3 文件

- `net.minecraft.realms`：4 文件

- `net.minecraft.recipebook`：3 文件

- `net.minecraft.references`：5 文件
