# 沉浸式传送门（Immersive Portals）

## 版本、入口和阅读范围

本手册以 Java 版 Minecraft **1.21.1、Fabric、模组 6.0.6** 为基线，标签 `v6.0.6-mc1.21.1`，提交 `c655bc80405574c679f9e91cb6290c9a5edcfee9`。构建钉住 Yarn `1.21.1+build.3`、Loader `0.16.2`、Fabric API `0.109.0+1.21.1`，模组元数据另列出 1.21 与 DimLib 依赖。清单同项目只有这份归档。README 另外链接 Forge 仓库，未将它纳入下文，也没有本地 26.4 发行证据。`gradle.properties:25` `src/main/resources/fabric.mod.json:46` `README.md:11`

索引有 492 个代码文件、5 份 Mixin 配置、4 个模型、2 个方块状态、12 张纹理、2 个数据条目。核心包以门实体、渲染、传送、区块跟踪和网络为主，外围包注册道具、地形生成器、群系源和创造标签页，`q_misc_util` 提供维度 ID 与 RPC 等工具。Fabric 为三部分分别接入 common 和 client 入口，另有独立服务器及 Mod Menu 入口。`src/main/resources/fabric.mod.json:21` `src/main/java/qouteall/imm_ptl/core/platform_specific/IPModEntry.java:14` `src/main/java/qouteall/imm_ptl/peripheral/platform_specific/PeripheralModEntry.java:12`

## 黑曜石框怎样连到下界？

在黑曜石框点火，火蔓延到框也可触发。普通与自适应模式分派给不同的门框匹配逻辑，主世界到下界的坐标比例为 8∶1。服务器申请临时区块加载器，等待目标区块就绪后异步搜框，必要时进入新框生成分支，完成后撤销加载器。占位方块记录门面轴并检查邻接变化。启用潜行点原版门选项时，合适框内潜行点火可留走原版流程。扩展门框谓词时，一起验证目标落点、区块加载收尾和拆框。`src/main/java/qouteall/imm_ptl/peripheral/portal_generation/IntrinsicPortalGeneration.java:71` `src/main/java/qouteall/imm_ptl/peripheral/portal_generation/IntrinsicPortalGeneration.java:107` `src/main/java/qouteall/imm_ptl/core/portal/nether_portal/NetherPortalGeneration.java:173` `src/main/java/qouteall/imm_ptl/core/portal/PortalPlaceholderBlock.java:93`

## 末地门有哪些视图？

末影之眼补齐门框后触发服务器生成。普通模式目标为末地 `(0,120,0)`，黑曜石平台模式指向末地出生点上方，另有缩小末地景观及旋转版本。缩小视图使用外向盒形、融合视图，关闭穿门交互、跨门碰撞与传送改体型。缺少末地维度即返回。扩展末地入口时要分别测试景观与实际通行，尤其是落点和平台。`src/main/java/qouteall/imm_ptl/peripheral/mixin/common/end_portal/MixinEnderEyeItem_CVB.java:77` `src/main/java/qouteall/imm_ptl/core/portal/EndPortalEntity.java:59` `src/main/java/qouteall/imm_ptl/core/portal/EndPortalEntity.java:155`

## 怎样做玻璃镜和同维度门？

启用镜面创建后，用打火石点击玻璃、玻璃板或对应染色变体的外露面。服务端沿点击面找连续玻璃区域，玻璃板顶底面或找不到有效区域时无法成镜。镜面的结构数据随镜实体保存，可破坏版本继续检查玻璃。用传送门辅助方块围两个空框后点火，可在同维度配对。辅助框可进入新框生成分支，配对后会移除各框一个方块并生成四个绑定门实体。建议分别测试拆玻璃和拆辅助框，两者的生命周期不同。`src/main/java/qouteall/imm_ptl/peripheral/mixin/common/nether_portal/MixinFlintAndSteelItem_CVB.java:40` `src/main/java/qouteall/imm_ptl/core/portal/BreakableMirror.java:143` `src/main/java/qouteall/imm_ptl/peripheral/portal_generation/IntrinsicPortalGeneration.java:48` `src/main/java/qouteall/imm_ptl/peripheral/portal_generation/PortalHelperForm.java:48`

## 怎样用魔杖创建、拖动和复制门？

