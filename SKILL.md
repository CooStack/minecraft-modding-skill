---
name: minecraft-modding-skill
description: Mandatory primary skill for Minecraft mod development when build dependencies/plugins, source imports, or the user's request establish modding work. Covers Minecraft Java 26.4 and 1.21.1 source atlases, exact-version API and mapping verification, authorized upgrade/downgrade compatibility, Mixin safety, architecture scope, reuse and caller tracing, Java/Kotlin conventions, constant admission, Blockbench UV-first assets, and version-aware OpenGL/Iris rendering. Use only as supplemental context for adjacent tools or sites without Minecraft build or source evidence.
---

# Minecraft Modding Skill

Skill version: `3.19`. If this field is missing, initialize it to `1.0`; increment it for later rule changes and keep the activation message and `agents/openai.yaml` synchronized.

## Encoding Safety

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

`"\u6211\u5df2\u77e5\u9053\u8fd9\u662f\u4e00\u4e2aMC\u9879\u76ee (3.19)"`

The version in the acknowledgement must exactly match the `Skill version` declared above. Never omit it or print the literal placeholder `(SkillVersion)`. Do not echo the escape sequence. After that acknowledgement, continue implementing the user's actual request without waiting unless clarification is otherwise required.

## Core Rules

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
2. For an empty or nearly empty project, first confirm the project's nature, audience, release or deployment expectation, and engineering stage with the user when repository evidence cannot answer them. If it is a reusable Mod API, API integration or compatibility layer, plugin or extension platform, library, or similar public framework project, design an API-appropriate framework before implementation: define clear module and responsibility boundaries, isolate callers from implementations with interfaces or abstract contracts where extension is required, and use factories or factory-backed registration only where implementations are interchangeable or creation/lifecycle must be centralized. Keep the framework tied to real API extension points and compatibility needs.
3. If an empty project only needs an ordinary gameplay or content feature, reject speculative architecture. Implement the requested behavior with the smallest direct structure that fits the target loader and existing build; do not add `Manager`, `Service`, `Factory`, extra interfaces, or other layers without a concrete responsibility or caller requirement.
4. For an established project, identify what it primarily serves (for example, a released mod, reusable API, test/demo module, or internal tool), whether its current framework is intended for release or is still exploratory, and what the user's change is meant to affect. Read representative nearby code before choosing the design. Match observed method-call patterns, parameter and return modeling, variable declarations, class boundaries, package/source-set layout, registration style, and naming conventions unless a higher-priority Skill rule forbids them.
5. For a feature addition or modification, scale the framework to the feature's real lifecycle, reuse, side, persistence, compatibility, and blast-radius needs. A new entity, or a new or changed entity behavior, may require more structure when those boundaries demand it, but must remain incremental when they do not. Similar-looking code is not evidence for an abstraction.
6. Never fill missing project intent, release status, architecture, API contracts, or implementation conventions with GPT memory or guesses. Separate facts observed in the repository from user-confirmed requirements and inferences. If the missing fact could change the architecture or compatibility result, stop and ask one focused question under section 11 before coding.

### Mandatory creative inventory inclusion

Every newly added item and block MUST appear in the mod's corresponding creative tab/item group unless the user explicitly requests that it not be included. This is a mandatory completion condition, not optional polish.

- Inspect the mod's existing tabs/groups and population code before adding content. Reuse the corresponding mod-owned category and its established registration path; when several categories exist, place each entry in the category matching its purpose. Do not substitute a vanilla tab or the search tab for the mod's own category. If the required mod tab/group does not exist, create it using APIs verified for the project's exact Minecraft version, loader, and mappings.
- Include each new item and the registered item form of each new block, normally its `BlockItem`. If a new block lacks an item form, provide the appropriate registered item representation and include it; do not silently treat missing item registration as an exemption. If a genuine technical conflict prevents this, report the conflict and obtain the user's decision instead of dropping the requirement.
- Only an explicit user request to exclude the affected content permits omission. Never infer an exemption from labels such as internal, technical, debug, test-only, hidden, or unobtainable, from existing omissions, or from availability through commands, recipes, loot, or creative search. An exclusion applies only to the content the user identifies.
- Apply this gate to handwritten implementations, registration helpers, generated examples/templates, and reviews. Registration alone is not completion: wire creative membership into the actual tab/group population path.
- During verification, enumerate the newly added items and blocks and trace each non-excluded entry to the correct mod tab/group, including the block-to-item registration and initialization/event wiring. Inspect the resulting entries in permitted automated checks or explicitly delegated client testing when available; otherwise report in-game visibility as unverified and leave client testing to the user under Verification Scope.

### 1. Limit static constants and shared object fields to approved cases

Store stable string IDs passed to registration APIs as static constants when the ID has multiple live use sites or an independent consumer. In Kotlin, use `const val`; in Java, use `static final String`. A stable ID used only once as a direct argument in one registered singleton or cache-key object's field initializer is an explicit one-use exception: keep the literal inline at that initializer and do not create a private ID constant merely to reference it immediately.

Correct Java pattern:

```java
public final class UsefulMagic {
    public static final String MOD_ID = "usefulmagic";
    public static final String SPELL_BOOK_ID = "spell_book";
}
```

```kotlin
object UsefulMagic {
    const val MOD_ID = "usefulmagic"
    const val SPELL_BOOK_ID = "spell_book"
}
```

Registration and use sites must reference the constants:

```java
@Mod(UsefulMagic.MOD_ID)
new ResourceLocation(UsefulMagic.MOD_ID, UsefulMagic.SPELL_BOOK_ID);
```

For a stable ID used only once by one registered singleton or cache-key object, keep the ID at the object initializer:

```kotlin
@JvmField
val EXPLOSION_TAIL_EMITTER =
    CacheKey.of<ParticleEmitters>(
        Identifier.of(YourSayIDo.MOD_ID, "explosion_tail_emitter")
    )

@JvmField
val PENETRATION_TAIL_EMITTER =
    CacheKey.of<ParticleEmitters>(
        Identifier.of(YourSayIDo.MOD_ID, "penetration_tail_emitter")
    )
```

Do not create a private ID constant only to reference it immediately from that one initializer:

```kotlin
private const val EXPLOSION_TAIL_EMITTER_ID = "explosion_tail_emitter"

@JvmField
val EXPLOSION_TAIL_EMITTER =
    CacheKey.of<ParticleEmitters>(
        Identifier.of(YourSayIDo.MOD_ID, EXPLOSION_TAIL_EMITTER_ID)
    )
```

Requirements:

