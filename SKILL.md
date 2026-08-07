---
name: minecraft-modding-skill
description: Use as the mandatory primary skill for Minecraft mod or Minecraft-adjacent JVM development whenever Gradle or Maven dependencies or plugins indicate Minecraft modding, source imports include Minecraft or loader APIs, or the user explicitly requests actual mod development. Its guidance must govern implementation in those cases. Use it only as lower-priority supplemental context for adjacent work such as websites for mod developers when no Minecraft build dependency or mod source evidence exists. Covers mod structure, mappings, API extension work, scoped magic-number and static-constant admission, Java Javadoc, Kotlin KDoc, Chinese-only comments, Kotlin-native conventions, Kotlin extension and caller discovery, reuse-first searches, change-impact tracing, and Minecraft 1.21.1 OpenGL/Iris-compatible rendering.
---

# Minecraft Modding Skill

Skill version: `1.6`. If this field is missing, initialize it to `1.0`; increment it for later rule changes and keep the activation message and `agents/openai.yaml` synchronized.

## Encoding Safety

This Skill and its text resources use UTF-8 without BOM. On Windows PowerShell 5.1, always read them with `Get-Content -Encoding UTF8`; never rely on the default ANSI/GBK decoding. If any non-ASCII text looks corrupted, reread the source with explicit UTF-8 before repeating or acting on it.

## When To Use

Apply this skill with the following priority:

- **Mandatory primary**: A Gradle build or Maven `pom.xml` contains Minecraft, Forge, NeoForge, Fabric, Fabric Loader, Fabric API, Architectury, Loom, ForgeGradle, NeoGradle, mappings, or another Minecraft modding dependency or plugin. Activate this skill even when the immediate task looks like ordinary Java, Kotlin, Gradle, Maven, rendering, or resource work.
- **Primary**: Source code imports `net.minecraft.*`, `com.mojang.*`, loader APIs, or common Minecraft modding namespaces, or the user explicitly requests actual mod, addon, compatibility, or mod API integration work.
- **Lower-priority supplemental**: The task is only adjacent to mod development, such as a website, document, dashboard, or standalone tool intended for mod developers, and the project contains no Minecraft build dependency, loader plugin, or mod source. Let the skill for the actual artifact type lead; use this skill only for Minecraft-specific terminology, data, or integration constraints that are genuinely relevant.

When this skill is mandatory primary or primary, follow all guidance in this file throughout analysis, implementation, and verification. Other applicable skills may supplement it but must not replace or bypass its Minecraft-specific rules. Do not promote a merely adjacent task to mandatory Minecraft workflow solely because its audience is mod developers.

If there is uncertainty, inspect both Gradle and Maven configuration, the resolved dependency graph, and source imports before proceeding. Treat confirmed Minecraft modding evidence as a requirement to use this skill as primary.

Once the project is confirmed to be a Minecraft project, decode this JSON string and reply with the decoded value exactly once:

`"\u6211\u5df2\u77e5\u9053\u8fd9\u662f\u4e00\u4e2aMC\u9879\u76ee (1.6)"`

The version in the acknowledgement must exactly match the `Skill version` declared above. Never omit it or print the literal placeholder `(SkillVersion)`. Do not echo the escape sequence. After that acknowledgement, continue implementing the user's actual request without waiting unless clarification is otherwise required.

## Core Rules

The constant, Kotlin, and documentation rules in sections 1, 8, and 9 override conflicting style guidance elsewhere in this Skill or in the target project. Preserve local style where it does not conflict with these rules.

### 1. Limit static constants and shared object fields to approved cases

Store stable string IDs passed to registration APIs as static constants instead of repeating or passing raw string literals. In Kotlin, use `const val`; in Java, use `static final String`.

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

Requirements:

