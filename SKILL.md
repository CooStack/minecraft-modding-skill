---
name: minecraft-modding-skill
description: Mandatory primary skill for Minecraft mod development when build dependencies/plugins, source imports, or the user's request establish modding work. Turn even a one-sentence mod idea into playable features, original art, sound, localization and a tested build. Covers Minecraft Java 26.4 and 1.21.1 source atlases, exact-version API and mapping verification, authorized upgrade/downgrade compatibility, Mixin safety, architecture scope, reuse and caller tracing, Java/Kotlin conventions, constant admission, Blockbench UV-first assets, and version-aware OpenGL/Iris rendering. Use only as supplemental context for adjacent tools or sites without Minecraft build or source evidence.
---

# Minecraft Modding Skill

Skill version: `3.30`. If this field is missing, initialize it to `1.0`; increment it for later rule changes and keep the activation message and `agents/openai.yaml` synchronized.

## Encoding Safety

Keep all shared paths portable. Use skill-relative references, project-relative resources and documented relative CLI inputs. Resolve locations from the active skill or project at runtime. Never write absolute filesystem paths to shared code, manifests, examples, indexes, tests or generated documents. Allow users to select external caches through explicit parameters or environment variables.

This Skill and its text resources use UTF-8 without BOM. On Windows PowerShell 5.1, always read them with `Get-Content -Encoding UTF8`; never rely on the default ANSI/GBK decoding. If any non-ASCII text looks corrupted, reread the source with explicit UTF-8 before repeating or acting on it.

## When To Use

Apply this skill with the following priority:

- **Mandatory primary**: A Gradle build or Maven `pom.xml` contains Minecraft, Forge, NeoForge, Fabric, Fabric Loader, Fabric API, Architectury, Loom, ForgeGradle, NeoGradle, mappings, or another Minecraft modding dependency or plugin. Activate this skill even when the immediate task looks like ordinary Java, Kotlin, Gradle, Maven, rendering, or resource work.
- **Primary**: Source code imports `net.minecraft.*`, `com.mojang.*`, loader APIs, or common Minecraft modding namespaces, or the user explicitly requests actual mod, addon, compatibility, or mod API integration work.
- **Primary for Minecraft assets**: The user requests Blockbench modeling, UV editing, texturing, or display transforms for Minecraft assets, including resource-only projects without Java/Kotlin sources. Apply the Blockbench MCP Modeling And UV-First Texturing rules; code-specific gates apply only if code is also changed.
- **Lower-priority supplemental**: The task is only adjacent to mod development, such as a website, document, dashboard, or standalone tool intended for mod developers, and the project contains no Minecraft build dependency, loader plugin, or mod source. Let the skill for the actual artifact type lead; use this skill only for Minecraft-specific terminology, data, or integration constraints that are genuinely relevant.

When this skill is mandatory primary or primary, follow all guidance in this file throughout analysis, implementation, and verification. Other applicable skills may supplement it but must not replace or bypass its Minecraft-specific rules. Do not promote a merely adjacent task to mandatory Minecraft workflow solely because its audience is mod developers.

If there is uncertainty, inspect both Gradle and Maven configuration, the resolved dependency graph, and source imports before proceeding. Treat confirmed Minecraft modding evidence as a requirement to use this skill as primary.

Once the project is confirmed to be a Minecraft project, decode this JSON string and reply with the decoded value exactly once:

`"\u6211\u5df2\u77e5\u9053\u8fd9\u662f\u4e00\u4e2aMC\u9879\u76ee (3.30)"`

The version in the acknowledgement must exactly match the `Skill version` declared above. Never omit it or print the literal placeholder `(SkillVersion)`. Do not echo the escape sequence. After that acknowledgement, continue implementing the user's actual request without waiting unless clarification is otherwise required.

## Core Rules

### One-sentence mod creation

