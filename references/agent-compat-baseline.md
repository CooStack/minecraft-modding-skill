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

For Minecraft `26.3`, read [references/minecraft-26.3.md](minecraft-26.3.md) before changing build tooling, render hooks, display/entity submission, or OpenGL shaders. This release changes the Java/toolchain and renderer baselines; do not carry 1.21.x assumptions forward. These notes do not authorize dependency changes; verify their applicability to the project's exact artifacts.

Preferred evidence order:

1. User project dependencies and Gradle configuration
2. Resolved dependency jars in the local cache or project environment
3. The exact target mod jar or source attached to the dependency
4. Official docs or upstream source for the exact version
5. Upstream repository source pinned to the exact tag or commit; a different version or moving branch may help locate evidence but cannot prove target-version compatibility

If necessary, inspect the target Minecraft jar or build a lightweight knowledge base for the Minecraft game jar to avoid incorrect symbol guesses.

#### Fabric 运行端边界

新增渲染器、模型、键位、着色器或修改公共入口、注册与客户端依赖时，按[运行端检查](build-evidence.md#运行端检查)选择与工程匹配的客户端包或源集，追踪公共初始化和宿主延迟回调。分别报告目录组织、无客户端类路径检查与专用服务端加载证据；不能用目录名、导入或打包成功判定运行端安全。

#### Upgrade and downgrade compatibility

Before any version upgrade, downgrade, backport, mapping migration, or multi-version compatibility work, read [references/version-compatibility.md](version-compatibility.md). Record the source baseline, user-authorized target, affected modules, and dependency/toolchain compatibility evidence before edits. A requested Minecraft version change authorizes that target, not arbitrary loader, API, mapping, Gradle, or other dependency changes; explain required companion changes and obtain confirmation before applying them. Keep unrelated versions fixed.

Preserve requested behavior and public, saved-data, resource, and network contracts unless a change is explicitly approved. When the target lacks an equivalent API or dependency, present the concrete limitation, alternatives, and impact before changing the contract or dropping functionality. A downgrade is not an inverse text replacement of an upgrade. Do not claim compatibility from compilation alone or widen published supported-version ranges beyond evidence.

#### Mixin safety gate

Before adding or modifying a Mixin, and when a version/mapping/dependency change affects an existing Mixin, read the Mixin checklist in [references/version-compatibility.md](version-compatibility.md). Verify the exact target class, method name and JVM descriptor, handler signature, injection point, local-variable capture, invocation order, and expected match count against the target's mapped source or bytecode.

Prefer an existing compatible event/API or project extension point. If a Mixin is necessary, choose the stable, smallest-impact injection supported by the verified target and existing dependencies; preserve vanilla behavior and minimize conflicts with other mods. Do not unnecessarily overwrite vanilla methods or replace their behavior wholesale.

Never hide Mixin injection failures with unsupported exception handling, `runCatching`, silent fallbacks, or weakened match requirements. Optional-mod gates must reflect a verified optional dependency, not conceal a broken required injection. After editing, inspect Mixin configuration, target matches, packaging/remapping where applicable, and relevant runtime logs. Compilation is not proof of injection success; runtime evidence must come from explicitly delegated testing or user-provided logs under Verification Scope, and missing evidence must be reported as unverified.