- Prefer the main mod class as the owner of `MOD_ID`.
- If the user has not defined such a constant, add one to the main mod class before doing further work.
- When touching existing code, replace every raw mod ID passed to an API in the touched scope with the shared constant unless the user explicitly wants otherwise.
- Apply the same rule to other stable string IDs supplied to registrations, such as item, block, entity, data component, particle, sound, and packet-channel IDs, when those IDs have multiple live uses or independent consumers. A stable ID used only once inside one registered singleton or cache-key object's initializer must stay inline; do not add a separate `const val` or `static final String` only to reference it immediately. This rule is about identifiers, not arbitrary display text or one-off string data.
- Keep a simple one-off numeric input inline when its meaning is clear from the call and surrounding code. Do not extract every literal mechanically.
- Constructor default arguments must not reference static, companion, or object value constants, including constants that otherwise pass the admission gate. For a one-use feature input, keep the literal inline in the default expression or an explicit overload; do not create a static constant merely to supply that default.
- In Kotlin, `class X(val amount: Int = DEFAULT_AMOUNT)` and `class X(amount: Int = DEFAULT_AMOUNT) { val amount = amount }` are both forbidden. Treat the parameter default and the property or field assignment as one feature value rather than as extra constant use sites.
- A method may replace magic numbers with semantically named local constants when a call argument contains a non-trivial formula built from multiple fixed values, or when one calculation combines fixed values with different meanings. In Java, declare each local constant with `final` before the type; in Kotlin, use `val`. These two cases are method-local only and do not by themselves justify a static or companion constant.
- When adding or modifying a class causes multiple methods to define local constants with the same semantic meaning and contract, consider promoting that shared value to a Java `static final` field or a Kotlin object/companion `const val` or `val`, as appropriate for the value type. The same promotion is allowed when other classes consume that shared semantic value. This is the third shared-value condition; a complex formula or multiple meanings inside one method do not justify static scope by themselves.
- Outside stable registration IDs and the shared semantic fixed-value case above, introduce static value constants only for physical or mathematical constants, fundamental constants that define a custom algorithm, or consensus basic constants unavailable from project or dependency APIs.
- Registered singleton objects are a separate allowed static field/property case: use it for an `Item`, data component type, entity tracked-data key, or comparable mod registry value only when registration and all use sites must share that one instance. In Kotlin these objects use `val`, not `const val`, unless the value is a compile-time primitive or string.
- A non-singleton object may be cached in a Java `static final` field or Kotlin object/companion `val` when one class's call chain would otherwise rebuild the same object on repeated method executions and that construction or constant-only setup has material cost. This remains allowed when only one method contains the use site; the reason for class scope is to avoid repeated expensive construction, not to increase the source reference count.
- Admit an expensive cached object only when its complete constructor, factory, and setup chain is deterministic and every input is fixed: no method parameter, receiver or instance field, world/entity state, time, randomness, mutable external state, or other runtime context may affect the result. A plain cheap lookup such as `Blocks.DIRT.defaultBlockState()` does not qualify by itself, but an identical state followed by materially expensive setup using only fixed constants may qualify.
- Treat every cached object as read-only after publication. A mutable type such as `ItemStack` qualifies only when every consumer can be audited, follows the same read-only convention, and never passes the shared instance to an API that may mutate it. Any consumer that needs mutation must first make an independent copy. If the call chain cannot enforce these conditions, keep construction local.
- Search project and dependency APIs before defining a physical, mathematical, or consensus constant. If one class alone uses a missing constant, keep it on that feature class. When a second class needs it, extract it into a focused provider such as `MinecraftPhysicsConstants.GRAVITY_VELOCITY` and update both callers.

#### Mandatory static value constant admission gate

Treat every Java class-level `static final` value and every Kotlin class/object/companion `const val` or `val` that is introduced as a value constant, registered singleton, or reusable cached object as forbidden until it is positively classified into one allowed category above. This gate does not cover infrastructure handles such as loggers that are not modeled as value constants. The burden is to prove that the constant is allowed; uncertainty means the literal or construction stays local.

Apply these rules before writing the declaration and again before finishing the edited file:

- Allowed static categories are exhaustive: a stable registration string ID with multiple live use sites or an independent consumer, one semantic fixed value shared by multiple methods or classes, a missing physical or mathematical constant, a fundamental base constant that defines a custom algorithm, a missing consensus basic constant, a registered singleton object whose identity must be shared, or a deterministic read-only object whose repeated constant-only construction has material cost. A stable ID used only once inside one registered singleton or cache-key object's initializer is not a separate static-constant category and must remain an inline literal. The two method-local numeric cases above are not static categories. Do not invent another category for convenience, naming, testing, or style-checker compliance.
- Constructor parameter defaults are never an allowed static-constant use site. The prohibition applies even when the referenced constant belongs to an otherwise approved category, and it still applies when Kotlin assigns the parameter again to a property or field.
- Cooldowns, tick counts, durations, delays, speeds, maximum speeds, acceleration, turn rates, biases, offsets, distances, radii, ranges, chances, counts, multipliers, thresholds, interpolation factors, animation values, and other tuning inputs for one concrete feature stay inline when used once in a simple expression. Use method-local semantic constants when a complex argument formula or calculation combines fixed values with different meanings.
- A descriptive uppercase name alone does not turn a tuning value into an algorithmic, physical, or shared constant. Promote it to class scope only when multiple methods created or modified in the class rely on the same semantic value, or when other classes consume that shared value; an equal literal with a different meaning is not a match.
- Use the narrowest correct scope. Java method-local constants use `final`; Kotlin method-local constants use `val`. Promote a value to static or companion/object scope only after method scope is insufficient for its actual consumers, or when static lifetime is needed to avoid an approved object's repeated expensive construction.
- Do not merge numerically equal values that represent different concepts. A damage multiplier and an animation multiplier remain separate even if both currently equal `1.5`.
- After deleting behavior or fixing a bug, recount every affected constant's live use sites and reassess its semantic owner. If a formerly shared static constant is now used by only one method or one local scope, move the value into that scope as Java `final` or Kotlin `val` and remove the static declaration unless it independently passes the registered-singleton or expensive cached-object category.
- If constant `C` is owned by class `A`, but the change removes all valid uses from `A` or changes `A` so that `B` is now the clearer semantic owner, migrate `C` to `B`. Use a class-level constant in `B` only when multiple methods or classes still share it, or when it independently passes the registered-singleton or expensive cached-object category; otherwise make it local to the remaining method.
- A feature-bound implementation parameter constant must be removed when its feature is deleted and no live use remains. This includes animation wait ticks, cooldowns, durations, speeds, multipliers, thresholds, offsets, ranges, chances, and comparable values that exist only to tune one behavior. Never retain or relocate one merely because it might be useful later.
- An expensive cached object must have at least one live consumer whose repeated execution would otherwise rebuild it. Delete the field when its last consumer disappears; avoiding construction cannot justify a zero-reference field.
- A zero-reference constant may remain only when it belongs in a dedicated constants collection class or object and already qualifies as a durable mathematical or physical constant, stable registration ID or registration object, fundamental custom-algorithm or domain constant, missing consensus basic constant, or an equivalent durable category allowed by this admission gate. The expensive cached-object category is not a zero-reference exception. Do not move an obsolete feature parameter into a constants collection to evade deletion.
- Document every retained zero-reference constants-collection entry in Chinese with its durable role or intended future integration point, and report that exception in the work summary. If the role is vague, the category cannot be proven, or the declaration still belongs to a deleted feature, delete it.
- When editing a file, inspect every touched or behavior-relevant static value constant in that file, including pre-existing declarations used by the changed code. Inline and remove each disallowed declaration instead of preserving it for consistency with surrounding code.
- Before the final response, report every newly added or intentionally retained static value constant and its allowed category, plus every retained zero-reference exception and its intended future role. If a physical, mathematical, or consensus constant remains, also state which project or dependency APIs were searched. If no value constant remains, state that directly.

Before finishing any Java or Kotlin implementation change, run this audit against every touched source file or their narrowest shared source root. Review every match; do not finish while an unclassified value constant remains:

```text
rg -n --glob "*.java" --glob "*.kt" "\bstatic\b|\bfinal\b|\bconst\s+val\b|\bval\s+[A-Z][A-Z0-9_]*\b" "<touched-path>"
```