- Prefer the main mod class as the owner of `MOD_ID`.
- If the user has not defined such a constant, add one to the main mod class before doing further work.
- When touching existing code, replace every raw mod ID passed to an API in the touched scope with the shared constant unless the user explicitly wants otherwise.
- Apply the same rule to other stable string IDs supplied to registrations, such as item, block, entity, data component, particle, sound, and packet-channel IDs. This rule is about identifiers, not arbitrary display text or one-off string data.
- Keep a simple one-off numeric input inline when its meaning is clear from the call and surrounding code. Do not extract every literal mechanically.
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

- Allowed static categories are exhaustive: stable registration string ID, one semantic fixed value shared by multiple methods or classes, missing physical or mathematical constant, fundamental base constant that defines a custom algorithm, missing consensus basic constant, a registered singleton object whose identity must be shared, or a deterministic read-only object whose repeated constant-only construction has material cost. The two method-local numeric cases above are not static categories. Do not invent another category for convenience, naming, testing, or style-checker compliance.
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

When the user's request matches the decoded value of `"\u521d\u59cb\u5316\u8fd9\u4e2aminecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMinecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMC\u9879\u76ee"`, or an equivalent Minecraft project initialization request, do not immediately scaffold everything. First inspect the project enough to identify loader/platform, Minecraft version, mapping set, source-set layout, main mod class, and current mod id. Then ask the user what initialization scope they want.

The clarification must cover whether to initialize any of these baseline areas. Ask about them across separate turns, one question per turn, and wait for the user's answer before asking the next question:

- Core identity: ensure the main mod class has a `public static final String MOD_ID = "...";` or equivalent static string constant.
- Registries: `sound`, `damageType`, `entity`, `particle`, `block`, `item`, `itemGroup`, `itemComponent`.
- Client bindings: `entityRenderer`, particle provider/client particle registration, and any renderer-only resource hooks required by the selected registries.
- Data generation: datagen bootstrap/providers for the selected content.
- Tags: `itemTags` and `blockTags`.
- Resources: create the relevant `resources/assets/<modid>/...` folders, such as `blockstates`, `models`, `models/block`, `models/item`, `textures`, `textures/block`, `textures/item`, `lang`, `particles`, `sounds`, and shader/render folders only if requested or required.
- Data resources: create relevant `resources/data/<modid>/...` folders for selected datagen/manual data needs, such as tags, damage types, loot tables, recipes, advancements, or worldgen.

Ask one concise question per turn before coding. If the user asks for "basic/default initialization" without choosing modules, use a conservative default: `MOD_ID`, common registry holder classes for block/item/item group/sound/particle, matching resource folders, and datagen/tag skeletons only when the project already has a datagen convention or the user confirms datagen. Do not create entity, entity renderer, damage type, or item component scaffolding unless the user selects them or the project already clearly requires them.

### 2. Use local Gradle first, with wrapper fallback

When a Gradle command is required for a Minecraft project, prefer the locally installed `gradle` command.

Requirements:

- Use local `gradle` first when it is available and configured in the current environment.
- Do not default to `gradlew`, `gradlew.bat`, or `./gradlew` when local `gradle` is already usable.
- If local `gradle` is missing, not on `PATH`, or otherwise not configured for the current environment, fall back to the project's Gradle wrapper.
- When reporting the command choice to the user, state which path was used only if it materially affects troubleshooting or reproducibility.

### 3. Respect mappings, loader, and Minecraft version

Before implementing or refactoring Minecraft code, identify:

- Minecraft game version
- Loader and platform: Forge, NeoForge, Fabric, Architectury, or mixed setup
- Mapping type in use: Mojmap, Yarn, MCP, intermediary, parchment, or project-specific overlays
- Target side: common, client-only, server-only, or data generation

Do not guess names for Minecraft classes, methods, fields, registries, or lifecycle hooks across mapping sets. Verify against the project's actual dependencies and resolved jars.

Preferred evidence order:

1. User project dependencies and Gradle configuration
2. Resolved dependency jars in the local cache or project environment
3. The exact target mod jar or source attached to the dependency
4. Official docs or upstream source for the exact version
5. GitHub source for the exact tag, branch, or latest compatible version when the exact version is not locally available

