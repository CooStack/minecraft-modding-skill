# Exposure / 拾光定影

概览：以 Minecraft Java 1.21.1 的 `heads/1.21.1` 快照 `6b757575c097165fd7526185c86c8b4ba71b6391` 为准。归档版本 1.9.21，清单同列 Fabric、NeoForge 1.9.21 发行，未对发行包逐字节比对；清单无 26.4 快照。SQLite 共 1049 条文件记录：470 个代码文件、250 个纹理、54 个模型、40 个配方资源、25 个标签、8 个方块状态、3 个 Mixin 配置、1 个动画元数据。主要实现分布在 `world`（玩法及存储）、`client`（取景、采集、渲染）、`network`（同步）和两套加载器目录。以下路径、行号均以去掉首层的 ZIP 为准；以下按源码静态核对，未运行游戏。基线见 `gradle.properties:8`、`gradle.properties:20`。

## 从哪里开始：注册、创造栏和战利品

先备相机、胶卷和冲印台；创造栏的内容与物品、组件、菜单等注册同由公共入口组织。Fabric 初始化后注册同步数据注册表、配置和包，战利品走修改事件；NeoForge 将注册挂在模组事件总线，战利品另走 modifier。新增道具时，按各加载器的注入方式分别检查注册、创造栏条目和获取路径。入口：`common/src/main/java/io/github/mortuusars/exposure/Exposure.java:87`、`common/src/main/java/io/github/mortuusars/exposure/Exposure.java:228`、`fabric/src/main/java/io/github/mortuusars/exposure/fabric/ExposureFabric.java:39`、`neoforge/src/main/java/io/github/mortuusars/exposure/neoforge/ExposureNeoForge.java:37`。

## 装胶卷、镜头、滤镜和闪光灯

未启用的相机潜行使用可开配件菜单，物品栏也有副键换装分支。每个相机堆栈独立保存配件；手持和支架各用对应菜单，换手或双持时需检查两只手（副手处于启用状态时，主手使用可放行）。扩展新配件先查插槽适配、快捷换装与模型着色三条路。见 `common/src/main/java/io/github/mortuusars/exposure/world/item/camera/CameraItem.java:394`、`common/src/main/java/io/github/mortuusars/exposure/world/item/camera/CameraItem.java:434`、`common/src/main/java/io/github/mortuusars/exposure/world/item/camera/CameraItem.java:619`。

## 举起相机、变焦、自拍和调参

正常使用未启用相机进入取景，再按使用尝试拍照。取景滚轮变焦，控制键打开设置；中键开设置取决于客户端配置，设置打开时滚轮不再给取景器处理。`CameraClient` 管理取景器及临时视点，`CameraItem` 从焦距、裁切和自拍态算相机参数；退出、换手或失去相机时，要把本地镜头恢复与权威相机状态分别检查。加自定义构图线可从覆盖层入手，缩放 UI 时保持实际拍摄 FOV 不变。见 `common/src/main/java/io/github/mortuusars/exposure/client/camera/viewfinder/Viewfinder.java:169`、`common/src/main/java/io/github/mortuusars/exposure/client/camera/CameraClient.java:46`、`common/src/main/java/io/github/mortuusars/exposure/world/item/camera/CameraItem.java:209`。

## 快门、延时自拍、闪光和卷片声

快门由服务端放行：冷却、正在倒数、快门已开、无可用胶卷或相机实例未就绪均拦截。自拍定时在物品组件记起止 tick，到整点重新释放；提示音间隔随剩余时间从 10、6、4 缩到 2 tick。闪灯按模式与光照判断，还得找到空气或水源位置；找不到合适位置时仍可拍摄，只跳过闪光。关闭快门才发放冷却，满卷与普通卷片声音分开。若加连拍，建议保留这些闸门，另测换手和计时到期。见 `common/src/main/java/io/github/mortuusars/exposure/world/item/camera/CameraItem.java:637`、`common/src/main/java/io/github/mortuusars/exposure/world/item/camera/Timer.java:67`、`common/src/main/java/io/github/mortuusars/exposure/world/item/camera/Flash.java:41`。

