# 三种接入方式：1.21.1 NeoForge 旧快照

[版本入口](index.md) · [快照清单](../manifest.json)。按清单中的 SHA 取缓存 ZIP 并核对 SHA-256，下面的行号都指各自快照。分支快照不自动等于清单同时列出的发行包。三者都不能当成 5.x 的示例。

## Occultism：存储控制器自己安排绘制

[ed24ee03c4d812411411e48a6b20fa2ba21b6a5e](https://github.com/klikli-dev/occultism/tree/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e) · `gradle.properties:16–17,53–54`、`build.gradle:202`、`neoforge.mods.toml:61–63`：实现依赖 `geckolib-neoforge-1.21.1:4.6.6`，关闭传递依赖；加载元数据范围 `[4.5.5,)` 不是编译版本。

`ClientSetupEventHandler:230` 将 STORAGE_CONTROLLER 绑定到 `StorageControllerGeoRenderer`，不是名字相近的旧 `StorageControllerRenderer`。`StorageControllerBlockEntity:91,210–213,663–664` 持有实例缓存，以 0 过渡注册 `controller`，持续循环 `animation.dimensional_matrix.new`。实际动画文件只有这一个键。

`StorageControllerGeoRenderer:48,57,76–90,99–100` 构造 `DimensionalMatrixModel`，自建 AnimationState，调用 `handleAnimations` 后遍历顶层骨；材质选 `entityTranslucentCull`。`DimensionalMatrixModel:33,38,43` 对应 `assets/occultism/` 下实存的 `geo/dimensional_matrix.geo.json`、`textures/block/dimensional_matrix.png`、`animations/dimensional_matrix.animation.json`。自定义主体绘制不能只复制递归循环，漏掉动画处理就只能看到静态姿势；只从某个方向不可见时另查剔除与面朝向。

## Theurgy：机器过渡和物品显示分开

[f41c065934bd2b0340cb7d9d678bfccbcf978535](https://github.com/klikli-dev/theurgy/tree/f41c065934bd2b0340cb7d9d678bfccbcf978535) · `gradle.properties:10–11,51–54`、`build.gradle:158`、`neoforge.mods.toml:55–57`：游戏是 1.21.1，但依赖插值取 `minecraft_version_major`，实际为 `geckolib-neoforge-1.21:4.5.8`，关闭传递依赖；元数据范围也为 `[4.5.5,)`。不要凭旧注释或游戏补丁号拼坐标。

`Theurgy:285` 注册 CALCINATION_OVEN → `CalcinationOvenRenderer:13` → `CalcinationOvenModel:15,20,25`。`assets/theurgy/` 下实存 `geo/calcination_oven.geo.json`、`textures/block/calcination_oven.png`、`animations/calcination_oven.animation.json`。`CalcinationOvenBlock:63,172` 只有下半部使用动态形状并创建方块实体，上半部走模型；双层都套渲染器会造成重复。

`CalcinationOvenBlockEntity:52,125–131` 把缓存与回调委托给行为对象，控制器过渡参数为 10。`CalcinationAnimationBehaviour:17–30,37–55` 取加工状态、上次状态和控制器状态，在放置后接 off，启动后接 on，停止后接 off，稳态循环；最后写回上次状态。动画文件的 `animation.calcination_oven.` 前缀下有 `orig/place/start/stop/on/off` 六键，定义了 orig 不表示该回调选择它。快速开停时先查过渡条件和客户端加工状态是否更新，别只改动画时长。

物品另走 `CalcinationOvenBlockItem:19–34` 与 `CalcinationOvenBEWLR:19–36`，共享模型类不表示共享方块实体控制器。世界里正常而背包不显示时查物品渲染接入，不要重复注册方块实体渲染器。

## Epic Fight：适配其他模组的渲染器

[48910370c04c2844249b6da845d2ee8d36c8848f](https://github.com/Yesssssman/epicfightmod/tree/48910370c04c2844249b6da845d2ee8d36c8848f) · `libs.versions.toml:28,63` 与 `build.gradle.kts:95` 指向 `geckolib-neoforge-1.21.1:4.8.3`，作用域 `compileOnly`。这不是把 GeckoLib 随包交付。`MinecraftMod:29` 关联兼容类，`neoforge.mods.toml:26` 声明专用 Mixin 配置，`GeckolibMixinPlugin:9` 提供目标 mod ID。

`GeckolibCompat:21–29` 在客户端 setup 的 enqueueWork 注册 `GeoModelTransformer`，另外注册盔甲纹理事件及实体 Pre/Post 监听。`40–76` 的 Pre 分支检查 Epic Fight 渲染器，命中后取消原绘制并提交自己的骨架，还需关注 GUI 朝向恢复；`82` 起另有 Post 处理。两个事件都订阅不代表每次都应该画两遍。

`GeoModelTransformer:70–81` 从装备栈判断 GeoAnimatable，经 GeoRenderProvider 取盔甲渲染器，先 `prepForRender` 再读纹理位置。这里绑定的是外部物品的资源，不是本项目固定的动画三件套。单参数 `transformArmorModel:86–87` 返回 null；要继续看带实体、物品栈和槽位的重载 `:92`。`MixinGeoArmorRenderer:9–33` 暴露头、躯干、四肢和靴骨；转换器 `:50–57` 按身体分区映射。升级时必须重新核对实际字段、插件启用条件和目标重载，不能用能编译来证明注入生效。该 ZIP 未见 `.animation.json`，不应由此推断没有其他动画系统。
