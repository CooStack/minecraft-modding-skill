# EnhancedVisuals（增强视觉）

主线是 Minecraft 1.21.1，`heads/1.21`，提交 `82b2cd72ea2a87b58ec83e9288e485130b59eee8`。清单分别列 Fabric 1.8.34、NeoForge 1.8.35；两者以本归档的声明与共用源码核对，不等同于逐一反编译发行包。索引计 85 个代码文件、2 个 Mixin 配置、111 张纹理；代码分为 `api` 类型/事件、`common` 处理器/包/兼容、`client` 渲染/音频、`mixin` 和少量空服务端类。默认效果是玩家本地视听反馈，不修改伤害、地形或生存数值。下文路径均相对归档源码根；26.4 独立说明，不回填到主线。

## 怎样安装、调节或关闭效果？

两端均依赖 CreativeCore ≥2.13.38；Fabric 还声明 Fabric API，主/客户端入口指向同一个类，NeoForge 走该类的 `@Mod`。公共初始化挂 3 种网络包、11 个内建处理器及条件适配；随后注册 `general` 和 `handlers` 为客户端配置，另有 `messages`。处理器有启用与透明度，类型还可单关；默认旁观不渲染，创造模式可用 `doEffectsInCreative` 放行。建议为强模糊/闪烁分别设可访问性开关。`src/main/resources/fabric.mod.json:19`；`src/main/resources/META-INF/neoforge.mods.toml:29`；`src/main/java/team/creative/enhancedvisuals/EnhancedVisuals.java:59`。

## 哪些触发需要服务端，哪些只读客户端？

挨打、爆炸、投掷药水命中由 Mixin 转进 `EVEvents`；服务端向受伤者或范围内符合条件的玩家发包，客户端再过对应开关，三种包的服务端执行方法为空。伤害包存伤害量、类型、实体 ID 或原始坐标；客户端按当前世界还原，实体缺失可能走不到专属分支。天气、血量、饥饿、浸水与邻近末影人则由客户端 Tick 读取；扩展时不要让客户端特效反写游戏状态，也不要把三类定向包当成无服务端支持的纯客户端功能。`src/main/java/team/creative/enhancedvisuals/common/event/EVEvents.java:33`；`src/main/java/team/creative/enhancedvisuals/common/packet/DamagePacket.java:33`。

## 为什么箭伤、钝击和坠落看起来不同？

命中先可叠加红屏（默认强度 0）；再按直接来源、手持武器类别或生物回落，分出刺穿、切割、冲击和普通飞溅，仙人掌归刺穿、坠落归冲击。血迹数量取伤害量、血量曲线和缩放值，跳过非正伤害，上限 5000；默认血色偏暗红，寿命随机 500–1500 Tick。伤害黑名单只挡未知伤害的普通飞溅回退，不是全局过滤。扩展武器兼容宜用标签并测投射物与来源实体丢失两种情形。`src/main/java/team/creative/enhancedvisuals/common/handler/DamageHandler.java:167`；`src/main/java/team/creative/enhancedvisuals/common/handler/DamageHandler.java:224`。

## 火焰、窒息和其他环境伤害如何分流？

溺水、冻伤、凋零、雷击、飞行撞墙走各自屏幕粒子；其中溺水和雷击的类型不被水清洗。火焰发布 `FireParticlesEvent`，扩展可改数量及时长。末尾还用伤害类型路径子串识别高温、寄生虫和脱水；饥饿或脱水伤害可加隧道视野。路径匹配可能误中同名来源，新增适配宜改为精确键/标签并覆盖未知类型。`src/main/java/team/creative/enhancedvisuals/common/handler/DamageHandler.java:195`；`src/main/java/team/creative/enhancedvisuals/api/event/FireParticlesEvent.java:21`。

## 爆炸时为什么扬尘、模糊或耳鸣？

爆炸查询的候选玩家收到中心、半径、交互类型和来源；客户端用距离与遮挡估视觉强度，尘量、耳鸣时间和模糊分别查曲线，不等于实际扣血。默认略过旋风人风弹、自己的风弹，以及满足源码判据的风爆附魔重锤。`VisualExplosionEvent` 可取消或改强度；此提交仅在 `isBlurDisabled()` 为真时添加模糊，与字段名相反，默认 `false`，不能把爆炸模糊当成默认可见。扩展应测隔墙、风弹与事件标志两态。`src/main/java/team/creative/enhancedvisuals/common/handler/ExplosionHandler.java:74`；`src/main/java/team/creative/enhancedvisuals/common/handler/ExplosionHandler.java:93`。

## 耳鸣如何压低原本正在播放的声音？

爆炸用音量曲线控制 `TickedSound` 耳鸣，另以衰减曲线调整声音引擎现有声道；匹配 `beepSound` 的声道免衰减，曲线归零时恢复。连续爆炸不总会重启压音，代码比较现有效果与新曲线起点；测试宜覆盖重叠爆炸、暂停、复活和更换耳鸣资源（播放处使用固定 `ringing` 键）。音频资源有两段心跳与长短耳鸣。`src/main/java/team/creative/enhancedvisuals/client/sound/SoundMuteHandler.java:31`；`src/main/java/team/creative/enhancedvisuals/common/handler/ExplosionHandler.java:103`；`src/main/resources/assets/enhancedvisuals/sounds.json:20`。