## 支架遥控、红石自动拍照与故障

拿相机点空支架装机，随后可接管视角或用红石触发。支架持有相机堆栈、操作者、旋转等状态；红石检测上升沿，用默认计数 2 进入延时，持续高电平不连发。真正采集仍需找到合适的执行玩家；不在范围或不允许借用其他玩家的投影客户端时，可能按配置进故障状态，右击可修理。自动相馆要在无人、离队、离线和持续高电平时分别检查执行玩家与故障状态。见 `common/src/main/java/io/github/mortuusars/exposure/world/entity/CameraStandEntity.java:272`、`common/src/main/java/io/github/mortuusars/exposure/world/entity/CameraStandEntity.java:457`、`common/src/main/java/io/github/mortuusars/exposure/world/entity/CameraStandRedstoneControl.java:20`。

## 胶卷帧、取景物与成就

彩色、黑白及高感光变体的胶卷有容量和帧尺寸设置；快门发包前服务端已向胶卷的 `FILM_FRAMES` 写入一帧，记录曝光标识和取景元数据，位图另存影像库。实体判定做视锥和可见性检查；投影路径不采集世界取景方块、实体，导入画面无法提供这两类拍摄判据。开发摄影任务可用曝光/打印触发器与帧条件，建议对照「光有像素、实体被挡」和「帧已写但上传没完成」。见 `common/src/main/java/io/github/mortuusars/exposure/world/item/camera/CameraItem.java:773`、`common/src/main/java/io/github/mortuusars/exposure/world/item/FilmRollItem.java:59`、`common/src/main/java/io/github/mortuusars/exposure/world/camera/frame/EntitiesInFrame.java:37`。

## 客户端采集、曝光效果和像素化

拍摄参数包到达负责采集的客户端后，相机模板组织屏幕捕获、效果、调色板量化、上传；直接捕获与后台截图均由客户端生成画面。拍摄动作临时更改画面状态，任务结束之后执行收尾；失败及超时走错误分支。胶卷属性影响风格与抖动，量化时将屏幕 RGBA 转成调色板索引。新增渲染效果应分别检查取景预览、实际采集、任务失败后 GUI/FOV 恢复。见 `common/src/main/java/io/github/mortuusars/exposure/client/capture/template/CameraCaptureTemplate.java:42`、`common/src/main/java/io/github/mortuusars/exposure/client/capture/Capture.java:62`。

## 联机上传、世界存盘和客户端缓存

服务端按执行玩家和曝光 ID 登记预期上传，允许期 60 秒；无匹配或超时丢弃。像素流编解码按总字节数限长，上限为 `2048 × 2048` 字节；数据对象另查宽、高均为正且像素数等于宽高积，此处未对单边设同样上限。图像走主世界 `SavedData`，文件在存档 `data/exposures/<id>.dat`；客户端依 ID 请求并缓存，更新包通知失效，资源重载或退出会清渲染缓存。迁移照片时要一并备份物品数据和影像库。见 `common/src/main/java/io/github/mortuusars/exposure/world/level/storage/ExposureRepository.java:40`、`common/src/main/java/io/github/mortuusars/exposure/world/level/storage/ExposureRepository.java:162`、`common/src/main/java/io/github/mortuusars/exposure/world/level/storage/ExposureData.java:34`、`common/src/main/java/io/github/mortuusars/exposure/event/ClientEvents.java:67`。

## 在工作台冲洗胶卷

黑白卷配水瓶；彩色卷配粗制、浓稠、平凡药水各一瓶。冲洗配方以胶卷为组件转移来源，输出已冲洗胶卷，药水材料适用时退回玻璃瓶；此处没有重新捕获或重编码像素。替换配方或做自动化时确认用的是对应加载器的 ingredient 语法，并检查命名及帧信息是否留存。见 `fabric/src/main/resources/data/exposure/recipe/black_and_white_film_developing.json:6`、`fabric/src/main/resources/data/exposure/recipe/color_film_developing.json:6`、`common/src/main/java/io/github/mortuusars/exposure/world/item/crafting/recipe/FilmDevelopingRecipe.java:22`。

