# Minecraft 1.21.1 Project Structure

This is the default orientation document for Minecraft `1.21.1` Mojang/named work. Read this before running query scripts. The scripts are for exact symbols and source excerpts after this structure is understood.

## Big Picture

Minecraft is not arranged like a small public API. It is a game runtime split across shared gameplay code, dedicated-server code, client-only rendering/UI/audio code, data generation/serialization code, and network packets that bridge server authority to client presentation.

The most important rule for mod work is side discipline:

- Shared gameplay packages under `net.minecraft.world.*`, `net.minecraft.core.*`, `net.minecraft.resources.*`, `net.minecraft.nbt.*`, and most `net.minecraft.network.protocol.*` can usually be referenced from common code, subject to loader rules.
- Dedicated server packages under `net.minecraft.server.*` are server/runtime control code. Do not pull them into client-only renderer code unless the target class is deliberately shared by the project.
- Client packages under `net.minecraft.client.*`, `com.mojang.blaze3d.*`, and `com.mojang.realmsclient.*` are client-only. They must stay behind Fabric/NeoForge client source sets, client init hooks, or client-only mixins.
- Datafixer and generated-data packages are often shared but should rarely be copied as a pattern for mod runtime behavior.

## Coverage Snapshot

The local KB indexes the full NeoForm patched source zip for Minecraft `1.21.1`:

- Java source files/classes: `5364`
- Methods/constructors: `44392`
- Fields: `28859`
- Packages: `347`
- Side estimate: client `1292`, shared `3792`, server `280`

Largest areas by package count and class volume:

- Blocks and world state: `net.minecraft.world.level.block`, `net.minecraft.world.level`, `net.minecraft.world.level.block.entity`
- World generation: `net.minecraft.world.level.levelgen`, `net.minecraft.world.level.levelgen.feature`
- Entities and AI: `net.minecraft.world.entity`, `net.minecraft.world.entity.ai.*`, `net.minecraft.world.entity.monster`, `net.minecraft.world.entity.animal`
- Items and menus: `net.minecraft.world.item`, `net.minecraft.world.inventory`, `net.minecraft.world.item.crafting`
- Networking: `net.minecraft.network.protocol.game`, `net.minecraft.network.syncher`, `net.minecraft.network.chat`
- Client rendering: `net.minecraft.client.renderer.*`, `net.minecraft.client.model`, `net.minecraft.client.particle`, `com.mojang.blaze3d.*`
- Server commands/runtime: `net.minecraft.server`, `net.minecraft.server.level`, `net.minecraft.server.commands`, `net.minecraft.server.players`
- Registries/resources/codecs: `net.minecraft.core`, `net.minecraft.core.registries`, `net.minecraft.resources`, `com.mojang.serialization`, `net.minecraft.nbt`

## Root Package Map

### `net.minecraft.core`

Core coordinates, directions, holders, registries, and low-level collection utilities.

Typical mod relevance:

- `BlockPos`, `Direction`, `Vec3i`, `SectionPos`
- `Registry`, `Holder`, `HolderLookup`, `RegistryAccess`
- Registry bootstrap and lookup patterns

Development style:

- Vanilla usually passes `Holder`/`HolderLookup.Provider` when data can be registry-driven.
- Avoid hardcoded registry object assumptions when the vanilla path uses holders or resource keys.

### `net.minecraft.resources`

Resource identity and registry keys.

Typical mod relevance:

- `ResourceLocation`
- `ResourceKey`
- registry/resource identifier handling

Development style:

- Prefer explicit `ResourceLocation`/`ResourceKey` ownership instead of raw strings scattered through code.
- In mod code, build IDs from a shared `MOD_ID` constant.

### `net.minecraft.world.level`

World access, block access, chunk state, explosions, game rules, level interfaces, materials, dimensions, portals, and storage-adjacent world behavior.

Important subpackages:

