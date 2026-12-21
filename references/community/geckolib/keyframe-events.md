# GeckoLib 声音、粒子与自定义关键帧

排查漏播或重复播放时，先确认实际播放动画的控制器、上一帧和当前帧的时间、所在动画段及循环模式。下文只对照官方 [1.21.1 分支的 4.9.6](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/gradle/libs.versions.toml#L1-L8) 与 [main 的 5.6-alpha-1](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/gradle/libs.versions.toml#L1-L8)。下游工程实际使用的版本需查其依赖解析结果。动画回调用于表现，伤害、消耗和奖励应由服务端游戏逻辑决定。

## 同一时刻写了多个标记，会收到几次回调

两版都从动画对象读取三条轨道。4.9.6 的 [KeyFramesAdapter](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/json/typeadapter/KeyFramesAdapter.java#L47-L118) 把时间键按秒解析后乘以 20，得到 tick。main 的 [JsonUtil](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/util/JsonUtil.java#L159-L184) 将单值和数组统一成列表，[ActorAnimation](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/definition/animation/ActorAnimation.java#L60-L122) 按元素生成标记，各轨按秒排序。

|轨道|4.9.6|main|
|---|---|---|
|`sound_effects`|单对象或数组中的对象逐个处理，缺少 `effect` 或值为空串时跳过。只保留时间与效果名。|[声音解析](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/definition/animation/ActorAnimationSoundEffect.java#L28-L45) 要求提供 `effect`，可附带 `locator`。|
|`particle_effects`|同样展开对象数组。`effect`、`locator`、`pre_effect_script` 缺省为空串，均传入标记。|[粒子解析](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/definition/animation/ActorAnimationParticleEffect.java#L25-L42) 要求提供 `effect`。与声音一样，烘焙结果仅含时间、效果名和可选定位器，未传递 `pre_effect_script` 和 `bind_to_actor`。|
|`timeline`|每个时间键生成一条指令。数组先转成列表再整体取字符串。|每个字符串生成一条指令，同一时间键下的两个字符串可以分别回调。|

例如同一时间键下写 `["open", "flash"]` 时，4.9.6 的处理器收到一条内容为 `[open, flash]` 的指令。main 在该时间点命中时依次交付 `open` 和 `flash`。迁移前先核对处理器是否仍把整个列表当作一条指令拆分。

## 没有处理器时，先看警告出现在哪一步

在播放该动画的控制器上分别检查 `setSoundKeyframeHandler`、`setParticleKeyframeHandler` 和 `setCustomInstructionKeyframeHandler`。这三个方法各自设置一个处理器，重复设置同一类会替换原值。可对照 [4.9.6 注册位置](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L128-L153) 和 [main 注册位置](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L184-L209)。

- **4.9.6 在标记到期时警告。** [控制器扫描三条轨道](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L643-L677) 时先判断 `adjustedTick >= getStartTick()` 并尝试加入 `executedKeyFrames`。加入成功后才检查处理器。缺失时记录警告并跳出本次该轨扫描，其他轨仍可执行。刚才触发警告的标记已记入集合，补装处理器不会在集合清空前补发该标记。
- **main 在建立时间线时检查。** [初始化](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L489-L513) 在起播偏移超过起算点时先扫描这段区间，再[逐段检查非空轨道](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L589-L611)。警告可能早于标记时刻。分发时只收集已有处理器的轨道，三者都缺失就直接返回。

## 跳帧、倒放和循环边界

**4.9.6 先处理片尾，再扫描到期标记。** 同一段内从第 4 tick 跳到第 9 tick，只要尚未到片尾，第 5 和第 8 tick 的未执行标记都能命中。事件收到的 `adjustedTick` 都是 9，查原定时刻要读标记的 `getStartTick()`。三轨依次处理声音、粒子、自定义指令，回退时间本身不会清空集合。

一旦达到或越过动画长度，[片尾分支](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L572-L598) 会先决定是否重播。普通循环重置时间并[清空集合](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L812-L814)。不重播时会切换下一段，队列为空就停止并返回。这些路径都可能漏掉刚跨过的旧段尾部标记。[保持末帧](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/Animation.java#L41-L48) 会设置 `PAUSED`，跳过普通循环的重置。

**main 按经过的区间筛选。** [时间线分发](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/state/AnimationTimeline.java#L127-L204) 跳过过渡段，把两端按大小排序并裁到各动画段的局部时间。通常取 `(低端, 高端]`，低端为零时也收零点。正放从 0.2 秒到 0.5 秒与倒放从 0.5 秒到 0.2 秒选中相同标记，倒放只在各轨内部反转顺序。两种方向均先声音、再粒子、最后自定义指令。若一步正好落到新段起点，下一步又从该起点出发，两次区间都可能包含零点。

[控制器推进](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L519-L563) 在时间增量为零时直接返回。跨段或到达段尾时，只有正向、未处于 `STOP` 且循环策略返回真才进入续播分支。它先扫旧段余下部分，再看策略改写后的时间。只有落点严格晚于旧段起点，且早于改写前时间和旧段终点两者，才从旧段起点补扫到落点。[普通循环与保持末帧](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/object/LoopType.java#L20-L33) 分别将超出段尾的时间加到段首、将时间固定在段尾。由于[推进前会限制时间线位置](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationController.java#L444-L461)，统计回调次数时要按实际扫描和补扫的区间逐次计算。