## 冲印台选帧、耗材、光照和漏斗

放入已冲洗胶卷，选择帧，备纸和对应染料再启动；菜单按钮交给方块实体，后者逐 tick 推进，拥有物品槽、选帧、经验及进度。生存模式缺帧、缺耗材、光线不足或输出不兼容都不能开始；普通冲印看上方光线，折射态改看上方周围和更高一格，普通流程用时乘三。产物写帧组件；自动化优先对照各面槽位和出入物条件，另测加工中能否抽走占用的物品。见 `common/src/main/java/io/github/mortuusars/exposure/world/inventory/LightroomMenu.java:170`、`common/src/main/java/io/github/mortuusars/exposure/world/block/entity/LightroomBlockEntity.java:264`、`common/src/main/java/io/github/mortuusars/exposure/world/block/entity/LightroomBlockEntity.java:576`。

## 分色拍摄如何叠成彩照

用不同颜色通道拍同一画面，再在折射冲印流程中逐层加到三色纸。冲印台的折射状态由上方方块标签决定；纸栈保存图层帧，到可合成时服务端登记一个新曝光，由执行客户端按图层标识合成并回传；没玩家时先保留纸栈。适合扩展「静物三色挑战」；把位移导致的彩边与缺失源图导致的失败分开。见 `common/src/main/java/io/github/mortuusars/exposure/world/block/LightroomBlock.java:131`、`common/src/main/java/io/github/mortuusars/exposure/world/block/entity/LightroomBlockEntity.java:390`、`common/src/main/java/io/github/mortuusars/exposure/world/item/ChromaticSheetItem.java:89`。

## 异界投影器导入现成图片

投影器装在滤镜位置，自定义名称提供图片路径，物品栏副操作可切换抖动模式；还必须通过服务器的投影开关。它替换客户端采集任务，导入图不再应用相机裁切；服务端相机实例等投影结果或超时。图片路径由执行采集的客户端在本地解析。扩展时可先保留原来的错误提示和超时，用损坏或缺失的本地测试图确认降级行为。见 `common/src/main/java/io/github/mortuusars/exposure/world/item/InterplanarProjectorItem.java:67`、`common/src/main/java/io/github/mortuusars/exposure/client/capture/template/CameraCaptureTemplate.java:60`、`common/src/main/java/io/github/mortuusars/exposure/world/item/camera/CameraItem.java:727`。

## 看照片、堆叠、复制和做旧

拿照片使用打开浏览界面；空帧或空标识直接放行，不会打开。物品栏副键可把两张并入照片叠，复制与做旧另有配方；纸面风格与源图分层处理，修改外观时沿用原截图。扩展相纸时，应检查照片提示框、叠放后的单张信息、原件返还和缺图占位。见 `common/src/main/java/io/github/mortuusars/exposure/world/item/PhotographItem.java:88`、`common/src/main/java/io/github/mortuusars/exposure/world/item/crafting/recipe/PhotographCopyingRecipe.java:21`、`common/src/main/java/io/github/mortuusars/exposure/world/item/crafting/recipe/PhotographAgingRecipe.java:24`。

## 挂墙、旋转、点亮与相册展陈

专用照片框用挂饰实体存物品、朝向、大小、四档旋转和发光状态，荧光墨囊可令其发光；原版展示框另有可配置的照片渲染入口。相册使用打开，放进讲台走原版放书入口；未签名页由菜单更新照片及注释，签名转换成独立的签名内容组件。做展览扩展时同时检验墙面支撑、翻页、签名锁定及远端客户端按 ID 取图。见 `common/src/main/java/io/github/mortuusars/exposure/world/entity/PhotographFrameEntity.java:323`、`common/src/main/java/io/github/mortuusars/exposure/event/ClientEvents.java:54`、`common/src/main/java/io/github/mortuusars/exposure/world/item/AlbumItem.java:72`、`common/src/main/java/io/github/mortuusars/exposure/world/item/AlbumItem.java:113`。

## 配置、数据包、资源包和管理员命令

