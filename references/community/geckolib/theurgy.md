# Theurgy：机器何时切动画，哪些外观根本不靠动画

两份 NeoForge 源码里，只有蒸馏器和煅烧炉各注册一个播放控制器。三种孵化容器靠贴图区分，氯化铵设备另画液体，新版物流枢纽按连接方向隐藏骨骼。**确认播放时，从控制器注册追到本次回调选中的片段。**

## 版本与定位

- **旧**：[1.21.1 · f41c065934bd2b0340cb7d9d678bfccbcf978535](https://github.com/klikli-dev/theurgy/tree/f41c065934bd2b0340cb7d9d678bfccbcf978535)。`gradle.properties:10–11,52–54`、`build.gradle:158`、`src/main/resources/META-INF/neoforge.mods.toml:55–57`：按 `minecraft_version_major` 拼成 `software.bernie.geckolib:geckolib-neoforge-1.21:4.5.8`；加载范围 `[4.5.5,)`。
- **新**：[head · 6bf4116779ddcb4cf32c2e2429cbefec44626e99](https://github.com/klikli-dev/theurgy/tree/6bf4116779ddcb4cf32c2e2429cbefec44626e99)。`gradle.properties:11–13,35`、`build.gradle:141,227`、`src/main/templates/META-INF/neoforge.mods.toml:78–80`：游戏 26.1.2，按 `minecraft_major_version` 拼成 `com.geckolib:geckolib-neoforge-26.1:5.5`；模板下限 5.5。两者均关闭传递依赖。[库导读](index.md)另取 4.9.6 和 5.6-alpha-1 作对照，运行时版本以目标工程的依赖解析结果为准。

下文行号均按**旧 → 新**，Java 根为 `src/main/java/com/klikli_dev/theurgy/`。设备文件在 `content/apparatus/<目录>/`，模型与渲染器再进 `render/`。表中 X 是类名前缀，三列注册分别指 `registry/BlockEntityRegistry.java`、`registry/ItemRegistry.java`、`Theurgy.java` 的方块实体工厂、物品构造、客户端方块实体渲染绑定。最后一列是 `XBlockEntity.java` 的 `registerControllers`。

|目录 / X|实体|物品|渲染|控制器入口|
|---|---|---|---|---|
|distiller / Distiller|53 → 59|177 → 188|284 → 271|127 → 142|
|calcinationoven / CalcinationOven|41 → 47|171 → 182|285 → 272|125 → 141|
|incubator / IncubatorMercuryVessel|61 → 67|181 → 192|287 → 274|108 → 126，空|
|incubator / IncubatorSulfurVessel|69 → 75|185 → 196|288 → 275|109 → 127，空|
|incubator / IncubatorSaltVessel|65 → 71|183 → 194|289 → 276|109 → 127，空|
|salammoniacaccumulator / SalAmmoniacAccumulator|77 → 83|187 → 198|286 → 273|205 → 212，空|
|salammoniactank / SalAmmoniacTank|73 → 79|189 → 200|290 → 277|99 → 96，空|
|logisticsnexus / LogisticsNexus|仅新 87|202|278|130，空|

这些 `XBlockEntity` 直接继承 `BlockEntity` 并实现 `GeoBlockEntity`，各自实现 `registerControllers`。旧版五种、新版六种设备的注册方法为空，它们直接持有 `createInstanceCache(this)`，依表顺序可查各实体字段 33 → 42、33 → 42、33 → 42、43 → 51、32 → 35、新 30。归类坩埚、消解槽等相邻注册项时，先检查各自的方块实体接口和控制器入口。

## 从加工状态到下一段动画

1. `DistillerBlockEntity.java:84–96 → 87–99`、`CalcinationOvenBlockEntity.java:83–95 → 87–99` 把热量和输入判定传给 `tickServer`，网络读写委托给加工行为。`content/behaviour/crafting/CraftingBehaviour.java:98–115,170–197,205–213,236–238 → 118–135,191–218,226–248,269–271`：有输入才查配方，能加工且通过可制作判定才推进；还要看输出能否容纳。零进度启动设真，缺输入、失热或不可制作走停止，必要时清进度、设假并通知客户端。完成一次会重置进度并更新，但完成方法本身不置假，因此连续生产时可保持运转动画。
2. `CraftingBehaviour.java:47–60,69–74 → 48–49,72–89` 将 `isProcessing` 作为网络布尔值（旧 `CompoundTag`，新 `ValueInput/ValueOutput`，缺值读假），存档进度和总时长另读。产物到账查服务端输出，读档恢复查存档字段。
3. `DistillerBlockEntity.java:53,127–133 → 61,142–148`、`CalcinationOvenBlockEntity.java:52,125–131 → 61,141–147` 各自创建行为，注册名为 `controller` 的控制器，回调绑定该行为，并返回行为的缓存。`content/behaviour/animation/AnimationBehaviour.java:15–30 → 14–29` 是普通组合对象，构造时用 **blockEntity** 创建缓存；`wasProcessingLastTick` 默认假，属于该行为实例。旧控制器传 `this`，过渡参数蒸馏器 0、炉 10；新控制器按具体实体泛型构造，两者均 0。

**判定表**：旧 `distiller/DistillerAnimationBehaviour.java:16–54`、`calcinationoven/CalcinationAnimationBehaviour.java:17–55`；新同路径分别 `14–46`、`15–47`。前值取上次回调留下的布尔值，两次采样之间的服务端 tick 数可变。旧用 `AnimationState.getController()`，新用 `AnimationTest.controller()`。

|前值 → 本次|旧条件|新条件|选择|
|---|---|---|---|
|假 → 假，旧炉优先|`STOPPED`|无此分支|`place` 一次再循环 `off`|
|真 → 假|非 `TRANSITIONING`|`!isTransitioning()`|`stop` 一次再循环 `off`|
|假 → 真|非 `TRANSITIONING`|`!isTransitioning()`|`start` 一次再循环 `on`|
|假 → 假|非 `RUNNING`，旧炉先排除首行|`!isAnimatingBones()`|直接循环 `off`|
|真 → 真|非 `RUNNING`|`!isAnimatingBones()`|直接循环 `on`|

旧蒸馏器是四个独立 `if`，布尔组合互斥；旧炉和两份新实现用 `else if`。命中才 `setAnimation`，未命中也写回本次值并返回 `CONTINUE`。因此切换时若正处过渡，下一次同值采样已走稳态条件，可能跳过这次起停段。旧炉在前后均未加工、控制器为 `STOPPED` 时选择 `place`。四个实现均未见命名 `triggerAnim`、显式强制重置或片段完成后重置前值；选中 `stop` 片段时仍返回 `CONTINUE`，整个回调没有返回 `PlayState.STOP` 的分支。

## 模型、片段和物品分流

资源根为 `src/main/resources/assets/theurgy/`。旧 `render/XModel.java:12–25` 返回 `geo/<名>.geo.json` 和 `animations/<名>.animation.json`；新 `render/XModel.java:14–27`（炉至 28）按 `block/<名>` 对应 `geckolib/models/block/<名>.geo.json`、`geckolib/animations/block/<名>.animation.json`。贴图两版均为 `textures/block/<名>.png`，例外见下。旧 `GeoModel` 到新 `GeoModel<T extends GeoAnimatable>`，新模型与贴图读取渲染状态，动画入口仍收 animatable。

- `distiller`：片段前缀 `animation.distiller.`，`start/stop/on/off` 在 `distiller.animation.json:4,24,40,61 → 4,38,62,95`。起、停分别 1.8、1.5 秒，`on` 循环 2 秒，`off` 标循环但未写长度。
- `calcination_oven`：前缀 `animation.calcination_oven.`，`orig/place/start/stop/on/off` 在 `calcination_oven.animation.json:4,268,520,652,769,886 → 4,488,948,1196,1413,1634`。`place` 3 秒，起、停和 `on` 各 1 秒；`on/off` 循环。两版都不选 `orig`，新版不再选 `place`。
- 三个 `Incubator…VesselModel` 共用 `incubator_vessel` 几何，汞、硫、盐贴图名依次是 `incubator_vessel_gold`、`incubator_vessel_iron`、`incubator_vessel_bronze`。它们与 `sal_ammoniac_accumulator`、`sal_ammoniac_tank` 的动画入口都返回 `Theurgy.loc("")`，归档中没有对应片段。
- 新 `logistics_nexus` 模型返回动画标识，但 `logistics_nexus.animation.json:4` 的 `center`（循环 6 秒）没有在实体或物品中注册播放。

世界端 `render/XRenderer.java` 继承 `GeoBlockRenderer`，普通设备构造见 11–13 → 12–14。物品端所有 `XBlockItem` 都是 `BlockItem implements GeoItem`，**不注册控制器**，缓存也不取自世界实体。旧常规 `XBlockItem.java:14–29`（炉 19–34），新 23–48（枢纽 37–38,88–103）。两端复用对应模型类，不共享同一播放实例。

旧 `Theurgy.java:327–356,371–378` 的客户端扩展返回各 `render/XBEWLR.get()`；如 `DistillerBEWLR.java:20–32,44–51` 是 `GeoItemRenderer` 单例，按缩放平移。`src/generated/resources/assets/theurgy/models/item/distiller.json:2` 指向 `minecraft:builtin/entity`。新 `DistillerBlockItem.java:42–48` 通过 `createGeoRenderer` 提供 `GeoRenderProvider`，用 `Suppliers.memoize` 延迟取得 `render/DistillerItemRenderer.java:13–26`。另查 `datagen/model/TheurgyBlockModelSubProvider.java:108,176,232–234,240,246,252,503–505` 的八个特殊物品模型及 `src/generated/resources/assets/theurgy/items/distiller.json:3–6` 的 `minecraft:special` 和 `geckolib:geckolib`；只看基础展示模型会漏掉这个入口。

## 没有控制器时看哪里

**液面**：`render/SalAmmoniacAccumulatorRenderer.java:19–63 → 27–30,113–174` 读 `waterTank`，`render/SalAmmoniacTankRenderer.java:19–62 → 27–29,111–172` 读 `tank`。空罐跳过流体；旧版按量与容量比调用 `renderFluidBox`，新版提取液面高度、静态纹理 UV、颜色与光照，提交阶段检查 `empty` 后画顶面及四侧。排查液面时看罐内容与渲染状态。

**仅新物流枢纽**：`logisticsnexus/render/LogisticsNexusRenderer.java:24–97` 创建自定义状态，写入实例 ID、从实体缓存取得的 manager 并填充状态；六向连接从方块属性写入布尔字段，开头声明的六个 `CONNECTOR_*` 票据未参与传值。`UP/DOWN` 对应 `Top/Bottom`，其余四向同名；未连接就跳过该骨骼及子树。普通绘制隐藏 `Portal`，`LogisticsNexusPortalLayer.java:19–35` 找到该骨骼才提交末地传送门效果。`LogisticsNexusItemRenderer.java:22–62` 则放大两倍并平移，隐藏整个 `Connectors` 与 `Portal` 子树，以内部层另画传送门。骨骼查找用 `ifPresent`，缺名时相应操作不会执行。

## 复查

从[导入清单](../gecko-usage.md)或[旧版案例](cases.md)定位，再用 `python -X utf8 scripts/mc_community.py evidence registerControllers -m theurgy -v 1.21.1`，换 `-v head` 查另一份。按上述 SHA 在 `research/community-cache/<sha>.zip` 去掉首层 `<sha>/`，或打开对应提交按相对路径查行。先查 `controllerRegistrar.add`，再追 `animationHandler`、`isProcessing` 和 `getAnimationResource`，最后逐项对照 JSON 的 `animations` 键。以上为静态分析，实际帧时序、联网重载和外部资源包覆盖需在目标环境验证。复用资产需另获授权。
