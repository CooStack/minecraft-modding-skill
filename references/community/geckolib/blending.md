# 两个控制器同时写一根骨骼时，哪组动作会保留

假设控制器 A 先让头部旋转，B 随后只给头部加一段平移。两者都在正常播放，已经过了过渡段。**4.9.6 可以保留 A 的旋转，main 的普通 B 会把旋转偏移写回零。** 在 main 上将 B 设为 `additiveAnimations()`，才会在已有旋转上加零并叠加平移。

这里对照[上游两个锁定快照](index.md)的客户端动画处理过程。4.9.6 对应 1.21.1 分支，main 对应 5.6-alpha-1 源码。排查[下游用例](../gecko-usage.md)时先核实项目实际解析的依赖。下文只推导控制器处理完的姿势，后续自定义骨骼操作仍能改变画面。

## 先确认两个控制器都参与了这次计算

[4.9.6 的注册器](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimatableManager.java#L202-L207)和 [main 的注册器](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animatable/manager/AnimatableManager.java#L156-L161)都把控制器依次放入 `Object2ObjectArrayMap`，键为控制器名。重名会替换已有值。对名称各异、建表后未改动的普通管理器，按注册顺序追踪 `values()`。如果运行中增删了控制器，应检查该实例当前的遍历顺序。

4.9.6 [逐个处理控制器并取出队列中的采样点](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationProcessor.java#L79-L108)。main [按遍历顺序收集非空状态](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L47-L73)，再由[渲染器依序应用状态数组](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/base/GeoRendererInternals.java#L149-L155)。同一根骨骼在这次处理里[复用同一份 `frameSnapshot`](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/base/BoneSnapshots.java#L34-L54)，所以 B 可以读到 A 刚写入的值。

## 4.9.6 分别检查旋转、位置和缩放

沿着[普通播放时的入队代码](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L615-L640)追到[三组赋值条件](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationProcessor.java#L109-L134)。每组都要求自己的 X、Y、Z 采样点齐全，写入后更新保存的快照并标记该组已改变。

- B 只有位置采样点时，旋转分支跳过，A 的旋转保留。
- B 也提供完整旋转时，三轴一起写入。每轴取 B 的插值加骨骼初始旋转。A 的旋转不会再加一次。即使 B 只想改变俯仰，另两轴的零采样也会覆盖 A 的偏移。
- 位置和缩放直接取后一次成功写入的插值。排查时应区分整组缺失与显式给出零位移或单位缩放。

## main 对命中的骨骼写入全部三组变换

[`createBoneSnapshots`](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L77-L97)按骨名取快照，找到后依次计算缩放、旋转、平移。普通采样[取不到目标关键帧时返回默认值](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L165-L178)。[三组默认值](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/state/AnimationPoint.java#L215-L218)分别为 1、0、0。整个动画没有这根骨骼时，普通播放不会进入它的写入分支。

控制器[默认关闭叠加](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L47-L50)。调用 [`additiveAnimations()`](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L246-L252) 会改变该控制器的[三个写入分支](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L119-L162)。普通模式直接写采样值。叠加模式逐轴将缩放乘以当前值，将旋转和平移加到当前值。若 B 负责附加动作，应让 B 在基础动作之后执行。只给 A 开启叠加，后面的普通 B 仍会覆盖它。

## 停止后先查谁还在写

**4.9.6** 的控制器遇到 [`PlayState.STOP` 会提前返回](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L462-L481)。处理器等所有控制器结束后，才对[本轮未标记改变的各组分别复位](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationProcessor.java#L139-L219)。如果 A 还在写旋转，B 停止后就能看到 A 的旋转。如果旋转无人写入，处理器从保存的姿势向初始快照插值，`getBoneResetTime()` 为零时直接到终点。位置仍在变化也不会阻止旋转复位。

**main** 首次进入 STOP 时，若时间线仍有效，控制器会[移到最后一段动画的结束时间，随后按条件继续推进](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L453-L472)。[零过渡时 STOP 立即失去写入资格](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L168-L177)，有过渡时仍可能输出状态。退出过渡会[从动作值向各组默认值插值](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L226-L242)。此时普通 B 仍能覆盖 A，叠加 B 的影响则随偏移回零、缩放回一而消退。

换动作时还要查 B 自己的前一段动画。过渡期间，[仅旧动作包含的骨骼会被补做复位](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L99-L115)。若新动作仍含这根骨骼，只缺某轴的目标关键帧，[该轴直接返回默认值](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L196-L214)。判断 A 为什么暂时不可见时，要同时核对 B 的前后动作、过渡进度和叠加开关。
