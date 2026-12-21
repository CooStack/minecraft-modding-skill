# 社区主线实战：不同效果为何采用不同降级

来源为研究目录 `research/community-cache/heads.json` 的默认分支快照和同目录 `<sha>.zip`，逐包核对清单 SHA-256 后检索 Java、Kotlin 和构建声明。以下行号相对归档去掉根目录后的路径。下列版本取自社区项目的构建声明，对照[官方分支快照](index.md)时先核对目标工程实际解析到的版本。

## AnvilCraft：投影切阶段，天体延迟重放

[releases/1.21/1.6 · 664c3477fb12450da41bd2948b5a484cd5131b66](https://github.com/Anvil-Dev/AnvilCraft/tree/664c3477fb12450da41bd2948b5a484cd5131b66)。`gradle/libs.versions.toml:14,35` 指向 Modrinth Iris `1.8.1+1.21.1-neoforge`，`dependencies.gradle:27` 使用 `compileClasspath`。下列路径相对 `src/main/java/dev/dubhe/anvilcraft/`。

- `integration/iris/IrisState.java:19–46` 先检查类资源与模组存在，再查询公开包/阴影状态。格式判断和 Sodium 重载代际使用内部实现，风险高于公开查询。
- `client/building/BuildingRodRenderer.java:109–131` 阴影直接返回；启用包时选 `AFTER_LEVEL`，否则 `AFTER_TRANSLUCENT_BLOCKS`。启用状态或代际变化即清网格，`finally` 恢复模型视图。同包重载也会使旧网格失效。
- `mixin/compat/IrisStellarMixin.java:11–26` 分别在 `beginLevelRendering` 入口、`finalizeLevelRendering` 返回和 `destroy` 入口开始收集、触发星体合成和清理。`integration/iris/CelestialIrisRenderer.java:54–100` 清队列、区分手部和阴影、复制姿态及法线、绑定主目标并恢复捕获状态。注意手部返回 false，而阴影返回 true 却不入队；混淆两者会导致重复画或错误投影。该代码依赖旧 GL 状态与内部注入点，移植到 26.4 Vulkan 时需重新定位命令提交和状态恢复位置。

## Ender IO：只关闭问题子集

[1.21.1 · ff72695a7ab226d301fe76db7bf47195f9c591ef](https://github.com/Team-EnderIO/EnderIO/tree/ff72695a7ab226d301fe76db7bf47195f9c591ef)。`gradle/libs.versions.toml:18,43` 指向 `1.8.12+1.21.1-neoforge`；`enderio/build.gradle.kts:149–152` 使用 compileOnly，localRuntime 被注释。`enderio/src/main/java/com/enderio/enderio/client/content/conduits/ConduitFacadeRendering.java:79–93` 仅在外观未标为不透明、检测到 Iris 且包正在使用时提前返回，跳过这部分几何；其他情况继续构造。此降级会隐藏相关外观，透明排序问题仍需单独处理。关闭包后检查区块是否及时重建。

## Immersive Portals：嵌套世界不共享当前管线假设

[1.21 · 2b1d3546aa60c7d866adfcb7236fba136a8433cb](https://github.com/iPortalTeam/ImmersivePortalsMod/tree/2b1d3546aa60c7d866adfcb7236fba136a8433cb)。`gradle.properties:15,19` 指向 `1.8.0+1.21.1-fabric` 并设开关；`build.gradle:94,112–116` 为编译和条件本地运行依赖。`src/main/java/qouteall/imm_ptl/core/render/MyGameRenderer.java:168,221,273` 保存、置空、恢复世界渲染器关联管线。先查实验渲染器的默认开关和实际入口，再沿异常退出路径检查管线是否恢复。跨世界队列至少按视图与管线分别标记本帧绘制状态。

以上为 1.21 系列源码样本。若仅查到 `modLocalRuntime`、注释、字符串或依赖目录，继续追到渲染入口和实际分支。迁移到 26.4 时，需在目标环境核对最终依赖图、光影包画面和不同驱动下的表现。
