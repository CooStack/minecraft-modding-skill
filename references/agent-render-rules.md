## Shader And Render Work

This skill also covers shader, framebuffer, render-pass, and RenderEntity workflows in Minecraft-adjacent JVM projects.

实体运动、程序骨或动画接入先按[实体动画实操](entity-animation.md)核对本帧时间、插值端点与最终姿态。实体表面附着效果缺失、错位或串姿时，先按[原版与 GeckoLib 渲染路径](community/geckolib/entity-overlays.md)核对实际渲染器、状态提取、姿态消费与延迟绘制。仅按工程已有路径选入口。

涉及世界定位或观察者反馈，选渲染方案前按[世界锚定与观察者反馈](vfx-review.md#世界锚定与观察者反馈)区分坐标参照、局部可见性与事件影响。把对应反例作为测试输入：固定事件并改变相机或深度，分别核对世界参照的投影位置和反馈触发条件。整屏亮度只作辅助读数。

### OpenGL and Iris compatibility

Do not hard-code GLSL `150`, `330`, or another shader version as a universal Minecraft baseline. Verify the OpenGL context version that the target Minecraft version and its active render backend actually request or guarantee, then choose a GLSL `#version` supported by that context. The declared GLSL version and every required shader or host-side OpenGL feature must not exceed that verified ceiling, even when the development GPU exposes a newer OpenGL version. If the target ceiling is unclear, inspect the exact game, loader, backend, and context-creation sources before selecting the shader version.

For Minecraft `26.3`, apply the backend and Iris notes in [references/minecraft-26.3.md](minecraft-26.3.md); RenderPearl or the presence of a Vulkan backend does not raise the OpenGL backend's guaranteed ceiling.

每次改着色器或渲染路径先按[Iris 适用范围](shader-compatibility.md#compatibility-scope)判断，命中则实现前读完整兼容规则。复用已有接入不免验。世界特效涉及遮挡、透射或场景形变时，按[空间合成](spatial-composition.md)查实际读写顺序并设计反例。

透明渐变逐帧对照驱动值、实际提交的顶点或纹理精度、材质裁切阈值和多层叠加后的画面。查同刻量化、重复提交、剔除和曝光，记录首个可见跳变。光影问题用反馈对应的包、版本和设置追实际选用的改色、采光与深度分支；固定构图对照开关、昼夜和相关天气，分开检查实体材质、发光层与雾。不得靠改玩家的光影包通过验收。

### 着色器效果测试

**先按[实际影响](agent-development.md#按影响选择验证)划定范围。** 新增或改变着色器输出必须实测效果。直接修改、内嵌、生成源码、共享 include 和渲染接线都要追到受影响的使用者。仅改注释且核实不影响生成或运行时，不启动渲染测试。没有 Minecraft MCP、未启动游戏或缺少现成测试套件时，主动用能验证目标的等效方法。

**游戏画面以目标客户端最终合成为准。** 交付游戏内世界效果或影响世界遮挡的后处理时，必须主动执行[实机介质换序](spatial-composition.md#实机介质换序)，在获准的游戏内逐项检查玻璃、水、云各作前景和背景，按[六项记录](../assets/templates/shader-spatial-plan.md#实机介质换序记录)给出证据。独立 OpenGL/FBO 只验证所供输入下的程序表现，不能签收游戏画面。遵守客户端授权和[取景策略](minecraft-mcp-evidence.md#多机位录像)；缺环境、缺介质或采不到目标层时保留缺项。纯离线试作仅报离线结果，纯 HUD、无空间关系的调色或纯数据计算不套世界遮挡矩阵。

**先定真实渲染路径，再定测试边界。** 从目标反推需要读取的场景信息、空间关系、时序和合成次序。区分目标游戏后端的真实限制与 MCP、模板或现成探针的限制。逐项核对输入、绘制能力和可观察输出。缺任一关键条件时标明探针覆盖范围，扩展夹具或自行编写独立 OpenGL 实验，复用正式程序和必要的渲染链。不得为适配单次绘制而删掉输入、简化成另一种效果或把演示样例交付。简单路径确能表达目标时不强加额外通道。

**按空间关系选测试，不按绘制原语选。** 黑洞、体积云、激光、魔法阵、空间扭曲、水面、折射、冲击波等只要与世界位置、表面、视线或深度有关，必须主动选三维网格场景，放入可追踪纹理的背景和能局部遮挡的实体几何，不能只测二维全屏图。全屏重建世界射线或深度可以是正式实现；不得为迁就工具把真正的三维效果降为 Billboard、纯二维贴图或屏幕空间假象。纯 HUD、屏幕调色不套用空间测试；混合效果分别核对主体和观察者反馈。

固定世界锚点、相位和随机源，分别改变角度、远近、偏离视轴程度；同镜位把遮挡物移至效果前后，核对露出边缘、遮挡区与背景的视差、透射或终止位置；再固定相机扫时间和实际动态参数，检查起止、极值与连续性。相机与场景颜色、深度和正式管线必须同步；依赖深度时，核对实际绑定及遮挡变化对输出的影响。按[世界锚定与观察者反馈](vfx-review.md#世界锚定与观察者反馈)补充适用的掠视、穿越和离屏反例。可用[空间测试计划](../assets/templates/shader-spatial-plan.md)记录预期与证据。

1. **实际执行。** 能独立判定时可用非交互测试，已有等效证据不重复搭建夹具。复用项目入口，缺失时补足。例如 OpenGL 可用符合目标约束的隐藏上下文和 FBO，加载本次实际着色器及依赖，按真实绑定传入固定场景、纹理和参数，执行绘制并回读；计算着色器派发后同步读回结果。其他后端用对应执行路径。不得用替代实现、空模板或只编译链接充数。
2. **先验证场景能揭错。** 按用户目标独立预定应变和不变的区域或数值。用已审基线或同条件对照，关闭关键作用或改变相关输入；若预期不同的结果仍无法区分，先查输入、绑定和观测方式。例如测色值可用纯色，查采样位置与位移须用可追踪的细节。动态效果采多个关键时刻。排除未执行、意外空白、输出不随输入变化等假通过。无基线也要断言目标特征，不能把首次输出直接当正确答案。失败修复后重跑。按需用[离屏流程](workflow.md#4-write-offscreen-tests-first)。
3. **四类证据按适用项分判。** ① 离屏编译：实际源码版本、上下文与编译链接结果；② 离屏画面：同条件对照、关键帧合成图与读回，涉及空间遮挡按[介质分验](spatial-composition.md#同场景视觉验收)；③ 游戏提交：按[客户端规则](agent-client.md#启动测试端)在获准测试端真实触发，关联目标帧、阶段、程序、目标附件、深度、混合与实际 draw/dispatch 调用，不能用加载日志、注册、绑定、进入回调或截图代替；④ 游戏视觉：查看同一构建游戏内最终合成与动态过程，确认可见贡献，对照设计复核空间关系和玩法反馈。影响重载或兼容状态时另测。逐项报输入、预期、观察和证据位置；必要证据受阻时说明缺口与恢复条件，继续可做的检查，不跨项推定通过。没有效果证据不得宣称验收完成。

**所有可见着色器都要独立回答下面两个问题。** 离屏试作和目标环境最终合成分别判断。先直接看未标注的全幅原图和原速片段，记录第一眼看到的主体、发生的变化和最可疑之处，再对照需求、实现与数据，避免用设计说明替画面补全。纯数据输出核对实际数据。

1. **画面兑现了用户的哪些要求？** 逐项回读原话、指定参考与返工意见。各找出能区分目标和最容易误认的普通效果的画面证据，指出哪处形态、光影、层次、运动或环境响应让差别成立。在预期使用尺度比较最关键的一刻和前后变化。若只能描述采用了什么算法、出现了哪些元素，或目标靠命名和讲解才能成立，退回设计。用户认可的表现退步也要修。特效另按[目标与试作](vfx-review.md#判断目标与完成度)和[实机与逐项验收](vfx-review.md#实机与逐项验收)执行。
2. **哪一处最可能穿帮？** 主动寻找最不利的正常使用条件，记录实际挑战的镜位、背景或输入。按原分辨率沿主体外侧留白、完整轮廓、连接处、前后层交界和画面边缘复查，再在运动中检查出现、遮挡、切换和消失。留意意外露出的绘制边界、重复纹理、接缝、错误透视、残色、闪断和拖影。对照开关或只换一个条件，判断异常是否随载体、屏幕或采样边界移动。明确设计的硬边与刻意抽帧按目标核对。不能只看中心或用远景、暗底、裁图掩掉反例。

两项各给出具体画面位置或帧段、观察和结论。穿帮按[多机位审查与修复](vfx-review.md#实机与逐项验收)执行。可见穿帮或需求落空即失败，修后复看原失败条件和关联玩法。缺少必要画面标未验证；低采样和漏采按[连续运动](visual-evidence.md#连续运动)处理。两个结论都通过才可称画面验收通过。

For brightness, emissive layers, combat cues or visual comparisons, follow [同条件画面与预警核对](visual-evidence.md). Isolate builds, match the camera and check the fallback against authoritative gameplay. Without [client testing permission](../SKILL.md#verification-scope), use existing evidence and offline fixtures only; record missing observations.