创造标签页有三种预设模式。潜行右键循环切换，拖动会话中禁止切换，潜行左键打开设置。建门时对两端各选左下、右下、左上三个点。客户端保存预览状态，魔杖模式随物品组件保存，服务端核验权限、边长及两面宽高比，再生成门。拖动和复制另走会话与剪贴板路径。扩展选点工具时应在服务端复查输入，可用过小、比例不符和同平面重叠作为回归样例。`src/main/java/qouteall/imm_ptl/peripheral/wand/PortalWandItem.java:148` `src/main/java/qouteall/imm_ptl/peripheral/wand/PortalWandItem.java:181` `src/main/java/qouteall/imm_ptl/peripheral/wand/PortalWandInteraction.java:56` `src/main/java/qouteall/imm_ptl/peripheral/wand/PortalWandInteraction.java:120`

## 命令怎样改形状、补门和缩放景观？

以 `/portal` 编辑，可用 `complete_bi_way_portal` 补反向门，或用 `complete_bi_faced_portal` 补同位置的背面。`make_portal_round` 生成圆形轮廓，`shape sculpt` 雕刻门面，`create_scaled_box_view` 布置缩放景观。命令棒右键由服务端读取物品组件中的命令，经权限检查后以等级 2 执行。扩展命令应按目标范围复用现有权限检查，并验证改门时相邻门是否随绑定关系更新。`src/main/java/qouteall/imm_ptl/core/commands/PortalCommand.java:149` `src/main/java/qouteall/imm_ptl/core/commands/PortalCommand.java:530` `src/main/java/qouteall/imm_ptl/core/commands/PortalCommand.java:720` `src/main/java/qouteall/imm_ptl/core/commands/PortalCommand.java:981` `src/main/java/qouteall/imm_ptl/core/commands/PortalCommand.java:1494` `src/main/java/qouteall/imm_ptl/peripheral/CommandStickItem.java:115`

## 数据包怎样声明生成规则？

服务器启动及数据包重载时读当前和旧版注册表，按方块上使用物品、抛出物品、原版跨维度移动建触发索引。规则声明来源和目的维度、坐标比、是否反向、门框形式、触发器和后置命令。物品使用分支排到服务端任务队列，表单执行成功后按条件扣除物品。无匹配或生成失败时会继续尝试候选规则。新数据包可把试验门框、触发物和消耗策略分开测试。`src/main/java/qouteall/imm_ptl/core/portal/custom_portal_gen/CustomPortalGeneration.java:65` `src/main/java/qouteall/imm_ptl/core/portal/custom_portal_gen/CustomPortalGenManager.java:53` `src/main/java/qouteall/imm_ptl/core/portal/custom_portal_gen/CustomPortalGenManager.java:145`

## 门实体保存什么，一组门怎样联动？

门保存两个空间的坐标、门面轴、尺寸、形状、转向和缩放等状态。点经原点偏移、方向和比例变换后落到目标空间。矩形、特殊平面和盒形走形状序列化分派，未知形状读取时退回矩形。反向、背面及并列门可绑定，联动整理由 `PortalExtension` 完成。新增几何时应一起定义视图网格、射线命中、碰撞和存档往返预期。`src/main/java/qouteall/imm_ptl/core/portal/Portal.java:233` `src/main/java/qouteall/imm_ptl/core/portal/Portal.java:366` `src/main/java/qouteall/imm_ptl/core/portal/Portal.java:464` `src/main/java/qouteall/imm_ptl/core/portal/PortalExtension.java:325`

## 怎样把地图边缘接回去，或连接维度上下边界？

管理员用 `/portal global create_inward_wrapping` 或 `create_outward_wrapping` 为矩形区域建向内或向外的环绕门，四个侧面分别有门。`connect_floor`、`connect_ceil` 建竖向连接。全局门存入来源世界的 `GlobalPortalStorage` 并同步给客户端。扩展地图时应把同一区域四边当一组管理，核对角落重叠、重登与删除后的状态。`src/main/java/qouteall/imm_ptl/core/commands/PortalCommand.java:162` `src/main/java/qouteall/imm_ptl/core/commands/PortalCommand.java:249` `src/main/java/qouteall/imm_ptl/core/portal/global_portals/WorldWrappingPortal.java:232` `src/main/java/qouteall/imm_ptl/core/portal/global_portals/GlobalPortalStorage.java:94` `src/main/java/qouteall/imm_ptl/core/portal/global_portals/GlobalPortalStorage.java:135`

## 怎样搭维度堆叠并加入空岛？

从维度堆叠界面排序、编辑相邻维度，可选闭环与重力变换，保存的预设可供下次载入。服务端为相邻层建立全局竖向门，记录基岩替换配置。维度缺失、上下面连接冲突或首次应用条件不满足时会失败。候选包括空岛、明亮空岛、混沌与虚空。堆叠预更新按所选层通过 DimLib 加载对应维度。扩展可从候选收集事件和预更新事件接入，再验证旧存档的层次与基岩边界。`src/main/java/qouteall/imm_ptl/peripheral/dim_stack/DimStackGuiController.java:166` `src/main/java/qouteall/imm_ptl/peripheral/dim_stack/DimStackInfo.java:108` `src/main/java/qouteall/imm_ptl/peripheral/alternate_dimension/AlternateDimensions.java:110`