## 为什么药水溅到屏幕上会随药水变色？

投掷物命中时，服务端在横向扩 4、纵向扩 2 的盒内筛可受药水影响的玩家，再要求距离平方小于 16；客户端从物品药水组件取色，为灰色贴图着色，距离越远初始透明度越低，随机 30–60 Tick 淡出。这里只做视觉提示，不以是否成功获得药效为判据；扩展自定义药水前需防组件缺失（此处直接解引用）。`src/main/java/team/creative/enhancedvisuals/common/event/EVEvents.java:43`；`src/main/java/team/creative/enhancedvisuals/common/handler/PotionHandler.java:23`。

## 低血量的心跳如何同步声音和屏幕？

默认低于 6 点生命值触发，也可切换为低于 30%；要求存活、未暂停。客户端倒计时到零时发红色覆层、短模糊、呼出声；到 5 时再发模糊与吸入声。周期默认按生命比例乘 100 再加 15 Tick，伤势越重节奏越快。扩展宜测试提高最大生命、恰等阈值与满血复位，不要只用固定血量。`src/main/java/team/creative/enhancedvisuals/common/handler/HeartbeatHandler.java:52`。

## 能不能让血迹在回血前一直留着？

默认关闭的 `health` 处理器可做到：逐 Tick 读缺失生命，按每点缺血粒子数向上取整，不足添常驻 `impact` 粒子，多余随机删；颜色复用伤害处理器。其本地列表和显示队列各有一份状态，而死亡清理只移除显示队列的粒子组；扩展时应以复活回血和再次受伤验证两处状态是否一致。`src/main/java/team/creative/enhancedvisuals/common/handler/HealthHandler.java:26`；`src/main/java/team/creative/enhancedvisuals/client/VisualManager.java:76`。

## 为什么饿了画面会慢慢变灰？

`saturation` 实际读取饥饿点 `foodLevel`，不是额外饱和度；以默认曲线 `(2,0)→(8,1)` 驱动常驻去饱和后处理参数，每 Tick 以 `0.0005` 向目标移动。死亡或无玩家时重置参数到曲线最大值。扩展状态警示应先分清参数 1 的含义，不要把色彩保留值当成普通覆层不透明度。`src/main/java/team/creative/enhancedvisuals/common/handler/SaturationHandler.java:16`；`src/main/java/team/creative/enhancedvisuals/api/type/VisualTypeSaturation.java:29`。

## 入水、出水、水下久留与洗掉污迹有何区别？

判断取玩家眼睛是否入水，不是脚踩水。`splash` 在眼部状态任一方向翻转时发可取消事件，默认生成 10 Tick 短模糊；默认关闭的 `underwater` 则按入水/出水向目标值渐变。另有清洗：眼睛在水中时，受水影响的已有粒子默认每 Tick 推进 10 次衰减，常驻视觉不会因此自动移除。扩展可对比齐腰水、反复出入水面和明确标为不受水影响的粒子。`src/main/java/team/creative/enhancedvisuals/common/handler/SplashHandler.java:32`；`src/main/java/team/creative/enhancedvisuals/common/handler/UnderwaterHandler.java:27`；`src/main/java/team/creative/enhancedvisuals/client/VisualManager.java:39`。

## 抬头接雨、在沙上冲刺分别有什么反馈？

雨滴由客户端查脚部或体型顶部对应位置是否下雨，再用仰/俯视角、计数与延迟控制生成量；默认仰视因子 2，俯视 0.1，雨滴用蓝色着色。沙尘要求着地、脚下方块有 `SAND` 标签且正在冲刺；默认数量是随机数乘 1.5 后取整，并非每 Tick 都喷。建议用同一路段对比棚下/露天、普通行走/冲刺与沙类标签，扩展积雪脚印时另设冷却。`src/main/java/team/creative/enhancedvisuals/common/handler/RainHandler.java:47`；`src/main/java/team/creative/enhancedvisuals/common/handler/SandSplatHandler.java:28`。

## 接近末影人为什么有雪花噪点？

`slender` 在客户端用玩家包围盒向外扩 16 搜最近目标，按逆平方距离放大，再夹到透明度上限；不是注视判定。`SelectEndermanEvent` 可改普通目标条件或取消。若反射发现 Mutant Monsters 的突变末影人类，第二次查询直接覆盖普通查询结果，即使返回空；共存测试应明确覆盖“只出现普通目标”。`src/main/java/team/creative/enhancedvisuals/common/handler/SlenderHandler.java:35`；`src/main/java/team/creative/enhancedvisuals/common/handler/SlenderHandler.java:60`。

## 温度和口渴要装哪些生存附属？

