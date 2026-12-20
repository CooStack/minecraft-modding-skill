### 从问题选择证据

先区分要找的是决策依据、具体实现还是可调用的接口。权衡方案时按[开发经验](experience/index.md)查前置条件、取舍与反例；具体实现沿下表回到来源；能否调用取决于本项目实际依赖。经验不能覆盖当前工程事实或扩大用户范围。

创作和同类问题归纳时，先按功能关系检索，再按实例名定位。分别追查适用的逻辑、模型、纹理、动作与[音效](sound-design.md)，不能拿其中一项的命中代替其余项。要把做法推广为类别规律，须对照来源独立、表面题材不同但具有相同约束的实现，并找一个不适用的边界。分支镜像、同一文件改名和不同版本的同一录音不算独立来源。单一参考可以决定用户指定的风格，不能证明行业通则。

把参考落到可检查的选择：记录来源和版本、观察到的关系、保留或拒绝的原因、它改变了本作哪项决定，以及怎样验证。代码查调用条件与结果，模型查枢轴、装配和遮挡，纹理查实际位图与面映射，动作查前后状态和事件，声音查事件变体、触发侧、起音、持续及停止。路径命中不是阅读，统计不是听辨，未取得原件或运行证据时明确缺口。若检索只返回同名样例，换成触发条件、状态变化、失败方式去查；证据仍不足就保留假设，不伪造共识。

先说清要判断的事，再选择能回答它的资料。知识库里的模型总结、专题和关键词是检索线索，不是用户需求、运行记录或 API 规范。以下入口互补，不必按目录通读。

