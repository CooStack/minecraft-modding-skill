# 数据迁移 · 1.21.1

[全局地图](index.md)

## 工作流

从存档版本追到模式选择和转换链。

## 关键符号（归档行号）

### `net/minecraft/util/datafix/DataFixers.java`

- class `DataFixers` L315–1370

- method `DataFixers#addFixers` L345–1357

- method `DataFixers#optimize` L334–343

- method `DataFixers#createFixerUpper` L328–332

- method `DataFixers#getDataFixer` L324–326

- field `DataFixers#SAME` L316–316

- field `DataFixers#SAME_NAMESPACED` L317–317

### `net/minecraft/util/datafix/fixes/BlockStateData.java`

- class `BlockStateData` L12–9622

- method `BlockStateData#bootstrap3` L962–3026

- method `BlockStateData#bootstrap8` L4832–6020

- method `BlockStateData#bootstrap6` L3847–4602

- method `BlockStateData#bootstrap11` L7415–8167

- field `BlockStateData#LOGGER` L13–13

- field `BlockStateData#MAP` L14–14

### `net/minecraft/util/datafix/fixes/ChunkPalettedStorageFix.java`

- class `ChunkPalettedStorageFix` L34–1046

- method `ChunkPalettedStorageFix#mapDoor` L153–374

- method `ChunkPalettedStorageFix.UpgradeChunk#UpgradeChunk` L749–967

- method `ChunkPalettedStorageFix.Section#upgrade` L662–708

- method `ChunkPalettedStorageFix#addBeds` L376–417

- field `ChunkPalettedStorageFix#FLOWER_POT_MAP` L56–79

- field `ChunkPalettedStorageFix#DYE_COLOR_MAP` L103–120

### `net/minecraft/util/datafix/fixes/ItemStackComponentizationFix.java`

- class `ItemStackComponentizationFix` L28–824

- method `ItemStackComponentizationFix#fixItemStack` L106–220

- method `ItemStackComponentizationFix#fixBlockEntityTag` L265–324

- method `ItemStackComponentizationFix#fixMapDecorationType` L474–511

- method `ItemStackComponentizationFix#fixBlockStatePredicate` L393–429

- field `ItemStackComponentizationFix#BOOLEAN_BLOCK_STATE_PROPERTIES` L51–99

- field `ItemStackComponentizationFix#BUCKETED_MOB_IDS` L40–47

### `net/minecraft/util/datafix/fixes/ChunkHeightAndBiomeFix.java`

- class `ChunkHeightAndBiomeFix` L41–574

- method `ChunkHeightAndBiomeFix#makeRule` L108–196

- method `ChunkHeightAndBiomeFix#updateChunkTag` L259–330

- method `ChunkHeightAndBiomeFix#makeBiomeContainer` L405–441

- method `ChunkHeightAndBiomeFix#getBiomeContainers` L219–253

- field `ChunkHeightAndBiomeFix#BLOCKS_BEFORE_FEATURE_STATUS` L61–96

- field `ChunkHeightAndBiomeFix#HEIGHTMAP_TYPES` L52–54

### `net/minecraft/util/datafix/fixes/WorldGenSettingsFix.java`

- class `WorldGenSettingsFix` L29–449

- method `WorldGenSettingsFix#fix` L91–219

- method `WorldGenSettingsFix#fixFlatStructures` L288–403

- method `WorldGenSettingsFix#vanillaLevels` L225–286

- method `WorldGenSettingsFix#noise` L64–77

- field `WorldGenSettingsFix#DEFAULTS` L39–49

- field `WorldGenSettingsFix.StructureFeatureConfiguration#CODEC` L427–434

### `net/minecraft/util/datafix/fixes/ItemStackTheFlatteningFix.java`

- class `ItemStackTheFlatteningFix` L23–445

- method `ItemStackTheFlatteningFix#makeRule` L407–434

- method `ItemStackTheFlatteningFix#updateItem` L437–444

- method `ItemStackTheFlatteningFix#ItemStackTheFlatteningFix` L402–404

- field `ItemStackTheFlatteningFix#MAP` L24–345

- field `ItemStackTheFlatteningFix#DAMAGE_IDS` L347–400

## 跨模块关系（静态导入证据）

- 被引用 [基础设施](base.md)：`net/minecraft/Util.java:83` 导入 `net.minecraft.util.datafix.DataFixers`

- 被引用 [客户端](client.md)：`net/minecraft/client/HotbarManager.java:13` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [数据生成](data.md)：`net/minecraft/data/structures/StructureUpdater.java:8` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:43` 导入 `net.minecraft.util.datafix.DataFixers`

- 被引用 [服务端世界](server-level.md)：`net/minecraft/server/level/ServerLevel.java:78` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [统计](stats.md)：`net/minecraft/stats/ServerStatsCounter.java:31` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 依赖 [工具](util.md)：`net/minecraft/util/datafix/ComponentDataFixUtils.java:11` 导入 `net.minecraft.util.GsonHelper`

- 依赖 [基础设施](base.md)：`net/minecraft/util/datafix/DataFixTypes.java:11` 导入 `net.minecraft.SharedConstants`

- 依赖 [二进制标签](nbt.md)：`net/minecraft/util/datafix/DataFixTypes.java:12` 导入 `net.minecraft.nbt.CompoundTag`

- 依赖 [核心容器](core.md)：`net/minecraft/util/datafix/fixes/BlendingDataFix.java:14` 导入 `net.minecraft.core.SectionPos`

- 依赖 [资源标识](resources.md)：`net/minecraft/util/datafix/schemas/NamespacedSchema.java:10` 导入 `net.minecraft.resources.ResourceLocation`

- 被引用 [工具](util.md)：`net/minecraft/util/worldupdate/WorldUpgrader.java:35` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [游戏规则](world.md)：`net/minecraft/world/RandomSequences.java:13` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [实体](world-entity.md)：`net/minecraft/world/entity/EntityType.java:32` 导入 `net.minecraft.util.datafix.fixes.References`

- 被引用 [实体智能](world-entity-ai.md)：`net/minecraft/world/entity/ai/village/poi/PoiManager.java:29` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [世界](world-level.md)：`net/minecraft/world/level/ForcedChunksSavedData.java:7` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [方块实体](world-level-block-entity.md)：`net/minecraft/world/level/block/entity/BlockEntityType.java:14` 导入 `net.minecraft.util.datafix.fixes.References`

- 被引用 [区块](world-level-chunk.md)：`net/minecraft/world/level/chunk/storage/ChunkStorage.java:18` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/LegacyStructureDataHandler.java:20` 导入 `net.minecraft.util.datafix.DataFixTypes`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/CommandStorage.java:10` 导入 `net.minecraft.util.datafix.DataFixTypes`

## 排错

升级丢字段检查目标类型与版本边界。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic util-datafix DataFixers
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref DataFixers
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/util/datafix/DataFixers.java:315"
```

## 包覆盖

- `net.minecraft.util.datafix`：7 文件

- `net.minecraft.util.datafix.fixes`：209 文件

- `net.minecraft.util.datafix.schemas`：90 文件
