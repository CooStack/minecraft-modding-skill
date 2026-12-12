# 结构生成 · 1.21.1

[全局地图](index.md)

## 工作流

从起点筛选追到拼图部件和包围盒。

## 关键符号（归档行号）

### `net/minecraft/world/level/levelgen/structure/Structure.java`

- class `Structure` L42–304

- method `Structure#generate` L79–104

- method `Structure#getLowestYIn5by5BoxOffset7Blocks` L174–190

- method `Structure#isValidBiome` L116–129

- method `Structure#getCornerHeights` L142–154

- field `Structure.StructureSettings#CODEC` L253–265

- field `Structure.StructureSettings#DEFAULT` L250–252

### `net/minecraft/world/level/levelgen/structure/structures/OceanMonumentPieces.java`

- class `OceanMonumentPieces` L28–1981

- method `OceanMonumentPieces.OceanMonumentSimpleRoom#postProcess` L1588–1749

- method `OceanMonumentPieces.MonumentBuilding#generateRoomGraph` L215–327

- method `OceanMonumentPieces.OceanMonumentDoubleXYRoom#postProcess` L886–996

- method `OceanMonumentPieces.OceanMonumentDoubleYZRoom#postProcess` L1097–1205

- field `OceanMonumentPieces.OceanMonumentPiece#FILL_KEEP` L1417–1422

- field `OceanMonumentPieces.MonumentBuilding#WIDTH` L160–160

### `net/minecraft/world/level/levelgen/structure/structures/StrongholdPieces.java`

- class `StrongholdPieces` L36–1909

- method `StrongholdPieces.Library#postProcess` L614–784

- method `StrongholdPieces.StrongholdPiece#generateSmallDoor` L1559–1695

- method `StrongholdPieces.PrisonHall#postProcess` L978–1090

- method `StrongholdPieces.PortalRoom#postProcess` L847–945

- field `StrongholdPieces#STRONGHOLD_PIECE_WEIGHTS` L43–65

- field `StrongholdPieces#SMALL_DOOR_WIDTH` L37–37

### `net/minecraft/world/level/levelgen/structure/structures/NetherFortressPieces.java`

- class `NetherFortressPieces` L28–1906

- method `NetherFortressPieces.CastleStalkRoom#postProcess` L1067–1256

- method `NetherFortressPieces.CastleEntrance#postProcess` L592–760

- method `NetherFortressPieces.MonsterThrone#postProcess` L1291–1391

- method `NetherFortressPieces.BridgeCrossing#postProcess` L159–227

- field `NetherFortressPieces#CASTLE_PIECE_WEIGHTS` L40–48

- field `NetherFortressPieces#BRIDGE_PIECE_WEIGHTS` L32–39

### `net/minecraft/world/level/levelgen/structure/structures/WoodlandMansionPieces.java`

- class `WoodlandMansionPieces` L34–1353

- method `WoodlandMansionPieces.MansionPiecePlacer#createMansion` L417–636

- method `WoodlandMansionPieces.MansionPiecePlacer#createRoof` L679–895

- method `WoodlandMansionPieces.MansionPiecePlacer#addRoom1x2` L961–1101

- method `WoodlandMansionPieces.MansionGrid#identifyRooms` L306–403

- field `WoodlandMansionPieces.MansionGrid#DEFAULT_SIZE` L101–101

- field `WoodlandMansionPieces.MansionGrid#CLEAR` L102–102

### `net/minecraft/world/level/levelgen/structure/structures/MineshaftPieces.java`

- class `MineshaftPieces` L42–1350

- method `MineshaftPieces.MineShaftCorridor#addChildren` L169–351

- method `MineshaftPieces.MineShaftRoom#addChildren` L1048–1198

- method `MineshaftPieces.MineShaftCrossing#postProcess` L789–915

- method `MineshaftPieces.MineShaftCrossing#addChildren` L684–786

- field `MineshaftPieces#LOGGER` L43–43