- `block`: all block classes and block behavior patterns
- `block.entity`: block entity state/lifecycle
- `block.state`: block states and properties
- `chunk`: chunk internals
- `levelgen`: noise, features, structures, biomes, placement
- `material`: fluids/material push behavior
- `portal`: dimension transition and portal behavior
- `storage.loot`: loot tables, predicates, functions

Development style:

- Blocks are state-driven. Keep persistent per-position data in block entities, not block singletons.
- World-changing behavior should respect server authority. Client world paths are usually visual/prediction only.
- Serialization often uses `Codec`, `MapCodec`, `StreamCodec`, or NBT depending on subsystem age.

### `net.minecraft.world.level.block`

Block behavior. This is the largest single package in the indexed source.

Typical mod relevance:

- `Block`, `BaseEntityBlock`, `EntityBlock`
- interaction and placement behavior
- shape/collision/render shape methods
- ticker patterns for block entities

Development style:

- Vanilla keeps block classes mostly stateless except settings/constants.
- Use `BlockState` properties for finite visible/logic states.
- Use `BlockEntity` for persistent inventories, timers, owners, and dynamic data.
- Split client model/render concerns from common block logic.

### `net.minecraft.world.level.block.entity`

Persistent per-block-position logic and data.

Typical mod relevance:

- `BlockEntity`
- ticking block entities
- data save/load and update packet patterns

Development style:

- Server mutates authoritative state.
- Mark dirty/set changed after persistent data changes.
- Sync only the data the client actually needs for rendering/UI.

### `net.minecraft.world.entity`

Entity base classes, movement, combat hooks, dimensions, attributes, spawn rules, projectiles, vehicles, mobs, animals, monsters, players, and AI hooks.

Important subpackages:

- `ai.goal`: goal-selector mob AI
- `ai.behavior`: brain/behavior based AI
- `ai.navigation`, `ai.control`, `ai.sensing`: movement and perception support
- `animal`, `monster`, `npc`, `boss`: vanilla entity families
- `projectile`, `vehicle`, `item`: specialized entities
- `player`: player entity logic

Development style:

- `Entity` is broad infrastructure; prefer subclass-specific hooks when available.
- Server owns position, damage, inventory, AI, and persistent state.
- Client renderers should observe entity state, not drive gameplay state.
- `SynchedEntityData` is for small live client-visible fields, not bulk save data.
- Persistent entity data goes through NBT/save methods; spawn-only data needs spawn packets or loader equivalents.

### `net.minecraft.world.entity.ai.goal`

Traditional mob AI goal system.

Typical mod relevance:

- Goal priority, `canUse`, `canContinueToUse`, `start`, `stop`, `tick`
- target goals under `goal.target`
- navigation/control integration

Development style:

- Keep `canUse` cheap. Expensive scans should be throttled or cached.
- Use `Navigation`, `MoveControl`, `LookControl`, and `Sensing` instead of manually teleporting or directly overwriting motion every tick unless the entity design truly requires it.
- Preserve goal priority and mutex flag semantics when injecting custom goals.

### `net.minecraft.world.entity.ai.behavior`

Brain/behavior based AI, used heavily by villagers, wardens, and newer mobs.

Typical mod relevance:

- `BehaviorControl`, memory modules, sensors, activities
- declarative behavior composition

Development style:

- State is mediated through brain memories and activities.
- Do not mix goal-selector assumptions into brain-driven mobs without checking the target entity class.

### `net.minecraft.world.item`

Items, item stacks, item use, equipment, food, tools, enchantment-adjacent behavior, and many item-specific classes.

Important adjacent packages:

- `world.inventory`: menus and slots
- `world.item.crafting`: recipes and serializers
- `world.item.component`: data components

Development style:

- `Item` objects are singleton definitions. Per-stack data belongs on `ItemStack` components/NBT-style data, depending on subsystem.
- Use interaction result flow carefully: hand, level side, hit result, and consumed/pass semantics matter.
- Menu/server container logic belongs in shared/server code; screens are client-only.

### `net.minecraft.core.component` and `net.minecraft.world.item.component`

