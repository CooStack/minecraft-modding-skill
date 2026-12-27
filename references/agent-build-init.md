### Project initialization requests

For an ordinary mod or gameplay creation request, including a first feature in an empty directory, follow [一句话创作流程](one-sentence.md) and select the infrastructure needed by the implementation. A request to create playable content establishes that scope. Do not ask the user to approve registries, tags, resources or technical modules individually. For a request explicitly limited to default initialization, apply the conservative default below. The scope questions below apply only to custom initialization when no feature, default or project evidence resolves the choice.

For custom initialization only, when the user's request matches the decoded value of `"\u521d\u59cb\u5316\u8fd9\u4e2aminecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMinecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMC\u9879\u76ee"`, or an equivalent Minecraft project initialization request, do not immediately scaffold everything. Apply the Project nature and architecture scope gate first, then inspect the project enough to identify loader/platform, Minecraft version, mapping set, source-set layout, main mod class, and current mod id. Then ask the user what initialization scope they want. The architecture check applies to all projects.

The clarification must cover whether to initialize any of these baseline areas. Ask about them across separate turns, one question per turn, and wait for the user's answer before asking the next question:

- Core identity: ensure the main mod class has a `public static final String MOD_ID = "...";` or equivalent static string constant.
- Registries: `sound`, `damageType`, `entity`, `particle`, `block`, `item`, `itemGroup`, `itemComponent`.
- Client bindings: `entityRenderer`, particle provider/client particle registration, and any renderer-only resource hooks required by the selected registries.
- Data generation: datagen bootstrap/providers for the selected content.
- Tags: `itemTags` and `blockTags`.
- Resources: create the relevant `resources/assets/<modid>/...` folders, such as `blockstates`, `models`, `models/block`, `models/item`, `textures`, `textures/block`, `textures/item`, `lang`, `particles`, `sounds`, and shader/render folders only if requested or required.
- Data resources: create relevant `resources/data/<modid>/...` folders for selected datagen/manual data needs, such as tags, damage types, loot tables, recipes, advancements, or worldgen.

For unresolved custom initialization, ask one concise question per turn before coding. Only after the project nature and architecture scope gate has classified the project may the implementation use a default initialization scope. If the user asks for "basic/default initialization" without choosing modules, use a conservative default for an ordinary feature project: `MOD_ID`, common registry holder classes for block/item/item group/sound/particle, matching resource folders, and datagen/tag skeletons only when the project already has a datagen convention or the user confirms datagen. For an API, integration, compatibility, plugin, extension, library, or platform project, first confirm the public extension points and compatibility boundary; do not apply the ordinary-feature default as a substitute for that design. Do not create entity, entity renderer, damage type, or item component scaffolding unless the user selects them or the project already clearly requires them.

### 2. Use the system-installed Gradle command

When a Gradle command is required for a Minecraft project, use the system-installed `gradle` command.

Requirements:

- Use `gradle` from the current system environment.
- Do not use `gradlew`, `gradlew.bat`, `./gradlew`, or another Gradle Wrapper entry point.
- If no compatible system Gradle is available to the required entry point, report that check as blocked instead of invoking the wrapper.
- When reporting the command choice to the user, state which path was used only if it materially affects troubleshooting or reproducibility.

先核实际解析插件要求的 Gradle 与 JDK。构建、独立测试和受管启动分别确认各入口选中的系统 Gradle、JVM 与工作目录，不能沿用上个终端的 PATH 结论。多版本时在入口支持且授权的范围内显式选已安装的兼容版本，不改全局环境、不降工程版本、不绕过启动授权。PowerShell 将带点的 JVM 或 Gradle 属性如 `'-Dfile.encoding=UTF-8'` 整项传入；诊断异常先看进程实收参数。隔离副本另核同模块成功记录、缓存根、初始化脚本、测试源集、审计所需原始资产和实际运行类路径，包含传递依赖。

#### 同源构建

1. 并行开发先对齐入口、实现、测试与资源落盘情况。中间态缺类不补空壳。交付前停止相关写入或固定完整输入快照，含同文件并行改动、生成输入、两端资源及各语言。按该快照重建所有约定交付包；后续有改动，重做受影响的构建与验证。隔离子集和当前全树分别报告。
2. 对照快照逐项核源码包与运行包应含文件。原样复制的内容比字节或摘要，生成、过滤和重映射的内容按实际任务变换核对；ZIP 目录项与文件分开。联查注册、模型、图集、音频解码、事件与字幕，数据包经目标版本实际加载。保留缺件、错版或损坏样本作为隔离反例。
3. 安装验收另查普通启动任务实际使用的目录、加载版本、重复注入与两包是否误含测试依赖。临时注入只验该次运行；实机遵守[授权流程](agent-client.md#启动测试端)。

#### 可移植构建

初始化或调整依赖时用仓库坐标和项目已有的版本管理机制，不要拼接 Gradle 内部缓存路径或按文件存在与否静默切换来源。交付可构建源码、变更解析路径或发现本机回退时，按[冷热构建对照](build-evidence.md#冷热构建对照)核对来源、实际版本和发布包；缺少网络或环境时标明未验证的路径，不清空用户缓存。
