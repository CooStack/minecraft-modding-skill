# Immersive Aircraft / 沉浸式飞机

本手册以 Minecraft 1.21.1 的 Fabric、NeoForge 同版发行 `1.7.0+1.21.1` 为准，归档标签 `tags/1.7.0+1.21.1`，提交 `7690eb782e8ca3d652a628c8ef74018722f64b0e`。本地清单只收录该项目的这一版，没有 26.4 或传统 Forge 发行证据。SQLite 索引有 199 个代码条目、27 条配方、38 个模型条目和 51 个贴图条目。主体在 `common` 的实体、库存、网络、资源解析、客户端渲染与 HUD 包，平台入口各在 `fabric`、`neoforge`。以下定位均相对于源码归档根目录。`gradle.properties:4` `fabric/src/main/resources/fabric.mod.json:18` `neoforge/src/main/templates/META-INF/neoforge.mods.toml:19`

## 从合成走到放置

双翼机配方用四个船体、一个引擎和一个螺旋桨。手持成品对准落点使用，物品端射线判断命中，构造实体、读取物品组件、采用玩家朝向并检查碰撞盒。无落点提示失败原因并返回 PASS，空间不足则返回 FAIL，成功后由服务端生成并在非创造模式扣一件。七种飞行器和载具组件同由物品注册收集进创造栏，Fabric 直接注册，NeoForge 使用延迟注册。新增机型时分别检查实体、可放置物品、配方及创造栏。`common/src/main/resources/data/immersive_aircraft/recipe/biplane.json:3` `common/src/main/java/immersive_aircraft/item/VehicleItem.java:45` `common/src/main/java/immersive_aircraft/Items.java:51` `fabric/src/main/java/immersive_aircraft/fabric/CommonFabric.java:29` `neoforge/src/main/java/immersive_aircraft/neoforge/CommonNeoForge.java:32`

## 登机、换座和离机

对准机体使用可登机，配置禁用的维度会拒绝。默认 R 离机，未落地时须在 20 tick 窗口内再按一次。飞行中用 Ctrl+1 至 Ctrl+9 选已有座位，服务器检查当前载具与座位范围，目标已坐人则交换。座号按乘客 UUID 写入同步数据和实体 NBT，读档后等乘客恢复再校正。新增座舱可用双人互换、重登及数据包缩减座位的组合测试。接触机体的部分较小生物也可自动上车，实体精确规则优先于标签，多个匹配标签中拒绝优先。`common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:213` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:694` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:881` `common/src/main/java/immersive_aircraft/mixin/client/KeyboardHandlerMixin.java:20` `common/src/main/java/immersive_aircraft/config/AutoEnterRules.java:31`

## 飞行按键怎样驱动载具

