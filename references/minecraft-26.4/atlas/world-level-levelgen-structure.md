# 结构生成 · 26.4

[全局地图](index.md)

## 工作流

从起点筛选追到拼图部件和包围盒。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/structure/Structure.java`

- class `Structure` L48–358

- method `Structure#generate` L85–122

- method `Structure.GenerationContext#GenerationContext` L218–244

- method `Structure.GenerationContext#couldStructureExistInColumn` L261–276

- method `Structure#getLowestYIn5by5Box` L181–194

- field `Structure.StructureSettings#CODEC` L307–319

- field `Structure.StructureSettings#DEFAULT` L304–306

### `net/minecraft/world/level/levelgen/structure/structures/OceanMonumentPieces.java`

- class `OceanMonumentPieces` L29–1988

- method `OceanMonumentPieces.OceanMonumentSimpleRoom#postProcess` L1598–1759

- method `OceanMonumentPieces.MonumentBuilding#generateRoomGraph` L228–341

- method `OceanMonumentPieces.OceanMonumentDoubleXYRoom#postProcess` L900–1008

- method `OceanMonumentPieces.OceanMonumentDoubleYZRoom#postProcess` L1109–1215

- field `OceanMonumentPieces.OceanMonumentPiece#FILL_KEEP` L1427–1432

- field `OceanMonumentPieces.MonumentBuilding#WIDTH` L173–173

### `net/minecraft/world/level/levelgen/structure/structures/StrongholdPieces.java`

- class `StrongholdPieces` L38–1733

- method `StrongholdPieces.Library#postProcess` L602–718

- method `StrongholdPieces.RoomCrossing#postProcess` L1056–1149

- method `StrongholdPieces.PortalRoom#postProcess` L779–871

- method `StrongholdPieces.StrongholdPiece#generateSmallDoor` L1442–1517

- field `StrongholdPieces#STRONGHOLD_PIECE_WEIGHTS` L45–67

- field `StrongholdPieces.StrongholdPiece.SmallDoorType#LEGACY_CODEC` L1714–1716

### `net/minecraft/world/level/levelgen/structure/structures/NetherFortressPieces.java`

- class `NetherFortressPieces` L28–1607

- method `NetherFortressPieces.CastleStalkRoom#postProcess` L894–1021

- method `NetherFortressPieces.CastleEntrance#postProcess` L506–594

- method `NetherFortressPieces.NetherBridgePiece#generateChildForward` L1221–1284

- method `NetherFortressPieces.NetherBridgePiece#generateChildLeft` L1286–1349

- field `NetherFortressPieces#CASTLE_PIECE_WEIGHTS` L40–48

- field `NetherFortressPieces#BRIDGE_PIECE_WEIGHTS` L32–39

### `net/minecraft/world/level/levelgen/structure/structures/WoodlandMansionPieces.java`

- class `WoodlandMansionPieces` L31–1303

- method `WoodlandMansionPieces.MansionPiecePlacer#createRoof` L660–871

- method `WoodlandMansionPieces.MansionPiecePlacer#createMansion` L412–617

- method `WoodlandMansionPieces.MansionPiecePlacer#addRoom1x2` L930–1048

- method `WoodlandMansionPieces.MansionGrid#identifyRooms` L298–395

- field `WoodlandMansionPieces.MansionGrid#DEFAULT_SIZE` L98–98

- field `WoodlandMansionPieces.MansionGrid#CLEAR` L99–99

### `net/minecraft/world/level/levelgen/structure/structures/MineshaftPieces.java`

- class `MineshaftPieces` L39–1245

- method `MineshaftPieces.MineShaftCorridor#addChildren` L166–348

- method `MineshaftPieces.MineShaftRoom#addChildren` L976–1098

- method `MineshaftPieces.MineShaftCrossing#postProcess` L731–849

- method `MineshaftPieces.MineShaftCrossing#addChildren` L640–728

- field `MineshaftPieces#DEFAULT_SHAFT_WIDTH` L40–40

- field `MineshaftPieces#DEFAULT_SHAFT_HEIGHT` L41–41

