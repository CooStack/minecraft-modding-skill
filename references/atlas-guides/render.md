# 客户端配方：渲染、模型、GPU、粒子、界面、重载与声音

从 [1.21.1 Atlas](../minecraft-1.21.1/atlas/index.md) 或 [26.4 Atlas](../minecraft-26.4/atlas/index.md) 进入。下文 `类:行` 使用各版 SQLite `meta` 指向的 Java 源码包内的行号。按任务查所属类，再按方法定位重载；私有方法只用于追踪原版客户端的调用链。加载器注册事件、渲染钩子及映射需对照项目依赖。服务端只传效果参数，不加载客户端渲染器或音频对象。

| 要实现 | 1.21.1 起点 | 26.4 起点 | 输入和产物 |
|---|---|---|---|
| [实体附着效果与渲染路径分叉](../community/geckolib/entity-overlays.md) | 原版活体 `LivingEntityRenderer.render` | 从实际渲染器查 `extractRenderState`、`submit` | 实体和帧内进度 → 姿势、材质、光照和几何 |
| 手持物、地面物品外观 | `ItemRenderer.renderStatic` | `ItemModelResolver.updateForTopItem` | 栈、展示上下文、持有者、种子 → 当前外观 |
| 自绘面片 | `MultiBufferSource.getBuffer` | 优先 `SubmitNodeCollector`；独立通道才看 `RenderPass` | 顶点、材质和变换 → 批次或绘制指令 |
| 动画粒子 | `TextureSheetParticle` | `SingleQuadParticle`、`ParticleResources` | 类型参数 → 实例 → 动画帧和四边形 |
| 滚动面板 | `Screen.render` | `Screen.extractRenderState` | 布局和鼠标 → 裁剪后的内容及提示 |
| 切资源包后更新缓存 | `SimplePreparableReloadListener` | 同名类，`reload` 签名不同 | 资源快照 → 准备结果 → 替换旧数据 |
| 循环环境音 | `SoundManager.play` | 同名方法返回 `PlayResult` | 事件、位置、类别 → 可停止的实例 |

## 1. 实体附着：跟随模型部件，避免坐标漂移

**1.21.1**：世界总入口是 `LevelRenderer.renderLevel:906`。随身装饰从实体渲染阶段的 `LivingEntityRenderer.render:52` 查起。它先做实体朝向、缩放和原点调整，`setupAnim:117` 设置本次动画，随后按 `RenderType` 取 `VertexConsumer:124`，`renderToBuffer:126` 接收姿势、光照、覆盖纹理和颜色。需要贴着动画部件的效果应在姿势就绪后使用该模型，复用调用方的光照与矩阵，不重复做实体世界平移。

**26.4**：`LevelRenderer.render:171` 在 188 行调用 `submitFeatures:323`，实体和方块实体分别进入 `submitEntities:1101`、`submitBlockEntities:1112`。`EntityRenderer.extractRenderState:161` 和 `LivingEntityRenderer.extractRenderState:240` 是从实体读取数据的位置；扩展状态时先保留父类填充，再写入插值后的角度、颜色、可见性等。每次都覆盖可选值，包括无装备、无目标的分支。`LivingEntityRenderer.submit:72` 在 95 行把模型、状态、姿势、材质、光照和覆盖参数交给 `submitModel`；99 行才为后续层设置动画。**读取共享模型的部件变换前，确认当前实体的姿势已应用。** 实际绘制可延后执行，回调使用已提取的状态，禁止重新读取可变实体。

**把挂件固定在子部件上**：保存 `PoseStack` → 从当前坐标系尚未应用的第一层开始，按父到子调用 `ModelPart.translateAndRotate` → 追加挂件自身偏移 → 绘制或提交 → 在退出时恢复栈。两版分别见 `ModelPart:148`、`:163`，枢轴位移已除以 16；手写同样的换算会缩小两次。若直接调用部件的 `render`，注意它自身也应用局部变换。`resetPose`（53 / 59）恢复该部件的初始姿势；自管模型切换实体时须清除上一实体的附加旋转。仅某个部件偏移时先查父链和枢轴，全体随视角漂移时查相机平移是否重复。

