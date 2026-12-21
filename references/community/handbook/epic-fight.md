# Epic Fight / 史诗战斗

**概览。** 本手册针对 Minecraft **1.21.1、NeoForge**，归档分支 `heads/1.21.1`，提交 `48910370c04c2844249b6da845d2ee8d36c8848f`。清单的发行线索为 `21.17.3.1-mc1.21.1-neoforge`，与分支快照的差异尚待核对；归档构建声明 NeoForge 21.1.219（`gradle/libs.versions.toml:10`）。同项目清单无其他 1.21.1 加载器或 26.4 快照，归档中另含旧式素材包。SQLite 索引有 939 个代码条目，主要分布在 `api`（287）、`client`（228）、`world`（119），另有 52 个兼容代码条目、43 个网络代码条目；资源包括 537 个动画、229 张贴图、73 个模型、162 个数据条目和 63 个配方。以下以归档内源码和资源抽样为准，未运行客户端。

## 安装后从哪里进入战斗系统？

默认 R 切换模式；想正常挖掘和交互时可切回原版模式。客户端 `ControlEngine` 响应模式动作，服务端更新 `ServerPlayerPatch` 并通知追踪者；普通连招输入循环在非战斗模式或暂停时提前退出。NeoForge 的 `@Mod` 主类分别接线注册表、配置、资源重载和事件总线；做附属时把客户端输入和公共注册分开，由服务端执行世界规则。入口：`src/main/java/yesman/epicfight/main/EpicFightMod.java:197`、`src/main/java/yesman/epicfight/client/input/EpicFightKeyMappings.java:91`、`src/main/java/yesman/epicfight/network/EpicFightServerBoundPayloadHandler.java:62`。

## 普攻、冲刺斩、跳斩和骑乘斩如何选招？

默认普攻和武器固有技能都绑定左键；共用输入时短按转为普攻，长按超过客户端阈值才申请固有技能，部分失败可暂存按键。服务端从当前物品能力读取招式表和槽内连招计数；地面常规招式循环，末两项分别供冲刺和空中分支，骑乘另读坐骑招式表且须允许使用。招式为空直接退出；附属应保留末两项位置并覆盖短表、冲刺耗费不足和骑乘不可用的用例。入口：`src/main/java/yesman/epicfight/client/events/engine/ControlEngine.java:214`、`src/main/java/yesman/epicfight/skill/common/ComboAttacks.java:136`。

## 刀挥过了，为什么不一定命中？

攻击状态谱把起手、有效接触和恢复拆开；服务端 `attackTick` 取前后动画进度，进入或离开有效窗口时将采样边界限制在 `preDelay` / `contact`。碰撞器由关节姿态驱动；候选再经命中优先级、最大命中数、存活、已尝试记录、无敌和视线筛选，然后才执行攻击。做宽扫或多段招式时先设计分段碰撞和去重，按有效接触窗口采样碰撞，特效宽度与动作总时长另调。入口：`src/main/java/yesman/epicfight/api/animation/types/AttackAnimation.java:118`、`src/main/java/yesman/epicfight/api/animation/types/AttackAnimation.java:222`。

## 受击、护甲穿透、冲击和硬直各管什么？

最大打击数、穿甲、冲击、重量和硬直护甲是注册属性，另有部分副手属性；受击钩子先取得实体补丁并走 `tryHurt`。正的最终伤害且未标记 `NO_STUN` 才进入相应硬直逻辑，硬直护盾高于冲击可抑制短、长硬直。附属应把伤害、击退和硬直分开调参，测试无硬直旗标及有无补丁的对象。入口：`src/main/java/yesman/epicfight/registry/entries/EpicFightAttributes.java:48`、`src/main/java/yesman/epicfight/api/event/impl/VanillaEntityEventHooks.java:263`。

## 怎样格挡，为什么会破防？

