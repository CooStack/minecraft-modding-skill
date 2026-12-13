# Combat Roll / 战斗翻滚

这份手册以 Minecraft **1.21.1** 的 Combat Roll **2.0.6+1.21.1** 为准，标签 `tags/2.0.6+1.21.1`，提交 `42f01cd64cd4fad2324996b6b7909d478b448411`。清单只有 Fabric 与 NeoForge 两个发行构建，未收录本项目的 26.4 归档；不要把本页的注入点、资源布局或配置行为外推到 26.4。档案索引列 68 个代码文件、1 项 Mixin 配置、3 项数据、1 个标签、1 项动画记录和 8 张 PNG，统计含仓库图稿与历史目录，并不等同发行资源。有效代码分为共享输入、状态、配置、属性、联网、动画和 HUD，以及两套加载器适配。下列锚点均为去掉归档首层后的路径。

## 选 Fabric 还是 NeoForge，功能有什么区别？

两者共用翻滚条件、属性和效果；进入游戏后默认都用 R。Fabric 的通用入口初始化配置、直接注册两项声音并接入网络；客户端通过按键和 HUD 回调注册。NeoForge 的通用入口用 `DeferredRegister` 注册声音，客户端改用事件总线注册按键及 HUD，画面仍由同一 helper 绘制。归档里的旧 `forge/` 树并未列入 Gradle 模块，不是同版可选发行。扩展时把规则留在 `common`，只在适配层处理生命周期和平台发送逻辑。`settings.gradle:12`；`fabric/src/main/java/net/combat_roll/fabric/CombatRollModFabric.java:10`；`neoforge/src/main/java/net/combat_roll/neoforge/CombatRollModNeoForge.java:15`。

## 为什么我按 R 没有翻滚？

玩家可在原版按键设置改键。客户端在输入处理末尾检查 `isPressed`，是按住而非只消费一次按键边沿；界面打开、暂停或无玩家时不触发。还须有次数、不在翻滚中、可自主移动、非 immobile 且移动速度大于零。默认须在地面；饥饿值必须**严格大于 6**；游动、爬行、骑乘、用物品、举盾、物品使用冷却未完也阻止翻滚。默认攻击充能低于 0.95 会阻止；普通情况下按住攻击键同样会挡住。设计双击或手柄输入时复用同一套判定，并明确是允许长按续滚还是只接受按下沿。`common/src/main/java/net/combat_roll/mixin/MinecraftClientMixin.java:64`；`common/src/main/java/net/combat_roll/internals/RollManager.java:33`。

## 怎么侧滚、后滚，为什么不同地面滚得不一样？

按方向键再翻滚：使用当前前后、左右输入，归一化后按玩家 yaw 旋转；不按方向时沿朝向向前。初始水平速度增量为 `0.475 × (distance + additional_roll_distance)`，叠加原速度而非传送到固定坐标；实际终点受碰撞、摩擦、惯性影响。接触水时按液面深度缩放、最低 30%，在熔岩中再用 30% 系数；脚下方块比草方块更滑时乘以两者滑度比的平方。要加地形专精，建议修改施力规则而不是直接覆写坐标，并分别测站立浅水、游泳和冰面。`common/src/main/java/net/combat_roll/mixin/MinecraftClientMixin.java:109`。

## 翻滚中能攻击、挖方块、用物品或跳跃吗？

默认这几项会被客户端抑制：攻击入口返回失败，持续破坏和用物品入口取消，移动输入中的跳跃位被清掉。原版自动跳有独立开关且默认开启；空中起滚另有开关，默认关闭。持续参数默认 8 tick，`isRolling()` 检查的是经过时间小于等于配置值，不能把动画帧数当成输入解锁的计时器。服主若放开手动跳或空中起滚，源码注释提醒会改变距离属性的实际效果；做取消窗口时应逐 tick 验证，并区分客户端锁输入与服务端的判定。`common/src/main/java/net/combat_roll/mixin/MinecraftClientMixin.java:39`；`common/src/main/java/net/combat_roll/mixin/ClientPlayerEntityMixin.java:35`；`common/src/main/java/net/combat_roll/internals/RollManager.java:42`。

## 多次翻滚怎样储存和恢复，换装何时生效？

本地 `ClientPlayerEntity` 拥有 `RollManager` 并在玩家 tick 末尾更新；起滚扣一格并清零动作计时。初始可用数和冷却长度都是 0，因此默认首格可在首个更新补上；之后每 tick 累加 `recharge / 20`，达到 `round(roll_cooldown × 20)` 恢复一格，保留超额进度。默认 `recharge=20`、冷却 4 秒，所以默认每 80 tick 补一格。容量每 tick 从 `count` 取整；卸下头盔后超额次数会被裁掉，满格清空恢复进度，不是每一格独立倒计时。扩展时可用 0 容量、0 冷却、恢复临界点换装和实体重建检查显示与状态是否一致。`common/src/main/java/net/combat_roll/internals/RollManager.java:19`；`common/src/main/java/net/combat_roll/internals/RollManager.java:46`。

