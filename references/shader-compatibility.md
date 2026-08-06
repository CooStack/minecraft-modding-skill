# Minecraft 1.21.1 Shader Compatibility

Use this reference for Minecraft `1.21.1` shader, framebuffer, post-process, shader API, and RenderType-like rendering work.

## Compatibility scope

Run a quick Iris impact check for every shader or render-path change. Perform full Iris compatibility design and validation when:

1. The user requests Iris support and inspection confirms that the existing implementation or project framework lacks a compatible path.
2. The task creates a shader API or shader framework.
3. The task creates a RenderType-like rendering mode, render layer, pass type, or equivalent pipeline abstraction.

Before adding Iris-specific code, search existing shader managers, render layers, callbacks, optional integration modules, and extension packages. Reuse the established path when it already owns Iris compatibility.

## OpenGL ceiling for 1.21.1

Treat OpenGL 3.2 Core and GLSL `150` as the required baseline. Development-machine support for newer OpenGL versions or extensions does not raise that baseline.

Do not use required-path features that depend on OpenGL 4.x, including:

- GLSL versions or syntax newer than `150`, including explicit `layout(location = ...)` qualifiers
- compute or tessellation shader stages
- shader storage buffer objects, `std430`, or shader storage bindings
- image load/store, image uniforms, or image binding APIs
- atomic counters or OpenGL 4-only memory barriers
- direct-state-access APIs such as named buffer or texture operations
- persistent mapped buffers or other OpenGL 4-only allocation paths
- host imports or calls from LWJGL `GL40` and newer classes

Do not depend on an extension merely because the local driver exposes it. The required path must work without OpenGL 4 features.

Prefer GLSL `150` vertex/fragment shaders, uniforms or supported uniform buffers, VBO/VAO input, textures, framebuffer attachments, and multi-pass ping-pong rendering. Replace compute work with CPU preparation or fragment-pass processing; replace shader storage with supported buffers, textures, or explicit pass inputs.

## Iris compatibility boundaries

When full Iris compatibility is triggered:

- Verify the exact Minecraft, loader, Iris, and shader-pack versions used by the project before choosing hooks or APIs.
- Do not assume the vanilla main framebuffer owns the active scene color, depth attachment, viewport, or final composite while Iris is active.
- Do not patch Iris or shader-pack source files, depend on private Iris internals, or hardcode shader-pack uniforms and attachment names.
- Keep shader resources under the mod namespace. Do not override `minecraft`, Iris, or shader-pack resources as an integration mechanism.
- Use project-established Minecraft, RenderSystem, and Iris integration hooks. Avoid direct GL state changes that desynchronize Minecraft's state cache.
- If a standalone GL layer owns state, restore every state it changes and resynchronize through the project's existing wrapper boundary.
- Preserve framebuffer binding, viewport, program, VAO, active texture, blend, depth, cull, color mask, and texture bindings owned by the surrounding pipeline.
- Avoid feedback loops, unrequested depth writes, and assumptions about color alpha or auxiliary attachments that a shader pack may consume.
- Keep Iris optional. Do not load Iris classes from common paths when Iris is absent; use the project's optional integration boundary.

If the requested effect cannot be made safe under Iris, provide an explicit fallback or disable only that effect while preserving the rest of the render path. Do not silently corrupt the frame.

## Verification matrix

For a full Iris compatibility case, verify at minimum:

1. Minecraft `1.21.1` without Iris.
2. Iris installed with shader packs disabled.
3. Iris installed with a representative shader pack enabled.
4. Resource reload, window resize, world join/leave, and effect enable/disable transitions.
5. No black frame, stale framebuffer, depth corruption, missing geometry, state leakage, or broken final composite.

Compile shaders against GLSL `150`, run the required path on an OpenGL 3.2 Core context, and scan shader and host sources for OpenGL 4-only tokens or LWJGL calls. Record any untested matrix entry instead of claiming compatibility.