装上格挡技能并用支持该动作的武器，默认按住右键；激活时客户端压低移动输入并停冲刺，服务端受伤监听看攻击源方向，水平朝向点积须大于零。无可用来源位置、背后、穿防标签或不可格挡来源不按普通格挡处理；耐力代价为当前累计惩罚乘冲击，付不起时选破防动作，击中敌人可清惩罚。附属应先定义武器类别与动作映射，再测连续格挡和精准格挡变体；触发破防动作后另查本次伤害是否返还。入口：`src/main/java/yesman/epicfight/skill/guard/GuardSkill.java:171`、`src/main/java/yesman/epicfight/skill/guard/GuardSkill.java:217`。

## 闪避、起身和耐力如何配合？

默认左 Alt 申请闪避；倒地时输入转向起身槽。客户端按移动输入及镜头朝向生成方向和转角，服务端技能容器校验状态和资源，随后选动作并同步；当前武器招式组可覆盖闪避动画，未返回动作时沿用原动画。耐力恢复由 `PlayerPatch` 的等待计数和属性驱动。附属应验证方向参数与动作数组边界，分别测倒地、耐力耗尽和自定义动作，另查无敌窗口内的实际受伤结果。入口：`src/main/java/yesman/epicfight/client/events/engine/ControlEngine.java:424`、`src/main/java/yesman/epicfight/skill/dodge/DodgeSkill.java:84`、`src/main/java/yesman/epicfight/world/capabilities/entitypatch/player/PlayerPatch.java:207`。

## 技能书如何学习、装备和施放？

技能书在物品数据组件保存技能 Holder，使用打开对应界面；默认 K 打开技能编辑。换装请求由服务端处理替换冷却、学习记录、非创造时的书本消耗及追踪同步。施放按槽分派为释放、取消或开始按住；空槽、状态、消耗检查及可取消事件可阻止执行，蓄力还有最短时间门槛。附属优先注册技能和类别，使用公开事件与槽数据，以服务端校验结果更新客户端界面和冷却。入口：`src/main/java/yesman/epicfight/world/item/SkillBookItem.java:25`、`src/main/java/yesman/epicfight/network/EpicFightServerBoundPayloadHandler.java:69`、`src/main/java/yesman/epicfight/skill/SkillContainer.java:356`。

## 武器、防具、配方和技能掉落如何接入？

打刀、巨剑、矛等经延迟注册表进入游戏，创造页另有填充流程；部分配方来自生成资源，可用钻石巨剑配方作为核对点。技能书生物掉落另走 NeoForge 全局战利品修饰器；普通物品需要单独配置技能组件或战斗能力。附属应分别核对创造入口、合成、技能掉落和能力配置；默认材质或物品资源加载失败时应修复对应资源，保持技能书掉落规则不变。入口：`src/main/java/yesman/epicfight/registry/entries/EpicFightItems.java:28`、`src/main/java/yesman/epicfight/registry/entries/EpicFightCreativeTabs.java:18`、`src/generated/resources/data/epicfight/recipe/diamond_greatsword.json:1`、`src/main/java/yesman/epicfight/registry/entries/EpicFightGlobalLootModifiers.java:17`。

## 怎样让其他模组武器使用这套动作？

区分具体物品能力与可复用武器类型：`capabilities` 重载器解析护甲或武器，武器可引用 `capabilities/weapons/types` 的类型预设；`WeaponCapability` 根据实体上下文选招式组，提供普攻、固有技能等。主入口先加载碰撞器、技能参数、物品预设、修饰器、条件、招式组，再接入武器类型和具体能力；解析异常有日志。附属优先用独立命名空间的数据覆盖，测试双持、切换姿态、缺 ID 和重载，出现解析错误时按日志修复对应资源，避免同名覆盖。入口：`src/main/java/yesman/epicfight/main/EpicFightMod.java:327`、`src/main/java/yesman/epicfight/api/data/reloader/ItemCapabilityReloadListener.java:140`、`src/main/java/yesman/epicfight/world/capabilities/item/WeaponCapability.java:181`。

## 生物和 Boss 如何选招？