Data component infrastructure used by modern item stack data.

Development style:

- Prefer component-style immutable values where vanilla uses components.
- Check codec/stream codec requirements for network and save support.

### `net.minecraft.world.inventory`

Menu/container logic shared between server and client menu state.

Development style:

- Server menu owns slot authority.
- Client screens display menu state and send interactions; do not trust client-only state.

### `net.minecraft.network`

Packet protocol, codecs, chat, synched data, connection, and protocol-specific packets.

Important subpackages:

- `protocol.game`: game packets
- `protocol.common`, `configuration`, `handshake`, `login`, `status`: other protocol phases
- `syncher`: entity data synchronization
- `chat`: chat components/signing/filtering
- `codec`: stream codec helpers

Development style:

- In vanilla 1.21.1, packet payloads strongly lean on `StreamCodec` and typed protocol classes.
- Server/client packet direction matters. In mods, use loader networking APIs but mirror vanilla's typed payload and minimal-sync style.
- Do not use network packets as storage; sync derived state from authoritative server data.

### `net.minecraft.server`

Dedicated/integrated server runtime, player list, commands, functions, packs, levels, tick loop, and server-side world orchestration.

Important subpackages:

- `level`: `ServerLevel`, chunks, tickets, server entity tracking
- `players`: player list, bans, ops, advancements/stats integration
- `commands`: command implementations
- `packs`: server resource/data pack loading

Development style:

- Server tick is the authority boundary for gameplay changes.
- Prefer `ServerLevel` checks before spawning entities, mutating blocks, or sending game events.
- Commands should use Brigadier patterns and permission checks.

### `net.minecraft.client`

Client entrypoint/runtime, local player, renderer, screens, input, sounds, particles, resources, and model systems.

Important subpackages:

- `renderer`: world/entity/block/item rendering, render states, render types
- `renderer.entity`: entity renderers
- `renderer.blockentity`: block entity renderers
- `particle`: client particle implementations
- `gui`: screens and widgets
- `model`: model classes
- `resources`: client resource reload
- `sounds`: client sound engine
- `multiplayer`: client connection/world wrappers

Development style:

- Never reference these classes from dedicated-server-loadable code.
- Renderer classes should consume world/entity/block state and submit rendering; gameplay mutations belong on server/common paths.
- Resource reload and renderer registration are lifecycle-sensitive. Use loader client init events and reload listeners.

### `com.mojang.blaze3d`

Low-level rendering, buffers, vertex formats, platform/windowing helpers, and audio channel primitives.

Development style:

- Treat this as client-only rendering infrastructure.
- Keep direct GL/blaze3d work isolated behind renderer/backend classes.
- Prefer vanilla abstractions such as `RenderType`, `VertexConsumer`, `PoseStack`, `MultiBufferSource`, and resource-managed shader paths unless a custom backend is justified.

### `net.minecraft.client.renderer`

High-level client rendering.

Important areas:

- `LevelRenderer`: world frame orchestration
- `RenderType`: render pipeline/material presets
- `entity`: entity renderer registry and implementations
- `blockentity`: block entity renderers
- `texture`: texture management
- `culling`, `chunk`, `debug`, `post`: rendering support systems

Development style:

- World rendering hooks are fragile. Prefer loader-provided render events or a contained mixin into well-understood points.
- Use existing buffer and render-type conventions before adding raw GL state changes.

### `net.minecraft.client.particle`

Client-only particle classes and providers.

Development style:

- Particle simulation is visual/client-side unless paired with server gameplay state.
- Register providers on client init, not common init.

### `net.minecraft.commands`

Brigadier command sources, arguments, and shared command support.

Development style:

- Commands should be explicit about permission/source requirements.
- Server command implementations live under `net.minecraft.server.commands`.

### `net.minecraft.data`

Data generation and providers.

Development style:

- Datagen should be a build-time/source-set concern.
- Do not use datagen classes as runtime gameplay dependencies.