## 门怎样旋转、往复和暂停？

`/portal animation pause`、`resume` 对绑定的一组门生效。门 NBT 保存两侧驱动、参考状态及暂停快照。普通动画逐阶段按 tick 时长和缓动采样，旋转按起止游戏时间与每 tick 角度计算，渲染帧含 partial tick。旋转末地景观绕 Y 轴每 tick 转 0.5°，另用普通阶段驱动振幅 0.3 格、周期 100 tick 的纵向往复。独立 `OscillationAnimation` 尚未接入且方法未实现。默认状态插值另有 10 tick 正弦缓动。设计移动门可验证暂停、存档读回和移动穿门。`src/main/java/qouteall/imm_ptl/core/commands/PortalAnimationCommand.java:58` `src/main/java/qouteall/imm_ptl/core/portal/animation/PortalAnimation.java:136` `src/main/java/qouteall/imm_ptl/core/portal/animation/NormalAnimation.java:318` `src/main/java/qouteall/imm_ptl/core/portal/animation/RotationAnimation.java:78` `src/main/java/qouteall/imm_ptl/core/portal/animation/DefaultPortalAnimation.java:32` `src/main/java/qouteall/imm_ptl/core/portal/animation/OscillationAnimation.java:23` `src/main/java/qouteall/imm_ptl/core/portal/EndPortalEntity.java:172`

## 玩家和普通实体穿门时发生什么？

客户端检查眼点路径与门面，分别处理静态和运动中的门，命中多个时取最近。跨维度时切到预载世界并更新眼点、包围盒、视角和速度，再发送来源维度、穿越前眼点及门 UUID。服务端核对状态并处理失败回正，骑乘路径有单独分支。普通实体由服务端传送。门可改变实体速度和体型，重力由兼容接口处理。扩展时应分别验证玩家、坐骑、普通实体和连续穿两道门。`src/main/java/qouteall/imm_ptl/core/teleportation/ClientTeleportationManager.java:225` `src/main/java/qouteall/imm_ptl/core/teleportation/ClientTeleportationManager.java:347` `src/main/java/qouteall/imm_ptl/core/teleportation/ServerTeleportationManager.java:160` `src/main/java/qouteall/imm_ptl/core/teleportation/ServerTeleportationManager.java:507` `src/main/java/qouteall/imm_ptl/core/ScaleUtils.java:48`

## 门两侧怎样算碰撞？

实体贴门移动时，碰撞处理先算本侧，再变换移动向量、位置和包围盒，检查另一侧。门面裁剪用于过滤碰撞形状，跨门碰撞可按门关闭，递归到五层、目标箱过大或目标区块未加载时有退让分支。实体碰撞上下文只在运行时维护。可用门紧贴墙、不同缩放倍率和目标区块未加载测试穿模或卡住边界。`src/main/java/qouteall/imm_ptl/core/collision/PortalCollisionHandler.java:92` `src/main/java/qouteall/imm_ptl/core/collision/PortalCollisionHandler.java:149` `src/main/java/qouteall/imm_ptl/core/collision/CollisionHelper.java:148`

## 隔门能操作方块、听见声音吗？

对可交互的门瞄准时，客户端穿门射线寻找方块，服务端按目标维度和实体可达条件处理挖掘、放置或使用包。魔杖有专门的禁用条件。远端客户端世界产生声音时，从能通往玩家维度的候选门中按距离选出口，把声源放在变换后的出口并按源到门距离衰减。扩展可独立给门划分交互和声学规则，分别验权限与听感。跨门红石归档只见空接口，未见可用玩法。`src/main/java/qouteall/imm_ptl/core/block_manipulation/BlockManipulationClient.java:64` `src/main/java/qouteall/imm_ptl/core/block_manipulation/BlockManipulationServer.java:141` `src/main/java/qouteall/imm_ptl/core/teleportation/CrossPortalSound.java:48` `src/main/java/qouteall/imm_ptl/core/redstone/CrossPortalRedstoneMediumBlockEntity.java:5`

## 远端地形和实体怎样送到客户端？