## 2. 物品模型：同一个栈为什么在手里和界面不同

- **1.21.1**：`ModelManager.getModel:81` 按模型键查烘焙结果。要追踪最终外观，从 `ItemRenderer.renderStatic:225,238` 的完整路径看 251 行调用的 `getModel:210`。后者在 221 行以栈、客户端世界、持有者、种子解析 `getOverrides().resolve`。`render:102` 还根据展示情境处理特殊模型并在 124 行做居中平移。预览与手持不一致时先比较展示上下文、持有者和世界，不要直接替换全局模型。
- **26.4**：有生命持有者选 `ItemModelResolver.updateForLiving:30`，其他实体看 `updateForNonLiving:34`；通用入口 `updateForTopItem:38` 先 `output.clear():46` 再判断空栈，因此空栈也要走清理。64 行把更新委托给所选物品模型，产物是 `ItemStackRenderState`，由 `submit:107` 提交各层。复用输出时先提交当前物品的各层，再为下一个物品做顶层更新。
- **缓存边界**：长期保存逻辑资源标识，资源重载后按标识重新取烘焙对象。换包后才变成缺失模型时，先检查 `ModelManager.reload` 和应用时机，再查自己的长期引用；只在某种展示情境失败，优先查状态解析。

## 3. 自绘几何与 GPU：先确定谁拥有批次

**借用原版批次（1.21.1）**：按目标材质选择 `RenderType`，向 `MultiBufferSource.getBuffer(type)` 返回的消费者完整写入该格式要求的属性。`MultiBufferSource.BufferSource` 在切换共享类型时可能结束上一批（45、57 行），`endBatch():76` 会处理多个类型，指定类型的版本在 84 行；96 行对需要排序的面片执行 `sortQuads`。因此不要跨类型切换保留旧消费者，也不要在单个附件中刷新调用方的整个批次。半透明顺序错误先查材质的排序、混合、深度写入和批次边界，不靠重复绘制掩盖。

**独立网格**：`BufferBuilder.build`（48 / 65）允许空批返回空值；`buildOrThrow`（57 / 74）要求有结果。裁剪后可能零顶点就走前者并跳过绘制。1.21.1 的 `BufferUploader.drawWithShader:24` 消费 `MeshData`，调用前要准备匹配的着色器和纹理。下一帧不可复用已消费的网格；迁移时按新版入口重新核对提交路径。

**26.4 独立索引绘制**：已有材质先查 `RenderType.prepare:61`。确实需要自管 GPU 通道时，按以下顺序检查：

1. 确认目标附件、清除或保留策略以及深度需求；用 `CommandEncoder.createRenderPass(RenderPassDescriptor):86` 开始通道。叠加已有画面时，不要误清空输入画面。
2. `RenderPass.setPipeline:35` 接收 `CompiledRenderPipeline`。`setUniform:37–43` 可按名称绑定纹理视图、可选采样器、缓冲或切片；核对名称和缓冲布局，手头只有资源 ID 时先解析出对应的 GPU 视图。
3. `setVertexBuffer:53` 传槽位和 `GpuBufferSlice`，`setIndexBuffer:55` 传缓冲和索引类型。`drawIndexed:57` 的顺序是索引数、实例数、首索引、顶点偏移、首实例。首参按索引元素计数；单实例从零开始时后三项为零、实例数为一。裁剪参数 `enableScissor:49` 是位置加宽高，与 GUI 的两个角不同。
4. `RenderPass:19` 可关闭，先结束自己创建的通道，再由编码器所有者调用 `CommandEncoder.submit:17`。不要提交借来的编码器或释放调用方的附件。通道结束后 GPU 仍可能在使用缓冲，复用前须满足实际后端的同步约束。

