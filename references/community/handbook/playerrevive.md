# PlayerRevive

本手册以 Minecraft **1.21.1 / NeoForge / PlayerRevive 2.1.3** 为准，分支 `heads/1.21`，提交 `94c790133e9193389a9f14bc901995dc7de789f2`。清单同项目仅另有 **26.4 / NeoForge / 2.1.4**（`heads/26.x`，`190538e0b32e01955544d8a93616c57142d9f16e`），差异单列。两归档 SHA-256 与清单相符；未发现同版本 Fabric、Forge、Quilt 构建或元数据，不从旧版历史推断支持。1.21.1 的构建用 Java 21，元数据要求 NeoForge ≥21.1、双端安装 CreativeCore ≥2.13.25；发行平台与源码许可标签不一致，不据此转用素材。基线见 `build.gradle:5`、`src/main/resources/META-INF/neoforge.mods.toml:15`。

索引与归档交叉核对：1.21.1 有 59 个文件、25 个 Java 文件；主包 2、API 3、事件 5、状态 1、客户端 2、Mixin 6、数据包 4、服务端 2；30 类、124 方法。资源包括 13 种语言、4 个 OGG、4 个着色器文件、1 个模组图标、1 个数据驱动伤害类型。26.4 为 56 个文件、26 个 Java 文件，客户端增加独立初始化类；没有沿用四个着色器资源。

## 安装后由谁初始化？

双方需有模组及其 CreativeCore 前置。`@Mod` 构造器订阅生命周期、命令及注册回调；注册可序列化的玩家附件 `bleeding` 和两种结果音效；公共初始化注册四种包、配置、服务端事件和选择器，客户端初始化才接入配置界面与客户端监听。扩展时按逻辑端划分规则与表现，专服要单独验证初始化。入口：`src/main/java/team/creative/playerrevive/PlayerRevive.java:59`、`src/main/java/team/creative/playerrevive/PlayerRevive.java:86`。

## 怎样进入倒地，哪些伤害直接致死？

默认未公开的单人世界不触发；可开 `bleedInSingleplayer`，创造玩家另受 `triggerForCreative` 控制。服务端监听死亡；首次有效致死解除乘骑、取消原死亡，写入玩家附件并给倒地生命值（默认 10 生命点）。倒地者再被打死不重新开计时。`bled_to_death`、配置列表中的伤害消息 ID 或注册名直接绕过；可另启用溢伤判定，按伤后计算的新伤害减当前生命值（下限 0）比较全局阈值或逐源阈值。建议用同一攻击对剩 1 点和剩多点生命的玩家分别验证阈值，而非把阈值理解为原始攻击力。入口：`src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:34`、`src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:130`、`src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:185`。

## 倒地后还能移动、挨打或开菜单吗？

服务器每 tick 维护游泳姿态；倒地建立时可临时把跳跃强度压到零。默认饥饿值锁到 6、刷新缓慢、不开高亮；短暂初始保护（默认 10 tick，以 `<=` 判断），之后默认禁生物伤害、允许玩家及其他伤害，显式绕过源先返回。生物敌对检测与可被推动由玩家 Mixin 处理。客户端取消交互键事件，并可限制背包、聊天或大部分界面（暂停及死亡界面有特殊处理）；这些界面限制不是服务端命令权限。扩展移动限制宜分别验证跳跃、外力推动及不同来源伤害。见 `src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:156`、`src/main/java/team/creative/playerrevive/mixin/PlayerMixin.java:23`、`src/main/java/team/creative/playerrevive/cap/Bleeding.java:127`、`src/main/java/team/creative/playerrevive/client/ReviveEventClient.java:89`。

## 怎样扶起队友，救援什么时候中断？

右键倒地玩家即可登记，不必持续按键；服务器接管实体交互。可只允许同队或盟队；源码直接调用施救者队伍的 `isAlliedTo`，无队情况不要假定会正常提示。一个人改救另一人，会先从全服目标的列表移除；距离大于默认 3 格或施救者退出会除名，可选受伤打断。服务端将施救名单挂在目标的附件上，成功或取消时发包关闭施救者 HUD；距离清理没有单独的视线检查。建议测试无队玩家、换目标和隔墙保持，以及断线与退出通知。见 `src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:89`、`src/main/java/team/creative/playerrevive/cap/Bleeding.java:48`、`src/main/java/team/creative/playerrevive/server/PlayerReviveServer.java:127`。

## 怎样配置消耗品和多人加速？

