# Occultism / 神秘学

概览：本文以 Minecraft 1.21.1、NeoForge 的 `heads/version/1.21.1` 源码快照为准，提交 `ed24ee03c4d812411411e48a6b20fa2ba21b6a5e`。构建属性指定 Minecraft 1.21.1 和 NeoForge 21.1.211（`gradle.properties:17`、`gradle.properties:25`）；清单另列发行件 `1.21.1-neoforge-1.228.0`，发行号与快照提交分开记录。清单无同项目 Fabric、Forge 或 26.4 行，归档亦只见 NeoForge 的加载元数据；其他历史移植需另查上游记录。以下是静态追踪，未启动客户端。

索引按文件分类有 761 份代码、1861 份配方、356 份标签、682 份其他 `data` 类条目、164 份方块状态、855 份模型、447 份纹理、46 份动画。代码中注册包 31 份、网络消息包 31 份、使魔包 24 份、职业包 18 份、仪式执行包 15 份。主入口先绑配置和内容注册，再挂职业工厂、仪式工厂、能力和网络监听；方块、实体、配方和物品组件分别注册。定位入口见 `src/main/java/com/klikli_dev/occultism/Occultism.java:77` 和 `src/main/java/com/klikli_dev/occultism/Occultism.java:104`。

## 怎样从灵体辞典查仪式阵型、材料和激活件？

右键辞典打开 Modonomicon，先查看目标仪式的阵型、材料与激活件。客户端根据书页与多方块定义显示预览；实际摆放是否匹配、仪式能否执行由服务端判定。新增引导时给配方、阵型和书页分别分配 ID，并联测玩家从书页能否找齐材料。书入口与阵型解析见 `src/main/java/com/klikli_dev/occultism/common/item/tool/GuideBookItem.java:59`、`src/main/java/com/klikli_dev/occultism/crafting/recipe/RitualRecipe.java:148`。

## 揭开异界方块：占卜、第三只眼与采收

潜行持占卜杖右键可识别的样本，绑定方块种类；松开潜行持右键开始搜索。搜索由客户端扫描并回传结果，未绑定不会开扫；杖上的组件保存目标与结果。看见目标后还要判断采收等级：天然异界方块用工具、第三只眼效果、Curios 法杖三者的最高等级决定采收状态，等级不足不按揭示态掉落。地下异界树林在地物生成阶段放置。扩展时分别测试伪装、客户端搜索提示与服务端采收掉落。见 `src/main/java/com/klikli_dev/occultism/common/item/tool/DivinationRodItem.java:78`、`src/main/java/com/klikli_dev/occultism/common/block/otherworld/IOtherworldBlock.java:51`、`src/main/java/com/klikli_dev/occultism/registry/OccultismFeatures.java:44`。

## 画阵、改符与收放仪式材料

用指定颜色粉笔点击顶面；已可替换的位置走替换分支，同色换符不扣耐久，潜行持刷可擦粉笔符。符号保存在世界方块状态。多方块仪式袋另有采集阵型与服务端逐位置尝试放置的路径，放置后须核对整套阵型是否有效。新增图案先验证旋转、支撑面、原本位置不可替换三种情况。见 `src/main/java/com/klikli_dev/occultism/common/item/tool/ChalkItem.java:63`、`src/main/java/com/klikli_dev/occultism/common/item/tool/ritual_satchel/MultiBlockRitualSatchelItem.java:124`。

## 金碗怎样启动、暂停与恢复仪式

摆好阵、外围祭碗及材料，主手持激活件点金碗。服务端以激活件与现场匹配配方，再借金碗插槽启动；未绑定的书、错误激活件、无材料碗、错阵有不同提示。每刻重验，变为无效就中断；有献祭或用物条件未完成则停在等待。金碗存配方 ID、施法者 UUID、计时、已消费材料和条件标志，恢复进度时读取金碗存档。扩展建议：在消耗一项后重载区块，再拆阵，核对进度和剩余材料。见 `src/main/java/com/klikli_dev/occultism/common/blockentity/GoldenSacrificialBowlBlockEntity.java:493`、`src/main/java/com/klikli_dev/occultism/common/blockentity/GoldenSacrificialBowlBlockEntity.java:359`、`src/main/java/com/klikli_dev/occultism/common/blockentity/GoldenSacrificialBowlBlockEntity.java:818`。