## 翻滚有无敌帧吗，会耗多少饥饿？

默认**没有无敌**；每次服务端处理翻滚上报会增加 `0.1` 饥饿消耗量（exhaustion），不是直接扣 `0.1` 格食物。服主设置正数 `invulnerable_ticks_upon_roll` 后，服务端给该玩家的 `LivingEntity` 注入字段写入计时，每 tick 末尾减一；计时为正的 `damage` 调用在入口直接返回失败，代码没有按伤害源分类，也不等于拦截所有可能的扣血途径。若做仅闪避近战或完美闪避奖励，建议另行筛伤害源，分开验证攻击、环境伤害与计时边缘。`common/src/main/java/net/combat_roll/config/ServerConfig.java:9`；`common/src/main/java/net/combat_roll/network/ServerNetwork.java:35`；`common/src/main/java/net/combat_roll/mixin/LivingEntityInvulnerable.java:16`。

## 哪些附魔能加距离、回充和次数？

装备长足靴每级加 1 距离（最高 IV）；杂技附魔只适用胸甲，以乘基础值每级多 20% 回充（最高 V）；多重翻滚头盔每级加 1 最大次数（最高 III）。三项都进 `minecraft:non_treasure` 标签；这里以 1.21.1 的数据资源为准，README 的杂技护腿与 10% 不是这个版本的规则。属性由 Mixin 在原版属性类初始化末尾注册，再添加到玩家；三个同步属性 `distance/recharge/count` 的默认值为 `3/20/1`，钳制范围为 `1–24/0.1–200/0–20`。数据包扩展可沿用 `minecraft:attributes`，给修饰器分配独立 ID，测试装备槽条件和封顶后的效果。`common/src/main/java/net/combat_roll/api/CombatRoll.java:44`；`common/src/main/java/net/combat_roll/mixin/EntityAttributesMixin.java:12`；`common/src/main/resources/data/combat_roll/enchantment/longfooted.json:6`；`common/src/main/resources/data/combat_roll/enchantment/acrobat.json:6`；`common/src/main/resources/data/combat_roll/enchantment/multi_roll.json:6`；`common/src/main/resources/data/minecraft/tags/enchantment/non_treasure.json:2`。

## 进服时同步哪些配置，改本地设置会影响别人吗？

服务端规则由 Cloth AutoConfig 的 `server` 分区加载，不放进客户端设置页；时长、动作开关、食物门槛、距离附加量等随连接配置阶段下发。Fabric 先询问对端是否能收包，能收才挂任务，匹配 ACK 后结束；NeoForge 通过配置任务和版本为 `1` 的 payload 注册器收发。客户端将 JSON 反序列化进 `CombatRollMod.config`，如果当时玩家对象存在，也会开启其 manager；manager 默认本就启用，所以别把 ACK 当成客户端功能锁。声音、闪光、HUD 位置颜色独立保存在本地；未见运行中再次广播配置的入口，调服建议用重连验证。`common/src/main/java/net/combat_roll/config/ServerConfigWrapper.java:8`；`fabric/src/main/java/net/combat_roll/fabric/platform/FabricServerNetwork.java:13`；`neoforge/src/main/java/net/combat_roll/neoforge/network/NetworkEvents.java:24`；`common/src/main/java/net/combat_roll/client/ClientNetwork.java:22`。

## 为什么自己先滚，旁人稍后才看见？

本机先加速度、扣次数，再上报方向和视觉参数，并立即播放本地效果；服务端用连接玩家的实体 ID 而非来包里的 ID 构造动画消息，不回发本人。Fabric 只向追踪该实体且支持动画包的客户端发送；NeoForge 适配取同世界所有玩家，接收端按实体 ID 查找玩家，没有该实体就不播。来包中的向量是视觉及事件参数，处理器并不靠它推动服务端角色，也没看到按地面、饥饿、次数和请求间隔重判翻滚资格。做服务端玩法时建议先补独立权威校验，再考虑把现有上报当成功信号。`common/src/main/java/net/combat_roll/mixin/MinecraftClientMixin.java:146`；`common/src/main/java/net/combat_roll/network/ServerNetwork.java:20`；`fabric/src/main/java/net/combat_roll/fabric/PlatformImpl.java:26`；`neoforge/src/main/java/net/combat_roll/neoforge/PlatformImpl.java:24`；`common/src/main/java/net/combat_roll/client/ClientNetwork.java:12`。

## 箭头怎么看、怎么移位和换配色？

