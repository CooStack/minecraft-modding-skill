# Epic Fight 如何接管 GeckoLib 实体与护甲

**实体看谁提交这一帧，护甲看谁提供几何、谁驱动关节。** Epic Fight 可以取消一次 GeckoLib 实体绘制，改用自己的骨架渲染器；也可以读取外部护甲的骨骼与贴图，将立方体转换为自己的蒙皮网格。这两条适配路径相互独立，动作播放另查 Epic Fight 的动画器。

核查范围：[Epic Fight 1.21.1 源码快照](https://github.com/Yesssssman/epicfightmod/tree/48910370c04c2844249b6da845d2ee8d36c8848f) `48910370c04c2844249b6da845d2ee8d36c8848f`。社区 head 与清单 `heads/1.21.1` 指向同一提交，按一个样本计。清单关联 [21.17.3.1 发布页](https://modrinth.com/mod/epic-fight/version/8HHhJt6i)，比对具体实现时还需核对发布包。下列 Java 路径相对 `src/main/java/yesman/epicfight/`，其余相对仓库根；行号按该提交。另见[案例对照](cases.md)和[使用索引](../gecko-usage.md)。

## 安装了 GeckoLib，哪些代码才会生效？

1. **编译。** `gradle/libs.versions.toml:28,63` 定义 `software.bernie.geckolib:geckolib-neoforge-1.21.1:4.8.3`，`build.gradle.kts:95` 使用 `compileOnly`。这个声明不负责随包交付，也不规定运行时最低版本。
2. **早期 Mixin。** `src/main/resources/META-INF/neoforge.mods.toml:26` 引入 `src/main/resources/epicfight-compat.geckolib.mixins.json:2–8`。配置为非必需，客户端列表包含 `MixinGeoArmorRenderer`。`compat/geckolib/GeckolibMixinPlugin.java:6–9` 提供模组 ID；`compat/ModMixinPlugin.java:26–27,43–44` 通过 `LoadingModList` 查找模组文件，决定是否应用。这里没有检查八个字段是否仍与目标版本匹配。
3. **模块装载。** `compat/MinecraftMod.java:29,41–48` 将 `geckolib` 标为仅客户端。`main/EpicFightMod.java:226–243` 按模组是否加载、是否物理客户端过滤，再交给 `compat/ICompatModule.java:12–29` 反射构造。先调用通用入口，再在物理客户端调用客户端入口；`ModLoadingException` 重抛，其他 `Exception` 记录错误。专用服务端不会经这条路径注册 GeckoLib 渲染监听。
4. **注册。** `compat/geckolib/GeckolibCompat.java:19–38` 的通用入口为空。模组总线上的 `FMLClientSetupEvent.enqueueWork` 将转换器追加到烘焙列表；游戏总线客户端入口向 Epic Fight 自己的 `ANIMATED_ARMOR_TEXTURE` 注册纹理函数，并向 NeoForge 游戏总线注册 GeckoLib 实体 Pre、Post 两个事件。

## 实体：Pre 何时取消原绘制

`compat/geckolib/GeckolibCompat.java:40–76` 的 Pre 排除无世界、非 `LivingEntity` 和无对应渲染器的对象。`client/events/engine/RenderEngine.java:274–287` 按实体类型查缓存，必要时从提供者创建渲染器。**只有实体补丁非空且 `overrideRender()` 为真**，监听器才取消事件，把原渲染器、缓冲源、矩阵栈、光照和插值时间交给 `renderEntityArmatureModel`，最终调用缓存中 Epic Fight 渲染器的 `render`。未通过时，这个监听器不取消绘制。

本地玩家补丁且插值恰为 0 或 1 时，Pre 在判断覆盖前保存模型朝向，设置 GUI 朝向并将矩阵上移 0.1；Pre 正常返回前恢复朝向。覆盖分支自行尝试绘制实体 UI；`GeckolibCompat.java:82–97` 的 Post 也可绘制 UI，但不再提交骨架或检查 `hasRendererFor`。两处都要求本地补丁存在、界面未隐藏、规则允许，并逐项调用 `shouldDraw`。Pre 取消后，分别记录 Post 是否派发和实际的骨架提交次数。

## 护甲：先排查是否走到转换器

以下 `WearableItemLayer` 指 `client/renderer/patched/layer/WearableItemLayer.java`，`Baker` 指 `api/client/model/transformer/HumanoidModelBaker.java`，`Transformer` 指 `compat/geckolib/client/GeoModelTransformer.java`。

| 观察到的现象 | 实际分支与核查点 |
| --- | --- |
| 转换断点从未命中 | `WearableItemLayer:237–255,299–314` 优先返回按物品注册名缓存的网格（要求不走原版模型模式），其次读同命名空间的 `animmodels/armor/<物品路径>.json`。只有资源不存在才预绘原层并调用 `bakeArmor`。存在但加载异常会置空，不会进入资源缺失的分支。 |
| 进入烘焙却没拿到 Geo 网格 | `Baker:47–48,77–106` 按注册顺序调用四参数重载，首个非空结果胜出。`Transformer:85–103` 的单参数重载恒返回空；四参数要求物品实现 `GeoAnimatable`，且 `GeoRenderProvider.of(stack)` 返回的护甲模型是 `GeoArmorRenderer`。否则返回空，允许继续尝试。 |
| 第一次报错，后面不再尝试 | `Baker:80–112` 捕获转换器的 `Exception`，记录并按 `ArmorItem` 加入异常集合；本轮仍可继续。没有结果且模型未替换时取实体槽位默认网格，替换过的人形模型则尝试原版转换器。后续已列入异常集合的物品会跳过整个转换及回退块，包括取默认网格的分支。 |
| 贴图正确但形状不对 | `WearableItemLayer:206–218` 独立发布纹理事件。`Transformer:70–81` 再查物品和渲染器，调用 `prepForRender` 后把 `getTextureLocation` 写回事件。非零着色层优先取覆盖值，否则查网格自定义路径或 `ClientHooks`。最终绘制仍传入实体补丁的 armature 和 poses。网格来源需另查缓存、资源文件和转换器返回值。 |

## 骨骼：转换保留了什么？

`Transformer:103–164` 准备渲染器，用上移 10000 的独立矩阵栈调用一次 `renderToBuffer`，再通过 `compat/geckolib/mixin/MixinGeoArmorRenderer.java:9–34` 访问头、躯干、左右臂、左右腿和左右靴。它递归把有初始快照的骨骼的位置、旋转和缩放写回初值，只为非空根建立分区。人体分区取自渲染器持有的八个骨骼字段。

`Transformer:49–57,166–217` 从分区根递归，隐藏骨直接跳过整棵子树，隐藏子项则仍处理本骨立方体。代码应用骨矩阵和立方体枢轴旋转，再按分区分配 Epic Fight 关节。例如头绑定 9，胸部在 8、7 间分配权重，四肢按裁切平面拆面并处理弯曲处（`Transformer:305–328,376–403,470–526`）。这些编号只适用于此处的 Epic Fight 人形骨架。

**子骨骼动画有额外限制。** 根部件不绑定局部动画；对子部件，代码尝试保存根、路径与逆变换。`api/client/model/SkinnedMesh.java:118` 将矩阵提供器交给网格部件。`Transformer:695–745,751–775` 会逐层按名字找子骨，找不到或没有根即返回空；成功时才结合初始快照与当前变换计算局部矩阵。尤其注意 `Transformer:173,188–208,215–217`：递归沿用原 `partName` 构造路径，部件判等也只看名称。排查挂件不动时，逐层比较路径和实际的 `childBone.getName()`，检查子骨查找失败和同名合并。

## 版本边界

同一快照的 `compat/MinecraftMod.java:29–31` 将 GeckoLib、AzureLib 和 AzureLib Armor 分开注册；`compat/azurelib/AzureLibCompat.java:20–25` 与 `compat/azurelib/AzureLibArmorCompat.java:12–17` 分别实现自己的转换器和纹理回调。迁移到其他游戏版本、加载器或 GeckoLib 大版本时，需重新核查事件取消与 Post 派发、渲染器字段、`prepForRender` 签名及骨骼快照语义。本专题基于源码，未运行上游构建或游戏。
