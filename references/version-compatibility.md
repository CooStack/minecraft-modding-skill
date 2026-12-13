# Version Compatibility And Mixin Safety

Read this reference before upgrading, downgrading, backporting, changing mappings, supporting multiple Minecraft versions, or adding/modifying Mixins. Recheck existing Mixins when a changed game, loader, API, mapping, or optional-mod artifact can affect their targets. These are mandatory constraints for analysis, implementation, generated examples/templates, and verification, not optional migration advice.

## Baseline And Authorization

1. Inspect the project's build files, properties/version catalogs, dependency constraints/locks, resolved artifacts, mod metadata, source sets, and existing implementation. Record exact Minecraft, loader, loader API, mapping namespace/artifact/overlays, build-plugin, build-tool, Java, and relevant mod dependency versions. For Fabric, record Fabric Loader, Fabric API, and Loom separately; none substitutes for another.
2. Separate the current source baseline from the user-authorized destination. For ordinary development, the current baseline remains fixed. For a migration, confirm the exact target game release and affected modules/platforms; do not silently interpret "upgrade" as "latest", choose a snapshot, switch loaders, or add multi-version support.
3. Verify target artifact availability and toolchain compatibility from the exact artifacts, upstream metadata/source, and version-specific official documentation. Do not infer compatibility from a nearby release, a permissive metadata range, a filename, or an example that builds elsewhere.
4. Do not independently upgrade or downgrade Minecraft, Fabric Loader, Fabric API, mappings, Gradle, Loom, Java, or other key dependencies. Explain any required companion changes, their evidence, and their impact, and obtain user confirmation unless those changes are already explicitly authorized. A toolchain mismatch is a blocker to resolve, not permission to edit versions or invoke a Gradle Wrapper.
5. Reuse existing compatible dependencies, helpers, events, extension points, and registration patterns. Do not introduce a new compatibility library, loader, or architecture just because an old example uses it.

## API lookup

从技能目录运行 `python -X utf8 scripts/mc_migrate.py '旧 API'`。仅对照原版 Java 1.21.1 Mojmap 与 26.4，使用两版 Atlas 和行为卡的同摘要索引。加载器接口与 Yarn 映射另查[框架指南](frameworks/index.md)。

| 想查什么 | 参数示例 |
|---|---|
| 类、字段、方法、构造器 | `ResourceLocation`、`Inventory.selected`、`Item#use`、`'ItemStack#ItemStack(ItemLike)'` |
| 粘贴一个调用 | `'ResourceLocation.parse("demo:wand")'` 或 `'key.location()' --owner ResourceKey` |
| 选定重载 | `'Registry#get(ResourceKey<T>)'`，括号内使用索引显示的类型。点号调用只按实参数量筛选 |
| 按旧类排查 | `net.minecraft.world.level.Level --changes`，跳过签名相同的方法和只知道同名的字段。用 `--offset`、`--limit` 翻页 |
| 供脚本读取 | `--json` 输出两版摘要、源码相对路径、行号、声明、侧别和截断状态 |

`#` 默认选方法，字段和方法同名时用 `Level.isClientSide` 查字段、`Level#isClientSide()` 查方法。短名冲突时指定全限定类名。调用示例中的新变量需由项目提供，参数表达式内部不会递归改写。签名比较忽略参数名、参数修饰与 `@Override`，完整声明可在 JSON 中查看。字段只收录名称与位置。按类排查以旧版直接声明为范围，不枚举纯新增成员或自动展开继承树。

优先核对返回类型、默认值、线程和生命周期。若旧类全名未命中且新版只有一个同名类型，查询会列出疑似移包的线索。多个候选、疑似移包、语法恢复和未命中的条目需继续查目标源码或字节码。比如 `LivingEntityRenderer#render` 需要分开处理状态提取与提交。用 `python -X utf8 scripts/mc_explain.py --version 26.4 'LivingEntityRenderer#submit' --mode flow` 追查具体调用。不要用静态配对证明运行时等价或直接批量替换项目代码。

## Migration Procedure

Before editing, trace affected callers and existing behavior under SKILL.md section 10. Give a concise impact summary covering the actual affected features, contracts, compatibility boundaries, and permitted verification scope.