## 绑定书、召唤与替换仪式结果

用专用合成得到已绑定书，再按仪式要求激活；配方把阵型、材料、条件与结果描述分开。`ritual_type` 选择执行工厂：召唤在服务端准备实体再加入世界，制作、修复、升级、复活等各有执行类。仪式条件不满足就停止；修改结果时识别条件保持独立。已有结果类型优先做数据包；确需新执行语义才加工厂。见 `src/main/java/com/klikli_dev/occultism/crafting/recipe/BoundBookOfBindingRecipe.java:53`、`src/main/java/com/klikli_dev/occultism/crafting/recipe/RitualRecipe.java:60`、`src/main/java/com/klikli_dev/occultism/common/ritual/SummonRitual.java:145`。

## 搬运与清洁：怎样设置取放目标和作业区？

召唤指定职业后，用召唤书绑定灵体并设置取放目标或作业区。搬运注册存入、取出、开门目标，清洁者先回工作区、拾取掉落、再存入。灵体保存职业与工作状态，书记录绑定关系，物品存量要查容器库存；空来源、满目标、错误面或走不到要分开排查。新增过滤时测单面容器与半满栈，确认不会凭空丢失余量。见 `src/main/java/com/klikli_dev/occultism/common/item/spirit/BookOfCallingItem.java:199`、`src/main/java/com/klikli_dev/occultism/common/entity/job/TransportItemsJob.java:58`、`src/main/java/com/klikli_dev/occultism/common/entity/job/CleanerJob.java:58`。

## 农夫与伐木工如何维持一个作业区

用对应指令书指定工作地点和范围，给结果预留存放处。农夫的 SmartBrainLib 传感器找作物，核心行为采收；伐木工找树、砍伐、回种树苗，另有处理不可达目标的行为。职业提供传感器和任务，灵体读档按序列化职业重建，当前任务目标和持久库存要分开核对。新增作物或树种时，应测成熟度、回种材料和被围住的目标。见 `src/main/java/com/klikli_dev/occultism/common/entity/job/FarmerJob.java:56`、`src/main/java/com/klikli_dev/occultism/common/entity/job/LumberjackJob.java:68`、`src/main/java/com/klikli_dev/occultism/common/entity/spirit/SpiritEntity.java:620`。

## 粉碎、冶炼、结晶、交易与天时服务

按职业召唤灵体并配置供料。加工或交易灵体需要匹配的物品，部分工种无需连接储存控制器。职业工厂区分阶级、交易种类及时间天气服务；粉碎从灵体主手与当前配方校验输入，装配成果后发事件并尝试送入下方容器或掉落。无匹配输入不会完成；核对产量查配方，核对阶级查职业工厂。扩展先加配方或处理结果事件，另测结果为零、标签为空及输出不接收。见 `src/main/java/com/klikli_dev/occultism/registry/OccultismSpiritJobs.java:54`、`src/main/java/com/klikli_dev/occultism/common/entity/job/CrusherJob.java:141`、`src/main/java/com/klikli_dev/occultism/common/entity/job/CrusherJob.java:167`。

## 机器管家：把储存订单实际送进机器

用管家书配置受管机器和输入、输出面。下单后查看机器输入槽，确认实际收货量。管家从储存按订单取料，先模拟机器面插入，再实际转移；提取产物也要看灵体库存能接收多少。机器引用与订单、机器自身库存分属不同对象。面或能力不可用、机器离线时，不能判定订单已完成。附属以物品能力对接，建议覆盖同一机器进出异面与回收目标满载。见 `src/main/java/com/klikli_dev/occultism/common/entity/ai/goal/ManageMachineGoal.java:123`、`src/main/java/com/klikli_dev/occultism/common/entity/ai/goal/ManageMachineGoal.java:145`。

## 维度矿井是配方抽取，不会挖周围地形

