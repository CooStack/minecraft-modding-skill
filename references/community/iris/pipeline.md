# 从加载到最终颜色

[索引和固定 SHA](index.md)。下文旧＝1.21.1，新＝26.4，路径相对 `common/src/main/java/net/irisshaders/iris/`。行号只对应表中提交。依次核对配置选包、读包结果和本次绘制实际使用的程序，定位最早出现偏差的环节。

## 加载、失效和回退

1. `Iris.java` 旧 211–245、新 229–263 的 `loadShaderpack` 是包选择入口。先核对启用状态和配置名称，再查目录或压缩包、预处理和程序集。读包失败时可进入 `fallback`，此时查实际管线。需要追具体文件时在声明表查 `ShaderPack#<init>`，调用表按同一外围类过滤；再沿 `IncludeGraph`、`ProgramSet`、`ShaderProperties` 查实际使用的 GLSL 文件和生效条件。
2. `Iris.java` 旧 556–579、新 575–601：`reload` 与清理、重新读包、按当前世界准备管线相关。`pipeline/PipelineManager.java` 旧 27–48、新 26–48 负责准备，两个版本 83–93 负责销毁。维度变化、同名包重载、关闭再启用分别测试；即使包名和启用状态相同，缓存也要区分不同的管线实例。自有资源按管线代际释放，避免把上一世界的深度、投影或顶点布局留下。
3. `Iris.java` 旧 632–653、新 655–676：无包与构建 `IrisRenderingPipeline` 异常都可能得到 `VanillaRenderingPipeline`，后者还设置失败状态。`apiimpl/IrisApiV0Impl.java` 旧 26–40、新 39–53 的公开查询区分实际管线和阴影状态。回退到原版画面时，保存第一条加载或编译异常。
4. 局部程序缺失是另一条路径。`shaderpack/programs/ProgramFallbackResolver.java:19–36` 顺 `ProgramId` 的 fallback 查找；`pipeline/IrisRenderingPipeline.java` 旧 645–699、新 710–759 还区分常规和阴影着色器创建。包仍可使用替代程序。排查时记录请求的程序、实际命中的替代项和最后的编译结果。

## 绘制时序和资源所有权

以下行号均在 `pipeline/IrisRenderingPipeline.java`，按目标包启用的阶段选择方法内的观察点。回溯调用时从 `mixin/MixinLevelRenderer.java` 旧 83–126、155–158、290–296 或新 163–220、273–281、363–388 进入，按注入位置和触发条件确定执行顺序。

| 观察点 | 旧 | 新 | 查什么 |
|---|---:|---:|---|
| `beginLevelRendering` | 846–1017 | 928–1052 | 主目标尺寸、清理与 begin，切换分辨率后重取资源 |
| `renderShadows` | 1019–1026 | 1054–1061 | 阴影绘制与 prepare；相机队列不能接收光源空间数据 |
| 手部之前的深度 | 1050 | 1081 | 副本不含手部；需要手部遮挡时另取绘制后的深度 |
| 透明之前与 deferred | 1053–1082 | 1084–1098 | 先复制深度，再进入 deferred；此时尚未绘制透明物体 |
| `finalizeLevelRendering` | 1084–1090 | 1100–1107 | composite 后 final；晚画可保留自定义颜色，但不再自动接受此前的包后处理 |

`targets/RenderTargets.java` 旧 147–231、新 166–233：尺寸和深度变更走 `resizeIfNeeded`；`copyPreTranslucentDepth` 与 `copyPreHandDepth` 是两份不同时间的副本。旧 353、新 279、306、383 展示按附件取目标，新版显式传递 `target.alt()`。**按 draw buffers 核对输出附件槽到逻辑 colortex 的映射。** 逐次记录实际主副面、是否翻转、源和目标尺寸、深度格式；写入时先核对采样源，避免同一面同时读写。目标重建后重新取得纹理号。

`pipeline/CompositeRenderer.java` 旧 253–337、新 247–294 与 `pipeline/FinalPassRenderer.java` 旧 194–312、新 143–190 分开检查。黑屏时依次查第一次无效输入、写入目标、最终呈现，不要用强绑主 FBO 掩盖中间阶段错误。新版还应核对 `prepare` 和实际执行是否使用同一布局。

## 程序、绑定和 uniform

旧版 `pipeline/programs/ExtendedShader.java:128–175` 追应用与更新；`gl/program/ProgramUniforms.java:195–236,274,356` 区分批次更新和动态通知。CPU 值改变后，查当前绑定程序、上传时机和更新频率，尤其注意切换世界或刚重载的帧。跟踪 `CommonUniforms` 的动态与非动态注册，分别核对 sampler 绑定的纹理单元和数值 uniform 的值。

新版 `pipeline/IrisRenderingPipeline.java:305–313,502,608,669,950` 将自定义 uniform 与 `FrameUniforms`、pack sampler 和程序相连；`uniforms/buffer/FrameUniforms.java:32–78,92–151` 包括布局、开始帧、快照、回收和关闭。`pipeline/programs/ExtendedShader.java:184–202,260–326` 还按源、格式和深度等建立变体。核对帧快照、布局与实际顶点输入，并在替换后的程序中重新查 uniform 名称。仅在当前后端证实可用时使用 GL 专属诊断；Vulkan 另查 `VulkanShaderPatcher`、`VulkanShaderBindings` 和 `VulkanWorldCommands`，按该后端的命令和绑定方式恢复状态。