一枚箭头是一格容量：已恢复格全亮，下一格自底向上填，其余只显背景；可关闭回充临界闪白。创造模式默认不显示，旁观模式不绘制，满格可选择隐藏，两加载器也尊重原版 HUD 隐藏。Fabric 可经 Mod Menu、NeoForge 经配置扩展进入设置；在“移动箭头”页拖动可改偏移，可切换六个锚点、重置，关页保存。无玩家时预览用满、半、空三格。界面样式在客户端配置，位置单存于 TinyConfig。做整合包时建议用 20 容量、不同 GUI 缩放和各屏角检查向右铺开的箭头是否出屏。`common/src/main/java/net/combat_roll/client/gui/HudRenderHelper.java:23`；`common/src/main/java/net/combat_roll/client/gui/HudRenderHelper.java:149`；`common/src/main/java/net/combat_roll/client/gui/HudConfigScreen.java:46`；`common/src/main/java/net/combat_roll/client/CombatRollClient.java:14`；`neoforge/src/main/java/net/combat_roll/neoforge/client/CombatRollClientModNeoForge.java:23`。

## 重画 HUD 贴图需要保留哪些尺寸和 UV？

PNG 实测：箭头 13×13，主体 `#FFFFFF`、`#F4F4F4`，由着色器默认染成 `#5488E3`；背景 15×15，主要为 `#222222`、`#2F2F2F`、`#444444`，默认不透明度 75%。两张以完整尺寸对齐，前景按 `v=13−填充高度` 裁底部区域；图标间隔 8 像素。按键图集 256×256，主要为黑、`#757575`、`#8E8E8E`；鼠标小图块为 10×12，首行 U 为 0/16/32、次行 V=16；键盘边框在 V=32，端帽宽 3、中段源宽 16，可随标签宽缩放。替换图集可保持这些像素 UV，不然必须一起改代码；默认模型没有新增装备或实体几何，HUD 使用平面矩形。`common/src/main/java/net/combat_roll/client/gui/HudRenderHelper.java:69`；`common/src/main/java/net/combat_roll/client/gui/HudKeyVisuals.java:9`；`common/src/main/java/net/combat_roll/config/ClientConfig.java:12`。

## 动画、烟尘和两种声音如何配合？

`roll` JSON 仅驱动现有玩家的头、躯干和四肢，不含新网格或 3D UV。它不循环，关键帧在 1、2、3、5、7、10 tick，起始、结束、停止标记为 1、10、13。客户端向 PlayerAnimator 动画栈装优先级 1000 的层，以 `endTick / roll_duration` 定播放倍率，正弦缓入；身体按实际滚向加入偏航，旋转修正按动画首尾权重淡入淡出。起滚视觉额外生成 15 个原版 `POOF`，可关翻滚音；管理器回充一格时另播可关闭的就绪提示音。找不到动画时播放入口记录异常，动画并非移动前提。做新动作可独立调整关键帧与输入窗口，尤其检查后滚和第一、第三人称，不要靠替换玩家几何改滚向。`common/src/main/resources/assets/combat_roll/player_animations/roll.json:6`；`common/src/main/java/net/combat_roll/mixin/AbstractClientPlayerEntityMixin.java:39`；`common/src/main/java/net/combat_roll/client/animation/AdjustmentModifier.java:25`；`common/src/main/java/net/combat_roll/client/RollEffect.java:20`；`common/src/main/resources/assets/combat_roll/sounds.json:2`。

## 怎么接 Better Combat，或设计新的闪避玩法？

检测到 `bettercombat` 且进入翻滚的相应分支时，客户端会取消其攻击前摇；未检测到前摇则仍按原版攻击键分支判断，后来检查到物品使用冷却时，翻滚仍可能未发生。没在清单中发现独立附属。扩展可监听公开的 `PLAYER_START_ROLLING`，它在服务端处理上报、设置无敌及记录饥饿消耗之后传出玩家和速度向量；这不是可取消的前置事件，也不证明躲过了攻击。原创测试构想：用“前摇中横滚进侧区”开一次反击窗口，比较无 Better Combat、有前摇、按住攻击、滚向反侧、被墙拦住、重复上报六种情形；奖励只认服务端确认的实际位置和威胁窗口。`common/src/main/java/net/combat_roll/compatibility/BetterCombatHelper.java:8`；`common/src/main/java/net/combat_roll/mixin/MinecraftClientMixin.java:98`；`common/src/main/java/net/combat_roll/api/event/ServerSideRollEvents.java:7`。

未读与未测：未打开 `animations/roll.blend` 的 Blender 工程内部，未逐条校读全部翻译、旧 Forge 兼容代码及构建发布脚本；未实机联机、运行上游代码或核验未收录的 26.4 发行。
