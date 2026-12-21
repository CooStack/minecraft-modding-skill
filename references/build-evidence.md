# 构建来源与运行端边界证据

按改动只读相关节。先核对[版本基线](agent-compat-baseline.md)和[验证范围](../SKILL.md#verification-scope)。下例针对 Fabric 内容模组，不更换已有加载器、映射、工具链或版本。构建取证前检查任务依赖，避免构建隐式启动游戏、安装或发布；客户端验收另按[启动流程](minecraft-mcp-recovery.md#启动客户端)执行。

## 运行端检查

**新建中型工程**：将共享实体、物品、同步数据留在 `src/main/java/demo/`，由 `Grove` 实现 `ModInitializer`。实体渲染器和模型放 `demo/client/render/`，键位与着色器重载分别由 `demo/client/` 下的客户端代码绑定，统一从 `GroveClient.onInitializeClient` 进入。只建实际需要的文件。`src/main/resources/fabric.mod.json` 入口片段：

```json
{"entrypoints":{"main":["demo.Grove"],"client":["demo.client.GroveClient"]}}
```

单源集时客户端包在 `src/main/java/` 下。若已确认该版本 Loom 支持拆分且宿主契约允许，客户端包改放 `src/client/java/`，按项目配置将两源集合成同一 mod。Groovy 示例（`grove` 换成实际模组 ID）：

```groovy
loom {
    splitEnvironmentSourceSets()
    mods {
        grove {
            sourceSet sourceSets.main
            sourceSet sourceSets.client
        }
    }
}
```

**已有工程**：例如已有 `demo.Core` 和同包的 `demo.View` 双入口，保留绑定。新渲染器放已有客户端源集，或在单源集中用 `demo.client.LeafRenderer`，由 `View` 注册，不让 `Core` 引用它。小工程不强制搬迁。确需移动时复查包可见性、元数据全名、Mixin、资源绑定与最终打包；拆分后公共源集不能反向依赖客户端源集。

1. **入口和初始化**：核对最终 JAR 中的 `fabric.mod.json`、入口类、环境限制和 Mixin 配置。沿 `main` 和专服入口追到父类、接口、成员签名、静态字段与 `<clinit>`、注册时的构造器、事件和方法引用。用 `jdeps -verbose:class -filter:none mod.jar` 发现边，再用 `javap -classpath mod.jar -p -c -s demo.Grove` 查执行位置；发布包按实际映射还原名称。逻辑世界的客户端判断不能阻止更早的物理端类加载。
2. **延迟接口**：例如 GeckoLib Fabric 1.21.1 的 4.8.4，核对实际依赖 `AnimatableInstanceCache` 中供应器先检查 `isPhysicalClient()` 再调用 `createGeoRenderer`，以及物品实现只在客户端回调内构造提供者、按需取得渲染器。保留宿主签名；不能在公共静态字段或物品构造时提前取渲染器。若拆分会破坏该契约，保留兼容布局或采用宿主明确支持的客户端绑定方式，不凭 `import` 判错，不跨版本照搬。
3. **独立类路径**：在单独 JVM 以相同版本、命名空间的公共或服务端游戏类、加载器、非客户端依赖和待测包运行 `-Xverify:all` 签名检查。排除合并游戏包和客户端专用依赖，先确认已知客户端类缺失。对公共入口和注册链上的每个类调用 `Class.forName(name, false, loader)`，再取 `getDeclaredConstructors()`、`getDeclaredFields()`、`getDeclaredMethods()`。用签名引用已移除类型的客户端类验证能报缺类。公共类失败先核对缺失类型、映射及依赖完整性；反例意外成功则检查污染。此法不运行静态初始化、Loader 转换、Mixin 或回调。
4. **分栏结论**：记录 `布局与入口 → 初始化链与例外 → 无客户端类路径/反例 → 专服实测`。实测只采用授权运行或用户提供的匹配日志，注明版本、产物、入口到达证据、启动结果和首个异常。缺少本次发布包的匹配日志（如仅有开发测试服旧日志）时，发布包加载写未测。

## 冷热构建对照

**新工程**用仓库坐标，例如 Loom Groovy 的 `modImplementation "${libraryGroup}:${libraryArtifact}:${libraryVersion}"`，值来自已核实的项目版本配置。**已有工程**如有 `files(...)` 本地分支，先按原样取证。保持版本不变，在授权副本改为同一坐标再复测，比较变体、传递依赖和发布元数据。确需离线时优先用预热后的 `--offline` 或受信镜像；本地回退须显式选择，记录制品来源、版本、摘要、触发条件和适用范围，缺失或校验失败即报错。

1. 从同一输入创建两份独立副本，保留构建逻辑、版本目录、锁文件、必要资源与子模块，不带项目缓存或旧产物。两边固定系统 `gradle --version`、JDK、平台、仓库和实际打包任务。按[框架索引](frameworks/index.md#便捷工具与核验)先查任务和可解析配置；探查不要预热冷组。多模块加任务路径前缀。
2. 冷组在首次调用前确保用户缓存与项目缓存均为空、允许联网，进程内不继承 `GRADLE_RO_DEP_CACHE`；核查本地 Maven、注入脚本、外部 Loom 缓存和环境覆盖，披露残留。热组换新副本与项目缓存，用户缓存用成功冷构建的隔离缓存或同版本预热副本。也可把 `GRADLE_RO_DEP_CACHE` 指向含 `modules-2` 的兼容只读快照，另用独立可写用户目录；它不提供 Loom 游戏缓存，也不触发读写目录内的硬编码文件分支。不能清理、改写或链接到原缓存作为可写目录。
3. 以下在两个副本的共同父目录执行，替换任务、配置与依赖名。热组加 `--offline` 另查离线解析，缺缓存时报失败阶段；比较耗时须另用相同网络条件。`--no-build-cache` 仅禁用任务输出缓存，保留依赖。即使执行 `clean` 或使用 `--refresh-dependencies`，冷组仍须按上一步核实缓存为空。

```text
gradle -p cold -g cold-home --project-cache-dir cold-state --no-daemon --no-build-cache --no-configuration-cache --info remapJar dependencyInsight --configuration compileClasspath --dependency library
gradle -p warm -g warm-home --project-cache-dir warm-state --no-daemon --no-build-cache --no-configuration-cache --info --offline remapJar dependencyInsight --configuration compileClasspath --dependency library
```

4. 两边各记 `输入摘要、命令与退出码、缓存来源、仓库下载或本地命中、声明→实际组件/版本、原依赖与最终包 SHA-256、日志定位`。Loom 重映射可能改名，文件依赖可能不在组件图中；对照分支条件、脱敏日志和原始文件摘要，不能从文件名、下载尝试或 `dependencyInsight` 单独断定来源。插件、仓库、网络或校验失败记录首个阻断点；未走到的分支与未生成的产物写未验证。

在技能目录使用 Python 3.11+ 运行 `python -X utf8 scripts/build_evidence.py cold.jar warm.jar`，对照两份已完成的同类 JAR，依赖和发布包分别比较。退出 0 表示字节相同，1 表示不同，2 表示输入错误。默认列前五个差异，用 `--json` 取全部文件摘要差异，`null` 表示该侧缺失。整包不同但解压文件无差异时继续查归档顺序、时间戳、目录项及压缩方式。脚本只读比较产物；仓库来源、运行兼容性和跨平台复现分别查构建记录、目标端运行结果和对应平台的复测结果。