默认 A/D 转向，W/S 在不同机型上负责前后或俯仰，空格和左 Shift 对应升降或增减油门。客户端采样后，载具在输入改变或需要续传时发三轴消息。服务端核对实体 ID、当前驾驶员及有限数值，把输入钳在 −1 至 1 并同步，离座、换驾驶员或超时清零。移动由 `isControlledByLocalInstance()` 分支执行，其他客户端走位置插值。新增模拟轴可沿用输入适配，并检查失焦、打开界面和交换驾驶员后的残留输入。`common/src/main/java/immersive_aircraft/client/KeyBindings.java:25` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:611` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:721` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:1052`

## 双翼机如何起飞、滑翔和着陆

双翼机采用固定翼控制，先增油门获得速度，再用俯仰离地。油门目标、平滑后的实际功率、推力和速度分属不同阶段。父类根据飞行方向、高度变化和滑翔参数更新速度，再处理摩擦、着地俯仰回正及风扰。减油门在一定操作条件下会触发刹车，近地低速不保证能抬升。机翼类扩展宜先调升力、摩擦和滑翔参数，并对比满功率起飞与断油滑翔。`common/src/main/java/immersive_aircraft/entity/AirplaneEntity.java:31` `common/src/main/java/immersive_aircraft/entity/AirplaneEntity.java:61` `common/src/main/java/immersive_aircraft/entity/AircraftEntity.java:142`

## 飞艇、货运飞船和战斗飞艇怎样分工

这些机型共享飞艇控制器，升降轴产生垂直推力，水平运动另行计算。普通飞艇有 16 个货格，货运飞船保留基础货格并增加四组 4×4 侧窗货格，货运变体的实体子类主要换回收物品。战斗飞艇有三锅炉、两组 3×11 货格和独立炮手席。炮手的视角驱动平滑炮塔变换，乘员席权限决定由谁使用内置武器。扩展货运机型时，先改数据里的容量与槽布局，再用多人测试角色交接与库存持久化。`common/src/main/java/immersive_aircraft/entity/AirshipEntity.java:42` `common/src/main/java/immersive_aircraft/entity/CargoAirshipEntity.java:14` `common/src/main/resources/data/immersive_aircraft/aircraft/cargo_airship.json:1` `common/src/main/resources/data/immersive_aircraft/aircraft/warship.json:1` `common/src/main/java/immersive_aircraft/entity/WarshipEntity.java:151`

## 固定旋翼机、四轴飞行器和竹制浮筒飞机的差异

固定旋翼机把驾驶员饱食度接进动力利用率，食物值须大于 5，动力拉满时还有专门的离地逻辑。四轴飞行器用垂直推力起降，水平运动结合驾驶员朝向及机身夹角。竹制浮筒飞机沿用固定翼系的速度更新，接触水时另做俯仰回正，其机型允许水下运转。三者分别受驾驶员状态、姿态及接水状态约束。原创轻型救援载具可先对照三者，验证掉速、狭窄地点转向和落水后二次起飞。`common/src/main/java/immersive_aircraft/entity/GyrodyneEntity.java:61` `common/src/main/java/immersive_aircraft/entity/GyrodyneEntity.java:110` `common/src/main/java/immersive_aircraft/entity/QuadrocopterEntity.java:41` `common/src/main/java/immersive_aircraft/entity/BambooHopperEntity.java:121`

## 锅炉补给、油门和烟花加速

将允许的燃料放进锅炉。引擎按目标油门、耗油属性与配置计算消耗，在服务端处理槽内燃料和容器剩余物，每锅炉 `FuelN` 余量随实体存档。实际功率为平滑输出乘燃料利用率的平方根，低油或断油有提示，零耗油配置与创造免耗是例外。启用液体燃料配置后，Fabric 用 Transfer API 事务，NeoForge 用物品流体能力，均要求可取出整桶量。带加速槽的机体可装烟花按 B，结束前不能再次触发，向前加速并定期放粒子。新增燃料建议验证试扣、实扣与空容器回写。`common/src/main/java/immersive_aircraft/entity/EngineVehicle.java:264` `common/src/main/java/immersive_aircraft/entity/EngineVehicle.java:372` `fabric/src/main/java/immersive_aircraft/fabric/cobalt/registration/CobaltFuelRegistryImpl.java:47` `neoforge/src/main/java/immersive_aircraft/neoforge/cobalt/registration/CobaltFuelRegistryImpl.java:42` `common/src/main/java/immersive_aircraft/entity/InventoryVehicleEntity.java:208`

## 打开货舱与安装升级

健康完好的机体可从外部潜行使用开舱。驾驶座有人时，这一交互先让该乘员离座。在机内可用载具库存入口。服务端菜单绑定当前库存，要求飞机存活且玩家距离小于 8 格。槽描述分别管货物、燃料、烟花、升级、挂架及外观，快速移动有专门的堆叠和插入检查。升级物品须由数据登记，同类升级不能重复插入。物品化时库存使用 `CONTAINER` 组件，世界存档用 `Inventory`。扩展槽型可同时验证普通点击、快速移动和自动提取，代码只允许从货物槽提取。`common/src/main/java/immersive_aircraft/entity/InventoryVehicleEntity.java:155` `common/src/main/java/immersive_aircraft/entity/InventoryVehicleEntity.java:176` `common/src/main/java/immersive_aircraft/entity/InventoryVehicleEntity.java:409` `common/src/main/java/immersive_aircraft/screen/VehicleScreenHandler.java:45` `common/src/main/java/immersive_aircraft/screen/slot/UpgradeSlot.java:23`

## 装挂架、射击与观察

机体定义按槽位区分旋转、前向和投放挂点，装备更换后由载具 tick 实例化。入座超过 20 个客户端 tick 且主手空着时，按住使用键可触发当前操作者的设备。旋转炮消耗对应火药弹药并发射模组弹体，重弩发射不可回收的箭，投弹舱按配置把弹药映射成实体，默认是小型 TNT，望远镜在客户端维持短暂瞄准并切到第一人称。服务端按座位操作者和挂架索引校验发射请求，战舰内置炮位另走专用分支。新增观察设备可沿用挂架类型，单独验证空间遮挡和空弹边界。`common/src/main/java/immersive_aircraft/ClientMain.java:86` `common/src/main/java/immersive_aircraft/entity/InventoryVehicleEntity.java:242` `common/src/main/java/immersive_aircraft/entity/InventoryVehicleEntity.java:433` `common/src/main/java/immersive_aircraft/entity/weapon/BombBay.java:45` `common/src/main/java/immersive_aircraft/entity/weapon/Telescope.java:40`

## 碰撞、维修与回收

机体移动偏差满足条件时，客户端上报撞击，服务端按驾驶员资格和配置应用掉血。着火、坠毁爆炸、乘员坠毁伤害及掉落开关各有判断。飞机受损后，下机潜行使用可维修，服务端增加玩家饥饿消耗并恢复耐久，客户端给粒子反馈，是否须潜行可配。世界存档保存 `VehicleHealth`，序列化为物品时可带自定义名称和货舱组件。建议把维修、空机受击回收和爆炸掉落作为三条独立测试链。`common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:372` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:434` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:896` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:911` `common/src/main/java/immersive_aircraft/network/c2s/CollisionMessage.java:35`