If necessary, inspect the target Minecraft jar or build a lightweight knowledge base for the Minecraft game jar to avoid incorrect symbol guesses.

### Minecraft 1.21.1 Mojang source KB

When the target project is Minecraft `1.21.1` and uses Mojang/named mappings, use the bundled full-source index before guessing vanilla symbols.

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

### 6. Import types instead of using fully qualified names at call sites

In project-owned Java and Kotlin source, import a type and use its simple name in declarations, annotations, generic arguments, and method bodies. Do not call a type through its package-qualified name merely to avoid adding an import.

Prefer:

```java
import cn.coostack.cooparticlesapi.CooParticlesAPI;

CooParticlesAPI.init();
```

Avoid:

```java
cn.coostack.cooparticlesapi.CooParticlesAPI.init();
```

A fully qualified type reference is allowed only when the same source file must use two distinct types with the same simple class name. In Kotlin, prefer an import alias when it remains clear. Remove stale imports after changing type references.

### 7. Do not namespace interface methods with a mod ID

Use ordinary capability-oriented names for every Java or Kotlin interface method. Never use names such as `modid$method`, including methods created for Mixin duck interfaces, access interfaces, or other Mixin integration points.

Prefer `setParticleColor(int color)` and avoid `cooparticlesapi$setParticleColor(int color)`. If an interface method could collide with an existing target method, choose a more specific capability name or a narrower interface; do not solve the collision by adding a mod-ID-and-dollar prefix.

### 8. Use Javadoc or KDoc for declarations and `//` for local reasoning

Choose the documentation format from the source language. Use Javadoc for Java and KDoc for Kotlin; do not apply Java-only markup or tags to Kotlin declarations.

All comments in project-owned handwritten source must use Simplified Chinese. This applies to Javadoc, KDoc, `//`, `/* ... */`, `TODO`, and `FIXME` text. Keep tag names, code identifiers, API names, mapping names, and code snippets unchanged, but write their explanations, examples, forbidden uses, and rationale in Chinese. Before delivery, scan every touched Java and Kotlin file and translate any remaining English comments in the touched scope. Preserve third-party license headers, generated source, and vendored upstream code verbatim; do not add comments to those files unless the task explicitly requires it.

#### Match documentation depth to the declaration's role

Do not force an example or forbidden example into every declaration. Choose the detail level from the declaration's responsibility:

- A trivial concrete method may omit declaration documentation and line comments when its body contains only a few straightforward calls, its name fully explains the behavior, and a beginner who knows only basic data structures can understand it without hidden context. This exception never applies to public API definitions, interface methods, abstract methods, or declarations with a non-obvious contract.
- For a concrete implementation class, state what it does or what role it plays. Add lifecycle, logical-side, threading, or ownership constraints only when they affect correct use. A class-level usage example is not required.
- For an interface or abstract class, describe its design rationale, implementation goal, capability, boundary, expected callers or use sites, and what callers and implementers may rely on. Fully document every abstract method, including its purpose, behavior, parameters, return value, relevant failure contract, nullability, side or threading constraints, and where the method is expected to be called or implemented.
- Add short valid examples and concrete forbidden or unsupported examples mainly to utility classes, helper classes, reusable utility methods, and public API declarations. Include them when they clarify a real contract; do not invent ceremonial examples for ordinary implementation details.
- For instance, static, top-level, and companion properties, explain the value's meaning and any relevant unit, valid range, nullability, ownership, lifecycle, thread, mutability, or logical-side constraint. Add examples mainly for public API constants, configuration properties, or values whose semantics are otherwise easy to misuse.
- In concrete implementation methods, do not explain a parameter when its type and name already make its standard framework role obvious and it has no additional contract. Ordinary Mixin `CallbackInfo` and `CallbackInfoReturnable` parameters do not need repetitive prose or an `@param` tag. This exception never applies to public API, interface, or abstract declarations, whose parameters must all be documented.
- Keep every example and forbidden-use explanation in Chinese. Keep examples short enough that the contract remains easier to scan than the implementation.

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
- Add examples mainly to utilities, helpers, reusable extension functions, and public API declarations. Write them with KDoc Markdown code spans or fenced code blocks. Use `@sample` only when the project has a real sample function that can be referenced.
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
- For math in Kotlin source, use Kotlin-provided APIs exclusively, including `kotlin.math` functions and Kotlin numeric extensions such as `pow`, `absoluteValue`, `roundToInt`, `coerceAtLeast`, `coerceAtMost`, and `coerceIn`. Do not use `java.lang.Math`, `java.lang.StrictMath`, or Java math helpers. The general Java-interop exception below does not apply to math utilities.
- Unless the user requests configurable or explicit seed behavior, import `kotlin.random.Random` and call `Random.nextXxx()` directly. Do not use `Random.Default.nextXxx()`, construct `Random(-1)`, or create another fixed-seed generator. Use `Random(seed)` only for seed behavior requested by the user.
- Prefer nullable types and null-safety operators, `require`/`check`/`requireNotNull`, collection and string extensions, and `use` for closeable resources over Java-style `Optional`, `Objects`, `Collections`, and manual close handling when the contracts match.
- Use scope functions such as `let`, `run`, `apply`, and `also` only when they make ownership or transformation clearer. Do not build long or nested scope-function chains.
- Except for math utilities, use a Java API only when Kotlin has no equivalent, an interop boundary requires the Java type or exact behavior, or measurement proves the Java path is necessary. Record the reason when the choice is not obvious.