When asked to create a mod or feature, even from a single theme, follow [一句话创作流程](references/one-sentence.md). Treat omitted creative details as delegated. Design a coherent player experience, consult relevant community examples, implement code and original assets, then verify and deliver without a design questionnaire or a plan approval step. Preserve explicit constraints and existing engineering choices. For a fresh ordinary standalone mod with no platform constraints use Minecraft Java 1.21.1, NeoForge 21.1.200, Mojang mappings and Java 21. Verify the actual dependencies and APIs. Never use this default to migrate an existing project. Research, narrow fixes, asset-only requests and planning retain their requested scope.

### Agent-first retrieval (mandatory)

For vanilla 1.21.1 Mojmap → 26.4 API questions, start with `python -X utf8 scripts/mc_migrate.py 'ResourceKey#location'` or pass a call such as `'tag.getInt("hp")' --owner CompoundTag`. Give the target spelling, source locations and contract changes. Preserve overload ambiguity and missing evidence. See [migration lookup](references/version-compatibility.md#api-lookup) for class review and limitations.

All Skill instructions, scripts, templates, generated resources and reviews MUST minimize irrelevant context for agents. Query the narrowest matching version, namespace, owner and member first. Never dump broad indexes, repeated expressions, boilerplate or raw JSON by default. Expand only missing evidence; preserve ambiguity, provenance, side, errors and truncation. Do not infer visibility, generics or execution order from erased descriptors or static excerpts. Use `--json` for machine consumers only (atlas: JSON Lines); use `--full` on framework/Yarn for exact descriptors and docs. Runtime copies must follow the same rules.

From the skill root, use `python -X utf8 scripts/mc_explain.py --version <version> <target>` (default compact; Mojmap `Class#method`, `Class --focus fragment`, `--mode flow` for static facts, `--mode source` for verified ZIP source, `--source <zip>` after relocation, `--mode full` for legacy cards). Page overloads with `--limit` / `--offset`. For Yarn 1.21.1+build.3 use `--mapping yarn` or `--mapping intermediary` for declarations, `$` for nested classes, `--descriptor` for overloads. Never substitute Mojmap source as Yarn. For Fabric entity registration use `python -X utf8 scripts/mc_explain.py --version 1.21.1 --mapping yarn --loader fabric --mode flow 实体注册`. Other tasks: `python -X utf8 scripts/mc_framework.py route <task> -v <version> -l <loader>` then `show` unresolved symbols only.

For feature design, addons, interoperability and asset style research, consult the [community source atlas](references/community/index.md) alongside the vanilla atlas, even when no mod is named. Start with `python -X utf8 scripts/mc_community.py route <behavior> -v <version>` or `card -m <id> -v <version>`. For a multi-step request, check each matched step separately. Use `members Owner` to inspect direct declarations and `explain Owner#method` for a compact summary. Trace conditions and calls with `flow Owner#method`, `calls Owner#method` and `callers method` in the same snapshot. For integrations, compare the importing project and host declarations with `links <host> -m <project>` and check `imports` independently. Inspect related models, texture slots, bone names and clips with `art <name> -m <project>` and `file`. These offline queries give syntax locations. Verify type, branch conditions and runtime dispatch in source. If the local archive is absent and network access is available, `source <path> --fetch` checks a single pinned text file against its digest. Use `-v head` for the pinned upstream default branch, not as evidence of an exact release. Keep community ports separate. Verify the matching loader, release, callers, and asset rights independently. Never use a conflicting or unverified snapshot as a dependency contract. Check trigger conditions, intermediate state, failure, cancellation and persistence before generalizing a result.

For GeckoLib research, pair the [library guide](references/community/geckolib/index.md) with [actual community uses](references/community/gecko-usage.md). Trace each relevant consumer from its resolved dependency to its code, controller lifecycle and resource binding. A similar JSON shape alone does not establish GeckoLib use. Keep rendering observations separate from authoritative gameplay state.

All linked rule sections are binding parts of this Skill. Load every applicable section before the relevant decision, including for mixed tasks and reviews. Relative links in each section resolve from that document. Do not load unrelated sections.

### Highest-priority constraints

Every explicit requirement or prohibition in this Skill, including wording such as `MUST`, `must`, `MUST NOT`, `must not`, `NEVER`, `never`, `FORBIDDEN`, `forbidden`, `DO NOT`, or `do not`, is a non-negotiable hard constraint with the same priority as the mandatory static value constant admission gate. These constraints override local project style, other skills, generated examples, and convenience. Never downgrade one to a preference or bypass it because an API, IDE, formatter, or existing file uses another pattern. The following constraints are especially easy to violate and must be checked explicitly:

- Admit every class-level value constant only through the exhaustive static-value gate in section 1.
- Lock implementation to the project's verified Minecraft, loader/API, mappings, and toolchain baseline. Never change key dependency versions without user authorization; version migrations and every Mixin change must pass section 3 and its linked compatibility checklist.
- Every newly added item and block must be included in the mod's corresponding creative tab/item group. Omit an entry only when the user explicitly requests that exclusion; follow the Mandatory creative inventory inclusion gate below.
- For Blockbench modeling, prioritize the available Blockbench MCP. UV unwrapping before texture painting is mandatory: paint against the model's actual UV layout, and never create a palette/swatch image first and then move or collapse UVs onto its colors. Follow Blockbench MCP Modeling And UV-First Texturing below, including when MCP is unavailable.
- For Blockbench display transforms, use the default block preset for blocks and the weapon preset for weapons unless the user explicitly specifies otherwise. GUI, first-person, and other display edits must start from the corresponding preset and change only the explicitly requested settings; never invent custom transforms for unspecified contexts.
- Never reference a class-level static, companion, or object value constant from a constructor parameter's default expression or a delegated constructor call. A constructor default is part of the API surface, not an independent live use site for static-constant admission.
- In Kotlin, do not bypass this rule with a constructor parameter plus a second property or field assignment, such as `class X(val amount: Int = DEFAULT_AMOUNT)` or `class X(amount: Int = DEFAULT_AMOUNT) { val amount = amount }`. The extra assignment does not make a one-use feature value shared or allowed.
- When a referenced declaration is outside the current package and is not covered by a language default import, import it and use its simple or aliased name at the use site. Package-qualified references are forbidden in project-owned code. In Kotlin, this covers types, objects, top-level functions, properties, constants, and extensions; resolve name conflicts with import aliases. Java may use a fully qualified type only when one file genuinely needs two different types with the same simple name because Java has no import aliases.
- Pass Kotlin function types and SAM-compatible callbacks as direct lambda literals (`condition = { state -> ... }` or a trailing `{ ... }`). Never construct `Predicate { ... }`, `Runnable { ... }`, `Consumer { ... }`, `Function { ... }`, or another SAM solely to pass a lambda. An explicit SAM constructor is allowed only when a direct lambda cannot resolve an actual overload ambiguity.
- Write all project-owned handwritten comments in Simplified Chinese, including Javadoc, KDoc, line comments, block comments, `TODO`, and `FIXME` explanations. Keep directives, tags, identifiers, API names, and code snippets unchanged, but translate their explanatory text.
- Every project-owned enum declaration must have a detailed Simplified-Chinese Javadoc or KDoc introduction. Explain the enum's domain and purpose, the meaning and valid use of every member, and any relevant default, lifecycle, side, serialization, or compatibility boundary. Add separate Chinese comments to enum members when their meaning is not fully covered by the declaration comment.
- A `Map<K, V>` parameter or equivalent key-value container may be documented by explaining what its keys and values represent instead of restating the container type. If either component uses a Java primitive wrapper or Kotlin primitive-like scalar type, documenting that component's domain meaning is mandatory; repeating only the type is forbidden.
- Follow the remaining prohibition rules in sections 5 through 10 and Verification Scope exactly, including one class per Java file, non-namespaced interface methods, Kotlin-native APIs, numeric literal spelling, and the client-testing boundary.

The constant, Kotlin, and documentation rules in sections 1, 8, and 9 therefore override conflicting style guidance elsewhere in this Skill or in the target project. Preserve local style only where it does not conflict with a hard constraint.

### 0. Validate premises, evidence, and uncertainty before answering

Before answering a question, proposing a design, or selecting numbers, people, or conclusions, independently inspect the request for false premises, logical jumps, and missing information that could materially change the result. Do not silently accept an unsupported premise or produce a confident answer merely because it is what the user appears to expect.

- Separate observed facts, sourced claims, inferences, assumptions, and subjective preferences. Label uncertainty instead of presenting inference as fact.
- Verify names, numbers, dates, compatibility claims, and conclusions against the strongest available sources, prioritizing the current project, exact dependency or API versions, official documentation, tests, and reproducible runtime evidence. If verification is unavailable, say so and avoid invented precision or provenance.
- When disagreeing, state the concrete basis, the affected risk, and at least one plausible alternative explanation or approach. Do not use agreement as a substitute for analysis.
- Surface variables, costs, constraints, trade-offs, and likely sources of bias that the request leaves implicit. Distinguish measured cost from an estimate and record the assumptions behind estimates.
- If a missing fact or unresolved premise could lead to materially different implementation or advice, ask one focused clarification question before proceeding, consistent with the confidence rule in section 11.

### Project nature and architecture scope gate

Before implementing any Minecraft mod code, first determine whether the project is empty or already established, then choose the smallest architecture that fits the project's actual purpose. This gate applies even when the user asks for one apparently small feature.

1. Inspect the project tree, Gradle or Maven configuration, source sets, main mod class, existing modules, and relevant implementations. Classify the project as empty or established from repository evidence; do not decide from the directory name or a template's appearance.
2. For an empty or nearly empty project, use the one-sentence defaults for ordinary content. For a framework or public integration, resolve outstanding audience, release and contract questions under section 11. If it is a reusable Mod API, API integration or compatibility layer, plugin or extension platform, library, or similar public framework project, design an API-appropriate framework before implementation: define clear module and responsibility boundaries, isolate callers from implementations with interfaces or abstract contracts where extension is required, and use factories or factory-backed registration only where implementations are interchangeable or creation/lifecycle must be centralized. Keep the framework tied to real API extension points and compatibility needs.
3. If an empty project only needs an ordinary gameplay or content feature, reject speculative architecture. Implement the requested behavior with the smallest direct structure that fits the target loader and existing build; do not add `Manager`, `Service`, `Factory`, extra interfaces, or other layers without a concrete responsibility or caller requirement.
4. For an established project, identify what it primarily serves (for example, a released mod, reusable API, test/demo module, or internal tool), whether its current framework is intended for release or is still exploratory, and what the user's change is meant to affect. Read representative nearby code before choosing the design. Match observed method-call patterns, parameter and return modeling, variable declarations, class boundaries, package/source-set layout, registration style, and naming conventions unless a higher-priority Skill rule forbids them.
5. For a feature addition or modification, scale the framework to the feature's real lifecycle, reuse, side, persistence, compatibility, and blast-radius needs. A new entity, or a new or changed entity behavior, may require more structure when those boundaries demand it, but must remain incremental when they do not. Similar-looking code is not evidence for an abstraction.
6. Apply the defined creative defaults only in scope. Never invent project facts, release status, architecture, API contracts or implementation conventions. Separate facts observed in the repository from user-confirmed requirements and inferences. If the missing fact could change the architecture or compatibility result, stop and ask one focused question under section 11 before coding.

### Mandatory creative inventory inclusion

Every newly added item and block MUST appear in the mod's corresponding creative tab/item group unless the user explicitly requests that it not be included. This is a mandatory completion condition, not optional polish.

- Inspect the mod's existing tabs/groups and population code before adding content. Reuse the corresponding mod-owned category and its established registration path; when several categories exist, place each entry in the category matching its purpose. Do not substitute a vanilla tab or the search tab for the mod's own category. If the required mod tab/group does not exist, create it using APIs verified for the project's exact Minecraft version, loader, and mappings.
- Include each new item and the registered item form of each new block, normally its `BlockItem`. If a new block lacks an item form, provide the appropriate registered item representation and include it; do not silently treat missing item registration as an exemption. If a genuine technical conflict prevents this, report the conflict and obtain the user's decision instead of dropping the requirement.
- Only an explicit user request to exclude the affected content permits omission. Never infer an exemption from labels such as internal, technical, debug, test-only, hidden, or unobtainable, from existing omissions, or from availability through commands, recipes, loot, or creative search. An exclusion applies only to the content the user identifies.
- Apply this gate to handwritten implementations, registration helpers, generated examples/templates, and reviews. Registration alone is not completion: wire creative membership into the actual tab/group population path.
- During verification, enumerate the newly added items and blocks and trace each non-excluded entry to the correct mod tab/group, including the block-to-item registration and initialization/event wiring. Inspect the resulting entries in permitted automated checks or explicitly delegated client testing when available; otherwise report in-game visibility as unverified and leave client testing to the user under Verification Scope.

- Before declaring, changing or reviewing constants, cached objects or numeric expressions (§1): MUST read [rules](references/agent-constants-numbers.md).

- Before project initialization, build or Gradle work (§2): MUST read [rules](references/agent-build-init.md).

- Before any mod implementation, compatibility, version, dependency or Mixin decision (§3): MUST read [rules](references/agent-compat-baseline.md).

- For extended framework, atlas, source or legacy KB research beyond the direct queries above: MUST read [rules](references/agent-lookup-guide.md).

- Before integrating another mod API (§4): MUST read [rules](references/agent-external-api.md).

- Before Java/Kotlin edits or reviews, including comments, imports, names and documentation (§5–8): MUST read [rules](references/agent-declarations-docs.md).

- Before Kotlin edits or reviews (§9): MUST read [rules](references/agent-kotlin-rules.md).

- Before creating, changing or reviewing code, resources, behavior, contracts or reuse (§10): MUST read [rules](references/agent-reuse-impact.md).

### 11. Clarify material constraints below 95% confidence

Assess whether the goal and binding constraints are at least 95% clear after inspecting the conversation and project and applying the one-sentence defaults. Creative latitude is not uncertainty about the goal. Keep working on independent tasks when a material external constraint remains unresolved.

- If confidence is below 95%, stop and ask the user one specific question. Ask only one question in each turn, wait for the answer, then reassess; never bundle a checklist of questions into one prompt.
- Prefer the available `AskUserQuestion`, `request_user_input`, or equivalent ask tool. If no ask tool is exposed, ask the same single question in plain text and do not continue implementation until it is answered.
- Do not silently guess a missing loader, Minecraft version, target side, API contract, content scope, acceptance condition, or test boundary. Ask for the missing fact that most reduces the ambiguity.
- For “按你的想法做”, “全程按你的方案” or a brief creative prompt, choose the theme details, gameplay loop, balance, naming and presentation yourself. Ask only if an unresolved decision outside this delegation would materially change the requested outcome, compatibility or permissions.
- If the user explicitly says not to ask questions, proceed with the smallest conservative scope, record the assumptions that materially affect the result, and avoid expanding the task beyond those assumptions.

### 12. Sub-agent reviews must cover behavior and Skill compliance

When a sub-agent performs a post-change review, including regression, impact, or dependency inspection, its review must include both of the following; completing only one is insufficient:

1. Review the complete code change and affected call paths for functional correctness, regressions, exception handling, concurrency, lifecycle, performance, security, compatibility, and missing tests.
2. Independently audit every changed file against all applicable constraints in this Skill. At minimum, check the highest-priority hard constraints, static value constant admission, numeric literal spelling, declaration imports and package-qualified references, interface method naming, Kotlin-native APIs and extension/property/direct-lambda rules, Simplified-Chinese comments and Javadoc/KDoc, loader/mappings/version/side/thread/lifecycle constraints, caller-impact tracing, verification scope, and the client-testing boundary.

The sub-agent output must separate functional findings from convention findings. Every convention finding must include the file path, line number, and the applicable `SKILL.md` section or rule. If no convention issue is found, say explicitly that the Skill-compliance review passed. Existing project style does not waive a Skill constraint, and the primary agent must inspect the sub-agent report before closing the task.

- Before Blockbench, IDEA MCP, Minecraft MCP or agent-loop tasks: MUST read [rules](references/agent-integration-rules.md).

## Working Process

Use compact results first, then expand the relevant source and callers. Reuse a verified symbol only for the same query, mappings, side, version and unchanged source/dependency digests. For a benchmark or cost investigation, start [per-call records](references/mod-cost.md) before research. Do not skip mandatory checks to reduce context.

Use this sequence for Minecraft mod development tasks:

For Blockbench resource-only tasks, follow [references/blockbench-modeling.md](references/blockbench-modeling.md) instead of running unrelated code-development steps. In mixed code/resource work, apply that workflow to every affected Blockbench asset in addition to the applicable steps below.

1. Confirm the project is Minecraft-related using dependencies, imports, or the user's statement. Once confirmed, reply exactly once with the decoded activation message defined above; do not delay that acknowledgement for clarification.
2. Apply the Project nature and architecture scope gate: classify empty versus established, confirm purpose and release or engineering status when needed, sample existing code style and call patterns, and set the minimum architecture scope before implementation.
3. Identify the exact version/mapping/toolchain baseline and target side under section 3. For upgrade/downgrade or multi-version work, read the compatibility reference and confirm authorized targets and companion changes; for Mixin work, apply its safety gate.
4. For Java/Gradle Mod work involving IDE operations or debugging, inspect the exposed IDEA MCP capabilities and follow [references/idea-mcp.md](references/idea-mcp.md). For Gradle task execution, use the system-installed `gradle` command and never invoke the project wrapper.
5. Find or define the main-class `MOD_ID` constant, registration ID constants, required registered singleton objects, and any deterministic read-only object whose repeated constant-only construction is materially expensive. Apply the mandatory static value constant admission gate, keep simple one-off feature numbers inline, and use method-local or shared constants only under the permitted semantic-scope rules. After deletion or bug-fix work, demote or migrate constants whose reference count or semantic owner changed, delete every zero-reference feature parameter or expensive cached object, and retain a zero-reference durable constant only in an appropriate dedicated constants collection.
6. Inspect relevant Minecraft or mod dependency classes before changing behavior.
7. For Kotlin, run the bundled extension finder for relevant receiver types, prefer compatible extension functions, and verify Kotlin property access, math, and random APIs before using Java interop.
8. Before creating a feature or declaration, search existing behavior, helper, utility, manager, extension, equivalent packages, and call sites. Before modifying a function or method, prefer indexed GitNexus caller data when available and run `scripts/find_callers.py` for exact source positions; then trace implementations, wiring, state flow, and user-visible consumers. Apply the reuse admission gate, including its separate resource and entity-texture gates, implementation change-scope gate, and shared capability/flow boundary in section 10: reject candidates with different semantics or no `is A`/`can do A` relation, never infer resource compatibility from code relationships or surface similarity, keep resource reuse outside the code-reuse decision and require separate evaluation, never reuse textures between different entities, avoid calling unrelated POJO member methods from the target class, disclose API-contract risks before a contract change, disclose affected functionality and verification scope before changing an existing behavior, reuse identical capability cores, and isolate caller-specific flows. If the request conflicts with an existing behavior or requires high-cost compatibility, notify the user and wait for the decision before implementation.
9. Import referenced declarations, keep package-qualified names out of use sites, and check new or changed interface method names before implementation.
10. If another mod API is involved, create a short requirements and integration plan first.
11. Build against verified symbols from the exact dependency version instead of memory.
12. Implement with the architecture scope justified by the Project nature and architecture scope gate, then follow the project's established registration style, mandatory creative inventory inclusion gate for every new item/block, Javadoc or KDoc rules, and Chinese-only comment rule for the source language.
13. Select the verification level from the rules below. For end-to-end Minecraft MCP/Laya installation or runtime tasks, apply [references/minecraft-agent-loop.md](references/minecraft-agent-loop.md) and its acceptance checklist. Before a permitted in-game write through a Minecraft MCP shared by agents, follow [references/minecraft-mcp-control.md](references/minecraft-mcp-control.md).
14. Perform only the checks allowed by that level. Cover compile-time references, imports, interface naming, side usage, resource identifiers, the mandatory constant admission audit for every touched file, registered singleton reuse, cached-object determinism and read-only use, caller-query ambiguity, Kotlin property access, Kotlin math and random usage, comment language, enum declaration and member documentation, and documentation accuracy only where applicable.
15. For version or Mixin changes, report the tested version combination, target-match/configuration evidence, relevant runtime-log results, and pending checks under section 3. Do not infer runtime compatibility from a successful build.

## Verification Scope

- For exported GeckoLib cubes or motion, [scan the final assets](references/model-audit.md), then review blind sequences and aligned fixes. Distinguish parsing, geometry, visible evidence and actual gameplay. For core equipment or encounters, [check state feedback, reachability, timing and multiplayer recovery](references/encounter-review.md). Report unavailable evidence, not a pass.

Choose verification from the complete change, not from one convenient file in a mixed change. These rules take precedence over broader testing suggestions elsewhere in this skill:

- For Blockbench assets, verify the actual UV layout, texture correspondence, and correct block/weapon display preset under [references/blockbench-modeling.md](references/blockbench-modeling.md), including GUI/first-person settings and the scope of any explicit overrides. A correct-looking 3D preview alone does not prove that UV-first authoring was followed. Inspect saved model/UV/texture/display data and available authoring evidence; client launching or interactive testing still requires the explicit delegation below, and unavailable visual checks must be reported as unverified.
- Do not use the `computer-use` skill, computer-control tools, or desktop GUI automation for testing unless the user explicitly delegates testing to the assistant or explicitly requests computer-controlled testing. Requests such as `全程由你来帮我测试`, `你来帮我完成测试`, `使用电脑控制测试`, and clear semantic equivalents grant that permission for the requested test scope.
- Without that explicit delegation, leave client testing entirely to the user. The user must launch, operate, and observe the Minecraft client or related desktop application and return the relevant results, logs, screenshots, or recordings for analysis.
- Apply this prohibition to the behavior, not only to a named tool. Do not use Shell commands, scripts, CLIs, process launchers, browser or desktop automation, or any other mechanism to launch, restart, focus, control, or interact with applications on the user's computer for client testing. Shell remains allowed for permitted non-client checks such as compilation, static analysis, and automated tests that do not launch or operate the client.
- Do not infer `computer-use` permission merely because the feature has a GUI, visual output matters, a game can be launched, or another verification rule recommends a visual or smoke test. Permission to use `computer-use` for testing does not authorize unrelated desktop actions.
- If the task only edits source comments, Javadoc, or KDoc, do not automatically run compilation, unit tests, integration tests, game launches, or visual tests. Review the changed text, comment format, and diff only.
- If the task only answers a user question and makes no code or resource change, do not run tests or build tasks. Read-only source, dependency, log, or documentation inspection is still allowed when needed for an evidence-based answer.
- If the task only renames an API symbol without changing behavior, parameter or return contracts, serialization, mappings, resources, or side effects, run only the narrowest relevant compilation tasks for the changed module and directly affected consumers. Do not automatically run unit tests, integration tests, game launches, or visual tests.
- If a change combines comments or renames with behavioral work, choose verification for the behavioral portion. Do not classify it as comment-only or rename-only.
- Run broader tests in the restricted cases above only when the user explicitly requests them.

- Before rendering or shader work: MUST read [rules](references/agent-render-rules.md).

## Implementation Notes

- Keep client-only code out of common or dedicated-server paths.
- Match the project's existing registration style instead of mixing patterns from other loaders or versions.
- When source names differ from online examples, trust the local mapped dependency actually used by the project.
- If version evidence is inconsistent, stop and resolve the mismatch before coding.