This deliberately broad scan catches reordered or multiline Java modifiers and annotations between modifiers and the value type. It is an admission list, not an automatic violation list: local `final` values, final types, registered object singletons, and approved constants may appear, but class-level value declarations must still be classified under the exhaustive categories before completion.

Forbidden when the values are used by only one simple call:

```java
private static final int WISH_RIDER_FIREWORK_CONTROL_TICKS = 32;
private static final double WISH_RIDER_FIREWORK_CRUISE_SPEED = 1.8;
private static final double WISH_RIDER_FIREWORK_MAX_SPEED = 3.6;
private static final float WISH_FIREWORK_ACCELERATION_TURN_SPEED = 45.0F;
```

Required for the same simple feature inputs:

```java
updateRiderFireworkControl(32, 1.8, 3.6, 45.0F);
```

Allowed when one argument is a complex formula whose fixed values have different meanings:

```java
final double baseDamageMultiplier = 1.5;
final double criticalDamageBonus = 2.0;
final double armorScale = 4.0;
applyDamage((attackPower * baseDamageMultiplier + criticalDamageBonus) / armorScale);
```

```kotlin
val baseDamageMultiplier = 1.5
val criticalDamageBonus = 2.0
val armorScale = 4.0
applyDamage((attackPower * baseDamageMultiplier + criticalDamageBonus) / armorScale)
```

Allowed when repeated execution would rebuild one materially expensive, constant-only, read-only value:

```java
private static final ItemStack READ_ONLY_DISPLAY_STACK =
        buildMateriallyExpensiveConstantDisplayStack();
```

The helper above stands for project-specific construction whose material cost has been verified; its full implementation may use only fixed inputs. Consumers may inspect `READ_ONLY_DISPLAY_STACK`; a consumer that needs to change it must call `READ_ONLY_DISPLAY_STACK.copy()` first. A normal `new ItemStack(...)` plus one cheap component assignment is not enough. Do not promote the construction when any argument or setup value comes from a method parameter or runtime state.

### Numeric literal spelling

Use these forms for Java and Kotlin floating-point literals. These spelling rules override surrounding project style:

- In Java, write an integer-valued `double` as `1D` or `1.0`. Write a fractional `double` as `1.2`. Do not append `D` when the literal already has a decimal point, so `1.0D` and `1.2D` are forbidden.
- In Java, write `float` literals with an uppercase `F`: `1F`, `1.0F`, or `1.2F`. Do not use lowercase `f`.
- Kotlin has no `D` suffix. Write every intended `Double` literal with a decimal point, including whole values such as `1.0`; write fractional values such as `1.2` without a suffix.
- In Kotlin, use the same uppercase-`F` forms as Java for `Float`: `1F`, `1.0F`, or `1.2F`.

Before finishing a Java or Kotlin change, run this deliberately broad audit on every touched source file and review every suffixed floating-point literal. It includes allowed uppercase `D` and `F` forms so lowercase suffixes, decimal `D` suffixes, scientific notation, hexadecimal floating-point values, and numeric separators cannot escape review. Also inspect Kotlin assignments and arguments whose expected type is `Double` so a whole value is not left as an integer literal:

```text
rg -n --glob "*.java" --glob "*.kt" --pcre2 "(?<![A-Za-z0-9_])(?:0[xX][0-9A-Fa-f_]+(?:\.[0-9A-Fa-f_]*)?[pP][+-]?[0-9_]+|(?:[0-9][0-9_]*\.[0-9_]*|\.[0-9_]+|[0-9][0-9_]*)(?:[eE][+-]?[0-9_]+)?)[dDfF](?![A-Za-z0-9_])" "<touched-path>"
```

Prefer:

```java
double whole = 1D;
double normalized = 1.0;
double ratio = 1.2;
float floatWhole = 1F;
float floatNormalized = 1.0F;
float floatRatio = 1.2F;
```

```kotlin
val whole: Double = 1.0
val ratio: Double = 1.2
val floatWhole: Float = 1F
val floatNormalized: Float = 1.0F
val floatRatio: Float = 1.2F
```

### Project initialization requests

When the user's request matches the decoded value of `"\u521d\u59cb\u5316\u8fd9\u4e2aminecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMinecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMC\u9879\u76ee"`, or an equivalent Minecraft project initialization request, do not immediately scaffold everything. Apply the Project nature and architecture scope gate first, then inspect the project enough to identify loader/platform, Minecraft version, mapping set, source-set layout, main mod class, and current mod id. Then ask the user what initialization scope they want. The gate also applies when the user asks for the first feature in a new project without using an initialization phrase.

The clarification must cover whether to initialize any of these baseline areas. Ask about them across separate turns, one question per turn, and wait for the user's answer before asking the next question:

- Core identity: ensure the main mod class has a `public static final String MOD_ID = "...";` or equivalent static string constant.
- Registries: `sound`, `damageType`, `entity`, `particle`, `block`, `item`, `itemGroup`, `itemComponent`.
- Client bindings: `entityRenderer`, particle provider/client particle registration, and any renderer-only resource hooks required by the selected registries.
- Data generation: datagen bootstrap/providers for the selected content.
- Tags: `itemTags` and `blockTags`.
- Resources: create the relevant `resources/assets/<modid>/...` folders, such as `blockstates`, `models`, `models/block`, `models/item`, `textures`, `textures/block`, `textures/item`, `lang`, `particles`, `sounds`, and shader/render folders only if requested or required.
- Data resources: create relevant `resources/data/<modid>/...` folders for selected datagen/manual data needs, such as tags, damage types, loot tables, recipes, advancements, or worldgen.

Ask one concise question per turn before coding. Only after the project nature and architecture scope gate has classified the project may the implementation use a default initialization scope. If the user asks for "basic/default initialization" without choosing modules, use a conservative default for an ordinary feature project: `MOD_ID`, common registry holder classes for block/item/item group/sound/particle, matching resource folders, and datagen/tag skeletons only when the project already has a datagen convention or the user confirms datagen. For an API, integration, compatibility, plugin, extension, library, or platform project, first confirm the public extension points and compatibility boundary; do not apply the ordinary-feature default as a substitute for that design. Do not create entity, entity renderer, damage type, or item component scaffolding unless the user selects them or the project already clearly requires them.

### 2. Use the system-installed Gradle command

When a Gradle command is required for a Minecraft project, use the system-installed `gradle` command.

Requirements:

- Use `gradle` from the current system environment.
- Do not use `gradlew`, `gradlew.bat`, `./gradlew`, or another Gradle Wrapper entry point.
- If system `gradle` is missing, not on `PATH`, or not configured for the project, report that validation is blocked instead of invoking the wrapper.
- When reporting the command choice to the user, state which path was used only if it materially affects troubleshooting or reproducibility.

### 3. Respect mappings, loader, and Minecraft version

Before implementing or refactoring Minecraft code, identify:

- Exact Minecraft game version
- Loader/platform and version: Forge, NeoForge, Fabric Loader, Architectury, or mixed setup; for Fabric, also the separate Fabric API version
- Mapping namespace, artifact/version, and overlays in use: Mojmap, Yarn, MCP, intermediary, Parchment, or project-specific overlays
- Gradle or Maven version, build-plugin versions (including Loom where applicable), Java toolchain, and other compatibility-critical dependencies
- Target side: common, client-only, server-only, or data generation

