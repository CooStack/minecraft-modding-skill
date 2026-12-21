# 世界实现指南：从生成到存档

按目标选入口。只想加矿脉，读第 1 节；想改变出现在哪种气候，读第 2 节；需要跨区块、可定位的遗迹，读第 3 节；运行中的机器从第 4～7 节开始。文中 `类:行号` 指源码包内 Java 行号，双数按 **1.21.1 / 26.4** 排列。查完整包名、重载和相邻声明用 [1.21.1 Atlas](../minecraft-1.21.1/atlas/index.md) 或 [26.4 Atlas](../minecraft-26.4/atlas/index.md)。两份源码 ZIP 的 SHA-256 已对照各自 Atlas `meta`，前缀分别为 `ace808c11f4d`、`16ddd963a1db`。这是原版路径指南，不假定加载器注册事件、注入 API 或其他映射名相同。

## 1. 世界生成：矿脉、植被和地形

### 在指定群系添加矿脉

1. **决定生成什么。** 优先用 `OreFeature` 与 `OreConfiguration`。为不同基岩材料分别配置目标测试和替换状态，例如普通石材与深层石材各一条 `TagMatchTest`。矿脉大小控制单次尝试的形状，实际产量按成功替换的方块数统计。配置实例属于 `ConfiguredFeature`；改产物、目标或大小从这里入手。
2. **决定在哪尝试。** `PlacedFeature` 引用上一步并带有有序的 `PlacementModifier`。典型顺序：`CountPlacement` 重复候选 → `InSquarePlacement` 打散水平位置 → `HeightRangePlacement` 抽取高度 → `BiomeFilter` 检查最终位置。稀疏分布可用 `RarityFilter`。把水平随机移到重复之前会让多个候选共享水平起点；把过滤移到坐标变换之前会按变换前的位置检查群系。用 `VerticalAnchor` 区分绝对高度和距维度底部的高度。
3. **决定何时由谁调用。** 在 `worldgen/configured_feature`、`worldgen/placed_feature` 分别注册数据包条目，再把后者接入目标群系的 `GenerationStep.Decoration.UNDERGROUND_ORES` 装饰步骤。自建群系看 `BiomeGenerationSettings.Builder.addFeature`（96 / 79），已有群系用目标加载器已验证的修改入口。不同群系共享特征时保持相对顺序一致，排序冲突查 `FeatureSorter`。
4. **验证执行链。** `ChunkGenerator.applyBiomeDecoration`（316 / 363）按装饰步骤处理结构和特征。1.21.1 在 391 调 `PlacedFeature.placeWithBiomeCheck`（40），48 用 `flatMap` 逐级展开候选；26.4 在 380 建立 `FeaturePlacer`，436 调它的 `placeWithBiomeCheck`（32）。新版不能继续把执行逻辑写成旧版 `PlacedFeature` 的实例调用。

两版 `BiomeFilter:22` 都取 `topFeature()`，25 用 `hasFeature` 检查当前位置群系的生成设置中是否已包含该特征。特征须事先接入群系，缺失顶层上下文时过滤会失败。手动调用普通 `place` 或嵌套子特征时，不要给没有该上下文的子项照搬顶层过滤器。

**树和地表斑块**：保留配置与放置两层，将高度范围换成合适的 `HeightmapPlacement`，用 `BlockPredicateFilter` 检查基底和空间。水面与海床要分别选用对应的高度图。高度图返回所选表面上方的位置，检查脚下材料时向下取一格。自定义 `Feature` 从 `FeaturePlaceContext` 取世界、起点、随机源、配置；使用传入随机源，记录是否实际放置，避免共享可变游标或自行调用服务器加载邻区块。

### 改山体、洞穴或表层

| 目标 | 选择的工具 | 不应做的事 |
|---|---|---|
| 调整大范围实心与空气分布 | 从维度生成器引用的 `NoiseGeneratorSettings` 追踪 `NoiseRouter`、`DensityFunction` 和最终密度 | 用每区块装饰扫描整个高度重塑山体 |
| 调整表土、沙层、裸岩 | 按 `SurfaceRules` 的条件顺序检查群系、深度、水位与替换结果 | 仅修改群系显示颜色或矿物配置 |
| 判断某列适合生成建筑 | 查生成器 `getBaseColumn`、高度类型及高度访问器；需要已放置方块时再读可用区域 | 假设预测列包含后续装饰或玩家建筑 |

