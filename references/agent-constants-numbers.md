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