Treat the verified current project configuration and resolved artifacts as the baseline for ordinary development. Do not upgrade or downgrade Minecraft, Fabric Loader, Fabric API, mappings, Gradle, build plugins, Java, or other key dependencies without user authorization, including to make an example compile or to work around an unavailable API. Reuse existing compatible dependencies and implementation paths first. If declared and resolved versions disagree, resolve the discrepancy before coding; do not silently pick either.

Never invent Minecraft APIs from memory. Verify every class, method, field, registry, lifecycle hook, and method signature used by the change against the exact project's mappings and resolved source/JAR, including owner, parameter/return types, overload, visibility, and static/instance form. A same-named symbol in a different mapping set or release is not proof. If evidence is unavailable, report the missing evidence instead of writing guessed calls.

Minecraft `26.x` releases may change APIs, mapping names, and internal implementation. Never assume code from `1.21.x`, an earlier `26.x` release, or another point release remains compatible; recheck both symbols and behavior for the exact target.

For Minecraft `26.3`, read [references/minecraft-26.3.md](references/minecraft-26.3.md) before changing build tooling, render hooks, display/entity submission, or OpenGL shaders. This release changes the Java/toolchain and renderer baselines; do not carry 1.21.x assumptions forward. These notes do not authorize dependency changes; verify their applicability to the project's exact artifacts.

Preferred evidence order:

1. User project dependencies and Gradle configuration
2. Resolved dependency jars in the local cache or project environment
3. The exact target mod jar or source attached to the dependency
4. Official docs or upstream source for the exact version
5. Upstream repository source pinned to the exact tag or commit; a different version or moving branch may help locate evidence but cannot prove target-version compatibility

If necessary, inspect the target Minecraft jar or build a lightweight knowledge base for the Minecraft game jar to avoid incorrect symbol guesses.

#### Upgrade and downgrade compatibility

Before any version upgrade, downgrade, backport, mapping migration, or multi-version compatibility work, read [references/version-compatibility.md](references/version-compatibility.md). Record the source baseline, user-authorized target, affected modules, and dependency/toolchain compatibility evidence before edits. A requested Minecraft version change authorizes that target, not arbitrary loader, API, mapping, Gradle, or other dependency changes; explain required companion changes and obtain confirmation before applying them. Keep unrelated versions fixed.

Preserve requested behavior and public, saved-data, resource, and network contracts unless a change is explicitly approved. When the target lacks an equivalent API or dependency, present the concrete limitation, alternatives, and impact before changing the contract or dropping functionality. A downgrade is not an inverse text replacement of an upgrade. Do not claim compatibility from compilation alone or widen published supported-version ranges beyond evidence.

#### Mixin safety gate

Before adding or modifying a Mixin, and when a version/mapping/dependency change affects an existing Mixin, read the Mixin checklist in [references/version-compatibility.md](references/version-compatibility.md). Verify the exact target class, method name and JVM descriptor, handler signature, injection point, local-variable capture, invocation order, and expected match count against the target's mapped source or bytecode.

Prefer an existing compatible event/API or project extension point. If a Mixin is necessary, choose the stable, smallest-impact injection supported by the verified target and existing dependencies; preserve vanilla behavior and minimize conflicts with other mods. Do not unnecessarily overwrite vanilla methods or replace their behavior wholesale.

Never hide Mixin injection failures with unsupported exception handling, `runCatching`, silent fallbacks, or weakened match requirements. Optional-mod gates must reflect a verified optional dependency, not conceal a broken required injection. After editing, inspect Mixin configuration, target matches, packaging/remapping where applicable, and relevant runtime logs. Compilation is not proof of injection success; runtime evidence must come from explicitly delegated testing or user-provided logs under Verification Scope, and missing evidence must be reported as unverified.

### Minecraft Java source atlas

Confirm the exact game version, mappings and side. Start with the guide for the task; combine guides when a feature crosses boundaries:

- [World](references/atlas-guides/world.md): generate terrain and structures, modify chunks and blocks, or persist block entities and world data.
- [Content](references/atlas-guides/content.md): register items, manage stack components and inventory transfers, or implement recipes, loot and enchantments.
- [Entity](references/atlas-guides/entity.md): spawn mobs, choose Goals or Brain, navigate, synchronize state or handle player respawn and effects.
- [Render](references/atlas-guides/render.md): trace client models, GPU batches, particles, GUI, resource reloads and sound.
- [System](references/atlas-guides/system.md): handle packets and commands, schedule server work, generate data, select codecs or calculate transforms.

Then query offline class and method cards with [mc_explain.py](scripts/mc_explain.py) from the skill directory. Use the target version (`26.4` or `1.21.1`) in both commands:

```text
python -X utf8 scripts/mc_explain.py --version 26.4 ItemStack
python -X utf8 scripts/mc_explain.py --version 26.4 "ItemStack#split"
```

Use the class card to identify the owner, then check the method signature and behavior. For broader context select the matching atlas and subsystem packs:

- Java `26.4` release: [26.4 source atlas](references/minecraft-26.4/atlas/index.md). Verify release provenance. Never substitute a snapshot, pre-release, release candidate or 26.3 build for the final release.
- Java `1.21.1`: [1.21.1 source atlas](references/minecraft-1.21.1/atlas/index.md). Prefer this atlas: the source ZIP path in the legacy manifest is stale.

Use [scripts/mc_atlas.py](scripts/mc_atlas.py) for targeted lookups. Run `python -X utf8 scripts/mc_atlas.py --help` from the skill directory for supported commands. Only inspect source when evidence is insufficient or when verifying an implementation. Verify declarations, descriptors and callers against the exact mapped dependency. The `26.4` decompilation has 36 files requiring syntax recovery and failure markers in `EnvironmentAttributeDebugRenderer` and `MonomorphicDelegateTemplate`; verify affected behavior against bytecode rather than trusting recovered code or stubs. Report coverage gaps; a missing hit does not prove absence. Never transfer symbols across versions without verification.

### Minecraft 1.21.1 Mojang source KB

For Minecraft `1.21.1` with Mojang/named mappings, use this legacy lookup only for the source checks above, after verifying or rebuilding the local ZIP reference.

Knowledge base entrypoint:

- `references/minecraft-1.21.1/INDEX.md`
- `references/minecraft-1.21.1/project-structure.md`
- `references/minecraft-1.21.1/mod-development-flow.md`
- `references/minecraft-1.21.1/systems.md`
- `references/minecraft-1.21.1/data/manifest.json`
- `references/minecraft-1.21.1/data/minecraft-1.21.1.sqlite`

Default use order:

1. Read `project-structure.md` for the static Minecraft package/system map, side boundaries, subsystem routes, and vanilla design patterns.
2. Read `mod-development-flow.md` for the Mojmap mod development flow: registry ownership, state containers, sync, serialization, resources, rendering, and verification.
3. Use `systems.md` and `INDEX.md` for coverage/provenance and package-size orientation.
4. Use scripts only for precision lookups after the subsystem is understood.

Precision query scripts:

```powershell
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py stats
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py search RenderType
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py class net.minecraft.world.entity.Entity --members 40
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py source net.minecraft.client.renderer.LevelRenderer --grep renderLevel
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py text "SynchedEntityData"
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py route mob_ai
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py map net.minecraft.world.entity.Entity --members 20
```

Use this call chain for 1.21.1 Mojmap tasks:

1. Identify the target subsystem and side boundary from `project-structure.md`.
2. Choose the implementation shape from `mod-development-flow.md`.
3. Inspect the user's project conventions and loader split.
4. Use `search`, `member`, `class --members`, `source --grep`, or `text --package` only when exact vanilla names or implementation details are required.
5. If names must be bridged to Fabric intermediary, use `map`; do not treat Yarn names as authoritative in Mojmap work.

The generated KB indexes every Java source entry in the local NeoForm patched source zip (`5364` files when generated on 2026-05-10). It stores indexes and provenance, not a copied full Minecraft source tree. If the local Gradle/NeoForm cache is moved or regenerated, rebuild it with:

```powershell
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_build_kb.py --project-root D:/java/mods/CooParticlesAPI-MultiPlatform
```

### 4. Build a knowledge base before using another mod's API

If the user wants extension work based on another mod's API, do not start implementation immediately.

Required sequence:

1. Parse the user request into a concrete implementation plan.
2. Identify the exact dependency version, loader, mapping set, and Minecraft version.
3. Build a focused knowledge base for the target mod from the best available sources.
4. Implement only after the API surface and conventions are understood.

Preferred knowledge sources:

1. The dependency version already used by the user project
2. The resolved target jar and any attached sources
3. The target mod's GitHub repository, favoring the exact compatible version or newest compatible branch
4. Official mod documentation, wiki, examples, or API docs

When building the knowledge base, capture at minimum:

- Public entry points and registries
- Required init timing and event hooks
- Expected side restrictions
- Capability, component, attachment, or data access patterns
- Serialization or codec expectations
- Network sync requirements
- Extension points and lifecycle constraints

Implementation should follow the target mod's documented patterns as closely as practical.

### 5. One class per class file

When writing or refactoring Java source for Minecraft projects, a class source file must define exactly one class.

Requirements:

- Do not place multiple `class` declarations in the same source file.
- Do not place `enum` declarations in a class source file.
- Do not mix a primary class with helper classes or enums in the same file, even for small internal helpers.
- Move helper classes and enums into their own files with clear names when they are needed.
- If existing code in the touched area violates this rule, split the extra classes or enums into separate files as part of the change unless the user explicitly asks to preserve the old structure.

### 6. Import declarations instead of using package-qualified names at use sites

In project-owned Java and Kotlin source, keep package names out of declarations, annotations, generic arguments, expressions, and method bodies. Import referenced types and use their simple names. In Kotlin, also import referenced top-level functions, properties, constants, and extensions, then use their simple or aliased names. For a member, import its owning type or object and use `Owner.member`; a separate member import is optional when the language and local style allow it.

Prefer:

```java
import cn.coostack.cooparticlesapi.CooParticlesAPI;

CooParticlesAPI.init();
```

```kotlin
import cn.coostack.cooparticlesapi.CooParticlesAPI
import kotlin.math.PI
import kotlin.math.sin

CooParticlesAPI.init()
val wave = sin(PI)
```

Avoid:

```java
cn.coostack.cooparticlesapi.CooParticlesAPI.init();
```

```kotlin
cn.coostack.cooparticlesapi.CooParticlesAPI.init()
val wave = kotlin.math.sin(kotlin.math.PI)
```

In Kotlin, name conflicts must use import aliases, including conflicts between types or top-level declarations. Do not keep a package-qualified name at the use site as a shortcut. Java may use a fully qualified type only when the same file genuinely needs two distinct types with the same simple name; this is the sole Java exception. Remove stale imports after changing references.

### 7. Do not namespace interface methods with a mod ID

Use ordinary capability-oriented names for every Java or Kotlin interface method. Never use names such as `modid$method`, including methods created for Mixin duck interfaces, access interfaces, or other Mixin integration points.

Prefer `setParticleColor(int color)` and avoid `cooparticlesapi$setParticleColor(int color)`. If an interface method could collide with an existing target method, choose a more specific capability name or a narrower interface; do not solve the collision by adding a mod-ID-and-dollar prefix.

### 8. Use Javadoc or KDoc for declarations and `//` for local reasoning

Choose the documentation format from the source language. Use Javadoc for Java and KDoc for Kotlin; do not apply Java-only markup or tags to Kotlin declarations.

All comments in project-owned handwritten source must use Simplified Chinese. This applies to Javadoc, KDoc, `//`, `/* ... */`, `TODO`, and `FIXME` text. Keep tag names, code identifiers, API names, mapping names, and code snippets unchanged, but write their explanations, examples, forbidden uses, and rationale in Chinese. Before delivery, scan every touched Java and Kotlin file and translate any remaining English comments in the touched scope. Preserve third-party license headers, generated source, and vendored upstream code verbatim; do not add comments to those files unless the task explicitly requires it.

#### Enum documentation

Document every project-owned Java `enum` and Kotlin `enum class` with a detailed declaration-level Javadoc or KDoc comment. The introduction must state the enum's domain, purpose, complete value set, and the meaning and valid use of each member. Include default behavior, lifecycle, logical-side, serialization, compatibility, or failure boundaries whenever they affect callers. Add a separate Chinese Javadoc/KDoc comment before an enum member when the declaration-level comment does not fully explain that member's semantics. This requirement applies to every enum declaration, regardless of visibility or whether it is used as an internal helper.

#### Match documentation depth to the declaration's role

Do not force an example or forbidden example into every declaration. Choose the detail level from the declaration's responsibility:

- A trivial concrete method may omit declaration documentation and line comments when its body contains only a few straightforward calls, its name fully explains the behavior, and a beginner who knows only basic data structures can understand it without hidden context. This exception never applies to public API definitions, interface methods, abstract methods, or declarations with a non-obvious contract.
- For a concrete implementation class, state what it does or what role it plays. Add lifecycle, logical-side, threading, or ownership constraints only when they affect correct use. A class-level usage example is not required unless the API-entry rules below require a basic call description.
- For an interface or abstract class, describe its design rationale, implementation goal, capability, boundary, expected callers or use sites, and what callers and implementers may rely on. Fully document every abstract method, including its purpose, behavior, parameters, return value, relevant failure contract, nullability, side or threading constraints, and where the method is expected to be called or implemented.
- For utility classes, helper classes, reusable utility methods, and public API declarations, follow the API-entry documentation rules below. Include examples unless one of the explicitly listed exceptions applies; do not invent ceremonial examples for ordinary implementation details.
- For instance, static, top-level, and companion properties, explain the value's meaning and any relevant unit, valid range, nullability, ownership, lifecycle, thread, mutability, or logical-side constraint. Add examples mainly for public API constants, configuration properties, or values whose semantics are otherwise easy to misuse.
- In concrete implementation methods, do not explain a parameter when its type and name already make its standard framework role obvious and it has no additional contract. Ordinary Mixin `CallbackInfo` and `CallbackInfoReturnable` parameters do not need repetitive prose or an `@param` tag. This exception never applies to public API, interface, or abstract declarations, whose parameters must all be documented.
- For a `Map<K, V>` parameter or another key-value container, the parameter documentation may explain what the keys and values represent rather than merely restating the container type. When a key or value uses a Java primitive wrapper such as `Integer` or `Double`, or a Kotlin primitive-like scalar such as `Int` or `Double`, the corresponding key or value description must state its domain meaning. Wording such as "the key is an integer" or "the value is a double" is insufficient. For example, document `Map<Integer, Double> damageByEntityId` as `键为实体 ID，值为累计伤害点数`, not `键为整数，值为双精度数`.
- Keep every example and forbidden-use explanation in Chinese. Keep examples short enough that the contract remains easier to scan than the implementation.