玩家进入近战距离时，生物动作由自身实体补丁和 `CombatBehaviors` 驱动，不复用玩家的输入链。行为组先检查可选条件，再按权重抽选，受连段、打断和冷却制约；数据包 `epicfight_mobpatch` 可按实体类型装载自定义提供器并过滤客户端数据，反序列化失败会警告。凋灵另注册幽灵攻击目标和扩展同步状态；附属可先做普通怪的新招组，再测目标丢失和冷却，Boss 的特殊行为另行验证。入口：`src/main/java/yesman/epicfight/api/data/reloader/MobPatchReloadListener.java:105`、`src/main/java/yesman/epicfight/world/entity/ai/goal/CombatBehaviors.java:37`、`src/main/java/yesman/epicfight/world/capabilities/entitypatch/boss/WitherPatch.java:129`。

## 一个动作怎样从关键帧变成姿势和状态？

`AnimationManager` 扫描 `animmodels/animations`；服务端 `ServerAnimator` 逐刻更新，客户端将动作路由到基础层或指定优先级的叠加层。例：剑第一击资源有 20 条关节轨，Root 关键时点为 0、0.1333、0.3667、0.6；Java 定义过渡 0.1、接触结束 0.1、恢复 0.4，另标基础攻速 1.6，命中判定在接触阶段结束，早于最后一个姿势关键帧。附属要把资源轨、阶段表与攻速、混合层分别核对，在打断和加速时也测试姿势。入口：`src/main/resources/assets/epicfight/animmodels/animations/biped/combat/sword_auto1.json:1`、`src/main/java/yesman/epicfight/gameasset/Animations.java:862`、`src/main/java/yesman/epicfight/api/client/animation/ClientAnimator.java:63`、`src/main/java/yesman/epicfight/api/animation/ServerAnimator.java:89`。

## 玩家网格和打刀贴图有什么区别？

渲染时由实体补丁取得骨架，使用姿势矩阵绘制蒙皮网格；模型准备事件可取消绘制。抽样的人形模型有 260 个位置、321 个 UV 坐标、20 个骨骼，分开存位置、UV、法线及权重索引。打刀主包画布实测 32×32，非透明像素主要是 `#444444`、`#181818`、白和浅灰；主模型由 `item/generated` 挤出平面纹理。仅旧包使用 OBJ 和 `flip_v`；新物件应先按真实几何展开 UV，再分别检查持握和物品栏变换。入口：`src/main/resources/assets/epicfight/animmodels/entity/biped.json:8`、`src/main/resources/assets/epicfight/models/item/uchigatana.json:2`、`src/main/java/yesman/epicfight/client/renderer/patched/entity/PatchedLivingEntityRenderer.java:125`。

## 如何锁敌、换目标，为什么会解锁？

默认 G 开关锁定，左右方向键可换目标。镜头 API 保存关注实体和锁定状态，开始／释放事件可被附属取消；目标死亡等情形可触发释放。服务端目标请求仅从玩家所在世界按实体 ID 查找，接受生物实体，实体不存在时清空；命中仍需通过服务端碰撞筛选。扩展镜头应测试遮挡、目标死亡、切换视角和输入冲突。入口：`src/main/java/yesman/epicfight/client/input/EpicFightKeyMappings.java:100`、`src/main/java/yesman/epicfight/api/client/camera/EpicFightCameraAPI.java:266`、`src/main/java/yesman/epicfight/network/EpicFightServerBoundPayloadHandler.java:131`。

## 命中音效、刀光和地面裂痕各由什么触发？

攻击成功减血后才走该阶段命中音效和粒子；客户端刀光按关节采样前、中、当前边缘并给尾迹点设置寿命，不负责扩大伤害框。裂痕区块实体保存原方块状态，寿命结束走恢复分支。扩展时分开管理命中反馈、动画尾迹和场景表现；测试关闭粒子、切换资源包和临时方块寿命结束的情况。入口：`src/main/java/yesman/epicfight/api/animation/types/AttackAnimation.java:247`、`src/main/java/yesman/epicfight/client/particle/AnimationTrailParticle.java:86`、`src/main/java/yesman/epicfight/world/level/block/entity/FractureBlockEntity.java:71`。

## 表情轮和装扮是否影响战斗？

