# Datagen：从任务到产物

先确认构建脚本、已注册的运行配置和资源源集。**不要将生成器放进正常游戏初始化链。** 先查 `route datagen` 获取接线，再查 `route tags` 等选 provider。示例命令从技能目录执行：

```powershell
python -X utf8 scripts/mc_framework.py route datagen -v 1.21.1 -l fabric
python -X utf8 scripts/mc_framework.py show 'FabricDataGenerator$Pack$RegistryDependentFactory#create' -v 1.21.1 -l fabric
python -X utf8 scripts/mc_framework.py show 'GatherDataEvent#*' -v 1.21.1 -l neoforge --limit 40
python -X utf8 scripts/mc_framework.py show 'PackGatherer$WithRegistries#addProvider' -v 26.4 -l neoforge --json
```

## 四条接线

| 组合 | 从哪里开始 | 下一步及差异 |
|---|---|---|
| 1.21.1 Fabric | 查 `fabric.mod.json` 的 `fabric-datagen` 入口，定位 `DataGeneratorEntrypoint#onInitializeDataGenerator` | `FabricDataGenerator#createPack` → `FabricDataGenerator$Pack#addProvider`。构造参数从 `FabricDataOutput` 和按需的 registry future 开始查；映射后的覆写方法看 Yarn 父类。 |
| 26.4 Fabric | 同样从 `DataGeneratorEntrypoint` 到 pack | 输出用 `FabricPackOutput`，分普通 `Factory` 与 `RegistryDependentFactory`。模型和声音位于 `api.client.datagen`，检查客户端源集；动态条目区分 `buildRegistry` 与 `buildReloadableRegistry`。 |
| 1.21.1 NeoForge | 模组事件总线的 `GatherDataEvent` | `includeClient()` / `includeServer()` 选择产物；`getGenerator()` 取得生成器，`getLookupProvider()` 传注册表依赖，资源引用按需传 `getExistingFileHelper()`。事件 `addProvider` 接受 provider 实例，另查 `createProvider` 重载。 |
| 26.4 NeoForge | 在模组事件总线区分 `GatherDataEvent$Client` 和 `$Server`，对照 `DataClient`、`DataServer` 运行配置 | `GatherDataEvent#addProvider` 接收 `DataProvider$Factory`，带注册表的重载追 `PackGatherer$WithRegistries`；`registries()` 提供 future，`subpack` 选择子包。注册表收集另查 `GatherDataRegistryEntriesEvent#add`。不要照搬旧版 `includeClient` 分支。 |

## 按产物选择

| 任务词 | Fabric 1.21.1 → 26.4 | NeoForge 1.21.1 → 26.4 |
|---|---|---|
| `recipes` | `FabricRecipeProvider` → `createRecipeProvider`，检查两个 bootstrap 上下文 | 同版原版 `RecipeProvider`，条件与包装从 `IConditionBuilder` → `IRecipeOutputExtension`、`ScopedRecipeOutput` |
| `tags` | `FabricTagProvider` → `FabricTagsProvider`，连同内部 `BlockTagProvider` → `BlockTagsProvider` | `createBlockAndItemTags` → `BlockTagsProvider`、`ItemTagsProvider`；查构造器所需依赖 |
| `loot` | `FabricBlockLootTableProvider` → `datagen.v1.provider.FabricBlockLootSubProvider`；不要误用同名 `loot` 接口 | 自有表查原版 `LootTableProvider`；修改既有掉落查 `GlobalLootModifierProvider` |
| `models` | `FabricModelProvider` 的 `generateBlockStateModels` / `generateItemModels`，注意新版包名 | `BlockStateProvider`、`ItemModelProvider` → 原版模型生成器与 `ExtendedModelTemplateBuilder` |
| `language` | `FabricLanguageProvider#generateTranslations` | `LanguageProvider#addTranslations` |
| `advancement` | `FabricAdvancementProvider#generateAdvancement` | `AdvancementProvider`，26.4 先查同版原版图谱 |
| `dynamic` | `FabricDynamicRegistryProvider#configure`，检查 bootstrap 后实际选择导出的条目 | `DatapackBuiltinEntriesProvider` → `forWorldLayer` / `forReloadableLayer` |
| `conditions` | `FabricCodecDataProvider`、`ResourceConditions` | `JsonCodecProvider`、`ICondition`；另查 `DataMapProvider` 生成数据映射 |
| 声音与粒子 | 26.4 查 `FabricSoundsProvider#configure`，粒子注册和粒子描述 JSON 分开 | `SoundDefinitionsProvider`、`ParticleDescriptionProvider`、`SpriteSourceProvider` |

## 示例：给新方块补齐数据

1. 先检查方块、对应物品和本模组创造栏的注册链。确认同一个命名空间及路径，不用生成资源代替注册。
2. 按 `models` 和 `language` 找客户端资产入口，检查 `assets/<id>/blockstates`、模型引用、物品表现和翻译。物品表现格式按游戏版本核对，不能直接搬运旧模型路径。
3. 按 `tags`、`loot`、`recipes` 找数据包入口；先生成方块标签再关联物品标签。检查 `data/<id>/` 下的标识符、注册表引用、条件和同名文件。运行时修改事件不是生成器。
4. 查系统 `gradle tasks --all` 和项目运行配置。确认生成输出目录被相应资源源集收录，避免手写和生成文件路径冲突。客户端启动受技能验证范围限制，未经授权不要运行客户端 Datagen。
5. 获得可用产物后检查 JSON 可解析、引用能解析、资源处理后确实进入模组包；同一输入再生成时不应有意外差异。若输出为空，依次查入口元数据或事件总线、侧别、provider 是否加入 pack、条件过滤、输出路径和源集。