#### API-entry classes and utility classes

When creating or changing a class that is intended to be called directly as a public API entry point or reusable utility, including classes named or functioning as `Manager`, `Helper`, `Util`, `Utils`, `Service`, `Facade`, or `Tool`, add class-level Javadoc/KDoc and document every `public` method declared by that class in detail. Apply the same method rules to public Kotlin top-level and extension functions that serve as reusable utility or API entry points. These requirements override the trivial-concrete-method documentation exception and any general guidance that examples are only needed mainly or conditionally.

- Explain each public method's purpose and observable behavior. Document parameter meaning and constraints, return values, failures, side, lifecycle, threading, mutability, and ownership constraints whenever they affect correct use.
- Include one short, valid usage example for every public method or function in this scope. Omit the example only when the method is a simple registration operation whose effect is obvious at a glance, or when its name, receiver, and parameters fully express the behavior, such as `Int.plus`. Even in those cases, keep the purpose and any non-obvious contract documented.
- For Kotlin, treat a method with omitted visibility as public when it belongs to a public API-entry class.
- For a `Manager` or semantically equivalent coordinator, the class-level comment must state what it manages, how it manages it (such as a registry, lifecycle, cache, or event flow), and the basic call or entry point that callers should use.
- Keep examples minimal and Chinese. Use a real call shape with representative values; do not add a ceremonial example that repeats a self-explanatory method signature.

#### Java: use Javadoc

Document every class, constructor, instance field, static field, and non-trivial method introduced or changed in Java source with a Javadoc comment using `/** ... */`. A trivial concrete method may use the role-based exception above. Always document API definitions, interface methods, and abstract methods completely. Do not use `//` as declaration documentation, and do not add an empty `/***/` comment merely to satisfy the format.

Write each Javadoc comment for the declaration it belongs to:

- For a concrete class, explain its responsibility or role. Do not require a class-level example unless it is a utility, helper, reusable API type, or otherwise difficult to use correctly without one.
- For an interface or abstract class, explain the design rationale, implementation goal, complete capability, expected use sites, and contract exposed to callers and implementers. For each abstract method, document every parameter with `@param`, every non-void result with `@return`, relevant declared or contract-level failures with `@throws`, and where callers or implementations use it.
- For a concrete method or constructor, explain its behavior and contract. Add `@param` only for parameters that need explanation, document every non-void result with `@return`, and record relevant declared or contract-level failures with `@throws`; add examples only when the role-based rules above call for them.
- For an instance or static field, explain what the value means and state relevant constraints. Add a valid or forbidden-use example only when it prevents a plausible misuse.
- If forbidden code would not compile, describe the attempted misuse in prose rather than adding misleading code.
- Update stale Javadocs when behavior or a declaration changes. Do not leave parameter names, return behavior, or constraints inconsistent with the code.

Preferred pattern for an API interface, where the capability and abstract method contract must be complete:

```java
/**
 * 定义客户端提交法术轨迹的渲染能力，使渲染回调不依赖具体的批处理实现。
 *
 * <p>目标是让客户端渲染回调只负责提交轨迹，由客户端轨迹渲染器实现批次写入。
 * 示例：在客户端渲染回调中调用 {@code renderer.render(trail)}。
 * 禁止在逻辑服务端创建或调用实现。
 */
public interface TrailRenderer {
    /**
     * 将一条有效轨迹提交到当前渲染批次。
     *
     * <p>由客户端轨迹渲染回调调用；实现负责校验渲染阶段并写入对应批次。
     *
     * @param trail 待提交的轨迹，不可为 {@code null}
     * @return 成功加入批次时返回 {@code true}
     * @throws IllegalStateException 当前不在渲染阶段时抛出
     */
    boolean render(Trail trail);
}
```

Do not write declaration documentation like this:

```java
// 创建资源 ID。
public static ResourceLocation id(String path) {
    throw new UnsupportedOperationException();
}
```

A concrete implementation class may use a concise role-only class comment:

```java
/**
 * 在客户端渲染阶段提交已排序的法术轨迹顶点。
 */
public final class SpellTrailRenderer implements TrailRenderer {
}
```

#### Kotlin: use KDoc

Document every class, object, interface, constructor, top-level or member property, and non-trivial top-level or member function introduced or changed in Kotlin source with KDoc using `/** ... */`. A trivial concrete function may use the role-based exception above. Always document API definitions, interface functions, and abstract functions completely. This includes ordinary top-level `val` and `var` declarations, plus members of objects or companion objects such as `const val`, `@JvmField`, and `@JvmStatic` declarations. Do not use `//` as declaration documentation.

Follow KDoc conventions:

- Apply the same role-based detail rules as Java: implementation classes need a concise responsibility or role, while interfaces, abstract classes, and abstract functions need their design rationale, implementation goal, complete capability, expected use sites, and contract.
- For concrete implementations, use `@param` for value and type parameters only when their meaning or constraints are not obvious. Document every parameter on public API, interface, and abstract functions. Use `@receiver` when an extension receiver needs explanation, `@return` for a non-`Unit` result, and `@throws` or `@exception` for contract-level failures.
- Use `@property` in the class KDoc for a property declared in the primary constructor. Put KDoc directly above properties declared in the class body, an `object`, or a `companion object`.
- For API-entry classes, utility classes, reusable extension functions, and public API declarations, follow the API-entry rules above. Write required examples with KDoc Markdown code spans or fenced code blocks. Use `@sample` only when the project has a real sample function that can be referenced.
- Do not copy Java-only forms such as `<p>`, `{@code ...}`, or `{@link ...}` into KDoc.
- Keep KDoc synchronized with renamed parameters, changed nullability, default values, units, ranges, thrown exceptions, and side constraints.

Preferred pattern for a reusable Kotlin utility extension, where a short example prevents misuse:

```kotlin
/**
 * 将任意透明度限制到渲染接口接受的范围并转换为单精度值。
 *
 * 示例：`rawOpacity.toRenderOpacity()`。
 * 禁止把返回值当作百分比整数使用。
 *
 * @receiver 原始透明度，可超出标准范围
 * @return 位于 `0.0F..1.0F` 的透明度
 */
fun Double.toRenderOpacity(): Float = coerceIn(0.0, 1.0).toFloat()
```

A Kotlin implementation class may likewise keep its class KDoc focused on its role:

```kotlin
/**
 * 将服务端同步的法术状态转换为客户端粒子表现。
 */
class ClientSpellEffectApplier : SpellEffectApplier
```

Omit line comments from trivial, self-explanatory implementations. Otherwise use `//` only inside a Java method body or Kotlin function body to explain a non-obvious branch, a special parameter case, or a necessary workaround. Tell the reviewer what the local approach is and why it is required; do not restate the next line of code.

Complex mathematical calculations and non-trivial algorithms must include Chinese line comments at the relevant stages. Explain the formula's purpose, invariant, coordinate-space conversion, numerical-stability measure, or algorithmic reason so a reviewer can follow the approach. Do not comment every arithmetic operator or translate the code into prose.

```java
// 法术状态由服务端维护，因此忽略客户端回调，避免重复应用施法结果。
if (level.isClientSide()) {
    return;
}
```

```java
// 先投影到切平面再归一化，避免法线分量让轨迹宽度随视角变化。
double tangentLengthSquared = tangentX * tangentX + tangentY * tangentY;
```