### `net.minecraft.nbt` and `com.mojang.serialization`

NBT and codec serialization.

Development style:

- NBT is still common for entity/block entity persistence.
- Codecs are common for registries, configured data, worldgen, loot, components, and modern declarative systems.
- If vanilla uses a `Codec`/`MapCodec`, mod code should usually follow that shape instead of ad hoc string parsing.

## Common Vanilla Design Patterns

### Registry First

Vanilla definitions are registry-oriented: blocks, items, entity types, particles, sounds, menus, recipes, attributes, effects, features, and many data-driven systems are keyed and looked up through registries or holders.

For mods:

- Define stable resource IDs from `MOD_ID`.
- Register through the loader's deferred/native registry system.
- Do not construct registry-owned vanilla objects at arbitrary runtime points unless vanilla does the same.

### Server Authority, Client Presentation

Gameplay state belongs to server/shared code; rendering, particles, sound playback, and screens belong to client code.

For mods:

- Mutate blocks/entities/items on the server.
- Sync only what the client needs.
- Keep visual-only effects client-side unless they need gameplay synchronization.

### State Objects Over Global Mutation

Vanilla tends to pass state objects (`Level`, `BlockState`, `ItemStack`, `Entity`, `Holder`, `RandomSource`, `DamageSource`) through behavior methods.

For mods:

- Avoid global mutable singletons for world-specific behavior.
- Prefer explicit state, registries, and side-specific lifecycle hooks.

### Serialization Is Part Of The Type

Many modern systems define codecs next to the type they serialize.

For mods:

- If a type crosses disk/network/data-pack boundaries, design serialization at the same time as behavior.
- Keep save codec and network codec separate when vanilla does.

### Small Sync, Rich Local Derivation

Vanilla often syncs small IDs/flags/values and derives presentation locally.

For mods:

- Use entity data parameters/components for small visible state.
- Use packets for events or state that vanilla/loader sync does not cover.
- Avoid syncing complete object graphs every tick.

## First-Read Routing For Mod Tasks

Use this table before reaching for the query script:

- New block: `world.level.block`, `world.level.block.state`, optional `world.level.block.entity`, client renderer/model/resource packages
- New block entity: `world.level.block.entity`, `world.level.block`, `network.protocol.game` for update patterns, client `renderer.blockentity` if visual
- New item: `world.item`, `world.item.component`, `world.inventory` if menu, client item renderer only when needed
- Entity or mob: `world.entity`, relevant family package, `world.entity.ai.goal` or `world.entity.ai.behavior`, client `renderer.entity`
- Projectile: `world.entity.projectile`, entity sync/spawn packet patterns, client renderer/particle packages
- Particle: `core.particles` for type/options, client `client.particle` for providers/rendering
- Sound: `sounds`, client `client.sounds`, loader sound registration/resources
- GUI/menu: shared `world.inventory`, client `client.gui.screens.inventory`
- Networking: `network.protocol.*`, `network.codec`, loader packet API
- Command: `commands`, `server.commands`
- Worldgen/data pack: `world.level.levelgen`, `data`, `resources`, codecs
- Rendering/shader: `client.renderer`, `com.mojang.blaze3d`, resource reload packages

## When To Use The Query Script

Do not make every task start by running scripts. Use scripts only when you need one of these:

- Exact method, field, constructor, or nested type names
- Exact line-level vanilla implementation behavior
- A package inventory beyond the static map above
- Mojang/intermediary mapping bridge
- A text search across all vanilla sources

Examples:

Run from the skill directory. Replace `<project-root>` with the project directory containing the matching cache. Manifest paths are relative to that directory.

```powershell
python -X utf8 scripts/mc1211_query.py class net.minecraft.world.entity.Entity --members 40
python -X utf8 scripts/mc1211_query.py --project-root "<project-root>" source net.minecraft.client.renderer.LevelRenderer --grep renderLevel
python -X utf8 scripts/mc1211_query.py package net.minecraft.world.entity.ai --samples 5
```
