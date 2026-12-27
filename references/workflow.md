# Workflow

This is one way to add or repair shader tests in a Minecraft/OpenGL project. Select applicable steps from [the affected behavior](agent-development.md#按影响选择验证). Reuse equivalent tests and artifacts; do not require a new harness, an offscreen run before a client test, or duplicate reports when existing checks cover the risk.

## 1. Locate the split point

Choose the smallest independent setup that can expose a failure of the intended effect. Test individual stages for diagnosis, then run the actual composition with its required inputs. If the existing harness cannot do that, extend it or build a separate OpenGL experiment; never narrow the effect to fit the harness. Leave Minecraft wrappers, hooks, and reload plumbing to smoke tests.

In a CooParticlesAPI-style JVM project, the usual split is:

- offscreen layer:
  `renderer/shader/api`
  `renderer/shader/*`
- smoke layer:
  client managers
  resource reload
  world or HUD pass hooks
  code that reads `Minecraft.getInstance()` or `mainRenderTarget`
  runtime test registries such as `test/api` and `TestManager`

If a shader path cannot run without Minecraft-owned frame state, do not pretend it is a pure golden test. Keep it in smoke coverage and explain why.

## 2. Choose Kotlin or Java, then adapt applicable templates

Default rule:

- choose Kotlin when the module already uses Kotlin and includes Kotlin stdlib
- choose Java when render code is mainly Java or the build has no Kotlin stdlib

Do not force Kotlin into a Java-first module just because the skill examples started in Kotlin.

Use the matching language only (`.kt.template` below or its `.java.template` counterpart). Copy the relevant entry points and their dependencies into the project rather than depending on the skill directory:

- `assets/templates/ShaderTestExtension.kt.template`
- `assets/templates/OffscreenShaderGoldenTest.kt.template`
- `assets/templates/MinecraftShaderSmokeTest.kt.template`
- `assets/templates/ShaderSceneRunner.kt.template`
- `assets/templates/ShaderDebugCapture.kt.template`
- `assets/templates/ShaderBaselineComparator.kt.template`
- `assets/templates/ShaderProbeRecorder.kt.template`
- `assets/templates/ShaderCaptureManifestWriter.kt.template`
- `assets/templates/ShaderCaptureCli.kt.template`
- `assets/templates/shader-scene.sample.json` (screen-only syntax example; identity matrices and flat color cannot test world anchoring)
- [Spatial test plan](../assets/templates/shader-spatial-plan.md) for world-related effects, including depth-aware fullscreen passes. This is a checklist, not a tool request.

Include the separate same-package templates referenced by the selected tests: `ShaderTestRuntime`, `ShaderSceneManifest`, `ShaderRenderResult`, `ShaderPassCaptureResult`, `ShaderProbeResult`, `ShaderCompareResult` for the offscreen suite and `SmokeClientHarness` for client smoke tests. Keep each in its own source file under the project package. Follow [client authorization](agent-client.md#启动测试端) for the client harness only.

## 3. Create the deterministic scene manifests

Lock the inputs needed to reveal the intended behavior and a plausible failure. The sample manifest illustrates syntax only. Replace its camera, inputs, depth and pass layout as needed. Verify a control can expose the difference before relying on the scene.

For a world-space effect, use a 3D mesh scene with a patterned background and a partial occluder. Vary camera angle and distance at fixed phase, swap foreground/background depth at fixed pose, then vary time and live parameters separately. Never replace intended 3D behavior with a billboard or a screen overlay to fit the fixture.

For multi-pass pipelines, record:

- pipeline variant
- pass inputs
- bound textures
- global uniforms
- depth source

Keep manifest validation in the chosen JVM language so the same scene model powers JUnit tests, optional CLI runs, and AI-readable feedback generation.

## 4. Write offscreen tests first

Run each effect and [check its output](agent-render-rules.md#着色器效果测试). A generated template or a capture with no assertion is not a passing test. For visible effects inspect the composite against the intended experience, not just the manifest. Iterate on the scene, implementation or design as appropriate.

1. Create a scene manifest.
2. Render it through a hidden context and FBO.
3. Save the actual output into the test artifact directory.
4. Capture intermediate pass outputs and write probe data.
5. If a reviewed baseline exists, compare against it and write `metrics.json` plus `diff.png`.
6. Write `capture-manifest.json` so AI has one stable summary artifact.

For CooParticlesAPI-style APIs, the core offscreen seam usually lives around:

- `CooShaderProgram`
- `GlShader`
- `GlFrameBuffer`
- `VertexBuffer`
- `GlTexture`
- `ShaderPipe`
- `PipeLinker`

Tests at this layer should prove program compile/link, uniform upload, texture sampling, pipe graph wiring, and framebuffer output without asking Minecraft to own the frame.

## 5. Keep the AI loop machine-readable

Every render run should leave a stable artifact bundle that AI can read directly:

- `actual.png`
- `metadata.json`
- `capture-manifest.json`
- pass captures
- probe JSON

When a baseline exists, add:

- `diff.png`
- `metrics.json`

Do not make AI depend on free-form logs when JSON can express the result. Let Kotlin capture deterministic state. Let AI interpret the images and captured state.

## 6. Review baseline updates

Baseline updates are manual review points. Do not overwrite the expected image on a normal test run. A safe workflow is:

1. Run the test and collect `actual`, `expected`, `diff`, metrics, metadata, and pass captures.
2. Review the diff artifact.
3. Confirm the visual change is intentional.
4. Replace the baseline in a dedicated baseline-update change.

## 7. Add Minecraft smoke checks

Use authorized client checks when the affected result depends on Minecraft integration or the user requires them. An offscreen suite is not a prerequisite.

Smoke checks should verify client integration risks such as:

- resource load and reload
- correct render pass hook
- shader use after window resize
- cleanup on world exit or client shutdown
- live use of `mainRenderTarget`
- compatibility with runtime test group orchestration

One smoke scenario should prove one integration path. Record offscreen compilation, offscreen output, actual in-game draw submission, and final in-game appearance separately per [evidence rules](agent-render-rules.md#着色器效果测试). A smoke callback alone proves neither a draw nor its visible result.

## 8. Reuse existing runtime harnesses

Bind the mod's runtime test harness to the [verified client](minecraft-mcp-recovery.md#启动客户端) without launching a second client. For hidden runs, check the client's actual window visibility.

For CooParticlesAPI-style code:

- `TestOption` is a single smoke case unit
- `TestGroup` is a live-client scenario bundle
- `TestManager` is the registry and ticking coordinator

That harness is appropriate for smoke and demo validation, not for pixel-perfect offscreen golden comparison.

## 9. Keep artifact paths stable

Prefer a build-local artifact root such as `build/test-artifacts/shaders/`. Save at least:

- actual image
- expected image copy or reference
- diff image
- metrics JSON
- metadata JSON for driver, version, scene id, shader variant, and pass configuration

## 10. Split local and CI lanes

Recommended lanes:

- fast lane: compile-only or manifest validation checks
- gpu lane: offscreen tests
- smoke lane: Minecraft integration checks

If the project cannot guarantee stable GPU hardware in CI, keep golden tests behind an explicit lane or runner label.