### 9. Use Kotlin-native syntax, APIs, and idioms

Write Kotlin source in Kotlin style throughout. Use project-owned Kotlin extensions and Kotlin standard-library APIs instead of Java-style syntax or Java utility classes when Kotlin provides equivalent behavior.

Requirements:

- Search the project for existing Kotlin extensions before introducing a wrapper or calling a Java utility directly.
- Access Java POJO properties with Kotlin property syntax such as `player.health` or `player.health = value`; do not write `player.getHealth()` or `player.setHealth(value)`. Keep an explicit `getXxx()` call only when it is an API operation rather than a property getter or setter. This restriction does not apply inside Java source.
- For math in Kotlin source, use Kotlin-provided APIs exclusively, including `kotlin.math` functions and Kotlin numeric extensions such as `pow`, `absoluteValue`, `roundToInt`, `coerceAtLeast`, `coerceAtMost`, and `coerceIn`. Import each referenced Kotlin math declaration and use its simple or aliased name: write `import kotlin.math.PI` and then `PI`, not `kotlin.math.PI` at the use site. Do not use `java.lang.Math`, `java.lang.StrictMath`, or Java math helpers. The general Java-interop exception below does not apply to math utilities.
- Unless the user requests configurable or explicit seed behavior, import `kotlin.random.Random` and call `Random.nextXxx()` directly. Do not use `Random.Default.nextXxx()`, construct `Random(-1)`, or create another fixed-seed generator. Use `Random(seed)` only for seed behavior requested by the user.
- Prefer nullable types and null-safety operators, `require`/`check`/`requireNotNull`, collection and string extensions, and `use` for closeable resources over Java-style `Optional`, `Objects`, `Collections`, and manual close handling when the contracts match.
- Use scope functions such as `let`, `run`, `apply`, and `also` only when they make ownership or transformation clearer. Do not build long or nested scope-function chains.
- Except for math utilities, use a Java API only when Kotlin has no equivalent, an interop boundary requires the Java type or exact behavior, or measurement proves the Java path is necessary. Record the reason when the choice is not obvious.

#### Use direct and trailing lambdas at call sites

When an argument accepts a Kotlin function type or a SAM-compatible interface, pass a lambda literal directly. Move an ordinary final lambda outside the parentheses. A final named lambda may remain inside the parentheses only when its parameter name is needed to distinguish multiple function arguments or clarify overload selection. If a call takes multiple function or SAM arguments without that need, keep earlier arguments as lambda literals inside the parentheses and move only the final lambda outside. This rule applies equally to Java functional interfaces such as `Predicate`, `Runnable`, `Consumer`, and `Function`.

Prefer:

```kotlin
doSth(args) {
    invokeAction()
}

checkState(condition = { state: BlockState ->
    !state.isAir && state.fluidState.isEmpty
})

doSth(args, {
    invokeFirst()
}) {
    invokeSecond()
}

beamTextures.drawWith {
    beamBuffer.draw()
}
```

Never construct a SAM type only to pass a lambda:

```kotlin
doSth(args, Predicate {
    invokeAction()
})

beamTextures.drawWith(renderContext = Runnable {
    beamBuffer.draw()
})
```

An explicit SAM constructor is allowed only when overloads accept different functional-interface types with compatible lambda shapes and a direct lambda makes overload resolution ambiguous. Use the constructor only on the argument needed to select the intended overload:

```kotlin
doSth(Runnable {
    invokeAction()
})

doSth(CustomRunnable {
    invokeAction()
})
```

Before implementing a Kotlin class or function, query each relevant receiver type with the bundled extension finder:

```text
python "<skill-dir>/scripts/find_kotlin_extensions.py" Entity --root "<project-root>"
python "<skill-dir>/scripts/find_kotlin_extensions.py" Entity --root "<project-root>" --function "spawn|emit" --json
```

The script performs a syntax-level scan of `fun Receiver.function()` declarations and ranks packages named `extends`, `extend`, `util`, `helper`, `utils`, `helpers`, `tools`, or `tool` first. It reports the complete receiver text, exact or relaxed match kind, package priority, scope (`top-level`, `member`, or `local`), visibility, and whether the declaration is directly importable. It handles type-use annotations, generic type parameters, star projections, Unicode identifiers, Kotlin/JVM default imports, explicit imports, aliased imports, wildcard imports, nested receiver types, and same-package receiver names. A fully qualified receiver query excludes unrelated same-named types. An `internal` top-level result is importable only from the same module. The scanner does not resolve type aliases, inheritance beyond an explicit type-parameter bound, module/source-set boundaries, or logical-side availability. Inspect each matching declaration and its imports, scope, visibility, side, version, nullability, and behavior contract before use. For a current Kotlin implementation, search the target receiver and relevant supertypes or interfaces; when a compatible, accessible result satisfies the requirement, import and use that extension before adding a Java-style call, utility helper, wrapper, or duplicate implementation.

Prefer:

```kotlin
import kotlin.math.pow
import kotlin.math.PI
import kotlin.math.sqrt

sqrt(deltaX.pow(2) + deltaY.pow(2))
val halfTurn = PI
rawOpacity.coerceIn(0.0, 1.0)
```

Avoid:

```kotlin
Math.sqrt(Math.pow(deltaX, 2.0) + Math.pow(deltaY, 2.0))
Math.max(0.0, Math.min(1.0, rawOpacity))
val halfTurn = kotlin.math.PI
```

#### Prefer `runCatching` for result-shaped exception handling

Use `runCatching { ... }` when a Kotlin operation deliberately converts an exception into `Result`, a fallback value, or a `mapCatching`/`recoverCatching`/`fold` chain. Do not hand-write a `try`/`catch` that only wraps success and failure into `Result`.

Prefer:

```kotlin
runCatching { configFile.readText() }
    .getOrElse { "{}" }
```

Avoid:

```kotlin
try {
    configFile.readText()
} catch (failure: Throwable) {
    "{}"
}
```

Do not replace `try` mechanically when `finally` is required, different exception types need distinct recovery, the code must preserve a narrower catch contract, or direct control flow is clearer. `runCatching` catches `Throwable`; around suspending work, rethrow `CancellationException` or use an existing cancellation-safe project helper so cancellation is never converted into an ordinary failure.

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

### 11. Clarify requirements below 95% confidence

Before coding, changing behavior, selecting a test scope, or making another decision whose plausible interpretations would produce materially different results, assess whether the user's intent is at least 95% clear.

- If confidence is below 95%, stop and ask the user one specific question. Ask only one question in each turn, wait for the answer, then reassess; never bundle a checklist of questions into one prompt.
- Prefer the available `AskUserQuestion`, `request_user_input`, or equivalent ask tool. If no ask tool is exposed, ask the same single question in plain text and do not continue implementation until it is answered.
- Do not silently guess a missing loader, Minecraft version, target side, API contract, content scope, acceptance condition, or test boundary. Ask for the missing fact that most reduces the ambiguity.
- A request such as “按你的想法做”, “全程按你的方案”, or another delegation to choose the approach does not waive clarification. Still ask what concrete content, scope, or outcome the user wants unless the user explicitly says not to ask questions, such as “不要问我”.
- If the user explicitly says not to ask questions, proceed with the smallest conservative scope, record the assumptions that materially affect the result, and avoid expanding the task beyond those assumptions.