服务端根据玩家、近门与目标区计算加载范围，缩放门、全局门和间接可见门有各自的预算。跟踪器按维度管理票据，常规更新间隔为 13 tick，区块跟踪和发送之后再同步实体。客户端按维度 ID 重定向包并建立次级 `ClientLevel`，也会清理失效维度的渲染资源。握手检查模组版本，默认可拒绝缺失模组的客户端。扩展加载需求时应限制半径并成对撤销加载器。`src/main/java/qouteall/imm_ptl/core/chunk_loading/ChunkVisibility.java:99` `src/main/java/qouteall/imm_ptl/core/chunk_loading/ImmPtlChunkTracking.java:41` `src/main/java/qouteall/imm_ptl/core/network/PacketRedirectionClient.java:45` `src/main/java/qouteall/imm_ptl/core/ClientWorldLoader.java:308` `src/main/java/qouteall/imm_ptl/core/network/ImmPtlNetworkConfig.java:176`

## 为什么门里能再看到一扇门？

客户端以门形网格做模板区域，使用变换后的相机进入目标世界渲染，结束后恢复视口和深度状态。递归层上限与可见性查询限制开销，前裁剪隐藏错误侧的物体，跨门实体渲染跟踪正在碰门的实体并绘制投影。客户端也初始化帧缓冲渲染器供对应模式选择。做套门画廊时可验证镜门组合、遮挡查询和退出后的渲染状态。`src/main/java/qouteall/imm_ptl/core/IPModMainClient.java:71` `src/main/java/qouteall/imm_ptl/core/render/renderer/RendererUsingStencil.java:72` `src/main/java/qouteall/imm_ptl/core/render/renderer/PortalRenderer.java:199` `src/main/java/qouteall/imm_ptl/core/render/FrontClipping.java:66` `src/main/java/qouteall/imm_ptl/core/render/CrossPortalEntityRenderer.java:41`

## 纹理、几何和 UV 从哪里来？

实测辅助框是 16×16 深灰，以 `#333333` 为最多的像素，立方柱父模型的端面和侧面共用同一贴图，模型继承父级几何和 UV，手持方块继承该方块模型。魔杖、命令棒都是 16×16 单层手持贴图，非透明区域分别以紫 `#9260CF` 配深棕 `#281E0B`、深棕配 `#493615` 为主。维度缩略图为 200×200，空岛及虚空浅蓝 `#B2D1FF`，主世界浅蓝 `#B5CFFF`，下界深红 `#2B0707`，末地深紫近黑。门体运行时提交位置和颜色三角形，使用门区域着色器采景，归档未见门体 UV 模型或逐帧贴图动画。自制素材应沿实际父模型的 UV 对位。`src/main/resources/assets/immersive_portals/models/block/portal_helper.json:2` `src/main/resources/assets/immersive_portals/models/item/portal_wand.json:2` `src/main/resources/assets/immersive_portals/models/item/command_stick.json:2` `src/main/java/qouteall/imm_ptl/core/render/ViewAreaRenderer.java:120`

## 附属模组怎样接入，哪些版本要锁定？

服务端可通过 `PortalAPI` 设门变换、生成反向门、增删全局门及玩家加载器，撤销加载器要保留原对象引用。客户端 GUI 示例把 `WorldRenderInfo` 与帧缓冲提交到下一帧。配置桥接渲染模式、递归限制、生成策略和权限，改配时会夹限部分数值。此归档有 Iris、Sodium 和 Flywheel 适配路径，元数据针对 Iris 1.8.0、Sodium 0.6.0 锁定选择，并声明与 OptiFabric、Canvas 等冲突。附属发布应按锁定组合核验独立服务器和渲染端。`src/main/java/qouteall/imm_ptl/core/api/PortalAPI.java:63` `src/main/java/qouteall/imm_ptl/core/api/PortalAPI.java:108` `src/main/java/qouteall/imm_ptl/core/api/example/ExampleGuiPortalRendering.java:183` `src/main/java/qouteall/imm_ptl/core/platform_specific/IPConfig.java:157` `src/main/java/qouteall/imm_ptl/core/compat/IPFlywheelCompat.java:13` `src/main/resources/fabric.mod.json:52`

## 原创玩法试验和未读范围

建议构思一座「折叠观测站」，窗户是可旋转的缩放门，展台以 GUI 预览远端景观，地图边缘用全局门闭合。先用双人验证门可见、无加载画面地通行、听声出口正确，再测试退出重登、拆框、存档恢复、切换着色器及撤销加载器后的区块回落。这里是建议用例。静态取证未逐一读完 Mixin 注入与可选兼容分支，未穷尽图形驱动差异、混沌地形公式、发行资源权利或 Forge 对应实现，也未运行客户端或服务端。`src/main/java/qouteall/imm_ptl/core/api/PortalAPI.java:122` `src/main/java/qouteall/imm_ptl/core/api/example/ExampleGuiPortalRendering.java:183` `README.md:9`
