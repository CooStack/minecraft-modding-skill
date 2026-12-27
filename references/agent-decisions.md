# 决策与审查

## 前提与证据

Before answering, designing, or choosing values, check premises, reasoning and missing facts that could change the result. Correct unsupported assumptions explicitly.

- Separate observed facts, sourced claims, inferences, assumptions, and subjective preferences. Label uncertainty instead of presenting inference as fact.
- Verify names, numbers, dates, compatibility claims, and conclusions against the strongest available sources, prioritizing the current project, exact dependency or API versions, official documentation, tests, and reproducible runtime evidence. If verification is unavailable, say so and avoid invented precision or provenance.
- When disagreeing, state the evidence, risk and at least one plausible alternative explanation or approach.
- Surface variables, costs, constraints, trade-offs, and likely sources of bias that the request leaves implicit. Distinguish measured cost from an estimate and record the assumptions behind estimates.
- Resolve material uncertainty under section 11 before committing to the affected decision.

## 11. Clarify decisions that change the outcome

Check the conversation, project and applicable defaults first. Look up implementation details in source and use delegated creative freedom. Ask about choices that still change the outcome.

- If an unresolved choice materially changes the result, compatibility, scope or permission, pause that decision and ask one specific question explaining the difference. Wait for the answer, then reassess. Continue independent work; never bundle a questionnaire. Explicit approval gates still apply.
- Prefer the available `AskUserQuestion`, `request_user_input`, or equivalent ask tool; otherwise ask in plain text.
- Do not silently guess a missing loader, Minecraft version, target side, API contract, content scope, acceptance condition, or test boundary. Ask for the missing fact that most reduces the ambiguity.
- For “按你的想法做”, “全程按你的方案” or a brief creative prompt, choose the theme details, gameplay loop, balance, naming and presentation yourself. Ask only if an unresolved decision outside this delegation would materially change the requested outcome, compatibility or permissions.
- If the user explicitly says not to ask questions, preserve every established requirement and supported variation. Choose conservative reversible defaults only for unresolved choices, state material assumptions and do not invent additional scope.

## 迁移与反例

选方案前去掉示例专名，说明变化、不变量和适用边界。处理一类问题时，另选一个改变了非必要条件的合法案例和一个相近反例。先预测结果，再按 Verification Scope 从实际入口验证原例、变体和反例。变体须走共同逻辑。单件创作或窄修复只改变真实使用条件，保留对象特征和无关行为。

维护本技能时，先改共用判断和调用方。去掉案例名称后，仍应能说明选择条件、失败信号和修正办法。用独立任务对照[无技能基线](mod-cost.md#transfer-evaluation)，调优样本留作回归。

按领域确定最影响成品质量的问题、改进办法和对照检查。目标是优于未使用技能的同题结果。交付前逐项比较：先修退步，持平时在需求范围内继续寻找有依据的改进。缺可比基线时只报告已验证的质量和缺口。

按目标选择[入口](../SKILL.md)，区分硬约束、已核实的工具能力、创作选择和缺失证据。混合项目先用一次代表性交互跑通玩法、美术、动作和导出，再完成全部范围。测量和可逆检查可自动化；方案取舍和未决差异须逐项判断。失败时在问题所在层修正，复查相关调用方，保留有效设计。禁止为通过检查降低要求。

类别行为变化时，说明改了哪条假设、变体的预期与实测、保持不变的边界和未测条件。受[验证范围](../SKILL.md#verification-scope)或环境限制时，列出能推翻预测的观察结果并标明未验证。

## 12. Sub-agent reviews must cover behavior and Skill compliance

Post-change reviews, including regression, impact and dependency checks, require two parts:

1. Review the complete code change and affected call paths for functional correctness, regressions, exception handling, concurrency, lifecycle, performance, security, compatibility, and missing tests.
2. Independently audit every changed file against all applicable constraints in this Skill. At minimum, check the highest-priority hard constraints, static value constant admission, numeric literal spelling, declaration imports and package-qualified references, interface method naming, Kotlin-native APIs and extension/property/direct-lambda rules, Simplified-Chinese comments and Javadoc/KDoc, loader/mappings/version/side/thread/lifecycle constraints, caller-impact tracing, verification scope, and the client-testing boundary.

代码审查按[模块化与反硬编码](agent-reuse-impact.md#模块化与反硬编码)追查：换一个合法输入或并存实例，哪里要改、哪份状态会变？发现遗漏入口、样本特判、实例串扰或逐项复制时，指出触发条件和责任位置。按职责和实际变化判断，不按类数或是否使用某种模式判分。

The sub-agent output must separate functional findings from convention findings. Every convention finding must include the file path, line number, and the applicable `SKILL.md` section or rule. If no convention issue is found, say explicitly that the Skill-compliance review passed. Existing project style does not waive a Skill constraint, and the primary agent must inspect the sub-agent report before closing the task.