| 要判断什么 | 最短路径 | 什么情况下继续查 |
|---|---|---|
| 特效应该怎样呈现 | [从目标到试作](vfx-review.md#判断目标与完成度) → 直接观察相关画面与变化 | 本地经验只答了接线或测试问题，不能当作视觉依据；缺什么就主动向外查什么，遵守参照限制。 |
| 音效如何体现动作或情绪 | [按效果设计](sound-design.md) → [跨社区素材和许可](sound-sources.md) → [复听验收](sound-review.md) | 原版和模组资料核对播放、变体与接入，不限定音色。按听觉特征向游戏、影视及录音社区取证。只修事件映射不触发创作。 |
| 当前工程能否这样调用 | 工程解析出的依赖、映射、源集 → 下方原版或框架声明 → 实际调用方 | 同名重载、补丁、可选依赖或线程不明时查目标实现和注册点。静态调用不保证事件已触发。 |
| 其他模组如何解决某一环节 | [社区检索](community/index.md)的 `route` → 同提交的 `calls` / `callers` → 条件与失败分支 | 无命中时拆成对象、动作、异常，改查 `mc_ideas.py` 的专题；回到实际目标快照重新定位，不能照搬专题行号。 |
| 某处画面如何形成 | [资源取证](community/index.md#asset-trace) → 实际引用与文件 → [造型和绘制](blockbench-modeling.md#minecraft-art-direction) | 区分资源存在、被选中、实际可见。缺少位图只能讨论结构，缺少运行证据不能声称游戏内效果。 |

示例：`机器 输出 堵塞` 可以命中气室的输出方法。专题与目标发行版可能不是同一提交。先看调用方何时尝试插入，再看失败时是否仍消耗输入。若只是修贴图，这条加工链与问题无关。判断依据已足够就停；若证据冲突，保留版本、提交、相关符号和未决差异，不用命中数量投票。

### Fabric, NeoForge, Datagen and Yarn lookup

For framework tasks on `1.21.1` or `26.4`, start at the [offline entry guide](frameworks/index.md). From the skill directory, pass the project's actual game version and loader to [mc_framework.py](../scripts/mc_framework.py). Use `route` for a task, then `show` for exact declarations. For generation read the [Datagen matrix](frameworks/datagen.md). For `1.21.1` Yarn use [yarn_docs.py](../scripts/yarn_docs.py) before consulting Mojmap cards. Examples:

```text
python -X utf8 scripts/mc_framework.py route 配方 -v 26.4 -l neoforge
python -X utf8 scripts/mc_framework.py show 'FabricDataGenerator$Pack#addProvider' -v 1.21.1 -l fabric
python -X utf8 scripts/yarn_docs.py 'ItemStack#split'
```

These pinned declaration snapshots are discovery aids, not dependency recommendations. Verify actual resolved versions, namespaces, source sets, event bus, logical side, registration timing and implementation before use. Do not infer API stability from public access, assume a missing declaration is absent from superclasses, or transfer Yarn names to 26.4.

### Minecraft Java source atlas

Confirm the exact game version, mappings and side. Start with the guide for the task; combine guides when a feature crosses boundaries:

- [World](atlas-guides/world.md): generate terrain and structures, modify chunks and blocks, or persist block entities and world data.
- [Content](atlas-guides/content.md): register items, manage stack components and inventory transfers, or implement recipes, loot and enchantments.
- [Entity](atlas-guides/entity.md): spawn mobs, choose Goals or Brain, navigate, synchronize state or handle player respawn and effects.
- [Render](atlas-guides/render.md): trace client models, GPU batches, particles, GUI, resource reloads and sound.
- [System](atlas-guides/system.md): handle packets and commands, schedule server work, generate data, select codecs or calculate transforms.

Then query offline class and method cards with [mc_explain.py](../scripts/mc_explain.py) from the skill directory. Use the target version (`26.4` or `1.21.1`) in both commands:

```text
python -X utf8 scripts/mc_explain.py --version 26.4 ItemStack
python -X utf8 scripts/mc_explain.py --version 26.4 "ItemStack#split"
```

Use the class card to identify the owner, then check the method signature and behavior. For broader context select the matching atlas and subsystem packs:

- Java `26.4` release: [26.4 source atlas](minecraft-26.4/atlas/index.md). Verify release provenance. Never substitute a snapshot, pre-release, release candidate or 26.3 build for the final release.
- Java `1.21.1`: [1.21.1 source atlas](minecraft-1.21.1/atlas/index.md). Prefer this atlas. Legacy source lookups require a matching local ZIP.

Use [scripts/mc_atlas.py](../scripts/mc_atlas.py) for targeted lookups. Run `python -X utf8 scripts/mc_atlas.py --help` from the skill directory for supported commands. Only inspect source when evidence is insufficient or when verifying an implementation. Verify declarations, descriptors and callers against the exact mapped dependency. The `26.4` decompilation has 36 files requiring syntax recovery and failure markers in `EnvironmentAttributeDebugRenderer` and `MonomorphicDelegateTemplate`; verify affected behavior against bytecode rather than trusting recovered code or stubs. Report coverage gaps; a missing hit does not prove absence. Never transfer symbols across versions without verification.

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

Run from the skill directory. Replace `<project-root>` with the project directory containing the matching cache. Manifest paths are relative to that directory. For a ZIP outside the project, pass `--source-zip "<archive>"` when building and again before `source` or `text`. The manifest keeps the checksum and omits the external path.

```powershell
python -X utf8 scripts/mc1211_query.py stats
python -X utf8 scripts/mc1211_query.py search RenderType
python -X utf8 scripts/mc1211_query.py class net.minecraft.world.entity.Entity --members 40
python -X utf8 scripts/mc1211_query.py --project-root "<project-root>" source net.minecraft.client.renderer.LevelRenderer --grep renderLevel
python -X utf8 scripts/mc1211_query.py --project-root "<project-root>" text "SynchedEntityData"
python -X utf8 scripts/mc1211_query.py route mob_ai
python -X utf8 scripts/mc1211_query.py --project-root "<project-root>" map net.minecraft.world.entity.Entity --members 20
```

Use this call chain for 1.21.1 Mojmap tasks:

1. Identify the target subsystem and side boundary from `project-structure.md`.
2. Choose the implementation shape from `mod-development-flow.md`.
3. Inspect the user's project conventions and loader split.
4. Use `search`, `member`, `class --members`, `source --grep`, or `text --package` only when exact vanilla names or implementation details are required.
5. If names must be bridged to Fabric intermediary, use `map`; do not treat Yarn names as authoritative in Mojmap work.

The generated KB indexes every Java source entry in the local NeoForm patched source zip (`5364` files when generated on 2026-05-10). It stores indexes and provenance, not a copied full Minecraft source tree. If cache paths or contents change within the project, rebuild the index with the actual project root.

```powershell
python -X utf8 scripts/mc1211_build_kb.py --project-root "<project-root>"
```

### 方案取舍

When design, diagnosis or implementation involves a real choice, use the [development experience guide](experience/index.md). Query `python -X utf8 scripts/mc_ideas.py "<user's description>" -v guide --limit 4`. For relevant implementation choices follow `snapshot` and `implementation` to the cited lines with `mc_community.py source`; expand `--details` only for additional anchors or callees. Check the actual branch and project contract before adapting it. Report missing evidence, not a guessed implementation. Split compound behavior into object, action, condition and exception queries as needed. A retrieved example is neither a new requirement nor a substitute for reasoning; a miss is not a reason to omit work.

### 精确查询

All Skill instructions, scripts, templates, generated resources and reviews MUST minimize irrelevant context for agents. Query the narrowest matching version, namespace, owner and member first. Never dump broad indexes, repeated expressions, boilerplate or raw JSON by default. Expand only missing evidence; preserve ambiguity, provenance, side, errors and truncation. Do not infer visibility, generics or execution order from erased descriptors or static excerpts. Use `--json` for machine consumers only (atlas: JSON Lines); use `--full` on framework/Yarn for exact descriptors and docs. Runtime copies must follow the same rules.

From the skill root, use `python -X utf8 scripts/mc_explain.py --version <version> <target>` (default compact; Mojmap `Class#method`, `Class --focus fragment`, `--mode flow` for static facts, `--mode source` for verified ZIP source, `--source <zip>` after relocation, `--mode full` for legacy cards). Page overloads with `--limit` / `--offset`. For Yarn 1.21.1+build.3 use `--mapping yarn` or `--mapping intermediary` for declarations, `$` for nested classes, `--descriptor` for overloads. Never substitute Mojmap source as Yarn. For Fabric entity registration use `python -X utf8 scripts/mc_explain.py --version 1.21.1 --mapping yarn --loader fabric --mode flow 实体注册`. Other tasks: `python -X utf8 scripts/mc_framework.py route <task> -v <version> -l <loader>` then `show` unresolved symbols only.

### 迁移查询

For vanilla 1.21.1 Mojmap → 26.4 API questions, start with `python -X utf8 scripts/mc_migrate.py 'ResourceKey#location'` or pass a call such as `'tag.getInt("hp")' --owner CompoundTag`. Give the target spelling, source locations and contract changes. Preserve overload ambiguity and missing evidence. See [migration lookup](version-compatibility.md#api-lookup) for class review and limitations.

### 社区与互操作

Choose evidence by [the question being decided](agent-lookup-guide.md#从问题选择证据). For textures, geometry and motion, follow the [asset trace](community/index.md#asset-trace) to distinguish a search result from a bound resource and from a visible result. A community example guides design; it does not impose its palette, topology, dependency or budget.

For feature design, addons, interoperability and asset style research, consult the [community source atlas](community/index.md) alongside the vanilla atlas, even when no mod is named. Sound timbre research follows [the target effect](sound-design.md) across audio communities without requiring vanilla or mod references. Check applicable game playback separately. Start implementation queries with `python -X utf8 scripts/mc_community.py route <behavior> -v <version>` or `card -m <id> -v <version>`. For a multi-step request, check each matched step separately. Use `members Owner` to inspect direct declarations and `explain Owner#method` for a compact summary. Trace conditions and calls with `flow Owner#method`, `calls Owner#method` and `callers method` in the same snapshot. For integrations, compare the importing project and host declarations with `links <host> -m <project>` and check `imports` independently. Inspect related models, texture slots, bone names and clips with `art <name> -m <project>` and `file`. These offline queries give syntax locations. Verify type, branch conditions and runtime dispatch in source. If the local archive is absent and network access is available, `source <path> --fetch` checks a single pinned text file against its digest. Use `-v head` for the pinned upstream default branch, not as evidence of an exact release. Keep community ports separate. Verify the matching loader, release, callers, and asset rights independently. Never use a conflicting or unverified snapshot as a dependency contract. Check trigger conditions, intermediate state, failure, cancellation and persistence before generalizing a result.

For GeckoLib research, pair the [library guide](community/geckolib/index.md) with [actual community uses](community/gecko-usage.md). Trace each relevant consumer from its resolved dependency to its code, controller lifecycle and resource binding. A similar JSON shape alone does not establish GeckoLib use. Keep rendering observations separate from authoritative gameplay state.
