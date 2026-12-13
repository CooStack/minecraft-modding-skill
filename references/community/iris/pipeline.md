# 从加载到最终颜色

[索引和固定 SHA](index.md)。下文旧＝1.21.1，新＝26.4，路径相对 `common/src/main/java/net/irisshaders/iris/`。行号只对应表中提交。先定位最早出现偏差的环节，不要把“选中了包”“包已读入”“本次绘制走包程序”当成同一状态。

## 加载、失效和回退

1. `Iris.java` 旧 211–245、新 229–263 的 `loadShaderpack` 是包选择入口。先核对启用状态和配置名称，再查目录或压缩包、预处理和程序集。读包失败时可进入 `fallback`，不能根据配置按钮认定当前正在绘制光影。需要追具体文件时在声明表查 `ShaderPack#<init>`，调用表按同一外围类过滤；再沿 `IncludeGraph`、`ProgramSet`、`ShaderProperties` 查实际使用的文件和条件，不能只看磁盘上同名 GLSL。
2. `Iris.java` 旧 556–579、新 575–601：`reload` 与清理、重新读包、按当前世界准备管线相关。`pipeline/PipelineManager.java` 旧 27–48、新 26–48 负责准备，两个版本 83–93 负责销毁。维度变化、同名包重载、关闭再启用分别测试；缓存不能只用包名或布尔值作键。自有资源按管线代际释放，避免把上一世界的深度、投影或顶点布局留下。
3. `Iris.java` 旧 632–653、新 655–676：无包与构建 `IrisRenderingPipeline` 异常都可能得到 `VanillaRenderingPipeline`，后者还设置失败状态。`apiimpl/IrisApiV0Impl.java` 旧 26–40、新 39–53 的公开查询区分实际管线和阴影状态。定位失败时保存第一条加载或编译异常，而不是只有末尾原版画面。
4. 局部程序缺失是另一条路径。`shaderpack/programs/ProgramFallbackResolver.java:19–36` 顺 `ProgramId` 的 fallback 查找；`pipeline/IrisRenderingPipeline.java` 旧 645–699、新 710–759 还区分常规和阴影着色器创建。缺少某个专用程序不等于整个包被禁用。排查时记录请求的程序、实际命中的替代项和最后的编译结果。

## 绘制时序和资源所有权

以下行号均在 `pipeline/IrisRenderingPipeline.java`，表示方法内部观察点，并不保证每个包都开启所有阶段。回溯调用时从 `mixin/MixinLevelRenderer.java` 旧 83–126、155–158、290–296 或新 163–220、273–281、363–388 进入，检查具体注入点而非按文件顺序推断执行顺序。

| 观察点 | 旧 | 新 | 查什么 |
|---|---:|---:|---|
| `beginLevelRendering` | 846–1017 | 928–1052 | 主目标尺寸、清理与 begin，切换分辨率后重取资源 |
| `renderShadows` | 1019–1026 | 1054–1061 | 阴影绘制与 prepare；相机队列不能接收光源空间数据 |
| 手部之前的深度 | 1050 | 1081 | 不能代替手部绘制后的深度 |
| 透明之前与 deferred | 1053–1082 | 1084–1098 | 先复制深度，再进入 deferred；不是透明绘制完成后的场景 |
| `finalizeLevelRendering` | 1084–1090 | 1100–1107 | composite 后 final；晚画可保留自定义颜色，但不再自动接受此前的包后处理 |

`targets/RenderTargets.java` 旧 147–231、新 166–233：尺寸和深度变更走 `resizeIfNeeded`；`copyPreTranslucentDepth` 与 `copyPreHandDepth` 是两份不同时间的副本。旧 353、新 279、306、383 展示按附件取目标，新版显式传递 `target.alt()`。**输出附件槽不等于逻辑 colortex 编号**。逐次记录 draw buffers、实际主副面、是否翻转、源和目标尺寸、深度格式；不能一边写一边默认采样同一面。不要缓存裸纹理号直至下次启动。

`pipeline/CompositeRenderer.java` 旧 253–337、新 247–294 与 `pipeline/FinalPassRenderer.java` 旧 194–312、新 143–190 分开检查。黑屏时依次查第一次无效输入、写入目标、最终呈现，不要用强绑主 FBO 掩盖中间阶段错误。新版还应核对 `prepare` 和实际执行是否使用同一布局。

## 程序、绑定和 uniform

旧版 `pipeline/programs/ExtendedShader.java:128–175` 追应用与更新；`gl/program/ProgramUniforms.java:195–236,274,356` 区分批次更新和动态通知。新值在 CPU 上改变，不代表当前程序已上传；检查绑定的是哪一个程序、更新频率、是否切换世界或刚重载。跟踪 `CommonUniforms` 的动态与非动态注册，不能把 sampler 的纹理单元当成数值 uniform。

新版 `pipeline/IrisRenderingPipeline.java:305–313,502,608,669,950` 将自定义 uniform 与 `FrameUniforms`、pack sampler 和程序相连；`uniforms/buffer/FrameUniforms.java:32–78,92–151` 包括布局、开始帧、快照、回收和关闭。`pipeline/programs/ExtendedShader.java:184–202,260–326` 还按源、格式和深度等建立变体。核对帧快照、布局与实际顶点输入，不能假定原版 uniform 名会穿过程序替换。仅在当前后端证实可用时使用 GL 专属诊断；Vulkan 另查 `VulkanShaderPatcher`、`VulkanShaderBindings` 和 `VulkanWorldCommands`，不要把 GL 状态恢复当成跨后端方案。
