# Neo Origins：不用直接导入，如何让变形替身播放动作？

这里有两个实体、两次身份查找。服务器知道的是**玩家**，因此给追踪者和本人发玩家的网络 ID。客户端用这个 ID 找玩家，再向变形渲染器取回该玩家当前的**替身**。真正接收 `triggerAnim` 的是替身，GeckoLib 从它自己的实例缓存查管理器。用玩家模型注册控制器，或者把玩家的网络 ID 当作替身的动画实例 ID，都会把排查方向带偏。

## 三个独立快照

下表链接到各自的 `src/main/java/com/cyberday1/neoorigins/`。表内数字是源码行；以下未特别标注时使用默认分支。三个提交的 `GeckoLibCompat`、`MorphAnimationBridges`、`SelfBranchingAnimBridge`、`MorphActionClientHandler` 正文逐字节一致。行号相近的网络和渲染类不作这个假设。

|快照|动作定义 `compat/action/BuiltinActions`|`network/NeoOriginsNetwork` 注册、发送、变形检查、接收|`client/MorphRenderHandler` 构建、取用、校时|
|---|---:|---|---|
|[head · 59358a52a0f0](https://github.com/CyberDay1/NeoOrigins/tree/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins)|779|220、1766、1787、1793|419、482、632|
|[26.4 · b70009b4e4e8](https://github.com/CyberDay1/NeoOrigins/tree/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/java/com/cyberday1/neoorigins)|775|217、1726、1747、1753|419、482、631|
|[1.21.1 · 4363c0b8a9d2](https://github.com/CyberDay1/NeoOrigins/tree/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins)|774|199、1694、1715、1721|341、401、538|

## 从动作字段到画面

1. **动作解析。** [BuiltinActions:779](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/compat/action/BuiltinActions.java#L779) 定义 `neoorigins:trigger_morph_animation`。`animation` 缺失或空串会记警告并返回空动作，`stop=true` 也一样。这里只查 `isEmpty`，不自动去空格。`controller` 缺失或 JSON null 才转为空 Optional；传空字符串是指定名字为 `""` 的控制器。`stop` 默认 false。动作名是目标作者传给 `triggerableAnim` 的注册键，不能靠猜动画 JSON 内部键来补。
2. **发送和接收。** [NeoOriginsNetwork:1766](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L1766) 用玩家 UUID 查 `ServerMorphState`；玩家空、无变形或没有模型都会提前返回。通过后，`sendToPlayersTrackingEntityAndSelf` 发给追踪者和本人。`network/payload/TriggerMorphAnimationPayload:27–53` 的顺序为玩家 ID、可选控制器、动作名、停止标志，不带替身 UUID、模型版本或资源内容。旧版用 `ResourceLocation`，另两份用 `Identifier`。接收端先判物理客户端，再 `enqueueWork`；旧版读 `FMLEnvironment.dist`，另两份读 `getDist()`，控制器缺省还原为 Java null。
3. **替身选择。** `client/MorphActionClientHandler:41–45,65–72` 遇到世界为空、ID 不是玩家就返回。`activeDummy` 再查客户端的 `ClientMorphState`，要求当前有模型。这里按接收时的变形取对象，没有按发送时的模型校验或排队重放。如果动作和换形紧邻，先查两边变形状态是否一致，不要只查贴图。
4. **创建或复用。** [MorphRenderHandler:419](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/client/MorphRenderHandler.java#L419) 先查不可渲染类型集合，再用玩家 ID、类型 ID、NBT 哈希（无值取 0）组成缓存键；不是完整 NBT 相等比较。未命中才找注册类型。默认分支拒绝玩家和人偶类型，世界为空直接返回；创建异常会记录警告，创建失败或类型不存在会标记不可渲染。创建成功才应用变体、放进缓存并清理过期项。因而第一次动作可以先于首次绘制创建替身。`626–642` 仅在玩家 tick 改变时校正替身 tick 并更新行走动画，不能用渲染帧数替代逻辑 tick。
5. **可选绑定。** `compat/GeckoLibCompat:29–38` 首次检查 `ModList` 后缓存结果；第一次取不到列表也会缓存 false。`compat/animation/MorphAnimationBridges:34–54,70–75` 用 volatile 和同步块延迟建立单项列表，先试 `software.bernie.geckolib.animatable.GeoEntity`，再试 `com.geckolib.animatable.GeoEntity`。先后顺序来自代码，不是按游戏版本号判断。若两套类型都能解析，只保留第一套；调用时目标类型不符不会回到第二套重试。
6. **反射执行。** [SelfBranchingAnimBridge:61](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/compat/animation/SelfBranchingAnimBridge.java#L61) 要求同一接口同时解析出 `triggerAnim(String,String)` 和 `stopTriggeredAnim(String,String)`。哪怕只想播放，缺停止方法也不能绑定。候选解析异常会清空两个句柄再试下一个；模组存在但全部失败才警告。`123–136` 过滤未加载、空目标、空动作、接口不匹配，按 stop 选择方法；调用异常由 `warnedOnce` 限制重复记录。返回 true 仅表示 `invoke` 没抛异常，客户端也没有消费此布尔值。

## 追到 GeckoLib：为什么没有报错，动作却没播？

下面对照[本库两个独立快照](index.md)，不是声称装载了这些具体版本。`GeoEntity` 在客户端按替身自身 `getId()` 取管理器；服务端才走 GeckoLib 网络服务。Neo Origins 已把事件分发给客户端，不需要第二次从服务端向不存在的替身发包。

|检查点|4.9.6 · 1.21.1|5.6-alpha-1 · main|
|---|---|---|
|实体分侧|`animatable/GeoEntity:69–83,96–115`，停止分支多一次管理器判空|`animatable/GeoEntity:29–46,57–74`|
|按名或遍历|`animation/AnimatableManager:123–166`|`animatable/manager/AnimatableManager:76–113`|
|播放|`animation/AnimationController:394–409` 从注册表查键；不存在返回 false。命中后设置触发动画，若原为 STOPPED 则进入过渡并重置计时标记。|`animation/AnimationController:305–318` 同样先查注册表；命中后记录过渡来源和当前 tick，清空采样点，设为 CONTINUE。|
|停止|管理器以注册对象和触发对象的引用相等作过滤；`AnimationController:416–429` 没有触发对象就返回 false，否则按需清当前动画并标记重载。|`AnimationController:585–587` 用当前动画与注册值的 `equals` 判断，`350–365` 还检查触发时间标记；时间线、采样点或当前动画不全时 reset，否则定位到末尾并改为单次播放。|

**不指定控制器并不是广播。** 两份管理器都在第一个成功的控制器处返回；指定名字时查不到就结束，不会再遍历。若多个控制器复用一个触发名，应明确指定控制器。若只有 `thenLoop`、状态谓词而从未注册该触发名，反射仍可能正常返回，库内部的布尔失败不会从 `GeoEntity` 的 void 方法回传。

**验证边界。** 上游 `src/test/java/com/cyberday1/neoorigins/compat/action/MorphActionParseTest.java:112–140` 覆盖缺名、空串、带或不带控制器、停止标志和旧 `apoli:` 前缀的解析。测试中的 `attack` 只是解析样本，不证明具体模型有这个键。`api/content/vfx/GeoJsonModel:24` 的自制几何加载器也不能证明模型实现了 `GeoEntity`。本节仅静态跟踪，没有运行上游测试或游戏。