1.21.1 的 `NoiseBasedChunkGenerator` 分别有 `createBiomes:77`、`fillFromNoise:324`、`buildSurface:232`、`applyCarvers:273`。26.4 先看 `ChunkStatusTasks` 的 `generateNoiseBiomes:90`、`upscaleBiomes:99`、`buildTerrain:125`、`generateFeatures:156`、`dropNoiseBiomes:170`；地形实现从 `NoiseBasedChunkGenerator.buildTerrain:226` 开始。迁移时按目标阶段找消费者，不要按旧方法名逐一替换。异步阶段返回 `CompletableFuture<ChunkAccess>`，不要在生成任务中阻塞等待依赖自己的区块。

## 2. 群系：定义、分布与查询

- **只改现有群系内容**：生成项看 `BiomeGenerationSettings`，自然生成生物看 `MobSpawnSettings`，视觉属性看 `BiomeSpecialEffects`。不需要为加一棵树替换 `BiomeSource`。
- **让新群系自然出现**：定义群系并取得其 `Holder<Biome>`，再让目标维度使用的群系源包含该条目。多噪声源将气候参数区间与群系关联，`Climate.Sampler` 采样得到 `Climate.TargetPoint`，`parameters().findValue` 查匹配结果。群系温度属性与气候参数表分别配置；调整分布时要修改群系源实际引用的列表或预设。
- **指定位置判定**：玩法条件优先从世界用 `BlockPos` 取 `getBiome`，通过持有者检查键或标签。重现生成算法才使用噪声坐标；`QuartPos.fromBlock` 对 X、Y、Z 都转换，负数不能用向零截断的整数除法。相同 X/Z 在不同高度可能属于不同群系，边界处世界查询与直接噪声采样也可能返回不同结果。

1.21.1 `MultiNoiseBiomeSource:60` 接收三个 quart 坐标和采样器，65 接收目标点。26.4 `createResolver:62` 将采样器绑定到 `NoiseBiomeResolver`，另有 `createResolverForChunk:67`，最终目标点查询在 100。自定义源还要使可能群系集合与实际输出一致，否则装饰候选或结构筛选可能遗漏。排错时固定世界种子、维度、坐标和高度，分别记录采样结果、实际群系键、装饰步骤中是否含目标特征。

## 3. 结构：从候选区块到跨区块放置

**例：能被定位的拼装遗迹。** 单次小景物可走特征；需要起点、引用、分片和定位时使用结构体系。

1. 建立模板、`StructureTemplatePool` 及起始池。使用 `JigsawStructure` 时检查起始高度、投影、扩展深度、连接点名称与目标池、备用池和空元素权重。模板处理器负责放置时的局部替换；池权重决定部件选择，不决定整座遗迹的区域间距。
2. `worldgen/structure` 定义允许群系、生成步骤与结构参数；`worldgen/structure_set` 关联候选结构、权重和放置策略。随机扩散的 `spacing`、`separation` 以区块计，前者必须严格大于后者（`RandomSpreadStructurePlacement:35 / 32`）。`getPotentialStructureChunk:70 / 67` 用种子和盐等参数求出候选区块，后续还要检查群系、高度等生成条件。
3. `ChunkGenerator.createStructures:461 / 510` 尝试建立起点，26.4 返回异步结果。自定义 `Structure.findGenerationPoint:192 / 196` 不适合时返回空，否则给出 `GenerationStub`，将锚点和部件构造关联起来。两版在 195 / 199 对结果继续做群系检查，锚点高度会影响判定。
4. `createReferences:566 / 568` 依据起点包围盒与目标区块相交关系建立引用。装饰阶段才调用 `StructureStart.placeInChunk:81 / 69`，相交部件执行 `postProcess:92 / 85`。自定义部件必须限制写入到本次传入的裁剪盒；部件包围盒要覆盖旋转、偏移后的真实范围。同一部件可能多次收到回调，须将一次性箱子或实体绑定到唯一落点所在区块并保存必要标记。

**按症状倒查**：无候选查结构集是否被使用及放置参数；有候选无起点查群系和 `GenerationStub`；有起点无方块查模板、部件列表、裁剪与装饰阶段；边界断裂查包围盒和引用；只有首个房间查池连接和深度。直接放置模板可检查模板本身；验收自然生成时还要定位已登记的结构，核对实际生成的起点和部件。