默认 Y 打开表情入口，轮盘取玩家表情槽，选中时调用动作播放并关闭。可注册表情数据，槽位可序列化；表情入口独立于技能槽和普通攻击阶段。扩展先测空槽、替换表情数据及重连后的槽位；另测远端播放表现，Epic Skins 联网装扮的账户契约需单独核对。入口：`src/main/java/yesman/epicfight/client/input/EpicFightKeyMappings.java:45`、`src/main/java/yesman/epicfight/client/gui/screen/EmoteWheelScreen.java:35`、`src/main/java/yesman/epicfight/world/capabilities/emote/PlayerEmoteSlots.java:25`。

## 管理员能改哪些规则，联机哪里会失败？

世界规则含全局硬直、死亡保留技能、坠落动作、初始模式、是否允许切模式等；玩家复制钩子用死亡与 `KEEP_SKILLS` 决定是否继承。管理命令另有模式、技能、耐力和动画入口。载荷有单独注册和协议版本；配对时动画注册表不一致可断开连接，技能参数同步失败有日志。附属应在同一版本和数据组合下验证专服重生、加入世界、旁观者更新及重载，对照服务端与各客户端的状态。入口：`src/main/java/yesman/epicfight/world/gamerule/EpicFightGameRules.java:22`、`src/main/java/yesman/epicfight/api/event/impl/VanillaPlayerEventHooks.java:96`、`src/main/java/yesman/epicfight/network/EpicFightNetworkManager.java:34`、`src/main/java/yesman/epicfight/api/animation/AnimationManager.java:360`。

## 编辑器导出的数据能直接上线吗？

客户端数据包编辑器可编辑武器类型、物品能力和生物补丁，校验后将条目与用户数据导出；存在提示后仍导出异常数据的流程。运行时读取所有权仍在服务端重载器，技能参数可由对应同步包另行送往客户端。在附属开发中把导出 ZIP 当草案，先审命名空间、重复定义、条件分支及依赖资源，再从独立存档测试重载。入口：`src/main/java/yesman/epicfight/client/gui/datapack/screen/DatapackEditScreen.java:297`、`src/main/java/yesman/epicfight/client/gui/datapack/screen/DatapackEditScreen.java:440`、`src/main/java/yesman/epicfight/api/data/reloader/SkillReloadListener.java:72`。

## 兼容模块按哪些依赖和物理端加载？

主类仅装载存在且符合物理端要求的兼容模块；名单包括 Curios、Vampirism、Werewolves，以及客户端的 GeckoLib、AzureLib、Iris、Skin Layers 3D、Player Animator、Better Third Person 等。归档也有 Controlify、JEI、KubeJS 的独立集成代码；兼容性按实际版本组合验证。新增附属应先选数据、注册／事件或模型适配之一，专服无可选依赖也要能启动；核对准确模组 ID 和依赖版本，素材许可须另查。入口：`src/main/java/yesman/epicfight/main/EpicFightMod.java:230`、`src/main/java/yesman/epicfight/compat/MinecraftMod.java:25`。

## 怎样核对原创攻击的命中窗口、伤害和动画？

建议做原创「回响短矛」练习：普攻最后一击只在窄窗口积一层回响，闪避后将下一次命中改成近身扩散；用槽数据存层数，按服务端实际命中消费，不绑定刀光。验收分别设隔墙、两只假人、同一目标跨帧、零耐力、倒地、换手、重登及远端观战；记录动作相位、受伤次数、层数和表现。参考碰撞与技能状态入口：`src/main/java/yesman/epicfight/api/animation/types/AttackAnimation.java:225`、`src/main/java/yesman/epicfight/network/EpicFightServerBoundPayloadHandler.java:97`。

## 尚未逐项核实什么？

已定位但未逐项细读全部技能、武器姿态、生物行为和 Boss 阶段、第一人称与 HUD 配置、底层渲染／着色器、投射物、各兼容 Mixin 以及 Epic Skins 账户和远端装扮；装扮界面仅定位到 `src/main/java/yesman/epicfight/epicskins/client/screen/AvatarEditScreen.java:1`。未验证实际联机表现、发布二进制与快照的差异、外部兼容矩阵及资源再分发授权。
