# Minecraft 1.21.1 Mojang Source Knowledge Base

Generated: `2026-05-10T09:09:25.154179+00:00`

This module indexes the full local Minecraft 1.21.1 Java source archive resolved by the CooParticlesAPI workspace. The primary namespace is Mojang/named. Yarn names are not the source of truth for this KB; the Loom `intermediary` namespace is available through the local `mappings.tiny` path when a bridge is needed.

## Coverage

- Java source files: `5364`
- Indexed classes/files: `5364`
- Indexed methods/constructors: `44392`
- Indexed fields: `28859`
- Packages: `347`
- Sides: `{"client": 1292, "shared": 3792, "server": 280}`

## Provenance

- Source zip: `D:\java\mods\CooParticlesAPI-MultiPlatform\.gradle-user-home\caches\neoformruntime\intermediate_results\patch_7acf05113ecb034282a3e49bd9d443f92a4da716_output.zip`
- Source zip SHA-256: `0348da537d0b9e611ee6d438a77b55d68ad5589cde002275beb01f75212c2415`
- Mappings:
  - `loom_tiny`: `D:\java\mods\CooParticlesAPI-MultiPlatform\.gradle-user-home\caches\fabric-loom\1.21.1\loom.mappings.1_21_1.layered+hash.2198-v2\mappings.tiny`
  - `loom_base_tiny`: `D:\java\mods\CooParticlesAPI-MultiPlatform\.gradle-user-home\caches\fabric-loom\1.21.1\loom.mappings.1_21_1.layered+hash.2198-v2\mappings-base.tiny`
  - `mojang_client_txt`: `D:\java\mods\CooParticlesAPI-MultiPlatform\.gradle-user-home\caches\fabric-loom\1.21.1\layered\working_dir\layered_hash_2198\mojang\client.txt`
  - `mojang_server_txt`: `D:\java\mods\CooParticlesAPI-MultiPlatform\.gradle-user-home\caches\fabric-loom\1.21.1\layered\working_dir\layered_hash_2198\mojang\server.txt`
  - `neoform_tsrg`: `D:\java\mods\CooParticlesAPI-MultiPlatform\.gradle-user-home\caches\neoformruntime\intermediate_results\mergeMappings_37703447528b13186a4fcd0b3da8be2a56f0121f_output.tsrg`

## Query Chain

Default reading order for AI work:

1. Read `project-structure.md` for the static Minecraft package/system map and common vanilla design patterns.
2. Read `mod-development-flow.md` for the Mojmap mod development workflow derived from vanilla structure.
3. Use `systems.md` for package volume and system counts when choosing an impact area.
4. Use `scripts/mc1211_query.py` only when exact vanilla symbols, source excerpts, or mapping bridges are needed.

Precision query examples:

```powershell
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py stats
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py search RenderType
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py class net.minecraft.world.entity.Entity --members 40
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py source net.minecraft.client.renderer.LevelRenderer --grep renderLevel
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py text "SynchedEntityData"
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py route rendering
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py map net.minecraft.world.entity.Entity
```

## Use Rules For Agents

1. Confirm the target project uses Minecraft `1.21.1` and Mojang/named mappings before trusting this KB.
2. Start with the static docs (`project-structure.md`, then `mod-development-flow.md`) instead of immediately running scripts.
3. Use `stats`, `route`, `search`, `package`, `class`, or `source` only after the subsystem and side boundary are understood.
4. Use `source --grep` or `text` before changing behavior that depends on exact vanilla internals; do not guess vanilla signatures from memory.
5. Treat client packages (`net.minecraft.client`, `com.mojang.blaze3d`) as client-only unless the local project already isolates them behind a client source set or loader hook.
6. For Fabric/NeoForge mixed projects, prefer Mojang names from this KB and then verify loader-specific hooks in the target workspace.
7. Do not copy large chunks of Minecraft source into answers or project docs; use the local query chain to inspect it.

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
