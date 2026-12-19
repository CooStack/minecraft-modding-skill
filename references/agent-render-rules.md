## Shader And Render Work

This skill also covers shader, framebuffer, render-pass, and RenderEntity workflows in Minecraft-adjacent JVM projects.

涉及世界定位或观察者反馈，选渲染方案前按[世界锚定与观察者反馈](vfx-review.md#世界锚定与观察者反馈)区分坐标参照、局部可见性与事件影响。把对应反例作为测试输入：固定事件并改变相机或深度，分别核对世界参照的投影和反馈触发。只读回整屏亮度不能证明二者正确。

### OpenGL and Iris compatibility

Do not hard-code GLSL `150`, `330`, or another shader version as a universal Minecraft baseline. Verify the OpenGL context version that the target Minecraft version and its active render backend actually request or guarantee, then choose a GLSL `#version` supported by that context. The declared GLSL version and every required shader or host-side OpenGL feature must not exceed that verified ceiling, even when the development GPU exposes a newer OpenGL version. If the target ceiling is unclear, inspect the exact game, loader, backend, and context-creation sources before selecting the shader version.

For Minecraft `26.3`, apply the backend and Iris notes in [references/minecraft-26.3.md](minecraft-26.3.md); RenderPearl or the presence of a Vulkan backend does not raise the OpenGL backend's guaranteed ceiling.

Perform a quick Iris impact check for every shader or render-path change. Require explicit Iris compatibility design and validation when any of these is true:

1. The user requests Iris compatibility and inspection proves the existing implementation or project framework does not already provide it.
2. The task creates a shader API or shader framework.
3. The task creates a RenderType-like rendering mode, render layer, pass type, or equivalent pipeline abstraction.

Reuse an existing Iris-compatible project path when one exists; do not add a parallel integration layer merely because the new code has a different name. Read [references/shader-compatibility.md](shader-compatibility.md) before implementing any triggered case.

### 着色器效果测试

**先定真实渲染路径，再定测试边界。** 从目标反推需要读取的场景信息、空间关系、时序和合成次序。区分目标游戏后端的真实限制与 MCP、模板或现成探针的限制。逐项核对输入、绘制能力和可观察输出。缺任一关键条件，探针只证明它覆盖的环节；扩展夹具或自行编写独立 OpenGL 实验，复用正式程序和必要的渲染链。不得为适配单次绘制而删掉输入、简化成另一种效果或把演示样例交付。简单路径确能表达目标时不强加额外通道。

新增、修改着色器或改变其实际输出的接线都必须在交付前主动执行效果测试，包括内嵌、生成源码和共享 include，不限改动大小。用户没提测试、没有 Minecraft MCP、未启动游戏或缺少现成测试套件都不能免测。

1. **实际执行。** 能独立运行的部分必须先做非交互测试。复用项目测试入口，缺失时补最小夹具。OpenGL 用符合目标约束的隐藏上下文和 FBO，加载本次实际着色器及依赖，按真实绑定传入固定场景、纹理和参数，执行绘制并回读；计算着色器派发后同步读回结果。其他后端用对应执行路径。不得用替代实现、空模板或只编译链接充数。
2. **先证明场景能揭错。** 从用户目标而非当前实现预定应变和不变的区域或数值。用已审基线或同条件对照，关闭关键作用或改变相关输入；若预期不同的结果仍无法区分，先查输入、绑定和观测方式。例如检验位移需要可追踪细节，纯色可测色值但不能证明采样位置。动态效果采多个关键时刻。排除未执行、意外空白、输出不随输入变化等假通过。无基线也要断言目标特征，不能把首次输出直接当正确答案。失败修复后重跑。按需用[离屏流程](workflow.md#4-write-offscreen-tests-first)。
3. **区分证据。** 尽量另测游戏挂接、重载及相关兼容状态。确实依赖游戏帧状态而无法独立复现的效果，说明依赖，按[客户端规则](agent-client.md#启动测试端)在获准测试端触发并核对画面，启动成功不算效果通过。报告实际命令、输入、预期与观察、图像或读回指标。缺权限、上下文不可用或测试跳过时继续可做的检查，明确阻塞和恢复条件；没有效果证据不得宣称验收完成。

**技术通过不等于视觉通过。** 可见输出必须亲自查看实际合成画面，动态检查连续表现；数值、单通道截图或成功回执不能代替。特效按[目标与试作](vfx-review.md#判断目标与完成度)独立判断设计，若效果按设计运行却仍不成立，重做设计再测。纯数据输出核对实际数据，不要求虚构画面。

For brightness, emissive layers, combat cues or visual comparisons, follow [同条件画面与预警核对](visual-evidence.md). Isolate builds, match the camera and check the fallback against authoritative gameplay. Without [client testing permission](../SKILL.md#verification-scope), use existing evidence and offline fixtures only; record missing observations.
