### 5. Java and Kotlin file boundaries

- **Java**: keep one top-level type per source file. Private nested records, enums and implementation classes are allowed only when they serve the enclosing type alone. Put shared helpers and other independently used types in their own files. Enum documentation still applies.
- **Kotlin**: at most one public top-level class per `.kt` file. Count implicit `public` too, including `data class`, `enum class`, `sealed class`, `value class` and `annotation class`. Public nested and `inner` classes are allowed; neither counts toward the top-level limit. This limit does not count private or internal classes, top-level functions or extensions. Never reduce visibility to evade it.
- `class A { class Xxx }` is valid: `A.Xxx` is public and nested. `class A` followed by `data class B(val id: Int)` at file scope is invalid even without explicit `public`. Move `B` to its own file, not inside `A` merely to satisfy the rule.
- Apply these rules to handwritten code, templates, generated output and reviews. When splitting touched files, preserve package, visibility, type identity and callers. Check Kotlin file annotations, private file scope and JVM names first. If compliance would change a public contract, follow section 10 before editing.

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

### 7. Interface names and Mixin collisions

Use capability-oriented names such as `setParticleColor` for ordinary Java and Kotlin interfaces. Mod-ID prefixes or suffixes are forbidden there, even if a Mixin happens to call the interface.

Only when a Mixin adds a new method to an external target (vanilla or another mod) may the injected method and its matching interface declaration use a unique namespace such as `modid$setParticleColor` or `modid_setParticleColor` to avoid collisions. Prefer namespacing where independent mods could add the same signature. Check the actual JVM name, descriptor and callers. This does not authorize renaming existing overrides, shadows, target selectors or published contracts. Apply section 3 and the section 10 compatibility gate.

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
