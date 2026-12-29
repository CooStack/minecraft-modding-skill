# GeckoLib 源码研读：先选版本，再追一次播放

以下是 [GeckoLib 上游](https://github.com/bernie-g/geckolib) 的两个独立浅快照。正文中 **4**、**5** 分别指下表的提交，`类名:行号` 按对应提交的原始源码定位。用[模块与源码定位表](modules.md)在相应版本下查类名，进入对应包；以固定提交链接为准。

|代号与分支|提交、版本目录|读法|
|---|---|---|
|4 · 1.21.1|[cc08a276569a00597fecb8ed639874a5107aebd1](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/gradle/libs.versions.toml)|4.9.6，Minecraft 1.21.1，`software.bernie.geckolib`。旧案例中，Occultism、Theurgy、Epic Fight 分别声明 4.6.6、4.5.8、4.8.3。|
|5 · 默认分支 main|[e1510b7cf7057b80a726864110b66c9e36d7272b](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/gradle/libs.versions.toml)|5.6-alpha-1，`com.geckolib`；Minecraft 声明 strictly `[26.4,)`、prefer `26.4`。发行状态查发布清单，兼容性按目标加载器和模组组合验证。|

## 从现象进入

- [实体附着效果为何只在部分模型上显示——原版与 GeckoLib 渲染路径](entity-overlays.md)：从粒子可见但缺壳、附加层未执行或随相机漂移追到实际提交。案例单独核对 Fabric 26.4 / GeckoLib 5.6 发行包。
- [控制器与骨骼轨道逐段对照](tracks.md)列出 Occultism 与 Theurgy 的 139 个片段，点击键名查动画原件，点击调用行查宿主。另见 [Foliot 运输工和 Djinni 的手持物挂点](occultism.md)。
- [声音、粒子和自定义关键帧](keyframe-events.md)按版本对照数组解析、缺少处理器、跳帧和循环边界的回调行为。
- [多控制器与姿势恢复](blending.md)对照同骨骼的覆盖、叠加与停播时机。[资源加载与缺失诊断](load-errors.md)区分模型占位、动画查询失败和附着层找不到骨骼。

- [动画、时钟、Molang 和网络](animation.md)：一次播放为何不重启？两个物品为什么同步摆动？暂停和重绘如何影响事件？
- [重载、几何、UV 和渲染](rendering.md)：资源存在却显示占位，子骨漂移，镜像后单面消失，附加层重复提交。
- [三个 1.21.1 NeoForge 实例](cases.md)：Occultism 自制绘制过程、Theurgy 机器开停与物品模型、Epic Fight 外部盔甲适配。
- [使用证据总表](../gecko-usage.md)：分开统计直接导入、反射候选、构建声明和资源格式。读业务实现可直接进入 [Occultism 实体与附着层](occultism.md)、[Theurgy 机器和物品](theurgy.md)、[Epic Fight 兼容转换](epic-fight.md) 或 [Neo Origins 变形动作](neo-origins.md)。
- [Cobblemon 的变体与姿势选择](../mainline/cobblemon.md)展示了相同资源后缀下的另一套实现。遇到模型变了、贴图或动作仍沿用旧值的情况，可以分别核查 `VaryingRenderableResolver` 的字段选择、姿势缓存和 `BedrockAnimation` 的骨骼匹配。
- [模块与源码定位表](modules.md)：按 common、Fabric、Forge、NeoForge 分开查入口、服务、事件、Mixin、数据类型及工具。先看调用者再选扩展点；依赖内部实现时逐版本核对签名和行为。

**阅读顺序**：业务对象给出动画实例及状态 → 管理器注册控制器 → 模型定位资源 → 客户端采样、求值并输出骨骼姿势 → 渲染器和图层消费。资源重载独立于实例生命周期；一次性动作查触发消息，持续状态查业务数据同步。诊断时同时记录提交、加载器、逻辑侧、实例 ID、控制器名、资源 ID、动画内部键和当前时间。本专题静态分析源码，未运行上游代码；复制资产需另获授权。
