# Minecraft 1.21.1 Mojmap Mod Development Flow

This flow is derived from the structure and style of Minecraft `1.21.1` Mojang/named sources. Use it as the default mental model before inspecting exact source with scripts.

## Baseline Rule

A good 1.21.1 mod feature should look like a small extension of vanilla's existing subsystem, not like a separate framework fighting Minecraft's lifecycle.

Before choosing the implementation shape, apply the project's nature and architecture scope gate:

- Inspect the repository tree, build files, source sets, main mod class, and nearby implementations to decide whether the project is empty or established.
- For an empty project, confirm its audience and release or engineering stage. A reusable Mod API, API integration or compatibility layer, plugin or extension platform, library, or similar public framework can justify structured module boundaries, interfaces or abstract contracts, and factories where implementations or creation lifecycles are interchangeable. An ordinary feature project should use the smallest direct structure and reject speculative `Manager`, `Service`, `Factory`, or interface layers.
- For an established project, identify its primary purpose and whether its current framework is intended for release or is still exploratory. Read representative code and follow its call style, parameter modeling, variable declarations, class boundaries, source-set split, and registration conventions.
- Scale structure to the requested feature's actual lifecycle, side, persistence, compatibility, reuse, and blast radius. Do not infer an abstraction from similar-looking code, and do not replace missing evidence with model memory. Ask one focused question before coding when the unresolved intent could change the design.

Before coding, classify the feature:

- Definition type: block, item, entity, particle, sound, menu, command, data-driven object, renderer, worldgen feature, capability/attachment-like state, or networking payload
- Side: common/shared, server-only, client-only, datagen-only
- Persistence: none, per-stack, per-entity, per-block-position, per-world, registry/data-pack, config
- Sync need: no sync, vanilla sync already covers it, small custom packet, spawn packet, screen/menu sync
- Serialization: no serialization, NBT, component, `Codec`, `MapCodec`, `StreamCodec`

## 1. Version And Mapping Check

For this skill module, the reference context is:

- Minecraft: `1.21.1`
- Primary mapping namespace: Mojang/named
- Fabric in the CooParticlesAPI workspace uses `loom.officialMojangMappings()`
- Common/NeoForge source comes through NeoForm and may use Parchment for parameter/docs enrichment

Rules:

- Do not use Yarn class/method names as authoritative names in Mojmap work.
- If online examples use Yarn, translate/verify against local Mojang names before coding.
- If the target project is not `1.21.1`, do not blindly apply this module.

## 2. Pick The Vanilla Subsystem First

Use `project-structure.md` to route the task. A feature usually belongs to one primary vanilla subsystem and one or two adjacent support systems.

Examples:

- A custom mob belongs primarily to `world.entity`, then `world.entity.ai.goal` or `world.entity.ai.behavior`, then client `renderer.entity` for visuals.
- A custom machine block belongs to `world.level.block`, `world.level.block.entity`, optional `world.inventory`, and optional client `renderer.blockentity`.
- A custom particle belongs to `core.particles` for type/options and `client.particle` for client rendering.
- A custom shader/render effect belongs to `client.renderer` and `com.mojang.blaze3d`; common code should only expose data needed by the renderer.

Do not start with mixins. Start with the nearest vanilla extension point or loader event, then use mixins only for behavior with no stable hook.

## 3. Define Registry-Owned Objects Like Vanilla Definitions

Registry-owned types are definitions, not per-world mutable state.

Common registry-owned examples:

- Blocks
- Items
- Entity types
- Block entity types
- Menu types
- Particle types
- Sound events
- Recipe serializers/types
- Attributes/effects
- Features/configured features/placed features

Development pattern:

1. Put the mod ID in a static constant owned by the main mod class.
2. Create IDs through `ResourceLocation`/loader helpers using that constant.
3. Register definitions in the loader's expected lifecycle.
4. Keep definition objects mostly stateless.
5. Store dynamic state in `BlockState`, `ItemStack` components/data, `Entity`, `BlockEntity`, or world saved data.
6. For every newly added item and block, apply the [mandatory creative inventory inclusion gate](../../SKILL.md#mandatory-creative-inventory-inclusion): register any required block item form and include the entry in the mod's corresponding creative tab/item group. Reuse the existing category or create the missing mod category through verified loader APIs. Only an explicit user request to exclude the affected content permits omission. Verify the actual group population and initialization wiring, not just registry registration or command availability, while respecting Verification Scope's client-testing boundary.

Vanilla style pressure test:

- If one placed block/entity/item stack needs different data from another, that data probably does not belong in the registered singleton object.
- If the value must survive save/load, design persistence before writing behavior.
- If the value must be visible client-side, design sync before writing rendering.

## 4. Keep Server Authority Clear

The server owns gameplay truth:

- block placement/destruction
- entity spawning/removal/movement/combat
- inventory and menu slot contents
- recipe execution
- command effects
- worldgen and world saved data
- game events that affect gameplay

The client owns presentation:

- models, renderers, particles, local animation
- screens and widgets
- local sound playback
- camera/view effects
- resource reload/render pipeline state

Development pattern:

1. In common behavior methods, check side before mutating gameplay state.
2. If code needs `Minecraft`, `LevelRenderer`, `PoseStack`, `RenderType`, `EntityRenderer`, `ParticleProvider`, or `Screen`, it is client-only.
3. If code needs `ServerLevel`, `MinecraftServer`, `ServerPlayer`, or server command sources, it is server-side or shared-with-server.
4. For visual feedback from server events, send a small packet or rely on vanilla sync, then render client-side.

Dedicated-server safety test:

- A dedicated server must be able to load common and server classes without resolving `net.minecraft.client.*` or `com.mojang.blaze3d.*`.

## 5. Choose The Right State Container

### Block State

Use `BlockState` properties for finite block-local state that affects behavior, shape, model, redstone, or placement.

Good examples:

- facing direction
- powered/open/lit flags
- small enum variants
- waterlogged

Bad examples:

- owner UUID
- large counters
- inventories
- arbitrary positions/lists

### Block Entity

Use `BlockEntity` for persistent dynamic data at a block position.

Good examples:

- inventory or energy-like state
- owner/team data
- timers/progress
- linked positions
- custom render state that must persist

Follow vanilla style:

- save/load only persistent data
- call changed/dirty hooks after mutation
- sync only data the client actually needs
- keep renderer in client code

### Entity Fields And Synched Data

Use normal fields for server-only/internal state. Use `SynchedEntityData` for small client-visible live state.

Good `SynchedEntityData` examples:

- animation state IDs
- boolean flags
- small numeric state visible to renderer
- variant IDs

Bad examples:

- large collections
- complete AI state
- high-frequency position data already covered by vanilla tracking

### ItemStack Components/Data

For 1.21.1-style item data, prefer vanilla's component direction when the subsystem expects components.

Good examples:

- per-stack mode
- custom name/lore-like data
- durability-like custom values
- small immutable value objects with codecs

### Codecs

Use `Codec`, `MapCodec`, and `StreamCodec` where vanilla uses declarative serialization or typed network serialization.

Good targets:

- configured/worldgen/data-pack types
- loot/recipe-style data
- component values
- custom packet payload data

## 6. Implement Behavior Through Existing Hooks First

Before mixins, search for a vanilla or loader-level hook shape:

- block: placement, use/interact, neighbor update, shape, ticker, entity collision, random tick
- item: use, use on block, inventory tick, hurt enemy, finish using, append hover text
- entity: tick, movement control, goals/brain, hurt/death, interaction, save/load, spawn finalization
- block entity: server ticker, load/save, update packet, menu provider
- menu: slots, quick move stack, still valid, data slots/container data
- renderer: registered renderer, render layer, model layer, particle provider, resource reload listener
- command: Brigadier registration event and command source checks

Mixin decision rule:

- Use a mixin when the target behavior is inside vanilla internals with no stable event/override/registry path.
- Keep mixins narrow: target one responsibility, document the vanilla method being changed, and avoid side effects outside that method's contract.
- Verify the target method name/signature against the local Mojang source before writing the mixin.

## 7. Networking Flow

Use networking only when vanilla/loader sync does not already cover the state.

Common cases:

- server tells client to play a visual/sound/camera effect
- client sends a UI/button/action request to server
- custom entity/block entity needs extra spawn or render state
- custom menu needs additional data beyond slots/data slots

Vanilla-style packet design:

1. Payload has a stable resource ID/channel.
2. Payload is small and typed.
3. Payload has explicit encode/decode, often `StreamCodec` shaped in 1.21.1-style code.
4. Receiver validates side and context.
5. Client-to-server packets are requests, not trusted facts.
6. Server-to-client packets update presentation or mirror authoritative state.

Avoid:

- syncing complete objects every tick
- trusting client position/inventory/gameplay claims
- using packets as persistent storage

## 8. Rendering And Visual Effects Flow

Rendering is client-only and resource-lifecycle sensitive.

Entity renderer flow:

1. Common registers entity type and authoritative entity state.
2. Entity exposes small render-relevant state through fields/synched data/getters.
3. Client registers `EntityRenderer`/model layers/textures.
4. Renderer reads entity state and submits vertices/buffers.
5. Renderer does not mutate gameplay state.

Block entity renderer flow:

1. Common block entity stores persistent state.
2. Server syncs render-relevant data to client.
3. Client registers block entity renderer.
4. Renderer reads block entity state and uses `PoseStack`, `MultiBufferSource`, `RenderType`, model/texture resources.

Particle flow:

1. Common defines particle type/options if the particle is triggered by gameplay or packets.
2. Client registers provider/factory.
3. Particle class simulates visual lifetime locally.
4. Server spawns/syncs only the event/parameters required.

Shader/custom render flow:

1. Keep shader and GL/blaze3d code in client-only classes.
2. Use vanilla `RenderType`, buffers, shader/resource reload patterns when possible.
3. Avoid raw global GL state changes unless contained and restored.
4. Test dedicated server loading separately from client rendering.

## 9. Resource And Data Flow

Resource/data files are part of the feature contract.

Common resource categories:

- blockstates and models
- item models
- textures
- sounds.json and sound files
- loot tables
- recipes
- tags
- lang files
- particles
- shaders/post resources
- data maps/worldgen JSON when applicable

Development pattern:

1. Register the runtime object.
2. Add required assets/data under the correct namespace.
3. If data can be generated, wire datagen rather than hand-maintaining many repetitive files.
4. Keep client assets out of common runtime assumptions.

## 10. Verification Flow

Minimum checks after implementing a feature:

For gameplay checks driven through a Minecraft MCP shared by multiple agents, first follow [../minecraft-mcp-control.md](../minecraft-mcp-control.md) for FIFO ownership, top-level write tokens, explicit release, disconnect cleanup, and the owner indicator.

- Compile with the project's chosen Gradle path. In this workspace policy, use system `gradle` when Gradle is required.
- Check dedicated-server classloading for common/server changes that might reference client classes.
- For renderer/resource changes follow [authorized reuse, preparation and startup](../minecraft-mcp-recovery.md#启动客户端); verify the change in the matching client.
- Test the actual gameplay path, not only compilation.
- For serialization/sync, test save/load and reconnect or dimension transition when relevant.

Feature-specific checks:

- Block: placement, state changes, drops, neighbor updates, save/load if block entity
- Item: use on both sides, stack data persistence, tooltip/rendering if any
- Entity: spawn, tracking, save/load, AI, damage/death, renderer
- Menu: server slot authority, quick move, close/reopen, client screen
- Packet: wrong-side handling, invalid entity/block references, reconnect behavior
- Renderer: resource reload, shader reload if applicable, no dedicated-server references

## 11. Common Failure Patterns

### Yarn/Mojmap Name Drift

Symptom: examples mention names that do not exist locally.

Fix: verify against the 1.21.1 Mojang KB. Use the mapping bridge only to translate, not as source of truth.

### Client Class In Common Code

Symptom: dedicated server crashes with class not found for `net.minecraft.client.*` or blaze3d classes.

Fix: move code into client source set/init/mixin path and expose only common data.

### State Stored In Registry Singleton

Symptom: all blocks/items/entities share state unexpectedly.

Fix: move per-instance state into block state, block entity, entity fields, item stack data, or world saved data.

### Overbroad Mixin

Symptom: unrelated vanilla behavior regresses.

Fix: narrow injection point, preserve original method contract, and verify the target method in source.

### Over-Syncing

Symptom: network spam, jitter, or client/server disagreement.

Fix: sync small authoritative deltas/events; derive visuals locally.

## 12. Default AI Workflow For 1.21.1 Mojmap Work

1. Apply the project nature and architecture scope gate: classify empty versus established, confirm audience and release or engineering status when needed, and sample existing style and call patterns.
2. Read `project-structure.md` to classify the target subsystem.
3. Read this `mod-development-flow.md` to choose state, side, sync, serialization, and resource strategy.
4. Inspect the user project's actual loader/source-set conventions.
5. Only then use `mc1211_query.py` for exact vanilla symbols, method bodies, package inventory, or mapping bridges.
6. Implement in the justified architecture scope and the user's project style.
7. Verify compile/load/runtime behavior with the narrowest meaningful Gradle/game checks.

This keeps most AI sessions from starting with scripts while still retaining exact-source accuracy when needed.