## 染色、旗帜和机体标识

飞艇、货运飞艇和战舰具有可染色物品，水炼药锅注册了清洗交互。机体染色值在追踪数据中同步，NBT 写入 `Color`，物品化由 `DYED_COLOR` 组件承载。渲染器还会检查旗帜与染料槽，用独立几何绘出外观，旗帜对象必须可提供模型面。新增涂装可分别验机体底色、高光和旗帜叠层，并在收回再放置后比对。`common/src/main/java/immersive_aircraft/Items.java:26` `common/src/main/java/immersive_aircraft/item/DyeableAircraftItem.java:9` `common/src/main/java/immersive_aircraft/entity/DyeableVehicleEntity.java:38` `common/src/main/java/immersive_aircraft/client/render/entity/renderer/InventoryVehicleRenderer.java:54`

## 鼠标操纵、镜头和飞行仪表

默认反引号切换鼠标驾驶，左 Alt 自由查看。没有手动输入时视线可以贡献转向，鼠标俯仰仅供满足条件的空中固定翼使用，失焦和开界面时退出输入计算。镜头 Mixin 结合机体四元数与乘客镜头偏移处理第一人称，第三人称按机型缩放。陀螺仪系属性决定 HUD 或机械仪表是否显示，仪表消费速度、姿态、航向、高度及告警信号，发动机低功率时 HUD 会变暗。扩展仪表可在切换座位、观察镜和自由查看后验证视角恢复。`common/src/main/java/immersive_aircraft/client/KeyBindings.java:39` `common/src/main/java/immersive_aircraft/client/MouseFlight.java:123` `common/src/main/java/immersive_aircraft/mixin/client/CameraMixin.java:32` `common/src/main/java/immersive_aircraft/client/OverlayRenderer.java:53` `common/src/main/java/immersive_aircraft/client/OverlayRenderer.java:152`

## 用数据包调整机型和升级

重载数据包时，共用注册分别收集 `aircraft` 与 `aircraft_upgrades`。机型定义含飞行属性、库存、挂点、乘员位置、附加碰撞盒及可选尾迹，未知机型查询回退空定义。升级以同 ID 的已注册物品为键，读取已认识的属性，找不到物品会记录错误。两加载器都把机型与升级数据同步给玩家。重载测试重点是两端定义一致，以及在线改槽位数量后旧菜单因换了库存实例而失效。静态实现中部分解析错误有捕获，仍应给资源结构做校验。`common/src/main/java/immersive_aircraft/DataLoaders.java:13` `common/src/main/java/immersive_aircraft/entity/misc/VehicleData.java:27` `common/src/main/java/immersive_aircraft/data/VehicleDataLoader.java:27` `common/src/main/java/immersive_aircraft/data/UpgradeDataLoader.java:39` `neoforge/src/main/java/immersive_aircraft/neoforge/NeoForgeBusEvents.java:59`

## 模型结构、UV 和贴图实测

客户端扫描 `objects/*.bbmodel`，解析 cube、mesh 与 outliner 骨骼树。双翼机有 5 个几何元素，`frame` 网格有 144 顶点、83 面，示例四边面 UV 位于约 `[2.625,2.375]` 到 `[2.75,3.125]`。战舰底板盒约 20×9×53 模型单位，北面 UV `[273,234,293,243]`。自由模型用各纹理的 UV 尺寸，双翼机 UV 基准为 16×16，其实际 PNG 为 128×128。非透明像素高频色为双翼机木棕 `#af8f55`、艇体沙棕 `#c7af7b`（128×128）、战舰铁灰 `#585858` 和土黄 `#bfad68`（512×512），战舰染色层是 256×256 灰阶。扩展应先定 UV 岛再绘制独立贴图，网格只收有纹理的四边面。`common/src/main/resources/assets/immersive_aircraft/objects/biplane.bbmodel:1` `common/src/main/resources/assets/immersive_aircraft/objects/warship.bbmodel:1` `common/src/main/java/immersive_aircraft/resources/BBModelLoader.java:34` `common/src/main/java/immersive_aircraft/resources/bbmodel/BBModel.java:89` `common/src/main/java/immersive_aircraft/resources/bbmodel/BBMesh.java:52`

