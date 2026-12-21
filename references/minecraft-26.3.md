# Minecraft 26.3 Migration Notes

Use these notes as a version-specific checklist, not as a substitute for resolving the exact Minecraft, loader, mappings, and mod artifacts used by a project.

## Toolchain and dependencies

- Minecraft 26.3's official version manifest specifies Java runtime major version 25. Configure the compile toolchain and mod metadata for Java 25, and confirm that the installed Gradle runtime and all build plugins support the selected Gradle version.
- The official NeoForge 26.3 MDK uses NeoGradle (`net.neoforged.gradle.userdev`), not the older ModDevGradle plugin. Follow the exact MDK branch and its Gradle version; do not infer plugin compatibility from a prior Minecraft release.
- Fabric 26.3 has its own compatible Loom plugin and loader/API artifacts. Resolve those from Fabric's 26.3 metadata and use its documented remapping mode. Do not carry a 1.21.x plugin ID, mappings declaration, remap task, or Sodium coordinate forward without verifying it exists for 26.3.
- If Parchment does not publish mappings for the target game version, use the supported Mojang mappings path. Do not leave a stale Parchment coordinate configured just to preserve the former build shape.
- Keep optional render mods out of the shipped/embedded dependency set. Use their exact target-version artifacts only as compile-only integration inputs where appropriate; retain optional loading boundaries and mixin gates.

## Render command submission

Minecraft 26.3 changes rendering from immediate/buffer-oriented submission to extracted render state and deferred command collection:

- Entity renderers use `createRenderState()`, `extractRenderState(entity, state, partialTick)`, and `submit(state, poseStack, SubmitNodeCollector, CameraRenderState)`.
- Level rendering uses command-submission methods such as `submitEntities(...)` and `submitFeatures(...)`; do not assume the older `renderLevel` injection point remains.
- `DisplayEntity` remains a concept, but `MultiBufferSource` is not present in the 26.3 client. A public API accepting that type cannot compile and cannot be kept binary compatible. Migrate such APIs to a collector/render-state contract and document the impact on external subclasses and recompiled consumers.
- `SubmitNodeCollector.submitCustomGeometry(...)` accepts a pose, a supported `RenderType`, and a deferred geometry callback. The callback receives a pose and `VertexConsumer`; it is not a synchronous replacement for a mutable `MultiBufferSource`. Preserve ownership, ordering, transforms, interpolation, and culling when adapting.
- For custom GPU work, inspect RenderPearl's public `GpuDevice`, `CommandEncoder`, `RenderPass`, pipeline, uniform, and buffer APIs. Submit work through the active backend rather than assuming direct OpenGL draws join Minecraft's queue.
- Place injections using exact 26.3 descriptors and bytecode call sites. Avoid carrying forward ordinal-only hooks whose surrounding control flow changed.

## OpenGL, GLSL, and Iris

The official Minecraft 26.3 client JAR inspected for this guide requests an OpenGL 3.3 core context from SDL in its OpenGL backend. It also contains a Vulkan backend. Neither fact raises the OpenGL backend's minimum or guarantees GL 4.x:

- Keep required OpenGL-host functionality within the context and extensions actually guaranteed by the selected backend. A driver's higher version does not change Minecraft's requested baseline.
- Do not raise ordinary shaders above the GLSL version supported by the verified OpenGL context. A GLSL 4.30 compute/SSBO route must remain capability-gated or be implemented through an API supported by the selected RenderPearl backend.
- Treat direct OpenGL calls as OpenGL-backend-only. Vulkan support requires the public GPU abstraction, not raw OpenGL as a supposedly cross-backend implementation.
- RenderPearl owns textures and samplers separately. `AbstractTexture.texture` provides a `GpuTexture`, not an integer texture name; an OpenGL-only bridge may inspect public `GlTexture.glId()` and `GlSampler.id`, but must not delete borrowed vanilla resources. Binding a texture name without its sampler can change filtering or make the sampling route incomplete.
- The inspected 26.3 vanilla pipelines use reverse-Z (`GREATER_THAN_OR_EQUAL`, depth clear `0`). Check the exact projection and active backend's NDC convention before converting depth or choosing GL comparisons. Do not retain `LEQUAL`, clear `1`, far-depth `>= 0.999`, or a forward-Z linearization formula merely because the old host code compiles.
- `RenderTarget` no longer exposes an engine FBO name. If an OpenGL compatibility owner creates an FBO referencing vanilla attachments, it owns only that FBO. Match the engine/Iris target by actual attachments and mip levels, not equality with the bridge FBO number; release bridge FBOs on target destruction and rebuild after texture replacement.
- Check the exact Iris artifact's metadata, public API, loader, Minecraft range and Sodium requirement.
- Keep Iris optional and preserve existing hooks/mixins. Test each supported combination at runtime and identify who owns the active framebuffer, pass and shader-pack state.

## FrameGraph and terrain

