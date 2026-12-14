## Shader And Render Work

This skill also covers shader, framebuffer, render-pass, and RenderEntity workflows in Minecraft-adjacent JVM projects.

### OpenGL and Iris compatibility

Do not hard-code GLSL `150`, `330`, or another shader version as a universal Minecraft baseline. Verify the OpenGL context version that the target Minecraft version and its active render backend actually request or guarantee, then choose a GLSL `#version` supported by that context. The declared GLSL version and every required shader or host-side OpenGL feature must not exceed that verified ceiling, even when the development GPU exposes a newer OpenGL version. If the target ceiling is unclear, inspect the exact game, loader, backend, and context-creation sources before selecting the shader version.

For Minecraft `26.3`, apply the backend and Iris notes in [references/minecraft-26.3.md](minecraft-26.3.md); RenderPearl or the presence of a Vulkan backend does not raise the OpenGL backend's guaranteed ceiling.

Perform a quick Iris impact check for every shader or render-path change. Require explicit Iris compatibility design and validation when any of these is true:

1. The user requests Iris compatibility and inspection proves the existing implementation or project framework does not already provide it.
2. The task creates a shader API or shader framework.
3. The task creates a RenderType-like rendering mode, render layer, pass type, or equivalent pipeline abstraction.

Reuse an existing Iris-compatible project path when one exists; do not add a parallel integration layer merely because the new code has a different name. Read [references/shader-compatibility.md](shader-compatibility.md) before implementing any triggered case.

For rendering-heavy tasks:

- Prefer deterministic offscreen regression tests around the lowest standalone OpenGL boundary.
- Add narrow Minecraft smoke checks for lifecycle, resource reload, render-hook integration, and required Iris compatibility states.
- Emit machine-readable artifacts such as metadata, manifests, metrics, actual images, and diffs when visual output matters.

Use the bundled templates and references in this skill directory when the target project needs shader capture, baseline comparison, or smoke-test scaffolding.

For brightness, emissive layers, combat cues or visual comparisons, follow [同条件画面与预警核对](visual-evidence.md). Isolate builds, match the camera and check the fallback against authoritative gameplay. Without [client testing permission](../SKILL.md#verification-scope), use existing evidence and offline fixtures only; record missing observations.
