# 特效兼容：先确定哪些语义不能丢

[版本与全量表](index.md) · [管线内部](pipeline.md) · [已落地的取舍](consumers.md)。除 API 外，下列路径以 `common/src/main/java/net/irisshaders/iris/` 为根。公开契约以 `common/src/api/java/net/irisshaders/iris/api/v0/IrisApi.java` 为准；同包名、同 v0 不代表同方法集。

## 选择接入点

下表是候选路径。先按[兼容规则](../../shader-compatibility.md)核目标包；涉及遮挡、透射或环境形变先查[空间合成](../../spatial-composition.md)。最终合成后重放不能自动恢复已混合的透明前景；普通透明回退不算折射达标。

| 需求 | 优先方案 | 代价与失败处理 |
|---|---|---|
| 普通实体、地形或粒子应受包光照 | 复用已兼容的绘制类型；若需映射，确认对应程序和输入格式 | 原片元逻辑可能消失，检查光照、裁剪、发光和透明混合 |
| 加法辉光、能量束、预乘 alpha、手绘渐变必须保留 | 分离本体与自有颜色层；验证后再选择 final 后重放或独立目标合成 | 不再自然参与包的曝光、雾、泛光；缺深度时宁可降级，不应无条件穿墙 |
| 软粒子、屏幕扭曲、折射 | 明确采样的是手部前、透明前或最终场景；只读已完成的副本 | 检查分辨率、深度方向、投影、UV、写读冲突；无可用副本时退回普通透明 |
| 投影、选区、仅相机可见的光环 | 阴影时跳过；相机绘制按实际阶段只提交一次 | 防止光源空间姿态污染正常队列；手部和嵌套世界单独处理 |
| 必须投影的几何 | 独立验证阴影程序、顶点形变和裁剪 | 主程序映射不保证阴影映射；形变不同会出现脱离本体的影子 |

## 版本分流

**1.21.1**：API 16–115 有包启用、阴影、配置和文本等接口，无 `assignPipeline`。查 `mixin/MixinGameRenderer.java:90–101,138–151,181–218,298–313` 的粒子、透明实体、能量旋转及发光覆盖。定位到实际 shader getter 和条件后再判断自定义类型是否被接管。Fabric 另看 `fabric/src/main/java/net/irisshaders/iris/mixin/fabric/MixinLevelRenderer.java:39–73` 的粒子阶段；NeoForge 另查 `neoforge/src/main/java/net/irisshaders/iris/mixin/fantastic/MixinLevelRenderer.java:84`。不能假设一个加载器上的事件在另一个位置相同。

**26.4**：API 32、46、67、119–142 有多后端能力查询、主/影映射、阴影回调和深度方向查询。`apiimpl/IrisApiV0Impl.java:86–103` 将主/影选择交给 `ShaderKey.findBestMatch` 后分别映射，深度方向还受阴影状态影响。继续查 `pipeline/programs/ShaderKey.java:216–263`、`pipeline/IrisPipelines.java:356–379`、`mixin/MixinShaderManager_Overrides.java:19–33` 和 `mixin/MixinWorldCommandEncoder.java:23–54`。注册映射、实际选择、绑定输出是三个不同检查点。只有确认替换后仍满足特效契约才映射；不要把 `supportsMultiBackend` 当作当前后端名称。26.3 请单独检索默认分支声明表，不能用 26.4 的新增接口补缺。

**Sodium**：旧版 `pipeline/programs/SodiumPrograms.java:105–136,195–199` 区分阴影和地形的实心、裁剪、透明 pass 及翻转状态。新版 `compat/sodium/mixin/MixinSodiumTerrainPipelines.java:20–31` 参与管线准备与查找。仅地形异常时先查实际 Sodium 版本、混入配置、扩展顶点布局、缓冲创建与上传格式、材质编号以及重载后的区块重建，再检查包。不要将内部代际计数器、`IrisVertexFormats` 或 Mixin 目标当作 v0 API。

**阴影与透明**：`shadows/ShadowRenderer.java` 旧 373、543–550、586–592，新 332–355、568–578、626–632。两版均可在透明阴影前复制独立深度，并由 `shouldRenderTranslucent` 决定透明分支。新版还恢复进入前的 ACTIVE 状态。不能以主场景透明绘制推断阴影也绘制，更不能把阴影深度当作相机深度。裁剪闪烁时对比主/影采样贴图、阈值、动画相位、面剔除和顶点布局。

## 最小验证记录

按同一场景对比：未装 Iris、已装但关闭、启用目标包、包加载失败回退；切换包和同包重载、调整窗口、维度往返、第一/第三人称、水前水后、前后遮挡、透明重叠和阴影。对目标支持的每个加载器与后端分别记录版本和日志。每次记录实际执行次数、主/影标记、相机与投影、输入格式、颜色/深度目标、混合因子、深度比较与写入、视口及退出状态。先验证退出和异常分支也释放队列与资源，再对比截图；不要将静态索引命中当成运行成功。按[客户端授权](../../agent-client.md#启动测试端)主动验收，缺权只询问缺项。