- `LevelRenderer.render(...)` builds and executes a FrameGraph; building a pass is not the moment its framebuffer is bound. Read exact source or bytecode to place GPU work inside actual execution, and restore state through the active backend's cache boundary.
- Terrain uses `ChunkSectionLayer`, not arbitrary `RenderType` keys in an enum map. Preserve custom effect geometry using an explicit owner for the compilation result, mesh upload, cancellation and section close. An overlay-only section must remain visible even if its vanilla mesh is empty; do not create dummy vanilla geometry.
- Improved transparency executes `DEPTH_BOUNDS`, `TRANSMITTANCE` and `ACCUMULATE` work. Do not write final color into bounds/transmittance targets or treat accumulation color as SceneColor. Reuse the exact `OitRenderPassProvider.Parameters` and vanilla `oit.glsl` contract when joining native OIT; preserve alpha/discard and shared scene inputs across all three stages. A sorted-alpha replay after OIT resolve is a compatibility strategy, not native OIT equivalence. A wrapper that reexecutes a custom fragment shader must reject unsupported MRT, custom depth and image/atomic side effects or provide a deliberate separate contract.
- `GameRenderer.renderLevel()V` still exists in the inspected client, unlike the removed `LevelRenderer.renderLevel`. Its later 3D HUD/hand path can clear world depth. Geometry that requires world depth must execute before that clear; verify the exact call site rather than using a generic frame-end RETURN.
- Replacement opaque geometry must write depth before entity features execute. Deferring every replacement to a late post pass loses occlusion even when the image looks correct in an empty test scene.
- Access FrameGraph internal handles only while acquired by the executing pass. `LevelTargetBundle` can retain released handles after a frame. Reacquire them for the next pass.

## Other source conversions

- Vertex types moved to `com.mojang.renderpearl.api.vertex`, topology to `PrimitiveTopology`, and attributes to `GpuFormat`. `BufferBuilder` recognizes names such as `UV0`, `UV1` and `UV2`; an old custom name associated with a former `VertexFormatElement` does not preserve its write channel.
- `CompoundTag`/`ListTag` scalar getters return `Optional`; prefer the verified `getXOr`, `getCompoundOrEmpty` and `getListOrEmpty` APIs when preserving the old defaults. Use `UUIDUtil.CODEC` for the existing int-array UUID representation rather than changing saved/network data to a string.
- Block/entity persistence uses `ValueInput`/`ValueOutput`. Container block-entity removal side effects belong in `preRemoveSideEffects`; conversion code must clear transferred inventories before removal so they are not dropped twice.
- Vanilla removed the compound entity-data serializer. A mod-owned NBT serializer needs a deep-copy contract and bounded network codec. The checked Fabric API requires `FabricEntityDataRegistry.register(id, serializer)` and actively rejects a mod's direct `EntityDataSerializers.registerSerializer` call; NeoForge requires its entity-data-serializer registry.
- Set the matching `ResourceKey` on `BlockBehaviour.Properties` and `Item.Properties` before constructing registered blocks/items. Registering an already-constructed object afterward is too late for 26.3's drop, translation and component initializers. Keep IDs identical between the properties and registry entry.
- Registry item components are bound with server data or synchronized registries, not merely because the client started. Registration prototypes created without a world must not construct ordinary `ItemStack`s from unbound items; use an empty prototype field and populate it when actual world data or network decoding is available.
- `FoodProperties` no longer owns consume duration/effects. Preserve those through the independent `CONSUMABLE` component, including animation, sound, effects and use remainder.
- GUI uses `GuiGraphicsExtractor` and input event objects. Inspect `Minecraft.gui.screen()`, `gui.setScreen(null)` and `setScreenAndShow(non-null)` rather than carrying the removed `screen/setScreen` members forward.
- `GuiGraphicsExtractor.text` uses ARGB and skips colors with zero alpha; old RGB-only values can silently hide labels. The framework owns background extraction: requesting blur again in the same frame throws `Can only blur once per frame`. Check the actual `Screen` extraction call chain before preserving old manual background calls.
- Entity GUI picture-in-picture uses GUI pixels per model unit for its scale. `GuiEntityRenderer` translates before rotating, so centering requires a rotated center compensation and the GUI vertical-axis convention. Use the full `EntityRenderer.createRenderState(entity, partialTick)` chain and keep helper lines in that same projection; `horizontalLine` arguments are `x0, x1, y`, not `x, y, length`.
- For Kotlin calls to `BlockEntityRenderDispatcher.tryExtractRenderState`, specify the result type explicitly (`BlockEntityRenderState`) when type inference has no result constraint. An inferred `Nothing` can compile to `CHECKCAST java/lang/Void` and crash as soon as a real chest or other block entity produces a state.
- Input moved from GLFW to SDL. Mouse buttons are SDL left/middle/right `1/2/3`, and keyboard key values are not old GLFW codes. Use `InputConstants` symbols and current `KeyEvent`/`MouseButtonInfo`. `KeyMapping` already fans out to multiple mappings on one key; old broadcast mixins would duplicate input.
- `ModelPart.Polygon`/`Vertex` are records; inspect `vertices()`, `x()/y()/z()`. In the inspected client only `ModelPart.cubes` and `children` still needed access widening for model sampling, not the old polygon/vertex layout.
- Item resources need an `assets/<modid>/items/<id>.json` client item definition in addition to `models/item/<id>.json`; merely preserving an old baked-model JSON does not bind it to the item. Preserve special-renderer ownership explicitly rather than pointing a normal item definition at removed `builtin/entity` parents.
- Audit Mixin method names and invocation sites independently of Java compilation. The inspected client has `SoundEngine.tickInGameSound()V`, multiple `calculateVolume` overloads, and F3 text extraction through `DebugScreenOverlay.extractRenderState`/`extractLines`; old `tickNonPaused` and `getGameInformation` targets are absent. Item damage now reaches break callbacks through a private `applyDamage` helper whose descriptor differs between vanilla and NeoForge. Verify the precise loader target before choosing a local capture or invocation descriptor.
- Keep an interface Mixin targeting a concrete class limited to `@Accessor`/`@Invoker` declarations. In the checked Fabric Mixin `0.17.5+mixin.0.8.7`, an ordinary non-synthetic helper/default method changes classification to a normal interface Mixin and produces a target-type mismatch for a class target. Perform chained resource queries outside the accessor interface. A compilation-only check misses this; inspect the emitted methods and the target fields.
- Optional-mod mixins can be supplied from `IMixinConfigPlugin.getMixins()` only after confirming presence and client side, so absent classes do not enter target preparation. `shouldApplyMixin` remains a second guard. Do not treat another mod's pre-launch entrypoint in the outer exception as proof that the mod is required; read the innermost Mixin failure, runtime mod source, dependency metadata and actual runtime classpath.
- Distinguish CPU geometry synchronization from GPU upload. A GL 3.3 fallback must not initialize SSBOs, compile `#version 430`, or upload a path SSBO merely because the CPU simulation reads the same logical layer. Capability gating must include initialization, reload, update, draw, and release paths, while preserving lifecycle and callback timing.

