# 决策与审查

## 前提与证据

Before answering a question, proposing a design, or selecting numbers, people, or conclusions, independently inspect the request for false premises, logical jumps, and missing information that could materially change the result. Do not silently accept an unsupported premise or produce a confident answer merely because it is what the user appears to expect.

- Separate observed facts, sourced claims, inferences, assumptions, and subjective preferences. Label uncertainty instead of presenting inference as fact.
- Verify names, numbers, dates, compatibility claims, and conclusions against the strongest available sources, prioritizing the current project, exact dependency or API versions, official documentation, tests, and reproducible runtime evidence. If verification is unavailable, say so and avoid invented precision or provenance.
- When disagreeing, state the concrete basis, the affected risk, and at least one plausible alternative explanation or approach. Do not use agreement as a substitute for analysis.
- Surface variables, costs, constraints, trade-offs, and likely sources of bias that the request leaves implicit. Distinguish measured cost from an estimate and record the assumptions behind estimates.
- Resolve material uncertainty under section 11 before committing to the affected decision.

## 11. Clarify decisions that change the outcome

Check the conversation, project evidence and applicable defaults first. Identify what would actually change between plausible answers. A missing implementation detail discoverable in source calls for research, not a user decision. Creative latitude is not uncertainty about the goal.

- If an unresolved choice materially changes the result, compatibility, scope or permission, pause that decision and ask one specific question explaining the difference. Wait for the answer, then reassess. Continue independent work; never bundle a questionnaire. Explicit approval gates still apply.
- Prefer the available `AskUserQuestion`, `request_user_input`, or equivalent ask tool; otherwise ask in plain text.
- Do not silently guess a missing loader, Minecraft version, target side, API contract, content scope, acceptance condition, or test boundary. Ask for the missing fact that most reduces the ambiguity.
- For “按你的想法做”, “全程按你的方案” or a brief creative prompt, choose the theme details, gameplay loop, balance, naming and presentation yourself. Ask only if an unresolved decision outside this delegation would materially change the requested outcome, compatibility or permissions.
- If the user explicitly says not to ask questions, preserve every established requirement and supported variation. Choose conservative reversible defaults only for unresolved choices, state material assumptions and do not invent additional scope.

## 迁移与反例

Before choosing a solution, state the rule without the example's proper names: what changes, what must remain true, where it stops. For category-level behavior or guidance, choose an independently derived in-scope case that breaks the sample's incidental assumptions and a close non-member that must not trigger it. Predict both results before implementation. Verify the example, the transfer case and the boundary through the actual entry point under Verification Scope. A renamed fixture or a second hard-coded branch is not transfer. For a deliberately unique asset or narrow fix, vary a real operating condition and preserve the requested identity and unrelated behavior instead of inventing a family.

When updating this Skill, fix the shared decision rule and its consumers first. Verify that removing example names still leaves a selection criterion, failure signal and corrective action. Evaluate against the [unassisted baseline](mod-cost.md#transfer-evaluation) on independent tasks; prompt edits and replays of tuning cases do not prove improvement.

技能的目标是让每个适用领域的实际成果都优于不用技能的同题结果。开工先找出普通可用方案最容易损失的用户价值，选择能改变结果的做法和能揭示差距的检查。交付前按领域核对实际收益与退步；若已有基线，逐项对照，退步先修，持平继续找有依据的改进。无可比证据时只报告已验证的质量和缺口，不虚构对照、不为凑差异扩大范围。不得用流程、篇幅、检索次数或审计通过代替收益。

Start from the requested observable result, not a fixed implementation or a previous model's tool limits. Separate binding constraints, verified target capabilities, creative choices and missing evidence. Use only applicable routes in [the entry](../SKILL.md). For mixed projects, prove one representative interaction across gameplay, art, motion and export before repeating it. Automate measurements and reversible checks; use judgment for design alternatives and unresolved discrepancies. On failure revisit the responsible layer, recheck affected consumers and preserve working decisions. Never lower a requirement to satisfy a checker.

For changed category behavior, report the changed assumption, expected versus observed result in the transfer case, and the boundary that remained unaffected. Identify untested conditions. When execution is not permitted or possible, give a falsifiable prediction and mark it unverified. A representative first slice is not completion. Existing verification [restrictions](../SKILL.md#verification-scope) still apply.

## 12. Sub-agent reviews must cover behavior and Skill compliance

When a sub-agent performs a post-change review, including regression, impact, or dependency inspection, its review must include both of the following; completing only one is insufficient:

1. Review the complete code change and affected call paths for functional correctness, regressions, exception handling, concurrency, lifecycle, performance, security, compatibility, and missing tests.
2. Independently audit every changed file against all applicable constraints in this Skill. At minimum, check the highest-priority hard constraints, static value constant admission, numeric literal spelling, declaration imports and package-qualified references, interface method naming, Kotlin-native APIs and extension/property/direct-lambda rules, Simplified-Chinese comments and Javadoc/KDoc, loader/mappings/version/side/thread/lifecycle constraints, caller-impact tracing, verification scope, and the client-testing boundary.

The sub-agent output must separate functional findings from convention findings. Every convention finding must include the file path, line number, and the applicable `SKILL.md` section or rule. If no convention issue is found, say explicitly that the Skill-compliance review passed. Existing project style does not waive a Skill constraint, and the primary agent must inspect the sub-agent report before closing the task.
