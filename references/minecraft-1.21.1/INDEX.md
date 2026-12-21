# Minecraft 1.21.1 Mojang Source Knowledge Base

Generated: `2026-05-10T09:09:25.154179+00:00`

This index covers the project's complete Minecraft 1.21.1 Java source archive. Look up symbols in Mojang/named. For Yarn projects, match owners, members and descriptors through Loom's `intermediary` namespace using the local `mappings.tiny`.

## Coverage

- Java source files: `5364`
- Indexed classes/files: `5364`
- Indexed methods/constructors: `44392`
- Indexed fields: `28859`
- Packages: `347`
- Sides: `{"client": 1292, "shared": 3792, "server": 280}`

## Provenance

- Source zip: `.gradle-user-home/caches/neoformruntime/intermediate_results/patch_7acf05113ecb034282a3e49bd9d443f92a4da716_output.zip`
- Source zip SHA-256: `0348da537d0b9e611ee6d438a77b55d68ad5589cde002275beb01f75212c2415`
- Mappings:
  - `loom_tiny`: `.gradle-user-home/caches/fabric-loom/1.21.1/loom.mappings.1_21_1.layered+hash.2198-v2/mappings.tiny`
  - `loom_base_tiny`: `.gradle-user-home/caches/fabric-loom/1.21.1/loom.mappings.1_21_1.layered+hash.2198-v2/mappings-base.tiny`
  - `mojang_client_txt`: `.gradle-user-home/caches/fabric-loom/1.21.1/layered/working_dir/layered_hash_2198/mojang/client.txt`
  - `mojang_server_txt`: `.gradle-user-home/caches/fabric-loom/1.21.1/layered/working_dir/layered_hash_2198/mojang/server.txt`
  - `neoform_tsrg`: `.gradle-user-home/caches/neoformruntime/intermediate_results/mergeMappings_37703447528b13186a4fcd0b3da8be2a56f0121f_output.tsrg`

## Query Chain

Read `project-structure.md` for packages, systems and vanilla patterns, then `mod-development-flow.md` for the Mojmap workflow. Use `systems.md` for package sizes and system counts. Once the subsystem and side are clear, use `scripts/mc1211_query.py` for exact symbols, excerpts or mapping bridges.

Run from the skill directory. Replace `<project-root>` with the project directory containing the matching cache. Manifest paths are relative to that directory.

```powershell
python -X utf8 scripts/mc1211_query.py stats
python -X utf8 scripts/mc1211_query.py search RenderType
python -X utf8 scripts/mc1211_query.py class net.minecraft.world.entity.Entity --members 40
python -X utf8 scripts/mc1211_query.py --project-root "<project-root>" source net.minecraft.client.renderer.LevelRenderer --grep renderLevel
python -X utf8 scripts/mc1211_query.py --project-root "<project-root>" text "SynchedEntityData"
python -X utf8 scripts/mc1211_query.py route rendering
python -X utf8 scripts/mc1211_query.py --project-root "<project-root>" map net.minecraft.world.entity.Entity
```

## Use Rules For Agents

1. Confirm the target project uses Minecraft `1.21.1` and Mojang/named mappings before applying these names.
2. Locate the target with `stats`, `route`, `search`, or `package`; inspect it with `class` or `source`.
3. Before changing behavior that depends on vanilla internals, verify signatures and implementation with `source --grep` or `text`.
4. Treat client packages (`net.minecraft.client`, `com.mojang.blaze3d`) as client-only unless the local project already isolates them behind a client source set or loader hook.
5. For Fabric/NeoForge mixed projects, prefer Mojang names from this KB and then verify loader-specific hooks in the target workspace.
6. Do not copy large chunks of Minecraft source into answers or project docs; use the local query chain to inspect it.

## Topic Routes

- `entity`: `net.minecraft.world.entity`, `net.minecraft.world.entity.ai`, `net.minecraft.world.entity.player`
- `mob_ai`: `net.minecraft.world.entity.ai`, `net.minecraft.world.entity.ai.goal`, `net.minecraft.world.entity.ai.behavior`
- `rendering`: `net.minecraft.client.renderer`, `com.mojang.blaze3d`, `net.minecraft.client.model`
- `particle`: `net.minecraft.core.particles`, `net.minecraft.client.particle`
- `level_world`: `net.minecraft.world.level`, `net.minecraft.server.level`
- `block`: `net.minecraft.world.level.block`, `net.minecraft.world.item.context`
- `item`: `net.minecraft.world.item`, `net.minecraft.world.inventory`
- `registry`: `net.minecraft.core.registries`, `net.minecraft.core.Registry`, `net.minecraft.resources`
- `network`: `net.minecraft.network`, `net.minecraft.server.network`, `net.minecraft.client.multiplayer`
- `command`: `net.minecraft.commands`, `net.minecraft.server.commands`
- `data_component`: `net.minecraft.core.component`, `net.minecraft.world.item.component`
- `codec`: `net.minecraft.util`, `net.minecraft.resources`, `net.minecraft.world.level.storage`
- `sound`: `net.minecraft.sounds`, `net.minecraft.client.sounds`, `com.mojang.blaze3d.audio`
- `gui`: `net.minecraft.client.gui`, `net.minecraft.world.inventory`
- `server`: `net.minecraft.server`, `net.minecraft.server.level`, `net.minecraft.server.players`
- `client`: `net.minecraft.client`, `com.mojang.blaze3d`
- `resource_reload`: `net.minecraft.server.packs`, `net.minecraft.client.resources`, `net.minecraft.resources`