## 螺旋桨、舵面和炮塔的动画时序

渲染读取 tick 插值后的输入、速度以及引擎累计转角。双翼机 `propeller` 在零秒的表达式帧绕 Z 轴取 `engine_rotation * 100`，`rudder` 绕 Y 轴取平滑横向输入的 −18 倍。飞艇旋桨系数为 80。战舰炮塔和座椅由炮手俯仰、偏航驱动，挂载武器时会关闭气囊摆动以保持视觉连接。采样器对单帧直接求值，多帧按长度取模并用相邻帧线性求值，骨骼又允许渲染器追加动作和 LOD 分支。扩展时可为新动作测试缺少通道、停机及改载时的瞬间跳变。`common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:1216` `common/src/main/java/immersive_aircraft/entity/EngineVehicle.java:390` `common/src/main/java/immersive_aircraft/entity/WarshipEntity.java:46` `common/src/main/java/immersive_aircraft/resources/bbmodel/BBAnimator.java:45` `common/src/main/java/immersive_aircraft/client/render/entity/renderer/utils/BBModelRenderer.java:41`

## 尾迹、音效与统计如何跟随飞行

机翼尾迹以数据定义的锚点和实体变换记录，双翼机排烟左右交替，带动力的飞艇也有定期粒子。启动声、运行声和维修声分别有资源条目，常规螺旋桨声衰减距离为 24，维修事件有六个 OGG 变体。飞行距离与乘坐时长由服务端给驾驶员记统计，界面、尾迹开关或声音反馈各自服务于显示。新增机型可比较近远监听、停机与没有尾迹锚点的情况。`common/src/main/java/immersive_aircraft/entity/AircraftEntity.java:86` `common/src/main/java/immersive_aircraft/entity/BiplaneEntity.java:26` `common/src/main/resources/assets/immersive_aircraft/sounds.json:34` `common/src/main/resources/assets/immersive_aircraft/sounds.json:82` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:655`

## 配置文件与附属模组兼容

配置保存在 `config/immersive_aircraft.json`，覆盖维度、燃料、风、撞损、掉落、自动登机和客户端显示。读入失败回落默认，版本不匹配会保存默认值。Cloth 配置界面由数字与布尔注解生成，映射项要查 JSON。输入适配优先 Controlify，其次 Controllable、MidnightControls。Fabric 描述符还声明 Mod Menu、JEI 和 REI 入口，JEI/REI 的共用适配为外扩货舱让出排版区域。Fabric 标记与 Ad Astra 低于 1.15.6、Controlify 低于 2.3.0 冲突，NeoForge 模板将 Controlify 2.3.0 起列为客户端可选。建议按加载器实测输入死区和货舱遮挡。`common/src/main/java/immersive_aircraft/config/JsonConfig.java:67` `common/src/main/java/immersive_aircraft/client/AircraftInput.java:25` `fabric/src/main/resources/fabric.mod.json:25` `fabric/src/main/resources/fabric.mod.json:52` `neoforge/src/main/templates/META-INF/neoforge.mods.toml:33` `common/src/main/java/immersive_aircraft/combat/REICombat.java:10`

## 原创玩法验证与未读范围

可设计风暴救援任务，用货运飞船装补给，抵达水上接应点后换竹制浮筒飞机，把换座、货物交接、低油告警和落水复飞串成验收。建议先做两加载器的数据包重载与掉线重登测试，再做空仓和满仓的 UI 核对。该玩法为测试构想，模组的告警和座位规则可从下列入口验证。未逐一读完全部配方、语言键、音频样本、各贴图图层、弹体伤害细节与全部 Mixin 注入点。运行表现和附属模组版本矩阵未实测。发行标注 GPL-3.0-only，模型、贴图与第三方素材尚未单独核查复用权。`common/src/main/java/immersive_aircraft/entity/EngineVehicle.java:200` `common/src/main/java/immersive_aircraft/entity/VehicleEntity.java:213`