## Evidence and limits

The version/toolchain and renderer notes above were checked against Mojang's official 26.3 version manifest and client JAR (SHA-1 `e877b6a07acd633fb3bb475002175cec036e7b87`), plus the official NeoForge 26.3 MDK. API or loader details can change between point releases and mod artifacts, so verify current artifacts again for each task.

One checked Iris distribution named `iris-neoforge-1.11.7+mc26.3.jar` contained broad metadata minimums for Minecraft `[1.21.3,)`, NeoForge `[21.3.9-beta,)`, and Sodium `[0.6,)`. Those permissive lower bounds neither prove nor disprove 26.3 compatibility. Inspect actual bytecode/API linkage and verify the published loader combination before making a support claim.

The attached 26.3 Iris artifacts expose `OuterWrappedRenderType.wrapExactlyOnce(String, RenderType, RenderingWrapper)` and `EntityRenderStateShard.setup/clear`, not the old `RenderStateShard` wrapper. `ShaderAccess` no longer supplies the former particle ShaderInstance getters. The checked `ShaderRenderingPipeline`/`ShaderMap` route returns RenderPearl `GlProgram`; do not retain a fake `ShaderInstance` compatibility shell or turn missing old hooks into an unreported no-op.

- A `RenderingWrapper` marks a phase; it does not itself map a new `RenderPipeline` to an Iris program or bind a shader-pack framebuffer. Use the public `IrisApi.assignPipeline` only when replacing the original shader with the chosen pack program preserves the effect's contract. Custom brightness, alpha, clamp, premultiplication and arbitrary fragment logic can disappear under a blind mapping.
- Direct geometry using Iris programs must respect UBOs, samplers, framebuffer ownership and image/tessellation requirements. The inspected public Iris setup operation updates image bindings. Gate the relevant GL capability, preserve image texture/level/layered/layer/access/format and publish writes with the appropriate barrier before restoring bindings.
- A tessellation program cannot accept ordinary triangle geometry as if it were patches. Preserve geometry through a deliberate own-shader route in the correctly selected Iris target when that is the supported fallback; isolate undeclared auxiliary color outputs and state that this preserves geometry rather than arbitrary pack tessellation/material semantics.
- A draw bridge should report whether a callback actually executed. Do not mark a batch submitted when target/program lookup failed, and do not silently consume an effect that did not draw.
- Iris can extend a pipeline's vertex format. When bypassing only shader replacement to preserve a custom native shader, the compiled pipeline and staged mesh must agree on the actual stride. Restore program/VAO/buffer/texture/sampler/raster state and check the native encoder's cache/dirty behavior before executing another draw.

Static checks cannot replace [shader effect tests](agent-render-rules.md#着色器效果测试). Attempt relevant shader-pack, resize, reload and world-transition checks under [client authorization](agent-client.md#启动测试端); report unobserved states as unverified.
