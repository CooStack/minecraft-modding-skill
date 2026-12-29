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

#### 协作与回收

- **项目资产先定位。** 用 [asset_manager](asset-manager.md) 查正式版、原生工程、依赖和工作单；需要修改才签出。已有资源原位登记，工作单可跨会话恢复。主代理把同单的不同资产委派给子代理；必须同时发布的文件成组签出，明确一位提交者。使用[原生工具](asset-native.md)，禁止复制整工程或把工具托管的源当临时文件。
- **先划分写入范围。** 同一任务树内，主智能体给子任务划分文件、接口和测试范围，共用入口、注册表和生成输出指定一人合并。能安全共用工作区就原地并行开发、只读查证和做不争用资源的局部检查。子任务交回改动、依赖、待测用例及临时资源去向，不各自启动整套构建或抢占测试端。
- **跨会话先核占用。** 同一工作区不意味着能联系或调度其他主智能体。写入、启动及清理前查相关差异、在途任务、锁或租约，不能凭任务树里看不到对方就认定空闲。冲突时用已有排队机制或等占用解除后重核，先做互不干扰的工作；无法确认安全时暂停冲突项并说明。禁止覆盖他人修改、破锁、停他人进程或另开副本绕过争用。
- **汇总后统一验证。** 主智能体收齐相关输入、核对合并差异，按同一版本合并兼容的 Gradle 任务和测试，指定执行者，逐项核对实际执行、失败和漏测。模组实测在准备前按[宿主调度](minecraft-mcp-recovery.md#启动客户端)分工。遇其他模块未完成，先协调接线或做局部验证，不能用中间结果替代集成验收。排队或测试期间输入改变，重新核对版本，只重验受影响项。
- **复用现有工程。** 沿用兼容的主工程、Gradle 与 Loom 缓存。查原版先只读索引或按需读包，禁止按人、按轮复制工程、解压全库或另起缓存。确需隔离且现有环境不能满足时，先说明原因，只隔离必要部分。获准的独立分支须并行改同一文件时可隔离源码再合并，不据此复制构建环境；[冷热构建对照](build-evidence.md#冷热构建对照)、互斥工具链等按需隔离构建。不得强制共享可写缓存。遇锁等待、重复启动或资源争抢，收敛本树并发，禁止追加同类任务抢跑。
- **测试端和世界分别判定。** 按[授权流程](agent-client.md#启动测试端)复用已加载本次改动的兼容空闲端。GameTest、服务端和客户端优先复用获准且状态可验证、可恢复的测试世界，禁止并发写同一存档。需要新地形先核未生成区块能否满足；种子、生成配置、初始状态等确需新世界时才按权限创建，禁止仅因换人或重跑就改名重建。不得用私人存档作夹具。
- **谁创建谁收尾。** 创建临时脚本、提取物、隔离副本、一次性世界等时在任务记录中标明归属和准确路径或受管标识。成功、失败或中断恢复时，保留正式产物、可复跑测试和必要证据，恢复共享现场，由持有者按契约释放占用。子任务退出前回收，主智能体核对并跟进未完成项，不代还其他执行者的租约。
- **按归属回收。** 仅回收本任务创建、已停用、无人依赖且获准处理的临时资源。文件清理先说明影响，列全并逐项核对绝对路径，精确清理并复查。受管世界只走获准接口，禁止直接改删存档。不得整目录清空 `build`、共享缓存或他人资源。缺少接口、权限、归属或占用不明时保留，报告位置、原因和后续处理条件。

#### 同源构建

1. 先对齐入口、实现、测试与资源落盘情况。中间态缺类不补空壳。普通构建要消费新图时，按[资产管理](asset-manager.md#正常构建需要已审贴图)在切换引用、启动测试前接入。不要临时改构建脚本、向共享构建输出塞稿或让正常启动依赖工作目录。
2. 局部改动只核受影响的产物、依赖和实际加载入口。缺图时逐一核对受影响的引用、源图和普通输出；已验证同版结果直接复用，不为记账另写全包脚本、反复重建或重拍。确有生成、过滤或重映射时按实际变换核对；原样复制可比字节或摘要。安装验收另查实际目录、加载版本和重复注入。实机遵守[授权流程](agent-client.md#启动测试端)。
3. 约定交付整包、打包规则影响全局或无法界定受影响范围时，停止相关写入或固定完整输入快照，含并行改动、生成输入、两端资源及各语言。按该快照构建约定交付包，逐项核应含文件和测试依赖泄漏，区分 ZIP 目录与文件、隔离子集与全树。按实际涉及的链路查注册、模型、图集、音频解码、事件与字幕，数据包经目标版本实际加载。保留缺件、错版或损坏样本作为隔离反例。

#### 可移植构建

初始化或调整依赖时用仓库坐标和项目已有的版本管理机制，不要拼接 Gradle 内部缓存路径或按文件存在与否静默切换来源。交付可构建源码、变更解析路径或发现本机回退时，按[冷热构建对照](build-evidence.md#冷热构建对照)核对来源、实际版本和发布包；缺少网络或环境时标明未验证的路径，不清空用户缓存。
