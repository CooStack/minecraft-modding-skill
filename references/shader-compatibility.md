# Minecraft Shader Compatibility

Use this reference for shader, framebuffer, post-process, shader API, and RenderType-like rendering work across Minecraft versions.

## Compatibility scope

Run a quick Iris impact check for every shader or render-path change. Perform full Iris compatibility design and validation when:

1. The user requests Iris support or the change affects a supported Iris path, including reuse of an existing integration.
2. The task creates a shader API or shader framework.
3. The task creates a RenderType-like rendering mode, render layer, pass type, or equivalent pipeline abstraction.

Before adding Iris-specific code, search existing shader managers, render layers, callbacks, optional integration modules, and extension packages. Reuse the established path when it already owns Iris compatibility.

## OpenGL and GLSL ceiling

Determine the OpenGL context version that the target Minecraft version and active render backend actually request or guarantee. Select a GLSL `#version` supported by that context; do not treat `150`, `330`, or any other version as a universal baseline. The shader declaration must not exceed the verified GLSL ceiling, and development-machine support for newer OpenGL versions or extensions does not raise it.

Do not use required-path features that exceed the verified OpenGL or GLSL ceiling, including:

- GLSL declarations or syntax newer than the selected compatible version
- shader stages that the target context does not provide
- buffer layouts, storage bindings, image operations, atomic operations, or memory barriers introduced after the target context version
- direct-state-access, persistent mapping, or other host APIs unavailable in the target context
- LWJGL OpenGL imports or calls for a version newer than the target context

Do not depend on an extension merely because the local driver exposes it. The required path must work within the capabilities guaranteed by the target game context.

Prefer the lowest GLSL version that satisfies the requested effect within the verified context ceiling. Use vertex/fragment shaders, uniforms or supported uniform buffers, VBO/VAO input, textures, framebuffer attachments, and multi-pass ping-pong rendering when they fit the target context. Replace unsupported compute work with CPU preparation or fragment-pass processing; replace unsupported shader storage with compatible buffers, textures, or explicit pass inputs.

## Iris compatibility boundaries

When full Iris compatibility is triggered:

按[空间合成](spatial-composition.md#确认实际顺序)分别追踪光影关闭与开启路径。检查 MRT 的片元输出位置、draw buffers 到实际颜色附件的映射、各附件语义与写掩码、切换或翻转后的读取方。不得盲写材质、法线等辅助附件，也不能假定只写第一路就能满足延迟光照。按已确认的输出契约接入，无法满足时另选安全阶段或独立目标。分清阴影重绘与主视图，不重复消费相机特效；需要投影时独立验证。核实深度复制在何时包含哪些层，追到后处理和最终合成，检查覆盖、重复混合及曝光变化。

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

1. The target Minecraft version without Iris.
2. Iris installed with shader packs disabled.
3. Iris installed with each user-specified real shader pack enabled. Only if none is specified, select and identify a representative real pack. Limit conclusions to tested configurations.
4. Resource reload, window resize, world join/leave, and effect enable/disable transitions.
5. No black frame, stale framebuffer, depth corruption, missing geometry, state leakage, or broken final composite.

对同一构建、同一场景分别拍光影关和开，每组再对照特效关和开。用加载与回退日志、运行时实际激活的包和管线状态、最终画面的可辨光影特征交叉确认，记录包版本及配置。只有安装记录、菜单勾选或文件名不算生效。指定包缺失、回退、降级或无法确认时，标出失败或未验证项；别的包、离屏复现和禁用效果均不能代验。

每组都在玩家主画面按阶段核对每个承诺的变化。局部空间效果可让同一地标先后进入作用区、被遮挡再露出，比较该点的颜色、偏折或透射。若基础几何和粒子仍在、需要合成的部分消失，单列后者失败，沿[实际绘制顺序](spatial-composition.md#确认实际顺序)追到第一次丢失的位置。独立机位可查运动和遮挡，不代替主画面的最终输出。

Compile shaders against the selected GLSL version, run the required path on the OpenGL context guaranteed by the target Minecraft version and render backend, and scan shader and host sources for declarations, syntax, or LWJGL calls above that ceiling. Record any untested matrix entry instead of claiming compatibility.