### `net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java`

- class `StructureTemplate` L69–912

- method `StructureTemplate#placeInWorld` L257–415

- method `StructureTemplate#save` L636–712

- method `StructureTemplate#processBlockInfos` L443–487

- method `StructureTemplate#placeEntities` L489–529

- field `StructureTemplate.Palette#jigsaws` L843–845

- field `StructureTemplate#LOGGER` L70–70

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/predicates/LocationPredicate.java:16` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:40` 导入 `net.minecraft.world.level.levelgen.structure.StructureSet`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/Octree.java:8` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:34` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockPos.java:23` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:138` 导入 `net.minecraft.world.level.levelgen.structure.StructureType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:64` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:76` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:87` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:172` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplateManager`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:35` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:102` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplateManager`

- 被引用 [标签](tags.md)：`net/minecraft/tags/StructureTags.java:5` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [工具](util.md)：`net/minecraft/util/debug/DebugStructureInfo.java:7` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/animal/feline/CatVariants.java:16` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [物品](world-item.md)：`net/minecraft/world/item/trading/VillagerTrades.java:37` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/EmptyStructureManager.java:5` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/JigsawBlock.java:17` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplate`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/JigsawBlockEntity.java:21` 导入 `net.minecraft.world.level.levelgen.structure.pools.JigsawPlacement`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:50` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Beardifier.java:17` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/BlockReplacement.java:6` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.RuleTest`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:13` 导入 `net.minecraft.core.BlockPos`

- 依赖 [网络](network.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:17` 导入 `net.minecraft.network.codec.StreamCodec`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:18` 导入 `net.minecraft.util.DevUtil`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:20` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:3` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:4` 导入 `net.minecraft.resources.Identifier`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:9` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:17` 导入 `net.minecraft.world.level.block.Rotation`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:18` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/structure/ScatteredFeaturePiece.java:7` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:26` 导入 `net.minecraft.world.entity.MobCategory`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:32` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:25` 导入 `net.minecraft.world.level.block.entity.ChestBlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:27` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:33` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:34` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/levelgen/structure/TemplateStructurePiece.java:6` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:4` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/levelgen/structure/pools/FeaturePoolElement.java:12` 导入 `net.minecraft.data.worldgen.Pools`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/structure/pools/FeaturePoolElement.java:21` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/levelgen/structure/pools/JigsawPlacement.java:39` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:11` 导入 `net.minecraft.world.RandomizableContainer`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:16` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/levelgen/structure/structures/MineshaftPieces.java:9` 导入 `net.minecraft.tags.BiomeTags`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/JigsawReplacementProcessor.java:6` 导入 `net.minecraft.SharedConstants`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java:43` 导入 `net.minecraft.world.entity.player.Player`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java:60` 导入 `net.minecraft.world.level.storage.TagValueInput`

- 依赖 [资源包](server-packs.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplateManager.java:26` 导入 `net.minecraft.server.packs.PackType`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/loader/TemplateSource.java:22` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:18` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/AABB.java:8` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/ticks/LevelTicks.java:30` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

## 排错

跨区块缺块时核对裁剪范围。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic world-level-levelgen-structure Structure
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref Structure
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/world/level/levelgen/structure/Structure.java:48"
```

## 包覆盖

- `net.minecraft.world.level.levelgen.structure`：18 文件

- `net.minecraft.world.level.levelgen.structure.pieces`：5 文件

- `net.minecraft.world.level.levelgen.structure.placement`：8 文件

- `net.minecraft.world.level.levelgen.structure.pools`：12 文件

- `net.minecraft.world.level.levelgen.structure.pools.alias`：7 文件

- `net.minecraft.world.level.levelgen.structure.structures`：32 文件

- `net.minecraft.world.level.levelgen.structure.templatesystem`：40 文件

- `net.minecraft.world.level.levelgen.structure.templatesystem.loader`：5 文件

- `net.minecraft.world.level.levelgen.structure.templatesystem.rule.blockentity`：7 文件