1.21.1 `ed24ee03c4d812411411e48a6b20fa2ba21b6a5e`：放入采矿灵体，红石供电或 unusing 生效且剩余耐久不足 6 时清零早退。服务端初始化周期和抽数，到期才按缓存池加权抽取；未建池才查方，空池也可缓存。正倒计时分支先减时、到期先采，再比较输入类型。若 A 已建池，供电复位时换 B 再断电，初始化直接记录 B，可能沿用 A 池。拓包用矿井配方调权重，另测空池换型。`src/main/java/com/klikli_dev/occultism/common/blockentity/DimensionalMineshaftBlockEntity.java:154-157,283-332,379-417`

空池直接返回；非空池合并同物同组件掉落，默认投内部输出，下方维度提取器有下游处理器时改用下游。实插忽略余量，即便拒收仍调用一次 hurtAndBreak，实际耐久扣减量需另查。开启 saveMiner 且损伤后恰剩一点耐久时先缩减输入再尝试送出矿工，也忽略余量。满仓可能连矿工一起损失，出现粒子后仍需核对接收端库存。推论：若要满仓免耗，附属须在实际转移时锁存本轮结果并处理未接收部分，配方权重只影响抽取。`src/main/java/com/klikli_dev/occultism/common/blockentity/DimensionalMineshaftBlockEntity.java:115,335-368,419-446,483-493`

## 维度战场消耗魂料和武器，模拟击杀

将灵魂样本、武器及所需燃料放入各槽；服务端缓存目标并计算生命，每到攻击时点扣模拟生命，武器有概率损耗，耗尽生命才结算。模拟攻击无需每次在世界生成实体；红石会暂停，缺魂、缺武器或燃料价值不足会回到等待。扩展魂料时分测样本自带价值、外供燃料及临界数量。见 `src/main/java/com/klikli_dev/occultism/common/blockentity/DimensionalBattlefieldBlockEntity.java:236`、`src/main/java/com/klikli_dev/occultism/common/blockentity/DimensionalBattlefieldBlockEntity.java:266`。

## 储存控制器、稳定器和远程入口如何分工

把物品存进控制器，按轴向布置附近的稳定器，分别提高可存品类和总量；扫描最大距离为 5。手持远程终端点击控制器绑定，稳定虫洞代理已链接的控制器，共用同一份库存。链接存全局坐标；访问失败时依次检查空链接、目标维度缺失、区块未加载和控制器被替换这几种情况。新增入口先测跨维度读写和卸载恢复。见 `src/main/java/com/klikli_dev/occultism/common/blockentity/StorageControllerBlockEntity.java:124`、`src/main/java/com/klikli_dev/occultism/common/item/storage/StorageRemoteItem.java:93`、`src/main/java/com/klikli_dev/occultism/common/blockentity/StableWormholeBlockEntity.java:115`。

## 背包、实体虫洞与魔灯不能混用

背包库存写入物品 `CONTAINER` 组件；实体虫洞则插入定位物，实体进入有效碰撞范围后解析目标，磁石指南针可给维度与坐标，旁观者不会传送；灵魂调谐宝石可调出口角度。魔灯用主手捕获自己的有职业灵体，单灯只存一个，右键方块放出；实体类型失效时会丢弃其组件。扩展运输时分测库存栈、玩家传送与实体封存，尤其是坏目的地与无效实体 ID。见 `src/main/java/com/klikli_dev/occultism/common/container/satchel/SatchelInventory.java:45`、`src/main/java/com/klikli_dev/occultism/common/block/EntityWormholeBlock.java:196`、`src/main/java/com/klikli_dev/occultism/common/item/tool/MagicLampItem.java:107`。

## 使魔戒指与玩家能力开关