## 4. 区块：安全读取、修改和坐标

| 需求 | 入口与行为 | 边界 |
|---|---|---|
| 只操作当前可用区块 | 在服务端主线程用 `ServerLevel.getChunkSource().getChunkNow(cx, cz)`（`ServerChunkCache:169 / 176`），结果可空 | 空时跳过或延后，禁止退回强制获取。若逻辑依赖实体 tick，拿到 `LevelChunk` 后另查区块的实体 tick 状态 |
| 生成期间读取邻域 | 使用任务提供的 `WorldGenRegion` 和当前阶段允许的 `ChunkAccess` | `ProtoChunk` 是生成中间态，不强转到 `LevelChunk`；`ensureCanWrite:244 / 288` 在写入路径 277 / 314 被检查 |
| 运行时改变地块 | 在服务端通过世界 `setBlock` 传入新状态和更新标志，检查结果 | 直接改 `LevelChunkSection` 调色板会绕过世界层通知等逻辑，不适合普通玩法 |
| 分批扫描大范围 | 先按 `ChunkPos` 分组，分 tick 限定预算，下一批重新确认区块与对象有效 | 不跨卸载保存区块对象，不在后台线程读取活动世界；异步计算仅用独立快照 |

坐标示例：方块 X 为 `-1` 时，区块 X 为 `-1`，区块内 X 为 `15`。用 `SectionPos.blockToSectionCoord`、`SectionPos.sectionRelative`；从绝对 Y 取数组索引用高度访问器 `getSectionIndex`，负节坐标直接作下标会越界。`BlockPos.MutableBlockPos` 适合循环复用，加入集合或排队前取 `immutable()`。不同世界可有相同的 `BlockPos` 或 `ChunkPos`，跨维度索引必须包含维度键。

## 5. 方块：实现一个有朝向的开关

1. 注册方块和对应 `BlockItem`，将物品形态接入模组对应创造栏；补齐方块状态变体、模型、掉落与翻译。`Block` 实例共享，不在实例字段保存某个坐标的开关值。
2. 用 `createBlockStateDefinition` 加入方向和布尔属性，`registerDefaultState` 明确默认组合，`getStateForPlacement` 从放置上下文取方向。`setValue` 返回另一状态，必须接住返回值。结构可旋转时同步处理 `rotate`、`mirror`。每个属性的取值数会相乘，高基数计数器应交给方块实体。
3. 右键先区分持物处理 `useItemOn` 和默认交互 `useWithoutItem`，选择保留物品行为或消费交互的返回值；客户端只做预测，扣物品、切换和发放奖励只由服务端执行一次。1.21.1 `BlockBehaviour:195` 返回 `ItemInteractionResult`，26.4 `:200` 返回 `InteractionResult`，不能原样搬运旧枚举。默认交互见 191 / 194。
4. 需要通知邻居并同步显示时用 `Block.UPDATE_ALL`；仅需客户端状态更新时评估 `UPDATE_CLIENTS`。先比较新旧值，避免互相触发。支撑丢失时从 `updateShape` 返回适当状态，邻居信号变化在 `neighborChanged` 处理，延迟复核用计划 tick；随机 tick 不适合精确定时。

**迁移边界**：`BlockBehaviour.updateShape:146 / 140` 的参数顺序和职责接口不同，26.4 转发处 839 可见世界读取、tick 调度、位置、方向、邻位、邻态与随机源。`neighborChanged:154 / 157` 也要按目标版本核对邻位参数。1.21.1 的 `onRemove:161` 应区分同一方块切状态与真正替换；26.4 将邻居影响与方块实体移除副作用分别查 `affectNeighborsAfterRemoval:165` 和 `BlockEntity.preRemoveSideEffects:234`。库存掉落只由一个回调负责。

## 6. 方块实体：可保存、可同步的机器

**装配**：`EntityBlock.newBlockEntity` 创建位置实例，`BlockEntityType` 的合法方块集合必须包含宿主。选用 `BaseEntityBlock` 时检查模型渲染相关默认行为。`getTicker` 用 `BaseEntityBlock.createTickerHelper:42 / 30` 匹配实际类型与预期类型，错误类型或不需要执行的一侧返回空。构造时不要依赖世界已绑定；服务端推进配方，客户端按需展示。低频工作优先计划调度或按需唤醒，不要每 tick 全量扫描周围容器。