新增管线、通道或渲染层时，除上述接口契约外，还须核对目标后端的 GLSL 支持和 Iris 路径，见 [着色器兼容性](../shader-compatibility.md)。

## 4. 动画粒子：从生成到首帧

1. 先配类型参数和客户端 provider。`ParticleEngine.createParticle`（352 / 48）经 `makeParticle` 查 provider，缺失会返回空值（369 / 64）。26.4 从 `resourceManager.getProvider(options)` 获取，创建时还传入随机源。引擎创建路径已经负责入队，不要对返回值再调用一次 `add`。
2. `add` 先把新粒子写入 `particlesToAdd`。`tick` 更新已有粒子后，才于 1.21.1 的 406–407 行或 26.4 的 99–100 行取出新粒子，加入可绘制集合。因此构造时就应设置寿命、初始尺寸和首帧；需要按年龄换帧时，在存活更新后调用 `setSpriteFromAge`。旧版看 `TextureSheetParticle:50`，新版看 `SingleQuadParticle:119`，均按 `sprites.get(age, lifetime)` 选帧。
3. 1.21.1 的 `SingleQuadParticle.render:32` 写入顶点；26.4 的 `ParticleEngine.extract:122` 按粒子集合提取可见状态，`SingleQuadParticle.extract:57` 在 85 行把四边形加入状态。两版位置公式都是 `lerp(partialTick, 上次位置, 当前位置) - 相机位置`，先用双精度相减，再转浮点（44–46 / 71–73）。自定义运动时同步维护旧位置；复用此路径就不要预先减相机坐标。
4. 换包后错帧：旧版查 `ParticleEngine.reload:246` 和 `rebind:308`，新版查 `ParticleResources.reload:230` 和 `rebind:291`。保留用于选帧的 `SpriteSet`，重载后从重新绑定的集合选帧，清除旧图集的单帧缓存。能创建但看不到时依次检查寿命、分组限制、入队时机、可见性裁剪、透明度和材质；无需先改纹理加载。

## 5. GUI：滚动列表、文字与提示层