### 12. Sub-agent reviews must cover behavior and Skill compliance

When a sub-agent performs a post-change review, including regression, impact, or dependency inspection, its review must include both of the following; completing only one is insufficient:

1. Review the complete code change and affected call paths for functional correctness, regressions, exception handling, concurrency, lifecycle, performance, security, compatibility, and missing tests.
2. Independently audit every changed file against all applicable constraints in this Skill. At minimum, check the highest-priority hard constraints, static value constant admission, numeric literal spelling, declaration imports and package-qualified references, interface method naming, Kotlin-native APIs and extension/property/direct-lambda rules, Simplified-Chinese comments and Javadoc/KDoc, loader/mappings/version/side/thread/lifecycle constraints, caller-impact tracing, verification scope, and the client-testing boundary.

The sub-agent output must separate functional findings from convention findings. Every convention finding must include the file path, line number, and the applicable `SKILL.md` section or rule. If no convention issue is found, say explicitly that the Skill-compliance review passed. Existing project style does not waive a Skill constraint, and the primary agent must inspect the sub-agent report before closing the task.

## Blockbench MCP Modeling And UV-First Texturing

For Blockbench modeling tasks, prioritize the available Blockbench MCP for operations it actually supports. Before calling it, inspect the exposed tools, descriptions, and schemas; never invent tool names, arguments, or capabilities. Follow [references/blockbench-modeling.md](references/blockbench-modeling.md) for the modeling, UV, painting, and verification workflow. If MCP is unavailable or lacks a required operation, report that limitation and use only an available, authorized alternative; the UV-first requirement still applies.

UV unwrapping is mandatory. Establish the geometry and unwrap its faces into a usable UV layout before painting the texture, then use that actual layout or its UV template to draw the corresponding surface details. Never paint a palette or swatch image first and then move, stack, or collapse UVs onto color patches as a substitute for unwrapping and UV-guided painting. A color palette may guide color selection, but must not replace the model-specific texture. Preserve a valid existing unwrap when editing a model; unwrap new or changed faces and update affected texture regions together. This is a hard constraint for analysis, implementation, generated assets/examples, and verification, not an optional art-style preference.

Display transforms must use the default block preset for blocks and the weapon preset for weapons unless the user explicitly requests a different presentation. This includes GUI, first-person, and other display contexts. When the user requests a particular display change, keep the appropriate preset as the baseline and override only the requested settings; preserve existing user-specified overrides outside that scope. Verify the actual preset identity and values in the current Blockbench environment instead of guessing preset names, IDs, rotations, translations, or scales. Follow the display-preset checks in [references/blockbench-modeling.md](references/blockbench-modeling.md).

## IDEA MCP Development And Debugging

Treat IDEA MCP as an existing external IDE bridge. Never implement, recreate, or install an IDEA MCP server, connector, or substitute as part of Mod work. Before using it, inspect the tools actually exposed in the current session and their descriptions and schemas. A project configuration or documentation may help identify an existing connection, but does not make an unavailable tool callable. Never guess a tool name, schema, or capability. For Java/Gradle Mod work, use only exposed IDEA MCP operations that are documented for project inspection, building, logs, run configurations, or debugging; read [references/idea-mcp.md](references/idea-mcp.md) first. Preserve the system-Gradle rule below for Gradle task execution and never invoke a Gradle Wrapper entry point. IDEA MCP is for IDE development and debugger operations; Minecraft MCP is for game state, screenshots, and in-game actions. Neither bridge substitutes for the other's role.

## Shared Minecraft MCP Control Ownership

When several agents share one Minecraft client, acquire exclusive task-level control once before the first write action and pass the current token at the top level of every write call; read-only calls need no token. The server provides FIFO queueing. Keep the same lease during observation, Laya inference, and agent reasoning; default MCP configuration has no idle expiry, and the task owner explicitly releases in `finally` on completion, failure, cancellation, or handoff. MCP-session, WebSocket, or Mod disconnects clear ownership and held inputs. A Mod that supports this protocol must show the current owning `agentName` and the latest agent request/Laya status at the top-left. Follow [references/minecraft-mcp-control.md](references/minecraft-mcp-control.md); use only the exposed service protocol and never invent additional operations or fields.

## End-To-End Minecraft Agent Workflows

For tasks that build or operate an integrated Minecraft MCP agent loop, including installation, client observation, local multi-step Laya control, and gameplay verification, follow [references/minecraft-agent-loop.md](references/minecraft-agent-loop.md). The current Codex task conversation is the high-level planner/chat; local Laya replaces JEV as the low-level controller and should make most repeated fast decisions from fresh state inside one bounded MCP session. Do not create separate Astra/JEV clients or call another model API for each primitive action. Treat the current fixed `candidateActions` schema as a task-level permitted action vocabulary rather than a step-by-step script; report its limitation honestly if it cannot cover the task. Keep the task lease through both local control and agent reasoning, and use ordinary goals and permitted actions rather than a game-specific completion macro. This reference defines architecture responsibilities and acceptance evidence; it does not establish that any component is present or working. For client screenshots, render targets, FBOs, and RenderDoc scope, also read [references/minecraft-smoke.md](references/minecraft-smoke.md). Report each acceptance item as verified, unavailable, or still pending from actual evidence.

## Working Process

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

## Shader And Render Work

This skill also covers shader, framebuffer, render-pass, and RenderEntity workflows in Minecraft-adjacent JVM projects.

### OpenGL and Iris compatibility

Do not hard-code GLSL `150`, `330`, or another shader version as a universal Minecraft baseline. Verify the OpenGL context version that the target Minecraft version and its active render backend actually request or guarantee, then choose a GLSL `#version` supported by that context. The declared GLSL version and every required shader or host-side OpenGL feature must not exceed that verified ceiling, even when the development GPU exposes a newer OpenGL version. If the target ceiling is unclear, inspect the exact game, loader, backend, and context-creation sources before selecting the shader version.

For Minecraft `26.3`, apply the backend and Iris notes in [references/minecraft-26.3.md](references/minecraft-26.3.md); RenderPearl or the presence of a Vulkan backend does not raise the OpenGL backend's guaranteed ceiling.

Perform a quick Iris impact check for every shader or render-path change. Require explicit Iris compatibility design and validation when any of these is true:

1. The user requests Iris compatibility and inspection proves the existing implementation or project framework does not already provide it.
2. The task creates a shader API or shader framework.
3. The task creates a RenderType-like rendering mode, render layer, pass type, or equivalent pipeline abstraction.

Reuse an existing Iris-compatible project path when one exists; do not add a parallel integration layer merely because the new code has a different name. Read [references/shader-compatibility.md](references/shader-compatibility.md) before implementing any triggered case.

For rendering-heavy tasks:

- Prefer deterministic offscreen regression tests around the lowest standalone OpenGL boundary.
- Add narrow Minecraft smoke checks for lifecycle, resource reload, render-hook integration, and required Iris compatibility states.
- Emit machine-readable artifacts such as metadata, manifests, metrics, actual images, and diffs when visual output matters.

Use the bundled templates and references in this skill directory when the target project needs shader capture, baseline comparison, or smoke-test scaffolding.

## Implementation Notes

- Keep client-only code out of common or dedicated-server paths.
- Match the project's existing registration style instead of mixing patterns from other loaders or versions.
- When source names differ from online examples, trust the local mapped dependency actually used by the project.
- If version evidence is inconsistent, stop and resolve the mismatch before coding.
