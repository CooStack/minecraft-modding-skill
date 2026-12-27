### 10. Search existing behavior and trace change impact

Before creating a feature, class, method, or function, translate the request into its capability and observable behavior, then locate implementations that already provide it. Do not conclude that an implementation is absent merely because the expected declaration name is missing.

Required search sequence:

1. Search behavior terms, outcomes, identifiers, events, hooks, registry entries, configuration keys, and candidate names with `rg` across the current module, shared/common source sets, and loader-specific source sets.
2. Inspect the owning paths and equivalent packages, including `helper`, `helpers`, `util`, `utils`, `manager`, `managers`, `extension`, `extensions`, registries, event handlers, mixins, render paths, resources, and data-generation providers.
3. Search call sites, Kotlin extension declarations, and exact dependency or vanilla APIs, not only ordinary declarations. A compatible implementation may have a different name or live on the owning type.
4. Trace the current behavior and compare side restrictions, mappings, version, lifecycle, threading, nullability, ownership, and user-visible results against the requested behavior.
5. Reuse or configure a matching implementation when the dependency boundary below permits it. If it partially satisfies the request, extend the existing owner or established extension point only when the extension preserves the original contract, responsibility, and caller expectations; put caller-specific behavior in that caller's flow instead of adding it to the shared owner.
6. Add an implementation only when no compatible path exists or the isolation exception below applies. Record the search and the concrete mismatch or boundary in the work summary.

#### Reuse admission gate

复用前逐项核对，任一适用条件不满足就排除该候选：

1. **语义**：业务含义、输入、输出、异常契约与核心副作用必须一致。
2. **关系**：确认目标和候选有 `is A`、`can do A` 关系或共享同一能力契约。
3. **协作**：可调用职责中立的工具、服务、组件或明确依赖的协作者。直接调用普通 POJO 成员方法须有组合、关联等领域关系且契约一致。否则在目标类实现，确认有共同能力后再提取中立方法或服务。
4. **资源**：纹理、模型、UV、材质、动画、粒子、声音、资源 JSON 等按目标对象独立创建或引用。用户明确要求复用时，单独评估资源的适用条件。
5. **实体纹理**：禁止跨实体复用，即使模型或代码共用也须创建独立纹理。逐项核验拓扑、部件布局、UV、纹理尺寸或图集区域、材质槽、渲染层或着色器、动画约束和加载路径。禁止用改引用或强改 UV 绕过隔离。

#### Implementation change-scope gate

在确定实现路径后，按下面的边界处理，并把必要的风险告知放在编辑之前：

1. 如果需求只需要实现现有接口或抽象类中已经声明、但尚未由具体类完成的契约，或者只需要增加独立代码而不改变既有契约和行为，可以直接实现。
2. 如果需求必须修改公共 API 接口、抽象类或抽象方法的签名、参数、返回值、异常、生命周期、逻辑侧或抽象语义，先告知用户兼容性和调用方风险，并说明为什么仅实现现有契约或采用增量代码不能满足需求；在用户确认前不要修改该契约。
3. 如果需求会修改已有具体实现（方法、类或分支）的行为，先追踪其调用方、实现或覆写、Mixin、事件或注册 wiring、序列化或网络边界，以及用户可见结果；在实施前向用户列出可能受影响的功能、兼容性边界和验证范围，再进行修改。

这里的“直接实现”仍须遵守本节的现有行为搜索、调用方追踪和验证要求；本门禁只规定何时需要先告知风险，不得用增量实现掩盖必须发生的 API 或既有行为变更。

#### 模块化与反硬编码

从首个用例开始，按需求、已有调用和目标 API 确定能力边界。先从入口追到结果，分清谁判断、谁持有状态、谁执行和结束。已有独立变化或生命周期的职责必须分开，不能把整套能力塞进示例对象的回调。将当前要求覆盖的入口接到相应实现，不能只做点名的那一条，也不为假想需求搭框架。设计、代码、注释、模板、测试和审查都按同一边界处理。

**判断依据。** 去掉示例专名、坐标、顺序、数量和默认环境，找出决定结果的条件。从参数、注册表、标签、配方、事件、当前实例或世界状态等权威来源取值。禁止把实例当前值当成类别常量，或用名称、路径、提示、异常文案的匹配、枚举已见样本或全量兜底代替语义判断。把样本文字搬进常量、正则或配置仍是特判。契约明确指定的唯一标识、固定值或文本规则须精确遵守。