用戒指点自己的或无主使魔来收容，装备后走 Curios 路径；持戒指点地放出，放出会改主人，因此与魔灯的职业用途不同。玩家开关按使魔实体类型保存；排查使魔能力时，除实体 tick 外还要查游戏事件，如海狸采掘和妖精救援。兼容附属先测摘戒、关闭能力、跨维度与所有权变更。见 `src/main/java/com/klikli_dev/occultism/common/item/tool/FamiliarRingItem.java:108`、`src/main/java/com/klikli_dev/occultism/common/item/tool/FamiliarRingItem.java:194`、`src/main/java/com/klikli_dev/occultism/common/capability/FamiliarSettingsData.java:93`、`src/main/java/com/klikli_dev/occultism/handlers/FamiliarEventHandler.java:119`。

## 灵火、铁砧与磨石的加工入口

把材料扔进灵火，有配方才移除掉落物并生成输出；颜色是方块状态，不用于替代配方。空手使用 Iesnium 铁砧或灵魂磨石走专用菜单；不要因为与原版长得像就假定所有代价和磨除规则相同。附属新增灵火结果宜先测匹配与未匹配物品、输出再落回火中的情形；工具菜单另测关闭返还。见 `src/main/java/com/klikli_dev/occultism/common/block/SpiritFireBlock.java:90`、`src/main/java/com/klikli_dev/occultism/common/block/IesniumAnvilBlock.java:70`、`src/main/java/com/klikli_dev/occultism/common/block/SpiritGrindstoneBlock.java:27`。

## 搬运灵体的材质、骨骼和动画怎样对齐

搬运 Foliot 的 `foliot_transporter.png` 实测 100×100，非透明像素以灰粉 `#B48584`、深绿 `#315636`、深灰 `#323131` 为主；几何使用 50×50 UV 基准，从几何 UV 换算到 PNG 像素时，两个轴都要乘二。`bone2` 的盒尺寸 2.6×3.1×2、UV 起点 `[0,24]`，躯干 `FAT` 是 6×6×6、起点 `[0,0]`。动作资源的 `idle`、`walk`、`idle_no_bag` 都是 2 秒循环；基类主控制器无过渡，挥手分支选 `attack`，否则按移动切 `walk`/`idle`，挥手时长 11 刻；搬运职业是否提供该动作要另查动画资源。重绘先按实际 UV 验证两倍贴图边界，补动作先查职业实际选用的资源。见 `src/main/resources/assets/occultism/geo/entity/foliot_transporter.geo.json:23`、`src/main/resources/assets/occultism/animations/entity/foliot_transporter.animation.json:5`、`src/main/java/com/klikli_dev/occultism/common/entity/spirit/FoliotEntity.java:101`。

## 附属接口、配方浏览器与网络边界

查配方可用 JEI 或 EMI 的独立插件；Almost Unified 提供标签首选产物，Theurgy 可增强占卜结果粒子，没装时走旧渲染。Modonomicon、Curios、GeckoLib、SmartBrainLib 是声明的必需依赖，其余可选项需按安装组合验证互操作。附属优先用配方与标签、职业工厂、储存和实体物品能力；GUI 发出取出请求后，服务端先检查当前菜单类型，再处理库存。扩展时同时测有无可选模组、服务器重载和关闭菜单后的请求。见 `src/main/resources/META-INF/neoforge.mods.toml:42`、`src/main/java/com/klikli_dev/occultism/integration/almostunified/AlmostUnifiedIntegrationImpl.java:21`、`src/main/java/com/klikli_dev/occultism/network/messages/MessageTakeItem.java:69`。

## 原创玩法试案与尚未逐项核对的范围

试案（非现成功能）：做一条「看得见才采得到」的补给链，先用占卜找到异界材料，办仪式得到搬运灵体，把两种阶级矿井产物分流到需要对应标签的加工机。验收可在祭品刚消耗时保存重进、卸载储存区块、更换机器方向；记录物品总量、订单与矿井进度，不只看动画。绑定数据与持久化的起点见 `src/main/java/com/klikli_dev/occultism/common/entity/spirit/SpiritEntity.java:566`。

未逐项读完：全部生成辞典页、配方、进度和战利品；各附身怪和使魔的变体行为、伴侣及流浪商人细节；全部兼容分支、数据包重载异常处理、网络消息授权、模型与音画；未验证实际客户端显示、多人重连、跨区块读档行为及资产权利。