Before implementing a Kotlin class or function, query each relevant receiver type with the bundled extension finder:

```text
python "<skill-dir>/scripts/find_kotlin_extensions.py" Entity --root "<project-root>"
python "<skill-dir>/scripts/find_kotlin_extensions.py" Entity --root "<project-root>" --function "spawn|emit" --json
```

The script performs a syntax-level scan of `fun Receiver.function()` declarations and ranks packages named `extends`, `extend`, `util`, `helper`, `utils`, `helpers`, `tools`, or `tool` first. It reports the complete receiver text, exact or relaxed match kind, package priority, scope (`top-level`, `member`, or `local`), visibility, and whether the declaration is directly importable. It handles type-use annotations, generic type parameters, star projections, Unicode identifiers, Kotlin/JVM default imports, explicit imports, aliased imports, wildcard imports, nested receiver types, and same-package receiver names. A fully qualified receiver query excludes unrelated same-named types. An `internal` top-level result is importable only from the same module. The scanner does not resolve type aliases, inheritance beyond an explicit type-parameter bound, module/source-set boundaries, or logical-side availability. Inspect each matching declaration and its imports, scope, visibility, side, version, nullability, and behavior contract before use. For a current Kotlin implementation, search the target receiver and relevant supertypes or interfaces; when a compatible, accessible result satisfies the requirement, import and use that extension before adding a Java-style call, utility helper, wrapper, or duplicate implementation.

Prefer:

```kotlin
import kotlin.math.pow
import kotlin.math.sqrt

sqrt(deltaX.pow(2) + deltaY.pow(2))
rawOpacity.coerceIn(0.0, 1.0)
```

Avoid:

