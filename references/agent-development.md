# 模组开发与验收

### One-sentence mod creation

When asked to create a mod or feature, even from a single theme, follow [一句话创作流程](one-sentence.md). Treat omitted creative details as delegated. Design a coherent player experience, consult relevant community examples, implement code and original assets, then verify and deliver without a design questionnaire or a plan approval step. Preserve explicit constraints and existing engineering choices. For a fresh ordinary standalone mod with no platform constraints use Minecraft Java 1.21.1, NeoForge 21.1.200, Mojang mappings and Java 21. Verify the actual dependencies and APIs. Never use this default to migrate an existing project. Research, narrow fixes, asset-only requests and planning retain their requested scope.

### Project nature and architecture scope gate

Before implementing any Minecraft mod code, determine the full supported behavior and whether the project is empty or established. Choose boundaries from actual variation, ownership and lifetime. Compare complexity only among designs that satisfy the same behavior and failure conditions. This gate applies even for one apparently small feature.

1. Inspect the project tree, Gradle or Maven configuration, source sets, main mod class, existing modules, and relevant implementations. Classify the project as empty or established from repository evidence; do not decide from the directory name or a template's appearance.
2. For an empty or nearly empty project, use the [one-sentence defaults](#one-sentence-mod-creation) for ordinary content. For a framework or public integration, resolve outstanding audience, release and contract questions under section 11. If it is a reusable Mod API, API integration or compatibility layer, plugin or extension platform, library, or similar public framework project, design an API-appropriate framework before implementation: define clear module and responsibility boundaries, isolate callers from implementations with interfaces or abstract contracts where extension is required, and use factories or factory-backed registration only where implementations are interchangeable or creation/lifecycle must be centralized. Keep the framework tied to real API extension points and compatibility needs.
3. 首次实现和后续扩展都按[模块化与反硬编码](agent-reuse-impact.md#模块化与反硬编码)确定职责、变化来源和实例生命周期。一个调用方也可能需要多个独立实例。无实际职责或调用需求时禁止预建 `Manager`、`Service`、`Factory`、接口或额外层级。
4. For an established project, identify what it primarily serves (for example, a released mod, reusable API, test/demo module, or internal tool), whether its current framework is intended for release or is still exploratory, and what the user's change is meant to affect. Read representative nearby code before choosing the design. Match observed method-call patterns, parameter and return modeling, variable declarations, class boundaries, package/source-set layout, registration style, and naming conventions unless a higher-priority Skill rule forbids them.
5. Add structure only where lifecycle, shared behavior, side, persistence, compatibility or change impact requires it. Keep other changes incremental, including new entities and behavior changes.
6. Apply the defined creative defaults only in scope. Never invent project facts, release status, architecture, API contracts or implementation conventions. Separate facts observed in the repository from user-confirmed requirements and inferences. If the missing fact could change the architecture or compatibility result, stop and ask one focused question under section 11 before coding.

### Mandatory creative inventory inclusion

**先判对象身份。** 所需就是原版方块或物品时直接引用原版注册对象，不能因换了生成地点就建同义占位、重复注册或自动塞进模组栏。检查生成、命令、放置、掉落、标签、搜索和自建栏手动填充的实际身份。旧键逐项注明目标对象，用隔离样本验证旧存档与旧栈；原数据无法区分的分支明确报告。

**再判变种与资源。** 不同机制确需独立变种，或明确要求与原版作为不同内容共存时，按新增对象注册并执行下列硬约束。方块要求同纹且几何、UV、材质和状态映射均适配时，直接引用原版各状态模型；同纹异形只引用适用纹理，保留独立造型。逐态检查朝向、部件和破坏粒子。

Every newly added item and block MUST appear in the mod's corresponding creative tab/item group unless the user explicitly excludes that entry.

- Inspect the mod's existing tabs/groups and population code before adding content. Reuse the corresponding mod-owned category and its established registration path; when several categories exist, place each entry in the category matching its purpose. Do not substitute a vanilla tab or the search tab for the mod's own category. If the required mod tab/group does not exist, create it using APIs verified for the project's exact Minecraft version, loader, and mappings.
- Include each new item and the registered item form of each new block, normally its `BlockItem`. If a new block lacks an item form, provide the appropriate registered item representation and include it; do not silently treat missing item registration as an exemption. If a genuine technical conflict prevents this, report the conflict and obtain the user's decision instead of dropping the requirement.
- Only an explicit user request to exclude the affected content permits omission. Never infer an exemption from labels such as internal, technical, debug, test-only, hidden, or unobtainable, from existing omissions, or from availability through commands, recipes, loot, or creative search. An exclusion applies only to the content the user identifies.
- Wire membership into tab/group population in handwritten code, registration helpers and generated examples/templates. Review that path for each entry.
- During verification, enumerate the newly added items and blocks and trace each non-excluded entry to the correct mod tab/group, including the block-to-item registration and initialization/event wiring. Verify the resulting entries via the actual population path. Use an authorized client when the required result depends on it, such as checking in-game visibility.

### 按影响选择验证

**必须充分验证本次改动。** 先确定哪些结果应变、哪些必须保持，再从实际差异追调用方、资源引用、数据读写、依赖与运行环境。把共享实现、生成物、兼容边界和用户明确要求的回归纳入范围。项目里已有某项功能、文件名命中关键词或工具可用，都不足以把它列为必验项。范围不清先查依赖，不能直接假定无影响。

对每个风险问：**如果这里改错，现有证据能看出差别吗？** 在能覆盖目标与失败条件的办法中自选成本最低的。下表是参考，可直接选、组合或用等效方法替代，不逐级执行。依据变化时重判，只补缺口。用户明确指定的验证、授权边界和宿主策略照办。

| 参考 | 本次需要确认什么 | 可用证据与边界 |
|---|---|---|
| L0 静态 | 纯注释、显示名、翻译或无布局风险的文本 | 审差异、语义、格式、引用、键与占位符。无行为影响就到此为止。若可能截断、遮挡或破坏交互，另验受影响布局。 |
| L1 编译与静态分析 | 等价重构、源码符号改名 | 核对契约、调用点、映射、反射和副作用，按需编译受影响模块与直接调用方。存在动态绑定或外部消费者时，另查实际装配和兼容性。 |
| L2 独立逻辑 | 算法、数值、边界或数据转换 | 直接调用生产实现，用单测、属性测试或自编检查对照预期、边界和失败输入。若还改变结算时机或接线，补相应集成验证。 |
| L3 机制集成 | 注册、配方、掉落、世界行为、读档或服务端结算 | 用项目集成测试、[GameTest](https://docs.neoforged.net/docs/1.21.1/misc/gametest/)、隔离服务端等触发实际机制并断言结果。已覆盖目标就不启动图形客户端。 |
| L4 客户端行为 | 必须经过真实输入、菜单交互、客户端生命周期或跨端同步才能判断 | 在[获准客户端](agent-client.md#启动测试端)从实际入口触发，对照回执、权威状态和接收端结果。可据状态判断时不默认截图或录像。 |
| L5 最终画面 | 必须看到界面、模型、动画、特效或游戏合成结果 | 按交付环境看最终输出。独立资产看相应预览；游戏画面遵守[取景策略](minecraft-mcp-evidence.md#多机位录像)，按[逐关系验收](visual-evidence.md#逐关系验收)核实受影响的画面与玩法交接。 |

游戏内动作依赖传力或连续运动时，先拆[动作专项](delivery-review.md#游戏内动作专项)。实体动作实现时先按[实体动画实操](entity-animation.md)用不同帧率驱动真实采样路径，查刻内停走、跨刻回跳和重绘副作用。审代码时用同一客户端时序重放[重复与跳过的快照](visual-evidence.md#连续运动)，核对实际展示相位和端点；接入后再看最终画面的重音与刻间衔接。服务端命中测试只核结算。

“改名”要查真正改变的身份。注册 ID、存档键、网络字段、资源路径或序列化格式变化，须追查消费者；影响持久化或协议兼容时，按契约用隔离样本核对旧版读取、迁移、往返和不兼容处理。只改显示文字且身份不变，不扩验这些链路。只改服务端判定，也不因同一对象带有动画就重审动作；若判定改变动作时机或反馈，再追到相关表现。

低风险直接说明改了什么、查了哪里、实际结果和剩余风险，不为流程新建报告、完整台账或批填 `N/A`。按[统一审查](delivery-review.md)使用脚本时，`init` 默认从 `core.verify` 一项开始，候选仅供查漏，实际差异触发的风险须补证或凭证据纠偏；单项用 `--check`，完整领域用 `--category`。复杂交付覆盖所有实际要求和受影响关系，不能用一条笼统结论代替分项证据。

### Choose the first useful check

Apply the required gates below at their decision points, not as a fixed sequence of deliverables. Revisit a decision when evidence contradicts it. No separate planning document is needed unless required by the task or a linked rule.

先把本次要求与旧断言、资源清单和说明对照：哪些保留、哪些由新需求替换、哪些是旧缺陷？只更新确已失效的预期，保留其余保护和可区分新旧的反例；明确撤销的项目反查不再出现。首次新增需求不记成遗漏。复发时保留首次失败输入、漏检原因、修正与同条件复验；已有台账按原格式续记，检查编号、表行连续性和列数。

撤功能或重排测试时，按改前报告核对用例身份、发现入口、执行次数与跳过原因。共享用例只替换失效断言，保留邻项；更名、合并或撤下专属用例要交代原保护范围的去向。另从注册、获取、生成和发行包反查残留，按约定分清兼容保留与仍可取得。

| Request | Start with | Evidence to seek |
|---|---|---|
| New gameplay | One obtainable example and a player action, including a refusal or interruption | Trace the action to its authoritative result and visible feedback before multiplying variants. Finish the full requested scope. |
| Regression | Smallest failing input, expected result and a working comparison | Locate the first divergence across callers, state and presentation. Recheck the failure and an unaffected path; if reproduction is unavailable label the hypothesis. |
| Addon or port | Consumer contract, actual host and target versions | Compare behavior across supported combinations: success, cancellation, optional dependency absent and saved data. |
| Performance | Reproducible workload and bottleneck evidence | Compare the same scene, population, warm-up and settings before/after. Separate server tick cost from client frame time; report an unmeasured prediction as such. |

#### 快速回归入口

开发、移植或修复时，按[实际影响](#按影响选择验证)随功能同步准备验证入口。已有检查能覆盖就复用，只为缺口补断言、样本或脚本；入口可以是项目测试、独立程序、服务端用例或获准客户端场景。静态检查足够时无需另写测试。按[协作与回收](agent-build-init.md#协作与回收)汇总待测项，区分可保留的用例和一次性运行数据。

1. **执行前校验**：核对依赖、参数、准备条件、真实触发、可判错的断言或取证、异常退出与清理。提供 Minecraft MCP 时，模组编程按[宿主调度](minecraft-mcp-recovery.md#启动客户端)由指定执行者先 `session_prepare(purpose="mod_test")` 核对工程和 `testPlan`，只读预检不自动触发启动。确需客户端时按[实际能力](minecraft-mcp-control.md#快速开始)编排，启动或复用前完成离线校验，连接后再核实在线标识、权限和方法。
2. **随项目保存**：需反复调试、复现缺陷、跨版本对照或准备成本高等有复用价值的测试，必须保留可重跑的源码或场景，写明相对入口、前提和运行方法。沿用项目布局，勿固化凭据、实例或任务编号。简单且确属一次性的检查可内联，不强制新建文件。
3. **真实复跑**：确认测试实际加载本次改动、用例被发现并执行，按授权回读真实结果，检查中断后的恢复及清理。不能用编排成功、空跑或强置状态代替实际触发。修复后按同等条件复跑原失败路径和相关正常对照。核实依赖、输入、环境及证据仍有效后复用无关结论；共享依赖变化时重验受影响的使用者。结果未知先查原回执，不重放写入。

确需测试端的游戏内开发回归且启用统一审查时，`init` 或 `sync` 加 `--category ingame`。按[游戏内回归](delivery-review.md#游戏内回归)在启动或复用前记录 `ingame.prepare`，通过后实测，另次记录 `ingame.run`、`runId` 与独立运行证据。仅在相关改动后重核并复跑，无需为记账重启。缺权记 `BLOCKED`。关闭门禁不强制台账脚本，仍须充分验证。

### Choose a Minecraft mechanism

For each changed behavior, compare only viable paths. These are design heuristics, not additional user prohibitions. Prefer the simplest path that preserves the verified contract; change course when a concrete limitation appears.

- **Content or code?** For a new recipe using existing semantics, check the target recipe format, tags and existing data generation first. Edit the source of truth, not both generated output and a competing hand-written file. When a new rule cannot be expressed in data, identify the missing behavior before adding code.
- **Where to hook?** Compare the owning type's lifecycle, a public host API and [loader events](https://wiki.fabricmc.net/tutorial:events). Check when the hook fires, side, cancellation and other listeners. A post-event cannot veto an already committed operation. If no supported path meets the contract, apply section 3 before a targeted Mixin. Do not substitute global polling for a missing hook without checking cost and timing.
- **Who owns state?** Distinguish stack, placed block, entity and world lifetimes. For example, separate a small visible block property from a machine's inventory and progress. For client requests, validate sender, access, target and current state on the logical server before committing. Check the actual handler thread. Derive presentation from the result; avoid two authorities or repeating a one-shot effect for late observers.
- **What survives?** For [NeoForge 1.21.1 block entities](https://docs.neoforged.net/docs/1.21.1/blockentities/), trace dirty marking for disk saves, initial tracking data for new observers and update packets for later changes. Send only what observers need. Compare scheduled work or change notifications with continuous ticking; check unload and invalidation.

## 实现前

- Apply the Project nature and architecture scope gate: classify empty versus established, confirm purpose and release or engineering status when needed, sample existing code style and call patterns, then map supported variations to their owners before selecting structure.
- Identify the exact version/mapping/toolchain baseline and target side under section 3. For upgrade/downgrade or multi-version work, read the compatibility reference and confirm authorized targets and companion changes; for Mixin work, apply its safety gate.
- 按项目实际依赖核对生产代码、测试助手与探针用到的类、常量、重载、返回值和单位。沿调用点查具体接收者、覆写、默认空实现、回调顺序及最终消费者；不能从接口名或相似读写方法推断行为。数据文件另查本版编解码、注册表层级与实际加载。
- If another mod API is involved, create a short requirements and integration plan first.
- Before creating a feature or declaration, search existing behavior, helper, utility, manager, extension, equivalent packages, and call sites. Before modifying a function or method, resolve direct callers and exact positions under section 10, reusing fresh evidence within the task or refreshing affected queries as needed; then trace implementations, wiring, state flow, and user-visible consumers. Apply the reuse admission gate, including its separate resource and entity-texture gates, implementation change-scope gate, and shared capability/flow boundary in section 10: reject candidates with different semantics or no `is A`/`can do A` relation, never infer resource compatibility from code relationships or surface similarity, keep resource reuse outside the code-reuse decision and require separate evaluation, never reuse textures between different entities, avoid calling unrelated POJO member methods from the target class, disclose API-contract risks before a contract change, disclose affected functionality and verification scope before changing an existing behavior, reuse identical capability cores unless the documented isolation exception applies, and isolate caller-specific flows. If the request conflicts with an existing behavior or requires high-cost compatibility, notify the user and wait for the decision before implementation.

## 编码

- 客户端代码不得进入公共或专用服务端路径。版本证据冲突时先解决，优先采用实际映射依赖。
- Never reference a class-level static, companion, or object value constant from a constructor parameter's default expression or a delegated constructor call. A constructor default is part of the API surface, not an independent live use site for static-constant admission.
- In Kotlin, do not bypass this rule with a constructor parameter plus a second property or field assignment, such as `class X(val amount: Int = DEFAULT_AMOUNT)` or `class X(amount: Int = DEFAULT_AMOUNT) { val amount = amount }`. The extra assignment does not make a one-use feature value shared or allowed.
- When a referenced declaration is outside the current package and is not covered by a language default import, import it and use its simple or aliased name at the use site. Package-qualified references are forbidden in project-owned code. In Kotlin, this covers types, objects, top-level functions, properties, constants, and extensions; resolve name conflicts with import aliases. Java may use a fully qualified type only when one file genuinely needs two different types with the same simple name because Java has no import aliases.
- Pass Kotlin function types and SAM-compatible callbacks as direct lambda literals (`condition = { state -> ... }` or a trailing `{ ... }`). Never construct `Predicate { ... }`, `Runnable { ... }`, `Consumer { ... }`, `Function { ... }`, or another SAM solely to pass a lambda. An explicit SAM constructor is allowed only when a direct lambda cannot resolve an actual overload ambiguity.
- Write all project-owned handwritten comments in Simplified Chinese, including Javadoc, KDoc, line comments, block comments, `TODO`, and `FIXME` explanations. Keep directives, tags, identifiers, API names, and code snippets unchanged, but translate their explanatory text.
- Every project-owned enum declaration must have a detailed Simplified-Chinese Javadoc or KDoc introduction. Explain the enum's domain and purpose, the meaning and valid use of every member, and any relevant default, lifecycle, side, serialization, or compatibility boundary. Add separate Chinese comments to enum members when their meaning is not fully covered by the declaration comment.
- A `Map<K, V>` parameter or equivalent key-value container may be documented by explaining what its keys and values represent instead of restating the container type. If either component uses a Java primitive wrapper or Kotlin primitive-like scalar type, documenting that component's domain meaning is mandatory; repeating only the type is forbidden.
- Follow the remaining prohibition rules in sections 5 through 10 and Verification Scope exactly, including Java private nesting and Kotlin’s one-public-top-level-class limit (§5), ordinary interface names with the external Mixin injection exception (§7), Kotlin-native APIs, numeric literal spelling, and the client-testing boundary.

The constant, Kotlin, and documentation rules in sections 1, 8, and 9 therefore override conflicting style guidance elsewhere in this Skill or in the target project. Preserve local style only where it does not conflict with a hard constraint.

- For Java/Gradle Mod work involving IDE operations or debugging, inspect the exposed IDEA MCP capabilities and follow [idea-mcp.md](idea-mcp.md). For Gradle task execution, use the system-installed `gradle` command and never invoke the project wrapper.
- Build against verified symbols from the exact dependency version instead of memory.
- Find or define the main-class `MOD_ID` constant, registration ID constants, required registered singleton objects, and any deterministic read-only object whose repeated constant-only construction is materially expensive. Apply the mandatory static value constant admission gate, keep simple one-off feature numbers inline, and use method-local or shared constants only under the permitted semantic-scope rules. After deletion or bug-fix work, demote or migrate constants whose reference count or semantic owner changed, delete every zero-reference feature parameter or expensive cached object, and retain a zero-reference durable constant only in an appropriate dedicated constants collection.
- For Kotlin, run the bundled extension finder for relevant receiver types, prefer extensions that match semantics, lifecycle, side effects and performance under section 9, and verify Kotlin property access, math, and random APIs before using Java interop.
- Import referenced declarations, keep package-qualified names out of use sites, and check new or changed interface method names before implementation.
- Implement with the architecture scope justified by the Project nature and architecture scope gate, then follow the project's established registration style, mandatory creative inventory inclusion gate for every new item/block, Javadoc or KDoc rules, and Chinese-only comment rule for the source language.

## 先验证测量

世界用例、实机取证和离线探针先校准再判结果，按所依赖的条件取证：

1. **样本是真的吗？** 触发前在实际世界回读结构边界、脚下承托、净空、碰撞、角色身份与控制权、目标距离和状态余量。先自然站稳，测试活动范围与周边用例隔离。跨刻、换维度或重载后重新确认区块实际可读、服务端已追踪目标及必要回调已发生，读取当前实例。记下被跳过的样本；虚空高度、空集合或失联先查测量路径，不能当作零产量或未受伤。
2. **能看见这次变化吗？** 用已知正常与原故障或隔离反例校准，核对量纲、坐标、时间原点和采样顺序。在下一次攻击、清场或效果到期前记录起始值、事件、结果及末态，不靠提前停 AI 截断目标动作。若探针看不出两者差别，先修测量，保留原验收目标；同时存在的实现缺陷分开追。
3. **走的是哪条路径？** 从实际操作进入，查生产调用点传入的参数和最终返回、提交或广播。离线先核加载器变换、注册初始化、运行类路径与本机原生依赖；不能直接载入时用可隔离的生产计算并对照实际调用，注明未覆盖的接线。手动强置状态、重写公式、AI 代按键、模拟服务器请求只能验所经过的部分。

## 行为验收

按[影响与风险](#按影响选择验证)确定范围。行为变化必须实测，沿[快速回归入口](#快速回归入口)执行能推翻预期的检查，测试前[先验证测量](#先验证测量)。玩法按[实际结果](gameplay-review.md#按任务选择)选检查，特效核[实机与逐项验收](vfx-review.md#实机与逐项验收)，着色器核[效果](agent-render-rules.md#着色器效果测试)，交付包另核[同源构建](agent-build-init.md#同源构建)。

报告实际入口、判据和观察结果。失败先返修，缺证继续补测；无法补齐时说明缺口、影响及恢复条件。无需执行的项目不列为阻塞，缺失的必要证据不能按不适用处理。

- 代码交付从玩家操作或调用者输入追到真实结果。按改动风险选最可能暴露差距的失败路径、边界或恢复场景，在相同环境下复验正常路径与该场景。按[模块化与反硬编码](agent-reuse-impact.md#模块化与反硬编码)复核新增类型承担的职责、共享状态的范围和同类变体实际改动点。用实际行为、兼容性、调用方影响和维护成本判断改进；优化主张需同负载实测。编译成功、代码更短或抽象更多均不足以证明更优。混合任务另查代码实际选中的资源、动作时机及中断后状态。

- For explicitly requested Laya integration, apply [minecraft-agent-loop.md](minecraft-agent-loop.md) and its acceptance checklist. For Minecraft MCP use [task routing and authorization](minecraft-mcp-control.md#快速开始).
- Cover compile-time references, imports, interface naming, side usage, resource identifiers, the mandatory constant admission audit for every touched file, registered singleton reuse, cached-object determinism and read-only use, caller-query ambiguity, Kotlin property access, Kotlin math and random usage, comment language, enum declaration and member documentation, and documentation accuracy only where applicable.
- For version or Mixin changes, report the tested version combination, target-match/configuration evidence, relevant runtime-log results, and pending checks under section 3. Do not infer runtime compatibility from a successful build.