| 通道 | 1.21.1 `BlockEntity` | 26.4 `BlockEntity` |
|---|---|---|
| 读取自定义字段 | `loadAdditional:74`，`CompoundTag` 与 `HolderLookup.Provider` | `loadAdditional:96`，`ValueInput` |
| 写入自定义字段 | `saveAdditional:89`，标签与查询提供者 | `saveAdditional:108`，`ValueOutput` |
| 标记变化 | `setChanged:183` | `setChanged:193` |
| 后续更新与初始可见数据 | `getUpdatePacket:205`、`getUpdateTag:209` | `getUpdatePacket:214`、`getUpdateTag:218`，标签仍为 `CompoundTag`，参数为 `HolderGetter.Provider` |

**一次加工完成的顺序**：服务端再次核对输入与输出容量 → 一次性更新库存、进度 → 用 `setChanged()` 标记待保存的变化 → 若亮灭变化才写方块状态 → 若客户端需要额外字段，提供更新标签和更新包并触发 `ServerLevel.sendBlockUpdated:1026 / 1135`。同步要覆盖区块初次可见和玩家已在场两种情况；只同步渲染必要字段，菜单高频进度走菜单数据通道。更新标签若为子集，接收端须保留未发送的库存字段。

读写自定义字段时保留父类逻辑，缺键采用安全默认值，旧值越界时明确修复策略。若拆下再放置要保留数据，另查掉落物的组件写入与放置时的恢复路径。排错：重进丢失查标脏、字段名和类型；旁观者不刷新查更新包与通知；开关一次就掉出库存查同方块状态替换；不执行查类型匹配、逻辑侧和区块 tick 状态。

## 7. 存档：维度数据、全局数据和区块快照

**例：记录已激活的遗迹。** 先确定所有者。机器自身状态放方块实体；每个维度独立的坐标集合用该 `ServerLevel.getDataStorage()`；跨维度共享的进度选择单一全局所有者并把维度键写进位置记录。原版地图示例在 1.21.1 `ServerLevel:1312` 使用主世界存储，26.4 `:1600` 使用服务器存储。不要混用两种所有者，否则相同标识可能取到两份数据。

1. **1.21.1**：派生 `SavedData`，实现保存并提供新建和从标签恢复的函数，组装 `SavedData.Factory:49`。`DimensionDataStorage.computeIfAbsent(factory, id):43` 读取或创建；`get(factory, id):55` 用于只查，`set(id, data):80` 用于替换。参照 `ServerLevel:271` 的维度级接入。保持字符串 ID 稳定。
2. **26.4**：`SavedDataType:8` 将 `Identifier`、新建 `Supplier`、`Codec`、`DataFixTypes` 放到同一描述符。`SavedDataStorage.computeIfAbsent(type):66`、`get(type):77`、`set(type, data):105` 不再另传文件名。参照 `ServerLevel:276`。为新增字段提供兼容默认值；选用原版修复类型时，另用旧存档副本核对模组自定义字段的迁移结果。
3. **共同写入规则**：服务端在实际加入新记录后才 `setDirty()`，重复激活不重复奖励。修改嵌套集合也要通知外层对象。不要自行在每次修改时写磁盘；26.4 `scheduleSave:147` 返回异步结果，`saveAndJoin:218` 会等待。存档不自动广播给客户端，需要另外设计初次同步和变化通知。
4. **升级前检查**：用只读副本核对旧 ID、维度归属、字段类型和缺省值；为旧格式保留明确读取分支，区分“首次创建”和“旧数据解码失败”。检查空集合、重复键、负坐标、同坐标不同维度、未知注册键，再核对保存后重读结果。不要拿默认空对象静默覆盖无法解析的旧数据。

**何时看区块序列化器**：仅在定位区块级丢失、格式转换或离线工具问题时深入。1.21.1 `ChunkSerializer.read:85` 恢复 `ProtoChunk`，`write:281` 生成标签。26.4 `SerializableChunkData.parse:128` 解析原始标签，`read:244` 重建区块；反向 `copyOf:359` 从活动区块取得序列化数据，再由 `write:432` 输出标签。原始标签存在而运行时没有对象，应查恢复与类型校验；运行时有对象而标签缺失，查标脏、快照时机及对象写入。普通模组字段优先使用上面的生命周期，不直接修改区域文件。