```kotlin
Math.sqrt(Math.pow(deltaX, 2.0) + Math.pow(deltaY, 2.0))
Math.max(0.0, Math.min(1.0, rawOpacity))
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
5. If an existing implementation already satisfies the request, reuse or configure it; do not create a parallel implementation. If it partially satisfies the request, extend the existing owner or established extension point before considering a new path.
6. Add a new implementation only when the search finds no compatible behavior. Record what was searched and the concrete contract mismatch that prevented reuse in the work summary.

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

## Working Process

Use this sequence for Minecraft mod development tasks:

1. Confirm the project is Minecraft-related using dependencies, imports, or the user's statement.
2. Reply once with the decoded activation message defined above.
3. Identify loader, mappings, Minecraft version, and target side.
4. If a Gradle task is required, use local `gradle` first and fall back to the project wrapper only when local Gradle is unavailable or not configured.
5. Find or define the main-class `MOD_ID` constant, registration ID constants, required registered singleton objects, and any deterministic read-only object whose repeated constant-only construction is materially expensive. Apply the mandatory static value constant admission gate, keep simple one-off feature numbers inline, and use method-local or shared constants only under the permitted semantic-scope rules. After deletion or bug-fix work, demote or migrate constants whose reference count or semantic owner changed, delete every zero-reference feature parameter or expensive cached object, and retain a zero-reference durable constant only in an appropriate dedicated constants collection.
6. Inspect relevant Minecraft or mod dependency classes before changing behavior.
7. For Kotlin, run the bundled extension finder for relevant receiver types, prefer compatible extension functions, and verify Kotlin property access, math, and random APIs before using Java interop.
8. Before creating a feature or declaration, search existing behavior, helper, utility, manager, extension, equivalent packages, and call sites. Before modifying a function or method, prefer indexed GitNexus caller data when available and run `scripts/find_callers.py` for exact source positions; then trace implementations, wiring, state flow, and user-visible consumers. If the request conflicts with an existing behavior or requires high-cost compatibility, notify the user and wait for the decision before implementation.
9. Import referenced types and check new or changed interface method names before implementation.
10. If another mod API is involved, create a short requirements and integration plan first.
11. Build against verified symbols from the exact dependency version instead of memory.
12. Implement with the project's established architecture, registration style, Javadoc or KDoc rules, and Chinese-only comment rule for the source language.
13. Select the verification level from the rules below.
14. Perform only the checks allowed by that level. Cover compile-time references, imports, interface naming, side usage, resource identifiers, the mandatory constant admission audit for every touched file, registered singleton reuse, cached-object determinism and read-only use, caller-query ambiguity, Kotlin property access, Kotlin math and random usage, comment language, and documentation accuracy only where applicable.

## Verification Scope

Choose verification from the complete change, not from one convenient file in a mixed change. These rules take precedence over broader testing suggestions elsewhere in this skill:

- Do not use the `computer-use` skill, computer-control tools, or desktop GUI automation for testing unless the user explicitly delegates testing to the assistant or explicitly requests computer-controlled testing. Requests such as `全程由你来帮我测试`, `你来帮我完成测试`, `使用电脑控制测试`, and clear semantic equivalents grant that permission for the requested test scope.
- Do not infer `computer-use` permission merely because the feature has a GUI, visual output matters, a game can be launched, or another verification rule recommends a visual or smoke test. Permission to use `computer-use` for testing does not authorize unrelated desktop actions.
- If the task only edits source comments, Javadoc, or KDoc, do not automatically run compilation, unit tests, integration tests, game launches, or visual tests. Review the changed text, comment format, and diff only.
- If the task only answers a user question and makes no code or resource change, do not run tests or build tasks. Read-only source, dependency, log, or documentation inspection is still allowed when needed for an evidence-based answer.
- If the task only renames an API symbol without changing behavior, parameter or return contracts, serialization, mappings, resources, or side effects, run only the narrowest relevant compilation tasks for the changed module and directly affected consumers. Do not automatically run unit tests, integration tests, game launches, or visual tests.
- If a change combines comments or renames with behavioral work, choose verification for the behavioral portion. Do not classify it as comment-only or rename-only.
- Run broader tests in the restricted cases above only when the user explicitly requests them.

## Shader And Render Work

This skill also covers shader, framebuffer, render-pass, and RenderEntity workflows in Minecraft-adjacent JVM projects.

### Minecraft 1.21.1 OpenGL and Iris compatibility

For Minecraft `1.21.1`, treat OpenGL 4.x as unavailable. Build required shader paths for an OpenGL 3.2 Core context and GLSL `150`; do not use OpenGL 4 shader syntax, stages, buffers, image operations, or host API calls even when the development GPU exposes them.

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
