# Minecraft Smoke Checks

Minecraft smoke checks are for integration risk, not full visual regression.

## What to verify

Choose a small set of scenarios that prove the shader survives the real client lifecycle:

- resource load or reload
- world render pass hook
- HUD or overlay path
- post-process chain
- window resize
- world exit or shutdown cleanup
- compatibility with live client-owned render targets

## What not to verify here

- every pixel of every effect
- every visual variant
- broad world traversal
- large random scene coverage
- low-level uniform upload or FBO ownership behavior that can already be proven offscreen

That belongs in offscreen golden tests.

## Evidence to capture

Every smoke failure should save enough evidence to debug without rerunning immediately:

- screenshot or frame capture
- log excerpt
- OpenGL error summary
- scene id or smoke scenario id
- driver and version strings
- pass name such as `world-pass`, `hud-pass`, or `post-process`

## Client State, Screenshot, FBO, And RenderDoc Boundaries

For an agent-loop scenario, read [minecraft-agent-loop.md](minecraft-agent-loop.md) for the full state/action flow. Obtain structured state and the screenshot through the documented Minecraft MCP client path. Supply the image pixels/frame through a supported visual input path; a file name, URL, or timestamp alone is not visual input. Keep image evidence distinct from structured player/world state.

When capture reads a client texture or framebuffer/FBO, use the existing client-owned render output at a safe frame boundary. Do not redirect the live main render target or add another FBO solely to produce the ordinary MCP screenshot. A feature that genuinely needs offscreen capture must verify target-version support, framebuffer ownership, client render-thread use, state restoration, resize/reload behavior, and cleanup; use the shader compatibility guidance when applicable.

RenderDoc is an optional GPU/framebuffer diagnostic for an explicitly scoped rendering investigation. It is not the routine screenshot source, a replacement for Minecraft MCP state, or a prerequisite for gameplay automation. Use it only when available and authorized, and report captures only after they were actually collected and inspected.

## Scenario design

Keep each smoke case narrow. Good examples:

- "effect renders in world pass after resource reload"
- "HUD overlay shader survives window resize"
- "post-process shader cleans up on world exit"
- "pipe chain using mainRenderTarget still renders after resize"

Bad examples:

- "play around in a world for five minutes"
- "verify all shaders in one smoke case"
- "treat a live Minecraft render as a baseline-perfect golden image"

## Integration pattern

Use the [authorized client flow](minecraft-mcp-recovery.md#启动客户端) before running a smoke case. Reuse the project's driver. Test discovery and fixtures must not install or launch a client. Bind only to the verified target; fail closed if unavailable. Run only authorized actions and release the task even on failure:

- attach to the verified client
- enter the authorized test world, never implicitly create one
- enable shader or render path
- wait for one known frame boundary
- capture a frame
- collect diagnostics

The bundled JVM templates show the structure, but the actual client driver depends on Fabric, Forge, NeoForge, or a custom harness.

## Reuse existing test harnesses

If the target mod already exposes runtime test abstractions, prefer reusing them.

For a CooParticlesAPI-style project:

- `TestOption` is the smallest smoke unit
- `TestGroup` bundles smoke options into a client scenario
- `TestManager` starts, tracks, and ticks those groups
- renderer demo entities under `test/options/renderer` are strong smoke candidates

That arrangement is useful for proving lifecycle integration and stability. It is not a substitute for deterministic offscreen golden tests against the standalone shader API.