**容器分段绘制**：先按[玩家区规范](../agent-art.md#容器界面)选择对应资源。Java 1.21.1 `ContainerScreen.renderBg:35–36` 和 26.4 `ContainerScreen.extractBackground:25–26` 都分两次绘制箱子背景，第二段随上方行数移动。复用时核对当前版本的资源标识、槽位原点和前景流程，不整屏叠画。

**箱子和个人背包可由资源包分别换肤。** 以 1.21.1 默认资源为例，箱子从 `generic_54.png` 逻辑坐标 `(0,126)` 取 `176×96`，含标题留白。个人背包 `InventoryScreen.renderBg:103` 用 `inventory.png`。两图从 `(0,139)` 和 `(0,83)` 起的 `176×83` 槽区及底边像素相同，但再往上取相同高度就会带入不同图案。若跟随个人背包，可从后者取槽区，另处理标题和接缝；首格物品原点相对该片段为 `(8,1)`。更换版本、布局或资源包后，重新核对所用背景、裁剪范围和槽位原点。

**1.21.1**：`Screen.render:120` 自己调用 `renderBackground:121`，再处理控件。自绘时确定背景、内容与控件的顺序，不要手绘背景后再无条件调用一次完整父流程。文字用 `GuiGraphics.drawString:266`，图片用 `blit`；`GuiGraphics:122` 会结束缓冲批次，不要每画一行就刷新。

**26.4**：外层 `Screen.extractRenderStateWithTooltipAndSubtitles:111` 先提取背景，再调用 `extractRenderState:120` 遍历控件。通常覆盖内容提取方法并保留父类控件处理，不重复提取背景。`GuiGraphicsExtractor.mouseX/mouseY` 取当前鼠标，`pose:157` 是二维 `Matrix3x2fStack`，文字用 `text:263`，图片看 `blit:327` 起的重载。这里收集本帧状态，实际画面要在后续绘制完成后检查。

**列表配方**：在未施加滚动偏移时设置 `enableScissor(left, top, right, bottom)`（154 / 169），保存矩阵，向上平移滚动量，仅处理与视口相交的行，随后恢复矩阵并 `disableScissor`，最后处理不应被裁掉的提示。两版裁剪都是栈，提前返回也要配对恢复。命中检测先检查鼠标在视口内，再按 `floor((mouseY - top + scroll) / rowHeight)` 求行并检查范围；绘制变换不会自动改写业务命中坐标。文字能滚动而点击错行就先查偏移符号和 GUI 缩放，不要混入物理像素。

## 6. 资源重载：一次解析，整批发布

两版 `SimplePreparableReloadListener.reload`（9 / 10）都把 `prepare` 的结果传给准备屏障（18 行），之后由重载执行器执行 `apply`。通过屏障时，其他监听器的 `apply` 可能尚未完成。不要在准备线程阻塞等待另一个监听器的应用结果。

1. `prepare` 从传入的 `ResourceManager` 读取并关闭流，解析到独立结果，记录资源 ID 和来源包。单份配置按覆盖规则选资源；需要叠加时参考 `SoundManager` 的 `getResourceStack`，明确同名键的合并规则。
2. `apply` 再替换运行期映射、使派生缓存失效并处理旧资源。解析失败时不要留下半张新表；若有 GPU 上传，须在目标后端允许的线程和 GPU 上下文中执行，并遵守资源所有权。
3. 多依赖示例：1.21.1 `ModelManager.reload:94` 在 125–126 行等待可上传结果和屏障；26.4 `ModelManager.reload:98` 在 113–114 行组织模型依赖和分组，160 行调度 `apply:255`。粒子图集则在重载时重新绑定帧。重载后仅某个自定义效果失效，优先核对它是否还引用旧模型、旧帧或旧视图。

## 7. 声音：一次播放、跟随与停止

- **资源路径**：例如事件 `demo:machine.hum` 对应 `assets/demo/sounds.json` 中的键 `machine.hum`，声音条目 `demo:machine/hum` 对应 `assets/demo/sounds/machine/hum.ogg`。事件键与文件路径是两层映射。`SoundManager` 在 82 / 62 行按命名空间读取整个资源栈；旧版用 `ResourceLocation`，新版用 `Identifier`。有事件却无声音先查配置解析、覆盖关系与文件存在性（143 / 120）。
- **一次播放**：客户端把 `SoundInstance` 交给 `SoundManager.play`。1.21.1 的入口在 164 行，返回 `void`；26.4 在 140 行返回 `SoundEngine.PlayResult`，`SoundEngine:351–352` 显示 `canPlaySound()` 为假就返回 `NOT_STARTED`。在目标听音位置确认声音是否可闻。已由服务端广播的效果不要再无条件本地播放一次。
- **持续音源**：为每个活跃音源持有一个可更新的实例，开始时播放一次，更新时修改位置、音量与音调。`SoundEngine` 每次更新检查 `canPlaySound` 和 `isStopped`（235、240 / 229、234）。离开世界或音源消失时停止原实例并清除对应引用，不要每 tick 新建实例；按事件或类别批量停止可能影响其他同类音源。
- **短音与流式音频**：`SoundEngine` 分别通过 `getCompleteBuffer` 和 `getStream` 异步准备音频（396、403 / 419、424）。长背景音可考虑流式条目，短促且频繁的音效先评估完整缓冲。重载会清理实例与通道映射（168–174 / 154–161），重载后按实际活跃音源重建播放关系，不能只凭旧引用判断仍在播放。

定位无声问题时按事件解析、候选音频、允许播放条件、类别音量、空间衰减、通道分配、异步加载顺序排查。上述行号供静态追踪；具体验收时记录目标加载器、显卡、资源包或音频设备上的实际表现。