按已装模组条件启用：Cold Sweat 读体温；Survive 读体温与饮水；Tough As Nails 读体温与口渴并尊重其启用开关；Legendary Survival Overhaul 读温度/口渴附件。温度驱动冷/热视觉渐变，口渴用后处理提示，数据归对应模组。它们注册同名 `temperature`、`thirst`，映射是 `put`，后注册覆盖同键，不是叠加；建议分别测试单装与共存，不把 `src/api` 签名当第三方实现。`src/main/java/team/creative/enhancedvisuals/EnhancedVisuals.java:81`；`src/main/java/team/creative/enhancedvisuals/common/addon/toughasnails/ThirstHandler.java:59`；`src/main/java/team/creative/enhancedvisuals/common/visual/VisualRegistry.java:15`。

## 怎样换贴图、做动画而不拉伸粒子？

资源包按 `visuals/<类别>/<名称>/<名称>N.png` 从 0 连续编号；首张定宽高比，断号停止扫描。样本按 alpha≥32 统计：`damaged0` 256×256、主色 `#AA0000`；`lowhealth0` 512×512、`#FF5467`；`slender0` 512×512、黑白为主；`drop0` 64×64、白底形状由代码染蓝；`sand0` 32×32、`#C6B363`。没有三维模型、骨骼或模型 UV 文件，覆层是铺满屏幕的四边形，粒子按长宽比、缩放和中心旋转画四边形，使用整张 UV `[0,1]²`。动画有两层：`animationSpeed>0` 以墙钟按约 `3ms×速度值` 切变体（雪花默认 50）；单变体也可用 `N-0.png` 等帧和 `.ani` 整数调间隔，与 Tick 淡出独立。替换前测断号、空纹理集和 `.ani` 非正值；不要将墙钟序列当作暂停会冻结的游戏动画。`src/main/java/team/creative/enhancedvisuals/api/type/VisualTypeTexture.java:69`；`src/main/java/team/creative/enhancedvisuals/api/type/VisualTypeTexture.java:112`；`src/main/java/team/creative/enhancedvisuals/client/render/TextureCache.java:22`。

## 屏幕效果怎样叠层，何时会被清理？

资源重载后重建类型资源，窗口变化时调后处理尺寸；1.21.1 先画 shader、重新绑定主目标，再画 overlay 和 particle。临时 `Visual` 每 Tick 查曲线降至零后移除；常驻实例由处理器调节，最终透明度是处理器、类型、实例三者相乘。死亡/复活的 `clearEverything` 只移除粒子组并处理跟踪的音效，不是清空全部视觉；死亡画面另抽本地消息，多条时 `nextInt(size−1)` 不会选到末条。命令类为空，不存在此归档支持的显示/清除指令。扩展后优先回归资源包重载、窗口缩放、死亡与复活，避免后处理污染其他 HUD。`src/main/java/team/creative/enhancedvisuals/client/render/EVRenderer.java:63`；`src/main/java/team/creative/enhancedvisuals/api/Visual.java:87`；`src/main/java/team/creative/enhancedvisuals/common/death/DeathMessages.java:23`；`src/main/java/team/creative/enhancedvisuals/server/command/ClearVisualCommand.java:3`。

## 26.4 可以直接照抄上述渲染入口吗？

不可以。独立归档 `heads/26.x`、提交 `93b5787ff1aaaa1525bbae77385d1a30e74e72af`：Fabric、NeoForge 均声明 1.8.36、CreativeCore ≥2.14.1；Fabric Loader ≥0.20.1，NeoForge ≥26.4.0.0-beta。公共入口用 `EVManagerServer` 作默认管理器，客户端绘制拆出 `renderShaders`，覆层/粒子改走 `GuiGraphicsExtractor` 和客户端类型，资源移到 `post_effect`；入口保留前三种生存兼容，未注册 Legendary Survival Overhaul。这是移植参考，不是运行结果。26.4 专用锚点：`src/main/resources/fabric.mod.json:30`；`src/main/resources/META-INF/neoforge.mods.toml:15`；`src/main/java/team/creative/enhancedvisuals/EnhancedVisuals.java:44`；`src/main/java/team/creative/enhancedvisuals/client/render/EVRenderer.java:29`。

## 如何设计原创玩法并验证？

建议做“雨中遗迹勘探”：湿镜头先用既有雨滴，潜水洗掉碍眼污迹；靠近任务装置才启用低频噪点，另给无闪烁玩家静态边框或音效选项。任务解锁必须由服务端独立判定，客户端只为本地状态排队视觉。先测遮雨、入水、暂停、死亡/切维、两玩家只提示当前操作者，再测不同帧率和 GUI 比例下的粒子寿命与可读性；给伤害/爆炸/药水包加入无服务器和无资源测试用例。这里是设计提议，不是原模组功能。`src/main/java/team/creative/enhancedvisuals/client/VisualManager.java:88`。

**未读或未验证：**未逐项审阅全部 PNG 变体、着色器程序与音频波形；未核发行 JAR、CreativeCore 内部实现、第三方实际 API 或各加载器的运行兼容；26.4 仅做入口、资源与渲染结构对照，未逐方法差分。未启动客户端或执行上游代码。
