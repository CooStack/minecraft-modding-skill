### 9. Use Kotlin-native syntax, APIs, and idioms

Apply the [Kotlin file boundary](agent-declarations-docs.md#5-java-and-kotlin-file-boundaries) to Kotlin code and templates. Prefer Kotlin-native APIs and matching extensions under the checks below.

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

#### Extension discovery and selection

Before implementing a Kotlin class or function, query each relevant receiver type with the bundled extension finder. Discovery is mandatory; a name match is not a reuse decision. Check the resolved overload, receiver, semantics, side, lifecycle, mutation and cost at the actual call frequency. Prefer existing extensions when equivalent. If an extension hides material work, extra allocation or side effects, use a suitable lower-cost Kotlin path instead and state the concrete difference. For example, avoid constructing a complete list on each tick to answer an existence query when a short-circuit lookup preserves the contract. Distinguish observed allocations from estimated cost; do not claim measured speedups without measurements. The Java interop and math restrictions above still apply.

```text
python "<skill-dir>/scripts/find_kotlin_extensions.py" Entity --root "<project-root>"
python "<skill-dir>/scripts/find_kotlin_extensions.py" Entity --root "<project-root>" --function "spawn|emit" --json
```

The script performs a syntax-level scan of `fun Receiver.function()` declarations and ranks packages named `extends`, `extend`, `util`, `helper`, `utils`, `helpers`, `tools`, or `tool` first. It reports the complete receiver text, exact or relaxed match kind, package priority, scope (`top-level`, `member`, or `local`), visibility, and whether the declaration is directly importable. It handles type-use annotations, generic type parameters, star projections, Unicode identifiers, Kotlin/JVM default imports, explicit imports, aliased imports, wildcard imports, nested receiver types, and same-package receiver names. A fully qualified receiver query excludes unrelated same-named types. An `internal` top-level result is importable only from the same module. The scanner does not resolve type aliases, inheritance beyond an explicit type-parameter bound, module/source-set boundaries, or logical-side availability. Inspect each matching declaration and its imports, scope, visibility, side, version, nullability, and behavior contract before use. For a current Kotlin implementation, search the target receiver and relevant supertypes or interfaces; when a compatible, accessible result passes the preceding selection checks, import and use that extension before adding a Java-style call, utility helper, wrapper, or duplicate implementation.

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