救援物默认配置为纸、无需携带和消耗；当开启需要救援物或倍率大于 1 时要求主手匹配。若启用消耗且本次倒地未结算，需数量达标，非创造玩家扣物；创造玩家不扣也会标记。之后仍验匹配，但该分支不再验数量。加速只在倍率大于 1 且目标的 `itemConsumed` 为真时生效，倍率乘的是所有外援产生的进度，而不是仅持物者；不启用消耗并不会仅因持物而加速。建议用两人轮换与取消重进测试“一次倒地一次扣物”。见 `src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:103`、`src/main/java/team/creative/playerrevive/cap/Bleeding.java:64`。

## 如何自救，何时足以站起来？

管理员启用 `selfRevive.enabled` 后，持匹配物并按住使用；默认 1 张纸、消耗物品、每 tick 增加 0.1 进度。客户端倒地时发请求，服务器优先主手、再副手，核对数量后设附件标记、播放提示音；启动后不要求一直按键。自救不会独自冻结倒计时；默认 1200 tick 窗口未必容得下受配置或帧时序影响的自救。处理器防重复启动，却未检查 `isBleeding()`，扩展时应在服务端补齐状态前置条件并测试无效请求。见 `src/main/java/team/creative/playerrevive/client/ReviveEventClient.java:139`、`src/main/java/team/creative/playerrevive/packet/StartSelfRevivePacket.java:17`、`src/main/java/team/creative/playerrevive/PlayerReviveConfig.java:188`。

## 倒计时和进度如何结算？

默认 1200 tick（20 TPS 下约 60 秒），每位施救者每 tick 加 1，满 100 立即扶起；帮助名单非空默认冻结倒计时，离开后的进度默认保留，可配无人时清零（自救中例外）。施救者同时累积疲劳值。服务端 tick 先推进、判救成，再判流血终结，因此同一 tick 达标且耗尽时救成优先。救成清状态、清姿态、施加配置效果、恢复默认 2 生命点并播放结局音效。建议对冻结、复归和双阈值边界做表驱动测试。见 `src/main/java/team/creative/playerrevive/cap/Bleeding.java:59`、`src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:57`、`src/main/java/team/creative/playerrevive/server/PlayerReviveServer.java:80`。

## 放弃、流血耗尽或断线会怎样？

倒地时默认长按攻击约 5 秒放弃，松开会重新计时；长按门槛仅客户端检查，服务器收到放弃包只检查发送者是否倒地。超时和正常退出时仍倒地均走 `kill`，并无“重连后继续待救”的常规流程。终结尝试恢复最初战斗记录和伤害源；缺失时用 `playerrevive:bled_to_death`。结算直接调用原版 `die`，并清空施救名单及姿态；可选写入并保存服务器封禁列表（默认关），不要在正式服误开。建议在隔离服核对重连及死亡文案归因。见 `src/main/java/team/creative/playerrevive/packet/GiveUpPacket.java:17`、`src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:80`、`src/main/java/team/creative/playerrevive/server/PlayerReviveServer.java:99`、`src/main/resources/data/playerrevive/damage_type/bled_to_death.json:3`。

## 状态怎么存档，又怎么同步给别人？

玩家附件持有状态，NBT 只有剩余时间、进度、倒地标志、已消耗和自救标志；伤害源、战斗快照、施救名单及已倒地 tick 不随它持久化。服务器另写 `playerrevive:bleeding` 持久布尔作为标记。状态切换和每 5 个倒地 tick 向追踪者与本人发送 UUID+NBT；客户端找不到对应玩家就忽略，恢复包令本地副本站立；独立的 `HelperPacket` 只更新客户端施救目标/开关。扩展新状态时先区分存档与显示需求，测试首次追踪、进出视距与断线恢复。见 `src/main/java/team/creative/playerrevive/cap/Bleeding.java:102`、`src/main/java/team/creative/playerrevive/server/PlayerReviveServer.java:46`、`src/main/java/team/creative/playerrevive/packet/ReviveUpdatePacket.java:21`、`src/main/java/team/creative/playerrevive/packet/HelperPacket.java:24`。

## 管理员怎样定位倒地者、处理权限和通知？

等级 2 可执行 `/revive <players>`，只对仍倒地的目标生效；可搭配玩家选择器 `@a[bleeding=true]`；在通用实体选择器里 `bleeding=false` 也可能匹配非玩家。服主可另设倒地权限等级或禁止倒地玩家执行命令，后者由服务端 `CommandEvent` 取消；默认倒地消息发追踪者与本人，可改全服或关闭。建议将管理员救援命令与倒地玩家命令限制分别回归，使用已有翻译键扩展消息。见 `src/main/java/team/creative/playerrevive/PlayerRevive.java:95`、`src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:40`、`src/main/java/team/creative/playerrevive/server/ReviveEventServer.java:221`、`src/main/java/team/creative/playerrevive/mixin/ServerPlayerMixin.java:20`。