1. Build a focused difference list between source and target: changed symbols/signatures, access and inheritance, lifecycle and call order, logical side/threading, registration/data generation, rendering, resources, persistence/codecs, and networking only where the mod uses them. Minecraft `26.x` requires exact-release reinspection of API, mappings, and internals; neither an older major release nor a neighboring `26.x` release is an authoritative template.
2. Verify each replacement class/method/field against the target's mapped source or bytecode. Record the owner, namespace, signature, and relevant behavioral contract. Translate mapping names using the actual mapping artifacts; a rename does not prove unchanged semantics, and compiling code does not prove preserved ordering or ownership.
3. Adapt the existing owner or extension point with the smallest changes that preserve behavior. Review changes to access wideners/transformers, Mixins, refmaps or other remapping outputs where the exact toolchain uses them, entrypoints, mixin plugins, resources, and mod dependency metadata together. Do not blindly copy legacy settings into a toolchain that does not use them.
4. For upgrades, check removed or replaced APIs and new lifecycle/data/render contracts. For downgrades, check missing APIs/features and target language/bytecode/toolchain limits. Do not reference a newer symbol on an older target merely because the call is behind a runtime version condition; verify class loading/linkage and source-set or artifact isolation as needed.
5. If the target has no equivalent, explain whether the alternatives preserve behavior, require a compatibility implementation, change a public/data/network contract, or omit a feature. Follow the existing confirmation gates before changing contracts or removing behavior; never silently degrade to a no-op.
6. Preserve saved and network data formats where possible. Do not claim world/save downgrades are safe from code compilation. If the task needs save conversion or runtime migration checks, disclose irreversible/data-loss risks and use separate test-world copies within the authorized scope, never an existing user world by default.
7. For explicitly requested multi-version support, keep version-specific symbols behind verified module/source-set/artifact boundaries and reuse only genuinely compatible behavior. Verify every claimed combination separately; do not introduce this structure for a single-target migration.
8. Keep unrelated versions and behaviors unchanged. Align metadata with the verified destination, but do not widen Minecraft/loader/API support ranges as a substitute for testing.

## Mixin Checklist

### Before Editing

- Search for a compatible event, public API, access mechanism, or established project hook first. Explain why an injection is needed when those paths cannot satisfy the request.
- Inspect the exact target under the current/authorized target mappings and loader transformations. Confirm the owning class, target method name, full JVM descriptor including return type, overload, static/instance form, and handler signature. Include constructor targets, shadows, accessors, and invokers where used. Java/Kotlin source-call compatibility is not sufficient evidence.
- Inspect source and, where exact placement or locals matter, bytecode around the injection point. Check the invoked owner/name/descriptor, field access, slice, ordinal, shift, return paths, expected match count, and cancellation behavior as applicable. Do not reuse an ordinal solely because it worked on the source version.
- For local capture, verify the variables' types, slot/lifetime, initialization, and values at the exact injection point. Do not guess a handler's local parameters from old source order or names. If capture is fragile, choose a verified less-coupled hook when possible.
- Trace call order, side, thread, lifecycle, reentrancy, and ownership. Confirm the injection still runs before/after the intended operation and does not duplicate vanilla or existing mod callbacks.
- Check other project Mixins and relevant supported mod integrations for overlapping targets, cancellation, redirection, and ordering. Minimize replaced behavior and shared target state; do not claim conflict-free compatibility without evidence.

### Implementation Boundaries

- Choose the narrowest stable injection that satisfies the behavior using the project's available Mixin capabilities. No annotation type is universally safe; judge coupling to the actual target and other supported mods.
- Avoid unnecessary `@Overwrite`, whole-method replacement, unconditional cancellation, broad redirection, and priority escalation. If a replacement is genuinely required, explain why a smaller hook is insufficient and trace the lost vanilla and integration behavior before editing.
- Keep selectors precise and validate expected matches. Do not suppress a broken required injection with broad `try/catch`, Kotlin `runCatching`, empty fallback handlers, relaxed required counts such as `require = 0`, removal of the Mixin, or blanket disabling of its config.
- Optional targets may use presence/version/side gates only when the integration is genuinely optional and the exact loading mechanism is verified. Absence of an optional mod is different from a present supported mod whose injection fails. Never catch or ignore the latter as if the mod were absent.
- Keep Mixin settings, remapping flags, handler signatures, and any companion accessor/duck interfaces consistent with the exact target and existing skill conventions. Do not copy another mapping namespace into descriptors.

### After Editing

1. Inspect mod metadata links to Mixin configs, config package/class names, common/client/server lists, plugins, required flags, compatibility settings, access files, and remapping outputs where applicable. Confirm modified classes are actually included in the built artifact.
2. Run the narrow permitted compilation/build and available automated target-matching or bytecode checks for the affected artifact. Verify selectors and expected match counts; do not equate annotation processing or compilation success with runtime application.
3. Inspect logs from the actual changed artifact and exact tested version/mod combination. Check the root cause of target/descriptor mismatches, invalid injection, local-capture errors, missing classes/members, and remapping failures. Distinguish existing/stale logs from evidence for this change; do not infer success merely because an error string is absent.
4. Verify the affected behavior and preserved vanilla/integration paths, including relevant logical sides and optional-mod present/absent states within the supported scope. Runtime checks must obey SKILL.md Verification Scope: without explicit client-test delegation, ask the user to run the client and provide fresh logs/results. Never launch or control it indirectly.
5. Report static target/configuration checks separately from runtime injection and behavioral results. When fresh logs, matching tooling, target artifacts, or a supported mod combination are unavailable, mark those checks as unverified and state the required evidence.

## Completion Evidence

The migration/Mixin summary must identify the source and target version combinations, authorized dependency changes, verified replacement symbols/targets, affected contracts, checks performed, and missing runtime or compatibility evidence. A successful build alone must never be reported as complete runtime or multi-mod compatibility.