**选结构。** 首版和每次追加需求都先与已有实现比较，按实际差异决定改哪里。若旧实现只服务首个样本，本次又需要同一能力，按上方变更边界和下方共享规则提取共用部分，让新旧入口都走它；不能只给新对象另写一套。未经确认不得改变公开契约，保留无关行为。

| 变化 | 必须保持的边界 |
|---|---|
| 同一规则，不同参数、资源引用或组合 | 共用实现，用数据、构造参数或已有组件表达差异。禁止按样本复制实现、每项派生一个仅换值的类，或把这些类换成集中按对象名分支。保留宿主要求的独立注册、类型和接线。 |
| 同类对象能独立存在、变化或结束 | 用可实例化的类、组件或现有宿主状态承载各自的数据与行为，按实际所有者创建、恢复和释放。当前只举一个对象不能推出全局唯一。注册定义可共享；禁止让定义或全局“当前对象”替各实例保存一份可变状态。确实唯一的职责、无状态共用逻辑可保留单例，静态值仍按[§1](agent-constants-numbers.md)准入。 |
| 局部行为、协议、生命周期或副作用不同 | 分离差异，复用契约一致的部分。能由现有方法或组件承担就直接使用；需要独立维护状态、不变量或行为契约时，建立相应类型或模块。禁止把互不相干的流程塞进万能类或用一串开关强行共用。 |

例如只有一种加工台，但每台都能独立加工，进度就应归各台。配方已支持耗时时，增加仅耗时不同的配方只改数据；若某工序中断必须退料，则由该工序处理退料，不能改变其他工序的结算。

**扩展检查。** 从实际入口换入未参与设计的合法变体，核对结果和需要改动的位置。纯数据差异若迫使复制业务类、修改公共算法或增加对象特判，回查最早绑死的条件。允许多实例时交错操作，改变或结束其中一个，检查其他实例不受非预期影响。再用外观相似但条件不成立的反例，核对契约要求的拒绝、回退或反馈，排查非预期副作用。测试替身不得预先返回待验证的判定结果。按真实使用条件选样，不为验证新增产品功能。

#### Shared capability and flow boundary

复用时区分共享能力和各自的调用流程：

1. 输入含义、输出、异常、逻辑侧、生命周期和核心副作用一致，且需求和目标环境不要求区分算法时，必须共享实现；隔离例外见下。若实现绑定了 A 的状态，先尝试在已有公共层提取不依赖 A 的核心，不要把 A 的依赖带给 B。
2. B 专属的检查、状态更新、效果和异常处理放在 B 的流程方法中，由它调用共享核心。禁止在核心内按调用方分支。
3. 输入含义、结果、异常、逻辑侧、生命周期或副作用有差异，或确需不同算法时，只提取共同的底层逻辑，分别保留 A、B 的流程或实现。已有代码写法不同本身不能作为分开的理由。
4. 问题应修复在其所属层：共享核心本身的错误由共享实现修复，并回归验证 A、B；只发生在 B 额外流程中的问题由 B 的流程修复，不得修改共享核心。若修复 B 必须改变共享核心的契约或结果，先按本节的 API 和既有行为变更门禁告知 A 的影响，再决定修改契约或拆分实现。

**隔离例外**：先检查公共源集、不依赖特定运行端的纯逻辑或已有适配接口。仅在共享仍会导致专服加载客户端类、加载器模块相互依赖、形成循环依赖，或给独立发布的模组引入不合理强依赖时，才可对受阻部分保留独立实现。说明具体依赖方向、共享障碍和一致性验证方法。不得借此变更公开契约或绕过冲突确认。

新增 B 的相同能力时，验证 A、B 在共同输入下得到一致结果；隔离实现也要用相同的正常、边界和失败用例分别核对，不能为共享测试引入被禁止的依赖。新增 B 的专属流程时，验证 A 的原有路径不变；修改共享核心时，同时回归 A、B 的调用路径；修改 B 专属逻辑时，不得只验证共享核心。