- field `MineshaftPieces#DEFAULT_SHAFT_WIDTH` L44–44

### `net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java`

- class `StructureTemplate` L54–845

- method `StructureTemplate#placeInWorld` L222–374

- method `StructureTemplate#save` L597–692

- method `StructureTemplate#fillFromWorld` L83–124

- method `StructureTemplate#processBlockInfos` L404–439

- field `StructureTemplate#PALETTE_TAG` L55–55

- field `StructureTemplate#PALETTE_LIST_TAG` L56–56

## 跨模块关系（静态导入证据）

- 被引用 [进度](advancements.md)：`net/minecraft/advancements/critereon/LocationPredicate.java:17` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/screens/PresetFlatWorldScreen.java:40` 导入 `net.minecraft.world.level.levelgen.structure.StructureSet`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/debug/StructureRenderer.java:18` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [命令](commands.md)：`net/minecraft/commands/arguments/ResourceArgument.java:33` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [核心容器](core.md)：`net/minecraft/core/BlockPos.java:25` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [注册表](core-registries.md)：`net/minecraft/core/registries/BuiltInRegistries.java:101` 导入 `net.minecraft.world.level.levelgen.structure.StructureType`

- 被引用 [数据生成](data.md)：`net/minecraft/data/Main.java:64` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestHelper.java:57` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/common/custom/StructuresDebugPayload.java:9` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/RegistryDataLoader.java:59` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [服务端](server.md)：`net/minecraft/server/MinecraftServer.java:156` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplateManager`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/CloneCommands.java:31` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:93` 导入 `net.minecraft.world.level.levelgen.structure.StructureStart`

- 被引用 [标签](tags.md)：`net/minecraft/tags/StructureTags.java:5` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/npc/VillagerTrades.java:60` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/NaturalSpawner.java:41` 导入 `net.minecraft.world.level.levelgen.structure.BuiltinStructures`

