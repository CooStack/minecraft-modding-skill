# 数据迁移 · 26.4

[全局地图](index.md)

## 工作流

从存档版本追到模式选择和转换链。

## 关键符号（归档行号）

### `net/minecraft/util/datafix/DataFixers.java`

- class `DataFixers` L432–1700

- method `DataFixers#addFixers` L461–1678

- method `DataFixers#optimize` L450–459

- method `DataFixers#getDataFixer` L442–444

- method `DataFixers#getFileFixer` L446–448

- field `DataFixers#SAME` L433–433

- field `DataFixers#SAME_NAMESPACED` L434–434

### `net/minecraft/util/datafix/fixes/BlockStateData.java`

- class `BlockStateData` L12–9446

- method `BlockStateData#bootstrap8` L4998–6583

- method `BlockStateData#bootstrap3_2` L1920–3401

- method `BlockStateData#bootstrapC` L8358–9103

- method `BlockStateData#bootstrap6` L4088–4776

- field `BlockStateData#ID_BY_OLD` L15–17

- field `BlockStateData#ID_BY_OLD_NAME` L18–20

### `net/minecraft/util/datafix/fixes/ChunkPalettedStorageFix.java`

- class `ChunkPalettedStorageFix` L40–1183

- method `ChunkPalettedStorageFix.UpgradeChunk#UpgradeChunk` L844–1109

- method `ChunkPalettedStorageFix.MappingConstants#mapDoor` L312–570

- method `ChunkPalettedStorageFix.MappingConstants#addBeds` L572–621

- method `ChunkPalettedStorageFix.Section#upgrade` L759–803

- field `ChunkPalettedStorageFix.MappingConstants#FLOWER_POT_MAP` L214–237

- field `ChunkPalettedStorageFix.MappingConstants#DYE_COLOR_MAP` L261–278

### `net/minecraft/util/datafix/fixes/ItemStackComponentizationFix.java`

- class `ItemStackComponentizationFix` L26–810

- method `ItemStackComponentizationFix#fixItemStack` L104–218

- method `ItemStackComponentizationFix#fixBlockEntityTag` L270–327

- method `ItemStackComponentizationFix#fixMapDecorationType` L481–518

- method `ItemStackComponentizationFix#fixBlockStatePredicate` L400–436

- field `ItemStackComponentizationFix#BOOLEAN_BLOCK_STATE_PROPERTIES` L49–97

- field `ItemStackComponentizationFix#BUCKETED_MOB_IDS` L38–45

### `net/minecraft/util/datafix/fixes/ChunkHeightAndBiomeFix.java`

- class `ChunkHeightAndBiomeFix` L41–581

- method `ChunkHeightAndBiomeFix#makeRule` L108–197

- method `ChunkHeightAndBiomeFix#updateChunkTag` L262–337

- method `ChunkHeightAndBiomeFix#getBiomeContainers` L220–256

- method `ChunkHeightAndBiomeFix#makeBiomeContainer` L412–448

- field `ChunkHeightAndBiomeFix#BLOCKS_BEFORE_FEATURE_STATUS` L61–96

- field `ChunkHeightAndBiomeFix#HEIGHTMAP_TYPES` L52–54

### `net/minecraft/util/datafix/fixes/ItemStackTheFlatteningFix.java`

- class `ItemStackTheFlatteningFix` L21–441

- method `ItemStackTheFlatteningFix#makeRule` L404–431

- method `ItemStackTheFlatteningFix#updateItem` L433–440

- method `ItemStackTheFlatteningFix#ItemStackTheFlatteningFix` L400–402

- field `ItemStackTheFlatteningFix#MAP` L22–343

- field `ItemStackTheFlatteningFix#DAMAGE_IDS` L345–398

### `net/minecraft/util/datafix/fixes/WorldGenSettingsFix.java`

- class `WorldGenSettingsFix` L26–426

- method `WorldGenSettingsFix#fix` L87–209

- method `WorldGenSettingsFix#fixFlatStructures` L275–383

- method `WorldGenSettingsFix#vanillaLevels` L215–273

- method `WorldGenSettingsFix#noise` L60–73

- field `WorldGenSettingsFix#DEFAULTS` L36–46

- field `WorldGenSettingsFix.StructureFeatureConfiguration#CODEC` L404–411

## 跨模块关系（静态导入证据）

- 被引用 [客户端](client.md)：`net/minecraft/client/HotbarManager.java:13` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/components/debug/DebugScreenEntryList.java:26` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [数据生成](data.md)：`net/minecraft/data/structures/NbtToSnbt.java:27` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [基础设施](base.md)：`net/minecraft/gametest/framework/GameTestServer.java:53` 导入 `net.minecraft.util.datafix.DataFixers`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:45` 导入 `net.minecraft.util.datafix.DataFixers`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ChunkMap.java:71` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:37` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [工具](util.md)：`net/minecraft/util/Util.java:91` 导入 `net.minecraft.util.datafix.DataFixers`

- 依赖 [基础设施](base.md)：`net/minecraft/util/datafix/DataFixTypes.java:11` 导入 `net.minecraft.SharedConstants`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/util/datafix/DataFixTypes.java:12` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [工具](util.md)：`net/minecraft/util/datafix/DataFixers.java:23` 导入 `net.minecraft.util.Util`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomSequences.java:12` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityType.java:28` 导入 `net.minecraft.util.datafix.fixes.References`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/village/poi/PoiManager.java:31` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/TicketStorage.java:27` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BlockEntityTypes.java:11` 导入 `net.minecraft.util.datafix.fixes.References`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/storage/RecreatingSimpleRegionStorage.java:9` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [世界生成](world-level-levelgen.md)：`net/minecraft/world/level/levelgen/WorldGenSettings.java:10` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/loader/TemplateSource.java:22` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:11` 导入 `net.minecraft.util.datafix.DataFixTypes`

## 排错

升级丢字段检查目标类型与版本边界。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic util-datafix DataFixers
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref DataFixers
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/util/datafix/DataFixers.java:432"
```

## 包覆盖

- `net.minecraft.util.datafix`：6 文件

- `net.minecraft.util.datafix.fixes`：288 文件

- `net.minecraft.util.datafix.schemas`：126 文件
