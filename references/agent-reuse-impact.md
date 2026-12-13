### 10. Search existing behavior and trace change impact

Before creating a feature, class, method, or function, translate the request into its capability and observable behavior, then locate implementations that already provide it. Do not conclude that an implementation is absent merely because the expected declaration name is missing.

Required search sequence:

1. Search behavior terms, outcomes, identifiers, events, hooks, registry entries, configuration keys, and candidate names with `rg` across the current module, shared/common source sets, and loader-specific source sets.
2. Inspect the owning paths and equivalent packages, including `helper`, `helpers`, `util`, `utils`, `manager`, `managers`, `extension`, `extensions`, registries, event handlers, mixins, render paths, resources, and data-generation providers.
3. Search call sites, Kotlin extension declarations, and exact dependency or vanilla APIs, not only ordinary declarations. A compatible implementation may have a different name or live on the owning type.
4. Trace the current behavior and compare side restrictions, mappings, version, lifecycle, threading, nullability, ownership, and user-visible results against the requested behavior.
5. If an existing implementation already satisfies the request, reuse or configure it; do not create a parallel implementation. If it partially satisfies the request, extend the existing owner or established extension point only when the extension preserves the original contract, responsibility, and caller expectations; put caller-specific behavior in that caller's flow instead of adding it to the shared owner.
6. Add a new implementation only when the search finds no compatible behavior. Record what was searched and the concrete contract mismatch that prevented reuse in the work summary.

#### Reuse admission gate

在把搜索结果作为复用候选之前，逐项执行以下门禁；任一项不通过时，候选必须判定为不可复用，不得因为方法签名、名称、返回类型或实现代码相似而继续复用：

1. 语义一致门禁：如果用户功能和候选实现显然是两个功能，并且业务语义、输入含义、输出结果、异常契约或核心副作用存在实质差异，不得复用候选。它们不能只是表面相似的不同功能。
2. 关系门禁：用户实现的内容与候选内容必须存在清晰的 `is A` 或 `can do A` 关系，或者二者确实共享同一能力契约；仅具有相似计算、相似调用链、相似字段或相似返回类型但不存在该关系时，不得复用。
3. POJO 协作门禁：当目标实现类的方法需要调用候选方法时，如果候选方法不是职责中立的工具、服务、组件或目标类明确依赖的协作者，而是普通 POJO 的成员方法，并且该 POJO 与目标实现内容不存在组合、关联或其他领域关系，目标实现类不得直接调用它。此时应在目标类中实现所需逻辑，或在确认真正存在可复用能力后，将逻辑提取到职责中立的方法、服务或工具中；只有 POJO 与目标实现内容存在真实领域关系且契约一致时，才允许调用原成员方法。
4. 资源隔离门禁：本节代码复用规则不适用于纹理、模型、UV、材质、动画、粒子、声音、资源 JSON 或其他资源文件。不得因为代码能力关系、`is A`/`can do A` 关系、文件格式相同、尺寸相同、名称相似或视觉效果相似，就推导出资源可以复用。资源必须按目标对象独立创建或引用；如果用户明确要求资源复用，必须另行评估，不得套用本节代码复用结论。
5. 实体纹理专门门禁：不同实体之间不得复用实体纹理。必须为目标实体创建独立纹理，并分别核验模型拓扑和部件布局、UV 坐标、纹理尺寸或图集区域、材质槽、渲染层或着色器、动画约束以及资源加载路径。实体模型或代码可以复用，不代表实体纹理可以复用；UV 不一致时尤其不得通过修改引用或强行适配来复用纹理。

#### Implementation change-scope gate

在确定实现路径后，按下面的边界处理，并把必要的风险告知放在编辑之前：

1. 如果需求只需要实现现有接口或抽象类中已经声明、但尚未由具体类完成的契约，或者只需要增加独立代码而不改变既有契约和行为，可以直接实现。
2. 如果需求必须修改公共 API 接口、抽象类或抽象方法的签名、参数、返回值、异常、生命周期、逻辑侧或抽象语义，先告知用户兼容性和调用方风险，并说明为什么仅实现现有契约或采用增量代码不能满足需求；在用户确认前不要修改该契约。
3. 如果需求会修改已有具体实现（方法、类或分支）的行为，先追踪其调用方、实现或覆写、Mixin、事件或注册 wiring、序列化或网络边界，以及用户可见结果；在实施前向用户列出可能受影响的功能、兼容性边界和验证范围，再进行修改。

这里的“直接实现”仍须遵守本节的现有行为搜索、调用方追踪和验证要求；本门禁只规定何时需要先告知风险，不得用增量实现掩盖必须发生的 API 或既有行为变更。

#### Shared capability and flow boundary

复用实现时，先区分共享能力和调用流程，不要因为代码相似就把不同职责继续塞进同一个方法：