数据包能新增镜头、滤镜和调色板；滤镜按栈谓词选首个命中项，示例给出蜘蛛眼滤镜及配套资源包。添加滤镜须同时核对可装入的物品标签与资源位置，避免宽谓词抢占。管理员权限等级 2 的 `/exposure` 集中提供加载、采集、导出、显示、调色板及调试分支，普通玩家需通过相机和冲印台等玩法入口操作。建议用不同命名空间的镜头与滤镜测重载、缺资源以及兼容匹配。见 `common/src/main/java/io/github/mortuusars/exposure/data/Filters.java:11`、`example_datapack/data/example/exposure/filter/spider.json:1`、`common/src/main/java/io/github/mortuusars/exposure/commands/ExposureCommand.java:9`。

## 相机几何、贴图、姿势与投影器动画

相机贴图 `32×32`，可见像素常见暗灰棕 `#252220`；金版同尺寸，常见深金棕 `#753D1A`；冲印台侧面 `16×16`，常见炭灰 `#201F23` 和棕色 `#392418`。相机机身盒 `[5,0,4]` 至 `[11,6,12]`，北面 UV `[3,0,6,3]` 转 180°；镜头是独立盒，玻璃取单面 UV `[14,0.5,15,1.5]`、`tintindex: 1`。角色动作以 partial tick 采样、三次缓出并折返，区别于贴图动画：投影器 `16×48` 为三格，深绿色 `#1E4835` 常见，每格 6 tick、无插值，序列让静止格停留并间歇闪烁。新模型应保留镜面染色槽与配件组合测试；未核到独立骨骼动画资产。见 `common/src/main/resources/assets/exposure/models/item/camera.json:8`、`common/src/main/java/io/github/mortuusars/exposure/client/animation/CameraPoses.java:109`、`common/src/main/resources/assets/exposure/textures/item/interplanar_projector_active.png.mcmeta:2`。

## 两端兼容哪些附属模组

JEI 提供冲印、堆叠等分类及配方扩展，Jade 给冲印台和专用框提供提示；Real Camera 接入由模组检测启用，源码另有 Shoulder Surfing 与 Easy Anvils 的兼容路径。Create 要分加载器：NeoForge 有部署器假玩家判断和序列装配配方；Fabric 对应 `CreateFilmDeveloping` 主要是注释代码，相关功能在 Fabric 上需另行验证。新增兼容应保持无附属依赖也能加载，再按加载器分别确认。见 `common/src/main/java/io/github/mortuusars/exposure/integration/jei/ExposureJeiPlugin.java:46`、`common/src/main/java/io/github/mortuusars/exposure/integration/jade/ExposureJadePlugin.java:21`、`neoforge/src/main/java/io/github/mortuusars/exposure/neoforge/integration/CreateIntegration.java:7`、`fabric/src/main/java/io/github/mortuusars/exposure/fabric/integration/create/CreateFilmDeveloping.java:22`。

## 原创玩法测试：双人摄影馆

建议用两人模拟「展品档案」：甲架机接红石、乙在侧面调整灯光；拍普通帧和三色帧后，双方分别在冲印台选帧、签名相册并挂出展品。对照长按红石、短脉冲、执行者断线、重进世界、换资源包与缺源图；判据分别是帧是否写入、曝光 ID 是否可取、取景是否复原、照片能否跨会话显示。此方案尚未运行。测试观察点：`common/src/main/java/io/github/mortuusars/exposure/world/entity/CameraStandRedstoneControl.java:20`、`common/src/main/java/io/github/mortuusars/exposure/world/level/storage/ExposureRepository.java:64`。

## 未读与未实测范围

未逐一核对所有语言、音效、着色器、配方变体、进度谓词和 Mixin 注入目标，也未实测独服、第三方模组组合、图像导出或显卡捕获差异；两套加载器以入口和对应资源为佐证，例如 `fabric/src/main/resources/fabric.mod.json:17`、`neoforge/src/main/resources/META-INF/neoforge.mods.toml:8`。无本地 26.4 对照证据；模型、纹理及第三方素材的单独许可未审，不宜直接搬用。
