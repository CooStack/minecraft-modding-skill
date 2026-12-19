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

**按空间关系选测试，不按绘制原语选。** 黑洞、体积云、激光、魔法阵、空间扭曲、水面、折射、冲击波等只要与世界位置、表面、视线或深度有关，必须主动选三维网格场景，放入可追踪纹理的背景和能局部遮挡的实体几何，不能只测二维全屏图。全屏重建世界射线或深度可以是正式实现；不得为迁就工具把真正的三维效果降为 Billboard、纯二维贴图或屏幕空间假象。纯 HUD、屏幕调色不套用空间测试；混合效果分别核对主体和观察者反馈。

固定世界锚点、相位和随机源，分别改变角度、远近、偏离视轴程度；同镜位把遮挡物移至效果前后，核对露出边缘、遮挡区与背景的视差、透射或终止位置；再固定相机扫时间和实际动态参数，检查起止、极值与连续性。相机与场景颜色、深度和正式管线必须同步；有深度纹理不等于已参与测试。按[世界锚定与观察者反馈](vfx-review.md#世界锚定与观察者反馈)补充适用的掠视、穿越和离屏反例。可用[空间测试计划](../assets/templates/shader-spatial-plan.md)记录预期与证据。

1. **实际执行。** 能独立运行的部分必须先做非交互测试。复用项目测试入口，缺失时补最小夹具。OpenGL 用符合目标约束的隐藏上下文和 FBO，加载本次实际着色器及依赖，按真实绑定传入固定场景、纹理和参数，执行绘制并回读；计算着色器派发后同步读回结果。其他后端用对应执行路径。不得用替代实现、空模板或只编译链接充数。
2. **先证明场景能揭错。** 从用户目标而非当前实现预定应变和不变的区域或数值。用已审基线或同条件对照，关闭关键作用或改变相关输入；若预期不同的结果仍无法区分，先查输入、绑定和观测方式。例如检验位移需要可追踪细节，纯色可测色值但不能证明采样位置。动态效果采多个关键时刻。排除未执行、意外空白、输出不随输入变化等假通过。无基线也要断言目标特征，不能把首次输出直接当正确答案。失败修复后重跑。按需用[离屏流程](workflow.md#4-write-offscreen-tests-first)。
3. **四项分别取证。** ① 离屏编译：实际源码版本、上下文与编译链接结果；② 离屏画面：同条件对照、关键帧合成图与读回；③ 游戏提交：按[客户端规则](agent-client.md#启动测试端)在获准测试端真实触发，关联目标帧、阶段、程序、目标附件与实际 draw/dispatch 调用，不能用加载日志、注册、绑定或进入回调代替；④ 游戏视觉：查看同一构建游戏内最终合成与动态过程，对照设计复核空间关系和玩法反馈。提交不保证可见，截图不证明具体调用归属。尽量另测重载及相关兼容状态。逐项报输入、预期、观察和证据位置；未授权、依赖游戏无法离屏复现、未捕获或跳过时，说明缺口与恢复条件，继续可做的检查，不跨项推定通过。没有效果证据不得宣称验收完成。

**所有可见着色器都要独立回答下面两个问题。** 离屏试作和目标环境最终合成分别判断。先直接看未标注的全幅原图和原速片段，记录第一眼看到的主体、发生的变化和最可疑之处，再对照需求、实现与数据，避免用设计说明替画面补全。纯数据输出核对实际数据。

1. **画面兑现了用户的哪些要求？** 逐项回读原话、指定参考与返工意见。各找出能区分目标和最容易误认的普通效果的画面证据，指出哪处形态、光影、层次、运动或环境响应让差别成立。在预期使用尺度比较最关键的一刻和前后变化。若只能描述采用了什么算法、出现了哪些元素，或目标靠命名和讲解才能成立，退回设计。用户认可的表现退步也要修。特效另按[目标与试作](vfx-review.md#判断目标与完成度)和[实机与逐项验收](vfx-review.md#实机与逐项验收)执行。
2. **哪一处最可能穿帮？** 主动寻找最不利的正常使用条件，记录实际挑战的镜位、背景或输入。按原分辨率沿主体外侧留白、完整轮廓、连接处、前后层交界和画面边缘复查，再在运动中检查出现、遮挡、切换和消失。留意意外露出的绘制边界、重复纹理、接缝、错误透视、残色、闪断和拖影。对照开关或只换一个条件，判断异常是否随载体、屏幕或采样边界移动。明确设计的硬边与刻意抽帧按目标核对。不能只看中心或用远景、暗底、裁图掩掉反例。

两项各给出具体画面位置或帧段、观察和结论。穿帮按[多机位审查与修复](vfx-review.md#实机与逐项验收)执行，判断流畅性须核实原速录像实采至少 24 FPS。可见穿帮或需求落空即失败，修后复看原失败条件和普通玩法。缺少必要画面先补采，受阻标未验证。两个结论都通过才可称画面验收通过。

For brightness, emissive layers, combat cues or visual comparisons, follow [同条件画面与预警核对](visual-evidence.md). Isolate builds, match the camera and check the fallback against authoritative gameplay. Without [client testing permission](../SKILL.md#verification-scope), use existing evidence and offline fixtures only; record missing observations.