1. 如果 A 和 B 需要的能力在输入含义、输出结果、异常契约、逻辑侧、生命周期和核心副作用上完全一致，应让 A 和 B 调用同一个实现，不得复制等价代码。如果现有实现绑定了 A 的状态或职责，应把真正共享的核心提取到职责中立的服务、组件或工具中，再由 A 和 B 分别调用。
2. 如果 B 只是在执行相同核心能力前后增加自己的检查、状态更新、效果或异常处理，应增加 B 自己的流程方法，由它调用共享核心；不得为了 B 的专属流程在共享方法中添加 B 判断、调用方类型判断或只对 B 生效的分支。
3. 如果 B 的输入含义、结果、异常、核心算法、生命周期或副作用与 A 不同，不能继续把两者当作同一个能力扩展。提取 A 和 B 真正共同的底层逻辑，再分别保留 A、B 的流程或实现。
4. 问题应修复在其所属层：共享核心本身的错误由共享实现修复，并回归验证 A、B；只发生在 B 额外流程中的问题由 B 的流程修复，不得修改共享核心。若修复 B 必须改变共享核心的契约或结果，先按本节的 API 和既有行为变更门禁告知 A 的影响，再决定修改契约或拆分实现。
5. “实现代码高度相似”只能说明存在复用机会，不能决定是否修改原方法。是否共用同一个方法，应以契约、职责和调用方预期为准。

新增 B 的相同能力时，验证 A、B 在共同输入下得到一致结果；新增 B 的专属流程时，验证 A 的原有路径不变；修改共享核心时，同时回归 A、B 的调用路径；修改 B 专属逻辑时，不得只验证共享核心。

Before modifying a function or method, resolve its direct callers and exact source positions. Prefer semantic data when the current Codex environment exposes GitNexus and the repository is indexed: use GitNexus `context` for incoming calls, `impact` for the wider blast radius, or a `CALLS` Cypher query when disambiguation is required. GitNexus is environment-dependent, so do not assume it exists in every installation.

Use the bundled scanner when GitNexus or a language-server reference query is unavailable, and use it alongside semantic results when exact source line and column positions are needed:

```text
python "<skill-dir>/scripts/find_callers.py" applyDamage --root "<project-root>"
python "<skill-dir>/scripts/find_callers.py" applyDamage --owner com.example.combat.DamageService --root "<project-root>"
python "<skill-dir>/scripts/find_callers.py" com.example.combat.DamageService#applyDamage --root "<project-root>" --include-callable-references --json
```

The scanner builds a project-local package, import, type, method, and inheritance index before matching calls. It resolves declared or constructor-inferred receiver types, current-class and inherited calls, static type calls, Java static imports, generic receiver types, explicit generic method calls, Kotlin trailing-lambda calls, and optional Java/Kotlin `::method` references. Comments and string literals are masked; Kotlin `${...}` expressions remain searchable. When the target owner is an interface, the output also lists implementing classes and the implementation method line when one is declared.

A bare method name is accepted only when its declaring owner is unique inside the scanned roots. If unrelated packages or classes declare the same name, the script exits with an ambiguity result and lists candidates; rerun with `--owner` or `fully.qualified.Owner#method`. Never choose one same-named declaration by search order. Same-named overloads on one owner are intentionally grouped because the CLI target identifies a method name rather than a JVM descriptor.

The index is source-level, not a replacement for the Java or Kotlin compiler. Calls through unresolved chained return values, reflection, generated bytecode, operator syntax, property accessors, Kotlin infix syntax, dependency classes outside the roots, or overloads distinguished only by argument types still require GitNexus, an IDE/language server, compilation data, or manual inspection. The JSON output keeps these in `unresolved_candidates` instead of merging them into confirmed calls. Report those gaps explicitly.

Conflict gate:

- If the requested behavior and existing behavior may be mutually exclusive, or combining them would impose substantial complexity, performance, maintenance, compatibility, or version cost, do not choose silently.
- Tell the user what the existing behavior does, what the request changes, why both cannot reasonably coexist, the concrete cost of compatibility, and the available choices. Wait for the user's choice when the alternatives materially change the result.
- Do not hide the conflict by creating parallel implementations or cascading downstream patches. After the user chooses replacement or compatibility, trace the affected consumers and record the decision and its trade-offs.

Before modifying an existing feature, class, method, or function, map the behavior that depends on it and assess the effect of the proposed change before editing:

1. Identify the declaration's observable contract and invariants, including inputs, outputs, exceptions, side effects, mutation, ordering, lifecycle, logical side, thread, and ownership.
2. Find direct callers with GitNexus when available and the bundled `find_callers.py` scanner for exact source positions; then inspect interface implementations, overrides, mixins, callbacks, event or registry wiring, serializers, resource references, and tests. Follow produced state or data to the consumers that rely on it.
3. Trace the affected path to a stable boundary, such as a public API, persisted or networked state, game lifecycle boundary, renderer, or user-visible result. Include indirect consumers when the changed value or side effect flows through another class.
4. Compare the old and proposed behavior at every affected boundary. Preserve unrelated consumers and established contracts unless the user explicitly requests a contract change.
5. If fixing A requires compensating changes to B and then C, stop and reassess the change at A. Prefer correcting the earliest wrong assumption or contract over a chain of downstream patches.
6. After editing, review the diff and re-trace the affected paths. Use the verification level permitted below to check both the requested behavior and the previously working behavior at material risk.