- 被引用 [方块](world-level-block.md)：`net/minecraft/world/level/block/JigsawBlock.java:18` 导入 `net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplate`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/JigsawBlockEntity.java:19` 导入 `net.minecraft.world.level.levelgen.structure.pools.JigsawPlacement`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/ChunkAccess.java:52` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/Beardifier.java:11` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/feature/FossilFeature.java:14` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 依赖 [基础设施](base.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:12` 导入 `net.minecraft.SharedConstants`

- 依赖 [核心容器](core.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:14` 导入 `net.minecraft.core.BlockPos`

- 依赖 [世界](world-level.md)：`net/minecraft/world/level/levelgen/structure/BoundingBox.java:18` 导入 `net.minecraft.world.level.ChunkPos`

- 依赖 [注册表](core-registries.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:3` 导入 `net.minecraft.core.registries.Registries`

- 依赖 [资源标识](resources.md)：`net/minecraft/world/level/levelgen/structure/BuiltinStructureSets.java:4` 导入 `net.minecraft.resources.ResourceKey`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/world/level/levelgen/structure/LegacyStructureDataHandler.java:17` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [数据迁移](util-datafix.md)：`net/minecraft/world/level/levelgen/structure/LegacyStructureDataHandler.java:20` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/world/level/levelgen/structure/LegacyStructureDataHandler.java:23` 导入 `net.minecraft.world.level.storage.DimensionDataStorage`

- 依赖 [工具](util.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:14` 导入 `net.minecraft.util.RandomSource`

- 依赖 [方块](world-level-block.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:18` 导入 `net.minecraft.world.level.block.Rotation`

- 依赖 [区块](world-level-chunk.md)：`net/minecraft/world/level/levelgen/structure/PoolElementStructurePiece.java:19` 导入 `net.minecraft.world.level.chunk.ChunkGenerator`

- 依赖 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/structure/ScatteredFeaturePiece.java:7` 导入 `net.minecraft.world.level.levelgen.Heightmap`

- 依赖 [实体](world-entity.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:24` 导入 `net.minecraft.world.entity.MobCategory`

- 依赖 [群系](world-level-biome.md)：`net/minecraft/world/level/levelgen/structure/Structure.java:29` 导入 `net.minecraft.world.level.biome.Biome`

- 依赖 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:29` 导入 `net.minecraft.world.level.block.entity.BlockEntity`

- 依赖 [方块状态](world-level-block-state.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:32` 导入 `net.minecraft.world.level.block.state.BlockState`

- 依赖 [流体材质](world-level-material.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:37` 导入 `net.minecraft.world.level.material.FluidState`

- 依赖 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/levelgen/structure/StructurePiece.java:38` 导入 `net.minecraft.world.level.storage.loot.LootTable`

- 依赖 [命令](commands.md)：`net/minecraft/world/level/levelgen/structure/TemplateStructurePiece.java:6` 导入 `net.minecraft.commands.arguments.blocks.BlockStateParser`

- 依赖 [特征生成](world-level-levelgen-feature.md)：`net/minecraft/world/level/levelgen/structure/pieces/PieceGenerator.java:7` 导入 `net.minecraft.world.level.levelgen.feature.configurations.FeatureConfiguration`

- 依赖 [服务端](server.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:4` 导入 `net.minecraft.server.MinecraftServer`

- 依赖 [服务端世界](server-level.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:5` 导入 `net.minecraft.server.level.ServerLevel`

- 依赖 [资源包](server-packs.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:6` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 依赖 [放置规则](world-level-levelgen-placement.md)：`net/minecraft/world/level/levelgen/structure/pools/FeaturePoolElement.java:22` 导入 `net.minecraft.world.level.levelgen.placement.PlacedFeature`

- 依赖 [数据生成](data.md)：`net/minecraft/world/level/levelgen/structure/pools/JigsawPlacement.java:15` 导入 `net.minecraft.data.worldgen.Pools`

- 依赖 [物理](world-phys.md)：`net/minecraft/world/level/levelgen/structure/pools/JigsawPlacement.java:41` 导入 `net.minecraft.world.phys.AABB`

- 依赖 [游戏规则](world.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:11` 导入 `net.minecraft.world.RandomizableContainer`

- 依赖 [物品](world-item.md)：`net/minecraft/world/level/levelgen/structure/structures/EndCityPieces.java:15` 导入 `net.minecraft.world.item.ItemStack`

- 依赖 [标签](tags.md)：`net/minecraft/world/level/levelgen/structure/structures/MineshaftPieces.java:13` 导入 `net.minecraft.tags.BiomeTags`

- 依赖 [玩家](world-entity-player.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplate.java:35` 导入 `net.minecraft.world.entity.player.Player`

- 被引用 [战利品](world-level-storage-loot.md)：`net/minecraft/world/level/storage/loot/functions/ExplorationMapFunction.java:19` 导入 `net.minecraft.world.level.levelgen.structure.Structure`

- 被引用 [物理](world-phys.md)：`net/minecraft/world/phys/AABB.java:8` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/ticks/LevelTicks.java:29` 导入 `net.minecraft.world.level.levelgen.structure.BoundingBox`

## 排错

跨区块缺块时核对裁剪范围。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic world-level-levelgen-structure Structure
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref Structure
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/world/level/levelgen/structure/Structure.java:42"
```

## 包覆盖

- `net.minecraft.world.level.levelgen.structure`：21 文件

- `net.minecraft.world.level.levelgen.structure.pieces`：7 文件

- `net.minecraft.world.level.levelgen.structure.placement`：6 文件

- `net.minecraft.world.level.levelgen.structure.pools`：12 文件

- `net.minecraft.world.level.levelgen.structure.pools.alias`：7 文件

- `net.minecraft.world.level.levelgen.structure.structures`：32 文件

- `net.minecraft.world.level.levelgen.structure.templatesystem`：33 文件

- `net.minecraft.world.level.levelgen.structure.templatesystem.rule.blockentity`：7 文件