Before modifying a function or method, resolve its direct callers and exact source positions. Prefer semantic data when the current Codex environment exposes GitNexus and the repository is indexed: use GitNexus `context` for incoming calls, `impact` for the wider blast radius, or a `CALLS` Cypher query when disambiguation is required. GitNexus is environment-dependent, so do not assume it exists in every installation.

**Caller evidence is mandatory; repeated scans are not.** Within the same task reuse verified results only for the same owner, signature, query options, source roots and unchanged relevant sources, dependencies and build configuration. Include potential new callers, generated sources, registration and Mixin wiring in the freshness check. If freshness is uncertain or relevant inputs changed, refresh the affected queries before relying on them; never reuse stale positions or treat an empty result as proof of no impact.

Use current IDEA/language-server references, compiler evidence and the bundled scanner as complementary sources. Run the scanner when semantic results are unavailable or lack exact positions; resolve ambiguous or indirect uses with semantic evidence and inspection. Do not repeat a complete query just to invoke another tool. If evidence is incomplete, report the gap and follow the conflict gate where applicable.

```text
python "<skill-dir>/scripts/find_callers.py" applyDamage --root "<project-root>"
python "<skill-dir>/scripts/find_callers.py" applyDamage --owner com.example.combat.DamageService --root "<project-root>"
python "<skill-dir>/scripts/find_callers.py" com.example.combat.DamageService#applyDamage --root "<project-root>" --include-callable-references --json
```

The scanner builds a project-local package, import, type, method, and inheritance index before matching calls. It resolves declared or constructor-inferred receiver types, current-class and inherited calls, static type calls, Java static imports, generic receiver types, explicit generic method calls, Kotlin trailing-lambda calls, and optional Java/Kotlin `::method` references. Comments and string literals are masked; Kotlin `${...}` expressions remain searchable. When the target owner is an interface, the output also lists implementing classes and the implementation method line when one is declared.

A bare method name is accepted only when its declaring owner is unique inside the scanned roots. If unrelated packages or classes declare the same name, the script exits with an ambiguity result and lists candidates; rerun with `--owner` or `fully.qualified.Owner#method`. Never choose one same-named declaration by search order. Same-named overloads on one owner are intentionally grouped because the CLI target identifies a method name rather than a JVM descriptor.

The index is source-level, not a replacement for the Java or Kotlin compiler. Calls through unresolved chained return values, reflection, generated bytecode, operator syntax, property accessors, Kotlin infix syntax, dependency classes outside the roots, or overloads distinguished only by argument types still require GitNexus, an IDE/language server, compilation data, or manual inspection. `unresolved_candidates` lists only detected candidates with unresolved receiver or dispatch. Indirect uses may be missing entirely. Report those gaps explicitly.

Conflict gate:

- If the requested behavior and existing behavior may be mutually exclusive, or combining them would impose substantial complexity, performance, maintenance, compatibility, or version cost, do not choose silently.
- Tell the user what the existing behavior does, what the request changes, why both cannot reasonably coexist, the concrete cost of compatibility, and the available choices. Wait for the user's choice when the alternatives materially change the result.
- Do not hide the conflict by creating parallel implementations or cascading downstream patches. After the user chooses replacement or compatibility, trace the affected consumers and record the decision and its trade-offs.

Before modifying an existing feature, class, method, or function, map the behavior that depends on it and assess the effect of the proposed change before editing:

1. Identify the declaration's observable contract and invariants, including inputs, outputs, exceptions, side effects, mutation, ordering, lifecycle, logical side, thread, and ownership.
2. Resolve direct callers under the freshness and evidence rules above; then inspect interface implementations, overrides, mixins, callbacks, event or registry wiring, serializers, resource references, and tests. Follow produced state or data to the consumers that rely on it.
3. Trace the affected path to a stable boundary, such as a public API, persisted or networked state, game lifecycle boundary, renderer, or user-visible result. Include indirect consumers when the changed value or side effect flows through another class.
4. Compare the old and proposed behavior at every affected boundary. Preserve unrelated consumers and established contracts unless the user explicitly requests a contract change.
5. If fixing A requires compensating changes to B and then C, stop and reassess the change at A. Prefer correcting the earliest wrong assumption or contract over a chain of downstream patches.
6. After editing, review the diff and re-trace the affected paths. Use the verification level permitted below to check both the requested behavior and the previously working behavior at material risk.