## 界面、动作、后处理和音乐怎样联动？

无菜单且未隐藏 HUD 时，倒地者看到时间、进度、放弃及可选自救提示；施救者看目标的时间与进度。可启用每渲染帧用插值位置锁定施救者朝向；倒地动作是切换原版 `SWIMMING` 姿态，不是关键帧动画。默认加载屏幕后处理，`main→swap→main`，以 `Radius` 对像素邻域作通道最大值采样；配置虽有 `blurRadius`，未见 1.21.1 把它传进该链。剩余小于 400 tick 切到不循环的紧张乐，常态倒地曲循环；解除时停止音乐并恢复原版相机后处理。建议分别测试隐藏 HUD、快进临界、与其他后处理接管冲突。见 `src/main/java/team/creative/playerrevive/client/ReviveEventClient.java:148`、`src/main/java/team/creative/playerrevive/client/ReviveEventClient.java:176`、`src/main/resources/assets/playerrevive/shaders/post/blobs2.json:5`、`src/main/resources/assets/playerrevive/shaders/program/blobs2.fsh:15`、`src/main/resources/assets/playerrevive/sounds.json:18`。

## 能复用哪些美术和本地化结构？

唯一 PNG `src/main/resources/playerrevive.png` 是带透明区的 512×512 模组图标，非透明像素计数前列颜色为棕 `#965F41`、暗绿 `#014000`、蓝紫 `#302872`，另有深棕与青绿。归档无自定义模型几何、UV、骨骼、动画文件或游戏内贴图，HUD 用原版字体直接绘文本，玩家模型沿用原版。资源包扩展可做字幕、翻译与音效替换，不必借用其图标；13 种语言含 `zh_tw`、无 `zh_cn` 文件。锚点：`src/main/resources/META-INF/neoforge.mods.toml:8`、`src/main/resources/assets/playerrevive/lang/en_us.json:2`、`src/main/java/team/creative/playerrevive/client/ReviveEventClient.java:54`。

## 附属模组怎样接入？

NeoForge 事件总线可观察救援开始、取消、完成、实际扶起与流血终结。以调用位置为准：`PlayerRevivedEvent` 在重设状态与血量后才发，事件注释说“之前”不可信；而 `PlayerBleedOutEvent` 在 `Die` 路径之前发。全服移除施救者会先对遍历到的成员发取消事件再尝试从列表移除，监听器不能把收到取消等同于原来有进度。可先试作“营地救援统计”：开始登记目标，完成记一次队友功劳，实际扶起后核对名单；用两名助手、临界距离和退出覆盖重复/空取消。配置预置 `vampirism_dbno`、`hordes:infection` 等绕过字符串，不等于绑定或实测兼容；未见独立附属桥接，CreativeCore 才是硬依赖。见 `src/main/java/team/creative/playerrevive/server/PlayerReviveServer.java:80`、`src/main/java/team/creative/playerrevive/server/PlayerReviveServer.java:127`、`src/main/java/team/creative/playerrevive/PlayerReviveConfig.java:48`。

## 26.4 不能照搬哪些接口？

以下定位仅属 **26.4**：用 ModDev 与 Java 25，元数据最低 NeoForge `26.4.0.0-beta`、CreativeCore `2.14.10`。附件改 `ValueInput`/`ValueOutput`，网络仍用 tag 封装；命令禁用改 `CommandsMixin`，权限改 `PermissionSet` 映射。客户端入口拆出 `PlayerReviveClient`，使用 `RenderGuiEvent.Post` 与 `GuiGraphicsExtractor`，在 `AfterLevel` 调原版模糊，而不是加载 1.21.1 的 blobs2。移植时逐项对照，尤其核对权限数值到集合的语义，不按同名配置推定行为完全一致。见 `build.gradle:5`、`src/main/resources/META-INF/neoforge.mods.toml:15`、`src/main/java/team/creative/playerrevive/cap/Bleeding.java:100`、`src/main/java/team/creative/playerrevive/mixin/CommandsMixin.java:16`、`src/main/java/team/creative/playerrevive/mixin/ServerPlayerMixin.java:22`、`src/main/java/team/creative/playerrevive/client/ReviveEventClient.java:162`。

## 哪些部分还未验证？

未反编译发行 JAR、展开 CreativeCore 内部协议/配置同步、逐句校对各语言、试听 OGG 或查看历史提交；也未运行上游、开客户端或验证多人可见性、存档升级、实际权限及第三方组合。外部依赖的范围只能以此快照的元数据为起点，见 `src/main/resources/META-INF/neoforge.mods.toml:29`。
