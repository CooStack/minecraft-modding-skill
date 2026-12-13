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
- Java `1.21.1`: [1.21.1 source atlas](minecraft-1.21.1/atlas/index.md). Prefer this atlas: the source ZIP path in the legacy manifest is stale.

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

