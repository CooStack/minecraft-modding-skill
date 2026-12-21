# 社区模组设计案例 · 1.21.1

每个模组选取一个机制，按所列提交分析源码和资源。“原创变体”是设计提案，“待验场景”列出测试条件与预期结果。复用资源前须另核许可。

## Create / 机械动力

Create 6.0.10（NeoForge）传送带冲压：铁锭自动压板，省去逐件捡放；忙时无关材料也可能被暂扣。

**实现**：入带零速放行，非零运行中先扣留，空闲才模拟查方，不查下游容量。扣留期间失速或停机会解锁物品；物品是否移出、冲压周期是否取消需分别检查。进度 120 复查，失配放行，命中就地转换，非批量多件只处理一件。另看剪贴板：右键复制设置，左键按键名和点击面粘贴，客户端模拟、服务端执行，部分成功也可提示成功。

**扩展边界**：用独立坯料注册 pressing 配方；序列装配优先，勿让通用配方误吃中间件。资产保留权利，应另绘。剪贴板接入推论：行为或方块实体实现 ClipboardCloneable 时隔离键名，模拟读取不得改机，逐项拒绝不兼容值，不依赖整体回滚。

**纹理**：压头 16×16，主灰 #383838、#4A4A4A，以明暗区分金属面。

**模型**：独立 Head 从 [3,0,3] 至 [13,4,13]，侧面 UV [1,0,11,4]，上下 [1,5,11,15] 旋转 180°。

**动画与反馈**：进入 BELT 后按转速推进 240 个进度单位，所需 tick 数随转速变化。跨过 120 时钳回触底点；压头立方曲线下压至 19/16 格，160 后线性回升。

**原创变体**：做两道压纹工位：首压得到带方向标记的坯料，转向后再压成防滑板，错向送回返工线。

**待验场景**：关闭批量，投两件：首击只转一件；让同一坯料错向后再正确送入，最终只得一块成品。

依据 `ac0c444d9828`：[iron_ingot.json](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/generated/resources/data/create/recipe/pressing/iron_ingot.json#L1>)、[BeltPressingCallbacks.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/press/BeltPressingCallbacks.java#L22>)、[MechanicalPressBlockEntity.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/press/MechanicalPressBlockEntity.java#L149>)、[PressingBehaviour.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/press/PressingBehaviour.java#L33>)、[BeltInventory.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/belt/transport/BeltInventory.java#L119>)、[ClipboardValueSettingsHandler.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/equipment/clipboard/ClipboardValueSettingsHandler.java#L111>)、[ClipboardCloneable.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/equipment/clipboard/ClipboardCloneable.java#L10>)、[ClipboardBlockEntity.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/equipment/clipboard/ClipboardBlockEntity.java#L40>)、[MechanicalPressRenderer.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/kinetics/press/MechanicalPressRenderer.java#L29>)、[AllPartialModels.java](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/AllPartialModels.java#L46>)、[head.json](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/resources/assets/create/models/block/mechanical_press/head.json#L3>)、[mechanical_press_head.png](<https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/resources/assets/create/textures/block/mechanical_press_head.png>)

## Applied Energistics 2 / 应用能源 2

AE2 19.2.20（NeoForge）压印器：用逻辑模板反复制金锭印刷电路，避免把模板当耗材。

**实现**：内部结果槽 1 模拟可全收才取电推进，先试本地、不足改试网格；越过上限再模拟内槽。进入 smash 后不再取电，调度持续时第 8 次回调实插无余量才耗料，PRESS 先扣上下料再扣中料，其他仅扣中料；第 16 次复位。邻仓满只影响可选自动导出。另看熵操纵器：方块使用分支要求电量严格大于 1600，冷热配方命中扣 1600，优先方块、其次流体，否则清空；加热还可尝试原地熔炼。

**扩展边界**：新增 ae2:inscriber 配方，按模具是否复用区分 INSCRIBE 与 PRESS；错选后者会耗掉模具。贴图另绘。熵操纵器扩展推论：优先定义明确的熵配方；混合掉落中有不可熔项会拒绝原地熔炼，但还可能尝试邻位点火。

**纹理**：外壳 64×64，蓝灰 #413F54 配灰白 #DEDFE3；内板另用 16×16 深灰 #1D1E20。

**模型**：外壳顶板 [0,12,0] 至 [16,16,16]，北面 UV [0,4,4,5]；活动压板由渲染器另绘，上下对称。

**动画与反馈**：smash 上升沿记客户端时间；800 ms 一轮，前 400 ms 带过冲压合，后 400 ms 五次曲线回开。动画时钟不决定扣料。

**原创变体**：做可重复使用的线路版模，先印空白板，再用消耗型夹层封装；两阶段让玩家选择集中制板或就地组装。

**待验场景**：仅堵邻仓，内槽可收时应能压印；再堵内部结果槽，确认不扣料。疏通后得一张板、模具保留，封装时夹层才消耗。

依据 `ef54477d756d`：[logic_processor_print.json](<https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/ef54477d756dca07800904777b3b4b1f400f4bcb/src/generated/resources/data/ae2/recipe/inscriber/logic_processor_print.json#L1>)、[InscriberBlockEntity.java](<https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/blockentity/misc/InscriberBlockEntity.java#L178>)、[EntropyManipulatorItem.java](<https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/items/tools/powered/EntropyManipulatorItem.java#L73>)、[InscriberTESR.java](<https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/java/appeng/client/render/tesr/InscriberTESR.java#L57>)、[inscriber.json](<https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/resources/assets/ae2/models/block/inscriber.json#L3>)、[inscriber.png](<https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/resources/assets/ae2/textures/block/inscriber.png>)、[inscriber_inside.png](<https://github.com/AppliedEnergistics/Applied-Energistics-2/blob/ef54477d756dca07800904777b3b4b1f400f4bcb/src/main/resources/assets/ae2/textures/block/inscriber_inside.png>)

## Mekanism / 通用机械

Mekanism Generators 10.7.19.85（NeoForge）风机选址：用塔高和天空可见性解释同型机器的产能差。

**实现**：setLevel 遇 NO_WIND 强制停机。服务端每秒查基座上四格是否无流体且见天，按配置和世界边界限高后线性算倍率，更新 active；逐 tick 还须可运行且储能有缺口才写入。另看主模块纸箱搬运：空箱非潜行时检查黑名单、权限和访问权，再保存方块状态与实体数据、抑制掉落替换。潜行拆箱时邻接修正为空气则保留原箱；恢复成功分支才掉空箱。

**扩展边界**：附属先检测 Generators 模块，再做选址仪。分别提示遮挡、禁风与储满；叶片角度按客户端动画更新，入网电量看服务端实际传输量。纸箱接入推论：写入和恢复 BLOCK_DATA 均需找到对应方块实体。拆箱返回成功后，还要核对恢复的实体和库存内容。

**纹理**：render 目录下 128×128 图集，近白 #F1F1F1 与炭灰 #424244 形成轮廓对比。

**模型**：方块模型继承 nothing，实体用 Java 模型。叶片 1A 为 2×32×1，UV 起点 (20,32)，枢轴 (0,−48,−5.99)。

**动画与反馈**：活动时客户端每 tick 角度加 32°×（基座 Y+4−最低建造高度）/建造高度跨度，再按 partialTick 补间；停机保留原角。

**原创变体**：做可回收测风旗，在两个候选高度同步显示预计增益和遮挡原因，帮玩家权衡塔高与布线成本。

**待验场景**：选正常维度、配置线性区间内两处高度，无遮挡时高处预估更大；遮住高处天空，下一次重算应归零，移除后恢复。

依据 `a00109e4856f`：[ItemBlockCardboardBox.java](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/item/block/ItemBlockCardboardBox.java#L52>)、[BlockCardboardBox.java](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/block/BlockCardboardBox.java#L40>)、[BlockData.java](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/attachments/BlockData.java#L53>)、[TileEntityWindGenerator.java](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/generators/java/mekanism/generators/common/tile/TileEntityWindGenerator.java#L30>)、[RenderWindGenerator.java](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/generators/java/mekanism/generators/client/render/RenderWindGenerator.java#L28>)、[ModelWindGenerator.java](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/generators/java/mekanism/generators/client/model/ModelWindGenerator.java#L23>)、[wind_generator.json](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/generators/resources/assets/mekanismgenerators/models/block/wind_generator.json#L1>)、[wind_generator.png](<https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/generators/resources/assets/mekanismgenerators/render/wind_generator.png>)

## Tech Reborn / 科技复兴

Tech Reborn 5.11.19（Fabric）提取机：缺电能续作，出料拥堵时不白扣原料。

**实现**：提取机绑定 0 入、1 出、2 供电。红石允许加工时基类调用 RecipeCrafter.updateEntity；服务端选方先查容量，逐次扣足电才推进，中途堵塞仍可耗电至到期。另次更新复查输入、空间及 onCraft，无须再供电；堵塞或钩子拒绝保留到期状态，通过则调用 fitStack 再耗料。库存标脏且检测缺料才重置。

**扩展边界**：沿 techreborn:extractor 注册单产物配方；仅一个输出槽，增加副产物前须扩槽并复查索引。结算时检查 fitStack 和耗料结果。

**纹理**：待机正面 16×16，暗灰 #121212；运行条带 16×96，六帧沿用蓝灰 #ADBDC3，并有红色 #BD1010。

**模型**：继承 minecraft:block/orientable，按朝向绕 Y 转 0/90/180/270°；子模型只指定顶、正、侧纹理，未自定义几何和 UV，父模型坐标未核。

**动画与反馈**：active=true 选运行模型，图集每帧 3 tick，插值播放 0→1→2→3→4→5→4→3→2→1，每 30 tick 循环一次。单次加工耗时另查配方和服务端进度。

**原创变体**：做花瓣萃色：每批只出一份浓缩染料，将不同颜色分线，利用输出堵塞让上游暂停。

**待验场景**：一批花瓣中途断电应暂停；恢复后堵输出，恰好用完余电到期，再清空输出，验证零余电也只结算一份、原料只扣一次。

依据 `2a5cd9573e0e`：[ModRecipes.java](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/java/techreborn/init/ModRecipes.java#L49>)、[ExtractorBlockEntity.java](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/java/techreborn/blockentity/machine/tier1/ExtractorBlockEntity.java#L41>)、[GenericMachineBlockEntity.java](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/java/techreborn/blockentity/machine/GenericMachineBlockEntity.java#L84>)、[MachineBaseBlockEntity.java](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/RebornCore/src/main/java/reborncore/common/blockentity/MachineBaseBlockEntity.java#L172>)、[RecipeCrafter.java](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/RebornCore/src/main/java/reborncore/common/recipes/RecipeCrafter.java#L132>)、[ItemUtils.java](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/RebornCore/src/main/java/reborncore/common/util/ItemUtils.java#L51>)、[BlockMachineBase.java](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/RebornCore/src/main/java/reborncore/common/blocks/BlockMachineBase.java#L95>)、[extractor.json](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/resources/assets/techreborn/blockstates/extractor.json#L1>)、[extractor_on.json](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/resources/assets/techreborn/models/block/machines/tier1_machines/extractor_on.json#L1>)、[extractor_front_off.png](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/resources/assets/techreborn/textures/block/machines/tier1_machines/extractor_front_off.png>)、[extractor_front_on.png](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/resources/assets/techreborn/textures/block/machines/tier1_machines/extractor_front_on.png>)、[extractor_front_on.png.mcmeta](<https://github.com/TechReborn/TechReborn/blob/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/src/main/resources/assets/techreborn/textures/block/machines/tier1_machines/extractor_front_on.png.mcmeta#L1>)

## AnvilCraft / 铁砧工艺

电加热器：用红石停热，免去流水线反复拆装热源的麻烦。

**实现**：服务端邻居更新写 powered；每刻 flushState 在无网或停网时置 overload。红石开启时需求从16降为0并移除热源，否则登记；热源定义另要求未过载，仅指向正上方。

**扩展边界**：附属可参照 HeaterInfo.blockState 注册独立热源，再检查过载状态与供热方向。版本目录为 1.21.1，但元数据模板引用的区间不含该版，兼容性待核。

**纹理**：亮态顶图16×32，以深红褐 #7F3217 衬托浅金 #F4C983。

**模型**：加热板从[1,12.8,1]到[15,14.8,15]，上表面 UV [1,1,15,15]；亮态继承几何并替换顶面材质。

**动画与反馈**：仅 powered、overload 均为假才显示亮态；顶面两帧各20 tick，插值循环。

**原创变体**：做一只退火盘，连续受热后必须主动断热一次才能出料；过载不算主动断热。

**待验场景**：待验：分别对两只蓄热完成的盘拉杆、断网；两者均熄灭，仅拉杆盘出一件，保持信号不重复。

依据 `fec2f2000b82`：[libs.versions.toml](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/gradle/libs.versions.toml#L2>)、[gradle.properties](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/gradle.properties#L20>)、[neoforge.mods.toml](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/resources/META-INF/neoforge.mods.toml#L69>)、[HeaterBlock.java](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/java/dev/dubhe/anvilcraft/block/HeaterBlock.java#L66>)、[IPowerComponent.java](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/java/dev/dubhe/anvilcraft/api/power/IPowerComponent.java#L78>)、[HeaterBlockEntity.java](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/java/dev/dubhe/anvilcraft/block/entity/HeaterBlockEntity.java#L21>)、[HeaterManager.java](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/java/dev/dubhe/anvilcraft/api/heat/HeaterManager.java#L58>)、[ModHeaterInfos.java](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/java/dev/dubhe/anvilcraft/init/ModHeaterInfos.java#L52>)、[heater.json](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/resources/assets/anvilcraft/blockstates/heater.json#L2>)、[heater.json](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/resources/assets/anvilcraft/models/block/heater.json#L38>)、[heater_lit.json](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/resources/assets/anvilcraft/models/block/heater_lit.json#L3>)、[heater_top_lit.png](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/resources/assets/anvilcraft/textures/block/heater_top_lit.png>)、[heater_top_lit.png.mcmeta](<https://github.com/Anvil-Dev/AnvilCraft/blob/fec2f2000b826b5d53a68440addee3460994ba79/src/main/resources/assets/anvilcraft/textures/block/heater_top_lit.png.mcmeta#L2>)

## PolyFactory

蒸汽机：三槽自动续燃，以渐进升速缓解逐次手摇供动力的负担。

**实现**：仅中心块计时。依次查三槽，扣一件并储存燃值×10后返回；容器放不下则掉落。后续每燃烧刻 state 加0.005至1，断料每刻减0.02至0；向网络提供30×state、110×state。

**扩展边界**：断料后炉面随 LIT 切换，转轴仍会滑行；附属可接旋转网络读取实际轴速。

**纹理**：亮态正面32×64，深灰 #383737 机壳间用橙色 #ED5D0A 标记炉火。

**模型**：机身从[-8,0,0]到[24,24,16]，北面 UV [0,0,16,12]；亮态只换0号槽。

**动画与反馈**：LIT 切换炉面，两帧各10 tick并插值；另每3 tick读取上方轴角，双连杆反向位移，轴变脏时启动插值。

**原创变体**：设计余速分拣器，熄火后借滑行将最后一件送入回收箱，每次停机只触发一次。

**待验场景**：待验：单机带轻载，满速后断料，回收口预放两件；熄火至停轴间只送一件，静止时不再送。

依据 `75db0d9d7636`：[gradle.properties](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/gradle.properties#L7>)、[SteamEngineBlockEntity.java](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/java/eu/pb4/polyfactory/block/mechanical/source/SteamEngineBlockEntity.java#L46>)、[SteamEngineBlock.java](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/java/eu/pb4/polyfactory/block/mechanical/source/SteamEngineBlock.java#L101>)、[SteamEngineBlock.java](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/java/eu/pb4/polyfactory/block/mechanical/source/SteamEngineBlock.java#L132>)、[SteamEngineBlock.java](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/java/eu/pb4/polyfactory/block/mechanical/source/SteamEngineBlock.java#L177>)、[SteamEngineBlock.java](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/java/eu/pb4/polyfactory/block/mechanical/source/SteamEngineBlock.java#L227>)、[RotationAwareModel.java](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/java/eu/pb4/polyfactory/models/RotationAwareModel.java#L13>)、[RotationConstants.java](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/java/eu/pb4/polyfactory/block/mechanical/RotationConstants.java#L12>)、[steam_engine.json](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/resources/assets/polyfactory/models/block/steam_engine.json#L2>)、[steam_engine_lit.json](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/resources/assets/polyfactory/models/block/steam_engine_lit.json#L2>)、[front_lit.png](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/resources/assets/polyfactory/textures/block/steam_engine/front_lit.png>)、[front_lit.png.mcmeta](<https://github.com/Patbox/PolyFactory/blob/75db0d9d7636cf4e3aac977877e417ef91026bd6/src/main/resources/assets/polyfactory/textures/block/steam_engine/front_lit.png.mcmeta#L2>)

## Ender IO / 末影接口

斯特林发电机：用普通燃料补电，满电时避免再点一份燃料。

**实现**：燃料槽要求可熔炼燃烧且无容器残余。serverTick 先扣余燃，有所需电容才加能；允许工作、余燃已尽且未满电才按燃值×燃速×效率向下取整，扣一件并记录时长。

**扩展边界**：附属可按余燃和电量预测下一次投料。红石阻止续燃，炉面变暗后旧倒计时仍会递减。

**纹理**：活动正面32×64，近黑 #0E0E0E、灰绿 #3C4747 配少量橙红 #B5351D。

**模型**：继承原版 cube，不另写 UV；活动模型只替换北面，NeoForge 复合模型再叠加 I/O 层。

**动画与反馈**：每5 tick按 canAct 且余燃大于0更新 powered；活动正面按0、1各4 tick循环，animateTick 另发烟火并控制声音。

**原创变体**：加一只批次供料闸，预计可用储能空间容得下一整份燃料时才放行。

**待验场景**：待验：装电容，闸前放两份燃料；近满时不投，腾出一份空间后只投一件。燃烧中启用红石阻断，余燃仍减少。

依据 `4c482da69e76`：[libs.versions.toml](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/gradle/libs.versions.toml#L2>)、[StirlingGeneratorBlockEntity.java](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/main/java/com/enderio/enderio/content/machines/stirling_generator/StirlingGeneratorBlockEntity.java#L45>)、[StirlingGeneratorBlockEntity.java](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/main/java/com/enderio/enderio/content/machines/stirling_generator/StirlingGeneratorBlockEntity.java#L123>)、[MachineBlockEntity.java](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/main/java/com/enderio/enderio/foundation/block/entity/MachineBlockEntity.java#L127>)、[stirling_generator.json](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/generated/resources/assets/enderio/blockstates/stirling_generator.json#L3>)、[stirling_generator_active_combined.json](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/generated/resources/assets/enderio/models/block/stirling_generator_active_combined.json#L2>)、[stirling_generator.json](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/main/resources/assets/enderio/models/block/stirling_generator.json#L2>)、[stirling_generator_active.json](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/main/resources/assets/enderio/models/block/stirling_generator_active.json#L2>)、[stirling_generator_front_active.png](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/main/resources/assets/enderio/textures/block/stirling_generator_front_active.png>)、[stirling_generator_front_active.png.mcmeta](<https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio/src/main/resources/assets/enderio/textures/block/stirling_generator_front_active.png.mcmeta#L2>)

## Modern Industrialization / 现代工业化

蒸汽水泵：让池形决定供水量，玩家可通过布置水源提高单机产出。

**实现**：服务端输出余量不足1/8桶则暂停并保留进度，否则每刻尝试取1 EU。累计100后查同层八邻：正邻水源直接计数，对角须紧邻正邻水源；青铜每格产1/8桶，钢制翻倍，封顶剩余空间后归零进度。

**扩展边界**：附属可预览有效水源格，结算时须重查；仅有孤立对角水也会耗能空转。

**纹理**：活动正面16×64，每帧仅64个非透明像素，灰色 #666767 与 #272727 让底壳透出。

**模型**：青铜外壳上叠加整面四边形，局部坐标0至1，按面烘焙 UV；活动层深度为−2×Z_OFFSET。

**动画与反馈**：当刻取能成功才激活，状态变化即同步；方块实体渲染器叠加活动面，四帧各 2 tick。本轮产水量取决于结算时的有效水源与输出余量。

**原创变体**：设计可切换的节汽浮标：预计产量为零时停止进汽，水路恢复后续抽。

**待验场景**：待验：青铜泵开启浮标，关自动输出；仅东北水源时不耗汽，补北侧水源后累计100个有效刻应得1/4桶。

依据 `8f085cc9cef8`：[gradle.properties](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/gradle.properties#L12>)、[AbstractWaterPumpBlockEntity.java](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/main/java/aztech/modern_industrialization/machines/blockentities/AbstractWaterPumpBlockEntity.java#L50>)、[SteamWaterPumpBlockEntity.java](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/main/java/aztech/modern_industrialization/machines/blockentities/SteamWaterPumpBlockEntity.java#L41>)、[IsActiveComponent.java](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/main/java/aztech/modern_industrialization/machines/components/IsActiveComponent.java#L35>)、[bronze_water_pump.json](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/generated/resources/assets/modern_industrialization/blockstates/bronze_water_pump.json#L2>)、[bronze_water_pump.json](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/generated/resources/assets/modern_industrialization/models/block/bronze_water_pump.json#L2>)、[MachineBakedModel.java](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/client/java/aztech/modern_industrialization/client/machines/models/MachineBakedModel.java#L100>)、[MachineBlockEntityRenderer.java](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/client/java/aztech/modern_industrialization/client/machines/MachineBlockEntityRenderer.java#L90>)、[MachineBlockEntityRenderer.java](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/client/java/aztech/modern_industrialization/client/machines/MachineBlockEntityRenderer.java#L134>)、[ModelHelper.java](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/client/java/aztech/modern_industrialization/client/util/ModelHelper.java#L50>)、[overlay_front_active.png](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/main/resources/assets/modern_industrialization/textures/block/machines/water_pump/overlay_front_active.png>)、[overlay_front_active.png.mcmeta](<https://github.com/AztechMC/Modern-Industrialization/blob/8f085cc9cef82169047c06f5d67c17af0fb42d76/src/main/resources/assets/modern_industrialization/textures/block/machines/water_pump/overlay_front_active.png.mcmeta#L2>)

## Integrated Dynamics / 集成动力

机械榨干机：一次加工同时取得晶块和树脂，解决双产物生产线堵塞后难定位的问题。

**实现**：服务端 Ticker 查配方，进度为0及完工时预演固液容量；推进时耗能，预演失败设休眠40，正式结算才抽概率并扣一份原料。预演计入所有可能副产物。

**扩展边界**：附属可接流体能力做分罐器。原机每次只向首个可接收面排液，模拟后按实际接收量扣液。

**纹理**：侧面静图16×16，工作图16×96，深褐#2D2720配蓝黑#1C3F50。

**模型**：顶板从(0,13,0)至(16,16,16)，北面UV(0,0,16,3)，工作模型继承几何、仅替换侧纹。

**动画与反馈**：lit=true 切换侧纹；每帧1刻，0→4后第5帧停8刻，4至1各2刻再回0，共 22 刻。配方进度由服务端 Ticker 另行计算。

**原创变体**：增设双出口预警牌，区分固体堵塞和液罐不足，让玩家知道该清哪边。

**待验场景**：供电、关自动排液、罐满投一根门瑞欧原木；应只报液堵且不吞料。腾空后等重试，只结算一次晶块和树脂。

依据 `5d40bfa5a14f`：[BlockMechanicalSqueezer.java](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/java/org/cyclops/integrateddynamics/block/BlockMechanicalSqueezer.java#L54>)、[BlockEntityMechanicalMachine.java](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/java/org/cyclops/integrateddynamics/core/blockentity/BlockEntityMechanicalMachine.java#L39>)、[BlockEntityMechanicalSqueezer.java](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/java/org/cyclops/integrateddynamics/blockentity/BlockEntityMechanicalSqueezer.java#L68>)、[GameTestsMechanicalSqueezer.java](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/integrationtest/java/org/cyclops/integrateddynamics/gametest/GameTestsMechanicalSqueezer.java#L22>)、[mechanical_squeezer.json](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/resources/assets/integrateddynamics/blockstates/mechanical_squeezer.json#L2>)、[mechanical_squeezer.json](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/resources/assets/integrateddynamics/models/block/mechanical_squeezer.json#L4>)、[mechanical_squeezer_on.json](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/resources/assets/integrateddynamics/models/block/mechanical_squeezer_on.json#L2>)、[mechanical_squeezer_x_off.png](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/resources/assets/integrateddynamics/textures/block/mechanical_squeezer_x_off.png>)、[mechanical_squeezer_x_on.png](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/resources/assets/integrateddynamics/textures/block/mechanical_squeezer_x_on.png>)、[mechanical_squeezer_x_on.png.mcmeta](<https://github.com/CyclopsMC/IntegratedDynamics/blob/5d40bfa5a14f2e69caa9554503609a733c506bab/src/main/resources/assets/integrateddynamics/textures/block/mechanical_squeezer_x_on.png.mcmeta#L2>)

## PneumaticCraft: Repressurized / 气动工艺

手动压缩机：无动力时用体力换气，借越来越短的行程表现接近满载的阻力。

**实现**：双手空右击，经饥饿与模拟玩家配置检查后进入 onPumpCycleStep。冷却结束才按剩余容量除500取整推进，到100限量充气并嘶响；下一步归零，消耗双倍疲劳值。

**扩展边界**：附属可按同步进度显示阻力；储气采样有滞后，满载时可能耗体力却不推进，实际增气量看充气前后的储气差值。

**纹理**：128×128图集，暗红#BD4D47、炭灰#474241与中灰#747474。

**模型**：静态底座与活动杆分离；杆1×8×1、UV起点(21,9)，子把手10×1×1、起点(12,3)。

**动画与反馈**：每步4刻，进度0至100映射泵杆偏移0至6.75模型单位；客户端逐刻分段再按 partialTicks 线性插值，结束保持末位。

**原创变体**：加一枚节奏环，提示可按、需回拉或无有效行程，不替玩家自动泵气。

**待验场景**：空机双手空按一次，4刻内重按不推进；按到100只充一次，冷却后回拉归零不再加气，提示随之切换。

依据 `74ae220c0a8b`：[ManualCompressorBlock.java](<https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/java/me/desht/pneumaticcraft/common/block/ManualCompressorBlock.java#L77>)、[ManualCompressorBlockEntity.java](<https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/java/me/desht/pneumaticcraft/common/block/entity/compressor/ManualCompressorBlockEntity.java#L19>)、[ManualCompressorRenderer.java](<https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/java/me/desht/pneumaticcraft/client/render/blockentity/ManualCompressorRenderer.java#L23>)、[Textures.java](<https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/java/me/desht/pneumaticcraft/lib/Textures.java#L40>)、[manual_compressor_base.json](<https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/resources/assets/pneumaticcraft/models/block/manual_compressor_base.json#L3>)、[manual_compressor.png](<https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/resources/assets/pneumaticcraft/textures/pnc_model/manual_compressor.png>)

## Immersive Aircraft / 沉浸式飞机

竹制跳跃机 Bamboo Hopper：水面降落时用浮力和姿态回正减轻操纵负担，靠双侧水花判断接触。

**实现**：getFluidHeight 每刻缓存包围盒内最高液面相对底边的高度；区块不齐返回0。正值使重力返回−0.04×浸深，否则沿用父类；接水后 updateVelocity 将相对地面俯仰偏差乘0.9。

**扩展边界**：附属可做水面着陆判定；原高度扫描不限定水，且缺区块也返回零，须另验水标签并区分未知状态。

**纹理**：机体图256×256，以竹黄#C8B14D、暗金#998741和亮黄#E3CC6A分层。

**模型**：首块几何从(−103,25,4)至(−19,27,22)，北面UV(18,86,102,88)，薄面只占两像素高。

**动画与反馈**：发动机旋转量累加桨速后模1000，插值写入 engine_rotation；模型中桨Z乘60，左右桨乘±100。浸液时近距客户端按速度在两侧生成水花与气泡。

**原创变体**：设置水上邮路浮标，连续低速触水才签收，掠水不计。

**待验场景**：同一浮标先高速掠过再低速停水20刻，前者不签收，后者仅一次；卸载相邻区块不补发。

依据 `7690eb782e8c`：[BambooHopperEntity.java](<https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/BambooHopperEntity.java#L33>)、[EngineVehicle.java](<https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L139>)、[BambooHopperEntityRenderer.java](<https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/client/render/entity/renderer/BambooHopperEntityRenderer.java#L10>)、[bamboo_hopper.bbmodel](<https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/resources/assets/immersive_aircraft/objects/bamboo_hopper.bbmodel#L14>)、[bamboo_hopper.png](<https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/resources/assets/immersive_aircraft/textures/entity/bamboo_hopper.png>)

## Energized Power

基础物品传送带：将运输拆成可见的四个单件位置，箱满时可观察积压，不必猜测物品去向。

**实现**：服务端按等级调度，基础默认10刻一步。四槽各容一件，先尝试输出末槽，再从尾部寻找空位，前段前移一格。目标缺失时仅回查下方同向下坡带；事务插入量大于零才清末槽。

**扩展边界**：附属可从 Fabric 分面存储接收货物；拒收时必须保留原件。移植到 NeoForge 时先核对目标版本的存储接口。

**纹理**：基础带16×256，16个方帧，灰#5F5F5F配橙锈色#C65C35。

**模型**：平带模板是(0,1,0)到(16,1,16)的双面平面，上面UV(16,16,0,0)，下面(16,0,0,16)。

**动画与反馈**：基础带元数据写 frametime=2.5、关闭插值，实际小数解析未实测；货物另按非空槽绘制，吞吐量按单位时间内末槽成功转移的件数统计。

**原创变体**：加堵塞信号灯，末槽连续三次送不出才亮，成功交接立即熄灭。

**待验场景**：一件货抵达满箱前，三次输出失败后灯亮且货仍在；腾一格，下个调度点箱内只增一件，末槽清空且灯灭。

依据 `513ab170cff2`：[ItemConveyorBeltBlock.java](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/main/java/me/jddev0/ep/block/ItemConveyorBeltBlock.java#L192>)、[ItemConveyorBeltBlockEntity.java](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/main/java/me/jddev0/ep/block/entity/ItemConveyorBeltBlockEntity.java#L36>)、[ModConfigs.java](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/main/java/me/jddev0/ep/config/ModConfigs.java#L1808>)、[ItemConveyorBeltBlockEntityRenderer.java](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/main/java/me/jddev0/ep/block/entity/renderer/ItemConveyorBeltBlockEntityRenderer.java#L85>)、[item_conveyor_belt_flat.json](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/generated/resources/assets/energizedpower/models/block/item_conveyor_belt_flat.json#L2>)、[item_conveyor_belt_flat_template.json](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/main/resources/assets/energizedpower/models/block/item_conveyor_belt_flat_template.json#L3>)、[item_conveyor_belt.png](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/main/resources/assets/energizedpower/textures/block/item_conveyor_belt.png>)、[item_conveyor_belt.png.mcmeta](<https://github.com/JDDev0/EnergizedPower/blob/513ab170cff201c22f619cc93a5592bb55d50be0/src/main/resources/assets/energizedpower/textures/block/item_conveyor_belt.png.mcmeta#L2>)

## Additional Enchanted Miner / QuarryPlus

QuarryPlus：露天矿坑遇水且杂石塞箱，用泵与过滤模块分开处理。

**实现**：服务端按重复次数推进，缺能即返回。清场、搭框后按可用能量移头，到位转破块；有泵才排液，否则换目标。破坏事件取消返回 FAIL_EVENT。

**扩展边界**：附属可从 ConverterModule 接入掉落转换；现成 FilterModule 会把掉落转为空，要保留样本须另设留样条件。破坏事件仍须触发并检查取消结果。

**纹理**：钻臂条纹 16×16，橙 #FFAB2D 与炭灰 #4C4C4C 两色，图集将 entity/quarry 映射到 entity/。

**模型**：钻臂由代码逐段拼接，横梁截面半格见方；整段取 U 的左半和完整 V，末段按剩余长度裁 V。

**动画与反馈**：移头、破块、排液均显示钻臂；客户端每刻把 head 对齐上次目标，帧内按 tickDelta 向同步的 targetHead 线性插值。

**原创变体**：地质留样模块：每种石料首件留样，后续同类才按过滤规则处理。

**待验场景**：同种石两块加一格水，先断电再供电；验收断电不移头、无泵跳水、样本恰一件。

依据 `5bd754d770e0`：[QuarryBlock.java](<https://github.com/Kotori316/QuarryPlus/blob/5bd754d770e026e6863a45cbf9acbfa1cd26735f/common/src/main/java/com/yogpc/qp/machine/quarry/QuarryBlock.java#L73>)、[QuarryEntity.java](<https://github.com/Kotori316/QuarryPlus/blob/5bd754d770e026e6863a45cbf9acbfa1cd26735f/common/src/main/java/com/yogpc/qp/machine/quarry/QuarryEntity.java#L117>)、[ConverterModule.java](<https://github.com/Kotori316/QuarryPlus/blob/5bd754d770e026e6863a45cbf9acbfa1cd26735f/common/src/main/java/com/yogpc/qp/machine/module/ConverterModule.java#L12>)、[RenderQuarry.java](<https://github.com/Kotori316/QuarryPlus/blob/5bd754d770e026e6863a45cbf9acbfa1cd26735f/common/src/main/java/com/yogpc/qp/render/RenderQuarry.java#L18>)、[Sprites.java](<https://github.com/Kotori316/QuarryPlus/blob/5bd754d770e026e6863a45cbf9acbfa1cd26735f/common/src/main/java/com/yogpc/qp/render/Sprites.java#L20>)、[blocks.json](<https://github.com/Kotori316/QuarryPlus/blob/5bd754d770e026e6863a45cbf9acbfa1cd26735f/common/src/generated/resources/assets/minecraft/atlases/blocks.json#L2>)、[drill.png](<https://github.com/Kotori316/QuarryPlus/blob/5bd754d770e026e6863a45cbf9acbfa1cd26735f/common/src/main/resources/assets/quarryplus/textures/entity/quarry/drill.png>)

## Spectrum / 频谱世界

Spectrum（Fabric）：用午夜溶液将铁砧融合成基岩铁砧，基础 1200 刻；材料齐却不启动时须区分解锁和天窗问题。

**实现**：库存改变重选配方，换方清零。进度从 0 起每 60 刻查玩家资格、当前条件、结构与露天；失败归零，结构或天窗不合格还散落物品。达时合成、散余料、清液灭灯。

**扩展边界**：附属新增 fusion_shrine 配方，明确进度门槛及组件复制策略；使用 copy_components 前逐项核对原物属性是否适用于成品。

**纹理**：玄武岩祭坛 32×32，以灰紫 #555155 和蓝灰 #3A3B48 为主，配白色亮点。

**模型**：玄武岩版继承 base_fusion_shrine，含 4 个部件；颈部从 [2,0,2] 到 [14,12,14]，北面 UV [0,0,6,6]。

**动画与反馈**：库存非空即展示，开工另查配方和玩家资格。材料半径 1.2 格，约 128 刻公转一周、每刻自转 2°，上下振幅 1/3 格。

**原创变体**：设计“观星釉”：夜间露天融合，天亮只重置进度，封顶则退料。

**待验场景**：无升级开工，第 59 刻封顶，跨过进度 60 的检查点看退料且无产物；露天重新投料应只产一件。

依据 `290af943e1b9`：[anvil.json](<https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/src/main/resources/data/spectrum/recipe/fusion_shrine/bedrock/anvil.json#L1>)、[FusionShrineBlock.java](<https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/src/main/java/de/dafuqs/spectrum/blocks/fusion_shrine/FusionShrineBlock.java#L210>)、[FusionShrineBlockEntity.java](<https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/src/main/java/de/dafuqs/spectrum/blocks/fusion_shrine/FusionShrineBlockEntity.java#L119>)、[FusionShrineBlockEntityRenderer.java](<https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/src/main/java/de/dafuqs/spectrum/blocks/fusion_shrine/FusionShrineBlockEntityRenderer.java#L39>)、[fusion_shrine_basalt.json](<https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/src/main/generated/assets/spectrum/models/block/fusion_shrine_basalt.json#L1>)、[base_fusion_shrine.json](<https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/src/main/resources/assets/spectrum/models/templates/base_fusion_shrine.json#L3>)、[fusion_shrine_basalt.png](<https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/src/main/resources/assets/spectrum/textures/block/fusion_shrine_basalt.png>)

## Malum / 灵灾

Malum：加速镶嵌需两类灵体和两组基座辅料，分批吸取让玩家看清多材料灌注进度。

**实现**：主槽与九格灵体槽变更后按基座和暂存物排名。服务端达 int(300/速度) 后先复核排名，变化则重算退出；逐次吸料后进度乘 0.8，满足后扣主材和灵体、生成成品。无候选清零。

**扩展边界**：附属加速器可实现 IAltarAccelerator，用类型限额约束叠加；完成回调按重新核对后的设备列表执行，开工时的设备可能已被移除。

**纹理**：灵魂祭坛 64×64，深褐 #2D2024、红棕 #522F35 配金黄 #F7D85A。

**模型**：11 个方体；底座 [1,0,1] 至 [15,4,15]，北面 UV [4,8.75,7.5,9.75]，在原图占 14×4 像素。

**动画与反馈**：有候选配方时预热值每刻向 30 靠近 1，失去候选则回落。灵体加速且轨道收紧约 0.25 格，新物品用 6 刻放大到 0.5 倍。

**原创变体**：让基座按下一种缺料发光，补齐后把光转交下一座。

**待验场景**：加速镶嵌配方少放一枚精炼魂石，确认无成品；补齐后只产一件，不重复扣已吸收的辅料。

依据 `1b42436afa37`：[accelerating_inlay.json](<https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/src/generated/resources/data/malum/recipe/spirit_infusion/accelerating_inlay.json#L1>)、[SpiritAltarBlockEntity.java](<https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/src/main/java/com/sammy/malum/common/block/curiosities/sorcery/spirit_altar/SpiritAltarBlockEntity.java#L64>)、[IAltarAccelerator.java](<https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/src/main/java/com/sammy/malum/common/block/curiosities/sorcery/spirit_altar/IAltarAccelerator.java#L6>)、[SpiritAltarSpiritDisplayData.java](<https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/src/main/java/com/sammy/malum/common/block/curiosities/sorcery/spirit_altar/SpiritAltarSpiritDisplayData.java#L20>)、[SpiritAltarRenderer.java](<https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/src/main/java/com/sammy/malum/client/renderer/block/SpiritAltarRenderer.java#L17>)、[spirit_altar.json](<https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/src/main/resources/assets/malum/models/block/spirit_altar.json#L5>)、[spirit_altar.png](<https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/src/main/resources/assets/malum/textures/block/spirit_altar.png>)

## Occultism / 神秘学

Occultism：维度矿井让矿工代采，深层矿工池中深板岩铁矿石权重 750，抽取概率取决于池内候选及各自权重；无人值守时尤其怕满仓空耗。

**实现**：红石通电或触发 unusing 低耐久保护时清零返回。服务端到期按缓存池抽取，池未建立才查方；正倒计时分支先采后比较类型，复位期间换矿工可能沿用旧池。空池返回；否则合并同物同组件掉落，默认投内部输出，下方维度提取器有下游处理器时改投下游。即使拒收仍请求一次耐久损伤，实际扣减量需核对处理前后的耐久值。

**扩展边界**：附属用 miner 配方和矿工标签扩池。实插未处理余量，满仓可能丢产物；saveMiner 临界回收也先缩减输入再尝试送出，可能丢矿工。扩展应保留未接收余量。

**纹理**：实际模型绑定 32×32 的 lamp，铜褐 #846350、浅金 #D4BA84。

**模型**：朝向 0 的模型含 7 个部件，底片 5×1×5，绕 Y 轴 −45°，北面 UV [10.5,0.5,13.5,1]。

**动画与反馈**：客户端仅在剩余时间为正且世界时间为 10 的倍数时，在方块中心发一个 PORTAL 粒子。未把同名传送门序列图当作矿井模型动画。

**原创变体**：加入保管契约：满仓锁存本轮抽取结果，腾出空间才交货扣耐久，防反复抽奖。

**待验场景**：仅验收新保管契约：单配方、单抽、无附魔，满仓等一轮不耗耐久，腾一格后只交一份、只扣一点；原作没有这项保证。

依据 `ed24ee03c4d8`：[DimensionalMineshaftBlock.java](<https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/block/DimensionalMineshaftBlock.java#L132>)、[DimensionalMineshaftBlockEntity.java](<https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/blockentity/DimensionalMineshaftBlockEntity.java#L85>)、[deepslate_iron_ore.json](<https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/generated/resources/data/occultism/recipe/miner/deeps/deepslate_iron_ore.json#L1>)、[dimensional_mineshaft.json](<https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/resources/assets/occultism/blockstates/dimensional_mineshaft.json#L2>)、[dimensional_mineshaft.json](<https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/resources/assets/occultism/models/block/dimensional_mineshaft.json#L2>)、[lamp.png](<https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/resources/assets/occultism/textures/block/lamp.png>)

## Vampirism / 吸血鬼生存

棺材：把陈设开合与入睡资格分开，解决多人共用时“合盖是否有人”的误判。

**实现**：服务端将脚端交互转到头端。潜行且空闲先翻转两端 CLOSED，不限阵营；普通使用再依次拒绝非吸血鬼、占用和闭盖。不允许设重生点时拆棺并爆炸，否则尝试入睡；占用回调联动盖子。

**扩展边界**：附属可读头部 OCCUPIED 做床位牌；只读 CLOSED 会把手动合盖误报为有人。

**纹理**：红棺 128×128，深木棕 #4F3218 配暗红 #B8342C。

**模型**：红盖继承 coffin_top，首根边条从 (0,9,0) 到 (1.5,10,32)，东面 UV [7.125,0.875,11.125,1]。

**动画与反馈**：头部按 CLOSED 每 tick 将 lidPos 增减 0.02，限于 0–1，切换时响盖声。立放绕 +Z 转至 80°，平放绕 −Y 转至 35°，均伴随平移。

**原创变体**：旅店门牌把空闲闭盖显示为“请先开盖”，不泄露睡者身份。

**待验场景**：普通玩家从脚端潜行合盖，牌示空闲；开盖让吸血鬼成功入睡后，另一人不可潜行掀盖，牌示占用。

依据 `8ebbdd62ad8d`：[CoffinBlock.java](<https://github.com/TeamLapen/Vampirism/blob/8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947/src/main/java/de/teamlapen/vampirism/blocks/CoffinBlock.java#L191>)、[CoffinBlockEntity.java](<https://github.com/TeamLapen/Vampirism/blob/8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947/src/main/java/de/teamlapen/vampirism/blockentity/CoffinBlockEntity.java#L82>)、[CoffinBESR.java](<https://github.com/TeamLapen/Vampirism/blob/8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947/src/main/java/de/teamlapen/vampirism/client/renderer/blockentity/CoffinBESR.java#L86>)、[coffin_top_red.json](<https://github.com/TeamLapen/Vampirism/blob/8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947/src/generated/resources/assets/vampirism/models/block/coffin/coffin_top_red.json#L2>)、[coffin_top.json](<https://github.com/TeamLapen/Vampirism/blob/8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947/src/main/resources/assets/vampirism/models/block/coffin_top.json#L3>)、[coffin_red.png](<https://github.com/TeamLapen/Vampirism/blob/8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947/src/main/resources/assets/vampirism/textures/block/coffin/coffin_red.png>)

## Bending

疗愈之水：让玩家用同一技能自救和支援，依靠水源与视线选择救援位置。

**实现**：交互切换自疗或他疗，潜行激活，拒绝重复实例。每隔至少 250 毫秒检查一次；他疗射线落空，或目标不在水中且施法者无瓶，均结束。先清负面效果，缺血才尝试再生；松潜行或换槽退出，仅曾成功施加再生才进默认 3 秒冷却。

**扩展边界**：附属可加供水判定提示；hasFullBottle 这里只查 Item.POTION，未证实核对药液或消耗水瓶。

**纹理**：技能用 #00FFFF 的 DUST，默认尺寸参数 1；归档中 256×256、主色 #EEEEEE 的 PNG 用作 Fabric 模组图标。

**模型**：疗愈以手侧和目标中心为粒子锚点，未见独立几何或自定义 UV。

**动画与反馈**：每次持续更新在惯用手侧生成青色粒子；每轮检查发现目标缺血，在中心再发 6 粒，偏移 0.35；此反馈早于再生是否成功的判断。

**原创变体**：救援接力：连续两轮锁定同一伤员才给队友显示接手提示。

**待验场景**：无瓶对准岸上伤员应中止且无冷却；伤员入水后成功再生，再松潜行应进入冷却。

依据 `37b365928886`：[AbilityInitializer.java](<https://github.com/PrimordialMoros/Bending/blob/37b3659288861b06871efbdfb023eab0e3f6546a/common/src/main/java/me/moros/bending/common/ability/AbilityInitializer.java#L223>)、[ActivationControllerImpl.java](<https://github.com/PrimordialMoros/Bending/blob/37b3659288861b06871efbdfb023eab0e3f6546a/common/src/main/java/me/moros/bending/common/game/ActivationControllerImpl.java#L227>)、[HealingWaters.java](<https://github.com/PrimordialMoros/Bending/blob/37b3659288861b06871efbdfb023eab0e3f6546a/common/src/main/java/me/moros/bending/common/ability/water/HealingWaters.java#L63>)、[InventoryUtil.java](<https://github.com/PrimordialMoros/Bending/blob/37b3659288861b06871efbdfb023eab0e3f6546a/api/src/main/java/me/moros/bending/api/platform/item/InventoryUtil.java#L33>)、[ParticleBuilder.java](<https://github.com/PrimordialMoros/Bending/blob/37b3659288861b06871efbdfb023eab0e3f6546a/api/src/main/java/me/moros/bending/api/platform/particle/ParticleBuilder.java#L116>)、[icon.png](<https://github.com/PrimordialMoros/Bending/blob/37b3659288861b06871efbdfb023eab0e3f6546a/fabric/src/main/resources/assets/bending/icon.png>)

## Frostiful

Biter 的定身联动：玩家需要判断先解控还是先撤退，避免把冻伤误认为每次近战的固定效果。

**实现**：Biter 可跟随主人目标。近战调用 doHurtTarget，先设置 10 tick 计数并广播，再检查活体的定身组件；仅定身时尝试附加 300 tick 冻伤，强度从 0 到配置上限随机，之后才调用父类伤害。计数可存档，存活时递减。

**扩展边界**：附属可在定身时显示冻伤风险；事件先于基础伤害结算，命中次数按后续伤害结果统计，避免重复附加效果。

**纹理**：实体贴图 128×128，浅冰蓝 #BCD4FF、#B0CAF9 与深蓝 #2E64C3 形成明暗对比。

**模型**：头下分上下颚；下颚后片 12×4×0，UV 起点 (54,28)，底片 12×0×12，起点 (0,12)。

**动画与反馈**：客户端收到 START_ATTACKING 启动咬合。0.1125 秒上颚 −75°、下颚 +27.5°，0.225 秒复位。近战逻辑另设 10 tick 计数。

**原创变体**：加入协作解冻：队友在咬合判定前解除定身，可免去附加冻伤但不取消普通近战。

**待验场景**：让同一只 Biter 分别接触无免疫的自由与定身目标；两次均播咬合，仅定身组获得冻伤。

依据 `c1f857d9d95a`：[BiterEntity.java](<https://github.com/TheDeathlyCow/frostiful/blob/c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa/src/main/java/com/github/thedeathlycow/frostiful/entity/BiterEntity.java#L43>)、[BiterEntityModel.java](<https://github.com/TheDeathlyCow/frostiful/blob/c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa/src/client/java/com/github/thedeathlycow/frostiful/client/model/BiterEntityModel.java#L41>)、[BiterEntityRenderer.java](<https://github.com/TheDeathlyCow/frostiful/blob/c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa/src/client/java/com/github/thedeathlycow/frostiful/client/render/entity/BiterEntityRenderer.java#L14>)、[BiterAnimations.java](<https://github.com/TheDeathlyCow/frostiful/blob/c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa/src/client/java/com/github/thedeathlycow/frostiful/client/anim/BiterAnimations.java#L12>)、[biter.png](<https://github.com/TheDeathlyCow/frostiful/blob/c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa/src/main/resources/assets/frostiful/textures/entity/biter.png>)

## Theurgy

蒸馏器：用升降顶盖显示是否工作，让自动化玩家不打开界面也能发现产线停顿。

**实现**：服务端检查热源和槽 0 输入，查配方并模拟插入全部产物。有热且可容纳才逐 tick 推进；满仓、缺料或断热都会停机清零。达到时长后先插入产物再扣料，同步加工标志给客户端。

**扩展边界**：附属可新增蒸馏配方，明确原料数和时长；进度与总时长按 short 持久化，超长配方有溢出风险。

**纹理**：128×128，暗灰 #3A3E3E 与铜棕 #884D3C。

**模型**：GeckoLib 模型在 all 下分 base、top；底板 14×2×14，盒式 UV (0,0)，上层 9×2×9 用 (27,57)。

**动画与反馈**：isProcessing 变化且控制器不在过渡时切换。启动 1.8 秒，top 从 Y−10 升至 +2；运行每 2 秒在 +2→0→+2 循环，停止用 1.5 秒降回 −10 后待机。

**原创变体**：增加余热套：短时断热只暂停，换料或堵塞仍清零，防止跨配方继承进度。

**待验场景**：原机加工过半时塞满输出，下一 tick 应清零且不扣料；腾空后需完整周期才能产出一份。

依据 `f41c065934bd`：[DistillerBlockEntity.java](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockEntity.java#L47>)、[DistillationCraftingBehaviour.java](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillationCraftingBehaviour.java#L21>)、[CraftingBehaviour.java](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/behaviour/crafting/CraftingBehaviour.java#L55>)、[DistillerAnimationBehaviour.java](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerAnimationBehaviour.java#L16>)、[DistillerModel.java](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerModel.java#L14>)、[distiller.animation.json](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/resources/assets/theurgy/animations/distiller.animation.json#L4>)、[distiller.geo.json](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/resources/assets/theurgy/geo/distiller.geo.json#L7>)、[distiller.png](<https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/resources/assets/theurgy/textures/block/distiller.png>)

## Toil and Trouble

露天酿药：水加指定标签试剂变成粗制药水，靠液面辨认整锅是否开煮，减少反复查界面。

**实现**：服务端将存活超过10刻的掉落物交给 insert。有料且热源条件满足才推进，进度严格大于阈值才 brew；先查酿造，再查炼金，单料才走后备。失败也清零进度，不在失败分支清料；成功更新内容并把液量上限设为3。

**扩展边界**：用独立标签和 brewing 数据配方扩展，避开已有输入；先匹配的专用配方会挡住后备规则。

**纹理**：旋涡原图16×512，32格灰阶方帧，常见 #B5B5B5、#A9A9A9。

**模型**：满锅继承原版 template_cauldron_full，只换 content 槽，半透明；未自定义几何和面 UV。

**动画与反馈**：满水或满药且 brewing=true 时切换旋涡液面；动画元数据未指定帧时。成功另设冒泡计时20，每次冒泡减1。

**原创变体**：余温茶：中途撤火保留进度，用锅沿刻度提示暂停。

**待验场景**：开启需热，满水加合规试剂，中途撤火再复火；暂停时不产药，续煮只结算一次。

依据 `03b3e7ed731b`：[BrewingCauldronBlock.java](<https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/java/cc/cassian/cauldrons/blocks/BrewingCauldronBlock.java#L81>)、[CauldronBlockEntity.java](<https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L173>)、[awkward.json](<https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/resources/data/toil_and_trouble/recipe/brewing/awkward.json#L1>)、[cauldron.json](<https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/resources/assets/toil_and_trouble/blockstates/cauldron.json#L138>)、[active_cauldron_full.json](<https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/resources/assets/toil_and_trouble/models/block/active_cauldron_full.json#L2>)、[water_swirling.png](<https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/resources/assets/toil_and_trouble/textures/block/water_swirling.png>)、[water_swirling.png.mcmeta](<https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/resources/assets/toil_and_trouble/textures/block/water_swirling.png.mcmeta#L2>)

## The Twilight Forest / 暮色森林

林间萤火虫既照路又能带走，解决普通火把难融入树冠、夜游易迷路的问题。

**实现**：FireflyBlock 注册光照15并绑定方块实体。承托面能支撑中心或为树叶即可附着，失去支撑变空气。空梅森罐交互复制罐盖、耗罐、给虫罐并移除原虫。

**扩展边界**：附属可读取朝向做引路标记。客户端亮度只控制闪烁，任务条件由服务端核对；装罐分支未检查背包添加结果，满包要防丢。

**纹理**：64×32，荧光黄绿 #C0FF00 与棕色 #664140 对比。

**模型**：躯干4×2×6，UV起点(0,11)；独立10×0×10光片从(20,0)取样，全亮半透明绘制。

**动画与反馈**：客户端每刻亮度增减0.05，熄灭后随机停0至49刻；16格内有存活玩家才每刻以1/20概率发粒子。闪烁不改照明。

**原创变体**：回巢路标：不同罐盖标记支路，靠近时沿回程方向依次闪光。

**待验场景**：树叶上放虫，确认闪暗时光照仍为15；背包留空位，用带盖空罐捕获，原地为空且仅多一个同盖虫罐。

依据 `98924520632d`：[TFBlocks.java](<https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/init/TFBlocks.java#L58>)、[FireflyBlock.java](<https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/block/FireflyBlock.java#L32>)、[CritterBlock.java](<https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/block/CritterBlock.java#L69>)、[FireflyBlockEntity.java](<https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/block/entity/FireflyBlockEntity.java#L25>)、[FireflyModel.java](<https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/client/model/entity/FireflyModel.java#L32>)、[FireflyRenderer.java](<https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/java/twilightforest/client/renderer/block/FireflyRenderer.java#L24>)、[firefly-tiny.png](<https://github.com/TeamTwilight/twilightforest/blob/98924520632df2033ba7682b8f0d833bd47283d1/src/main/resources/assets/twilightforest/textures/entity/firefly-tiny.png>)

## The Aether / 天境

孵化器把等待变成可计划的燃料预算，让玩家区分离出壳还有多久和火还能烧多久。

**实现**：serverTick 查单料配方，燃料点燃后每刻加1；蓝色恐鸟蛋需1000刻，每支神能火把供500刻。燃尽且无燃料时每刻退2，满进度在上方尝试生成并读取幼体标签。

**扩展边界**：Fabric 快照用 incubation 配方和燃料数据映射。生成返回空仍扣蛋，扩展应验证出生空间及失败补偿。

**纹理**：默认侧面和顶面均16×16，深橄榄 #333122、#403D2A 配灰绿 #737558。

**模型**：cube_bottom_top 立方体，侧、顶单独贴图，底用祭坛底面，UV由父模板提供。

**动画与反馈**：进度显示在菜单中：先按整数缩放到 54 像素，再自下向上裁出 10×54 进度条；有余火时另绘燃料条。

**原创变体**：保温巢：加一层干草能抵消一次短暂断火，耗尽后正常回退。

**待验场景**：上方留空，放蓝蛋和两支 ambrosium_torch，连续1000个有效刻只出一只蓝色幼体；另测单支耗尽后进度500降至498。

依据 `0febf5a1e95c`：[IncubatorBlock.java](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/main/java/com/aetherteam/aether/block/utility/IncubatorBlock.java#L55>)、[IncubatorBlockEntity.java](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/main/java/com/aetherteam/aether/blockentity/IncubatorBlockEntity.java#L117>)、[blue_moa_incubation.json](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/generated/resources/data/aether/recipe/blue_moa_incubation.json#L1>)、[incubator_fuel.json](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/generated/resources/data/aether/data_maps/item/incubator_fuel.json#L1>)、[IncubatorMenu.java](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/main/java/com/aetherteam/aether/inventory/menu/IncubatorMenu.java#L139>)、[IncubatorScreen.java](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/main/java/com/aetherteam/aether/client/gui/screen/inventory/IncubatorScreen.java#L32>)、[incubator.json](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/generated/resources/assets/aether/models/block/incubator.json#L2>)、[incubator_side.png](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/main/resources/assets/aether/textures/block/utility/incubator_side.png>)、[incubator_top.png](<https://github.com/The-Aether-Team/The-Aether/blob/0febf5a1e95c880372e1101f9fad28f0c185e898/src/main/resources/assets/aether/textures/block/utility/incubator_top.png>)

## Cobblemon / 方块宝可梦

共享治疗机：玩家能分清机器忙碌、队伍无需治疗和电量不足，避免多人重复占用。

**实现**：交互先拒绝占用、战斗、无需恢复或已在治疗者，再查电量。activate 记录 UUID，置计时24、charge=6；服务端先递减24次，下次 tick 才执行治疗、恢复电量显示并解锁。空闲才充能。

**扩展边界**：候诊提示可读比较器信号，忙碌状态另查治疗占用；此快照满电时跳过扣费，电量不足仍尝试召回。

**纹理**：激活图16×160，十格方帧；银灰 #DBDCDF、#999DA5 为主。

**模型**：底座从(0,0,0)至(16,10,16)，南北面以 UV [0,6,16,16] 采激活图，东西面采静态图。

**动画与反馈**：charge=6 选激活模型，贴图每帧2刻，十帧一轮20刻；发奖应以服务端治疗倒计时完成后的结算为准。

**原创变体**：候诊铃：排队者收到一次空闲通知，离开后取消，不自动扣费。

**待验场景**：两名伤队玩家同时使用同机，仅一人占用；第24次递减后仍忙，第25次 tick 恢复队伍并允许下一人使用。

依据 `b79dbcca802e`：[HealingMachineBlock.kt](<https://gitlab.com/cable-mc/cobblemon/-/blob/b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/block/HealingMachineBlock.kt#L78>)、[HealingMachineBlockEntity.kt](<https://gitlab.com/cable-mc/cobblemon/-/blob/b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/kotlin/com/cobblemon/mod/common/block/entity/HealingMachineBlockEntity.kt#L89>)、[healing_machine.json](<https://gitlab.com/cable-mc/cobblemon/-/blob/b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/resources/assets/cobblemon/blockstates/healing_machine.json#L183>)、[healing_machine_active.json](<https://gitlab.com/cable-mc/cobblemon/-/blob/b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/resources/assets/cobblemon/models/block/healing_machine_active.json#L2>)、[healing_machine_active.png](<https://gitlab.com/cable-mc/cobblemon/-/blob/b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/resources/assets/cobblemon/textures/block/functional/healing_machine_active.png>)、[healing_machine_active.png.mcmeta](<https://gitlab.com/cable-mc/cobblemon/-/blob/b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/resources/assets/cobblemon/textures/block/functional/healing_machine_active.png.mcmeta#L2>)

## Roguelike Dungeons

音乐房：让重复地牢里出现可辨认、能停下来听唱片的地标。

**实现**：橡木层以 addRoomOnce 加入 MUSIC，Room 创建 MusicRoom。仅门侧打通；中央放唱片机，随机墙边尝试放箱。放置失败或容器不符返回空；成功绑定空池音乐表，启用 ROGUELIKE_LOOT 才再走填箱规则，MUSIC 项尝试抽一张唱片。

**扩展边界**：附属可给音乐箱表加线索，须分别检查自带填充开关，避免两路重复发唱片。

**纹理**：半径四格铺四色随机地毯，外框、双色棋盘、中心分层；未见房间贴图。128×128 蓝白图用作模组图标，地毯外观来自放置的方块。

**模型**：按房间中心向四方扩五格清空，柱和倒置楼梯围边；拼装原版方块，无独立房间网格或 UV。

**动画与反馈**：结构生成时依次铺地毯、挂灯、放唱片机和箱子；未见本房专属帧表或自动播放逻辑。

**原创变体**：让地毯边框的缺口指向藏有下一层曲谱的墙角。

**待验场景**：固定种子分别开关自带填充，检查缺口指向唯一线索箱；模拟放箱失败，不留下误导标记。

依据 `0b4c53ce3a4d`：[LevelSettingsOak.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/settings/level/LevelSettingsOak.java#L23>)、[Room.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/dungeon/room/Room.java#L39>)、[MusicRoom.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/dungeon/room/MusicRoom.java#L26>)、[Carpet.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/editor/blocks/Carpet.java#L22>)、[Treasure.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/treasure/Treasure.java#L29>)、[TreasureChest.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/treasure/chest/TreasureChest.java#L56>)、[Loot.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/treasure/loot/Loot.java#L54>)、[RoguelikeLootRules.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/treasure/loot/rules/RoguelikeLootRules.java#L25>)、[ItemMusic.java](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/java/com/greymerk/roguelike/treasure/loot/provider/ItemMusic.java#L11>)、[music.json](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/resources/data/roguelike/loot_table/chests/music.json#L1>)、[fabric.mod.json](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/resources/fabric.mod.json#L16>)、[icon.png](<https://github.com/Greymerk/minecraft-roguelike/blob/0b4c53ce3a4dbd37004c6261f297cde14d093c65/src/main/resources/icon.png>)

## Eternal Starlight / 永恒星光

寻眼星盘：把找群系、普通建筑和首领遗址的盲搜变为分层选目的地。

**实现**：使用时客户端开星盘，主环进入分类，选星后 packetSent 阻止重复提交。服务端校验类别与 ID、星光维度、双手持物，再定位；无目标提示且不扣物，找到才生成指路眼并调用 consume(1)。

**扩展边界**：目标来自枚举列表；新增星点时要同步更新两端可选项。群系查找半径 6400，宜限制重复请求。

**纹理**：寻眼物品图 16×192，深紫 #2F0D54、紫红 #D16BBB 与青色 #6BC2D1 对照。

**模型**：物品继承 minecraft:item/generated，由 layer0 生成轮廓，无独立面 UV；界面星点按环布局，每环至多 12 项。

**动画与反馈**：进入分类时星点用 0.35 秒三次缓动移位，选定后 0.2 秒缩隐。物品图另有 12 帧，每帧 2 刻插值循环。

**原创变体**：增加探索日志，星盘给已亲临的群系加光环，支持只看未到访目标。

**待验场景**：生存模式双击已定位目标仅发射一只、扣一件；抵达后过滤掉该群系，换维度重试不扣件。

依据 `e5e69ccb113b`：[SeekingEyeItem.java](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/item/misc/SeekingEyeItem.java#L17>)、[ClientSideHelper.java](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/client/helper/ClientSideHelper.java#L245>)、[SeekingEyeTargets.java](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/item/misc/SeekingEyeTargets.java#L20>)、[SeekingEyeScreen.java](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/client/gui/screen/SeekingEyeScreen.java#L24>)、[SelectSeekingEyeTargetPacket.java](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/network/SelectSeekingEyeTargetPacket.java#L42>)、[seeking_eye.json](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/generated/resources/assets/eternal_starlight/models/item/seeking_eye.json#L1>)、[seeking_eye.png](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/resources/assets/eternal_starlight/textures/item/seeking_eye.png>)、[seeking_eye.png.mcmeta](<https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/resources/assets/eternal_starlight/textures/item/seeking_eye.png.mcmeta#L1>)

## Enderscape

磁力电台：避免相邻音乐互相盖住，又让玩家用红石控制曲目。

**实现**：空手切换开机，关机停播。已开机且空闲时，服务端随机刻有 1/4 机会检查附近播放源；无干扰再以 1/8 播环境声，否则按群系筛曲。有电匹配最强信号，无电排除上首。候选为空时停止，保持未播放状态。

**扩展边界**：通过同步曲目注册表补充群系标签、正时长及 0 至 15 的信号值；避免同档多曲导致点播不唯一。资产保留权利，应自绘。

**纹理**：开机底图和发光层均 32×64；灰绿 #C1C4B9 机壳上叠浅蓝 #D9FAFF 和粉色 #F8A6B4 信号点。

**模型**：机身从 [0,0,3] 到 [16,12,13]，北面 UV [0,5,8,11]，侧面旋转 270°。

**动画与反馈**：按 enabled 和朝向换模型，不按是否有歌。开机底图与发光层均按 0→1→0 插值，各 16 刻，周期 48 刻。

**原创变体**：做群系调频寻宝：地图只给频段，玩家需换群系才能听齐三段旋律。

**待验场景**：固定随机分支并排除附近声源，同档在目标群系只播指定曲，换到无候选群系保持亮灯静音，关机清播放态。

依据 `759383d4c3a4`：[MagniaRadioBlock.java](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/java/net/bunten/enderscape/block/MagniaRadioBlock.java#L64>)、[MagniaRadioBlockEntity.java](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/java/net/bunten/enderscape/block/MagniaRadioBlockEntity.java#L61>)、[EnderscapeRegistries.java](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/java/net/bunten/enderscape/registry/EnderscapeRegistries.java#L19>)、[MagniaRadioSong.java](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/java/net/bunten/enderscape/sound/MagniaRadioSong.java#L24>)、[magnia_radio.json](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/resources/assets/enderscape/blockstates/magnia_radio.json#L3>)、[magnia_radio_enabled.json](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/resources/assets/enderscape/models/block/magnia_radio_enabled.json#L1>)、[magnia_radio_template.json](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/resources/assets/enderscape/models/block/magnia_radio_template.json#L3>)、[magnia_radio_enabled.png](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/resources/assets/enderscape/textures/block/magnia_radio_enabled.png>)、[magnia_radio_enabled_emissive.png](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/resources/assets/enderscape/textures/block/magnia_radio_enabled_emissive.png>)、[magnia_radio_enabled.png.mcmeta](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/resources/assets/enderscape/textures/block/magnia_radio_enabled.png.mcmeta#L1>)、[magnia_radio_enabled_emissive.png.mcmeta](<https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/resources/assets/enderscape/textures/block/magnia_radio_enabled_emissive.png.mcmeta#L1>)

## Deeper and Darker / 幽匿深域

幽匿光簇：在昏暗洞穴用自然下垂的光链标示洞顶和纵深。

**实现**：地下装饰阶段，深地与回响森林分别配置 16、28 次放置尝试。起点必须为空且上方是幽匿块或幽匿石，否则返回 false。种下首块后随机采样 1500 次，向下最多 11 格；仅在空气且六面恰邻一块同类时补块，抑制团块粘连。

**扩展边界**：优先调整放置次数及群系过滤。回响森林尝试 28 次，成功簇数取决于起点条件；每个成功起点另有 1500 次采样，增加密度会扩大世界生成开销。

**纹理**：16×32 竖图，黄白 #FDFFE6 与灰绿 #BBC39B 形成柔和明暗变化。

**模型**：无条件方块状态指向 cube_all 子模型，六面共用 all 纹理；几何与 UV 继承原版，不为枝状外形另建网格。

**动画与反馈**：两帧各 30 刻插值，60 刻一轮；纹理循环与触碰无关，方块光照恒为 15，不随亮色起伏。

**原创变体**：让少数光簇沿地下溪流生成，玩家追着亮点寻找水源。

**待验场景**：固定采样点，在临水幽匿顶下只填单邻位，双邻位留空；换普通石顶不生成，远水处不出现引路簇。

依据 `0b46b30a162d`：[OthersideBiomes.java](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/java/com/kyanite/deeperdarker/world/otherside/OthersideBiomes.java#L43>)、[DDPlacedFeatures.java](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/java/com/kyanite/deeperdarker/world/DDPlacedFeatures.java#L76>)、[sculk_gleam_forest.json](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/generated/data/deeperdarker/worldgen/placed_feature/sculk_gleam_forest.json#L1>)、[sculk_gleam_extra.json](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/generated/data/deeperdarker/worldgen/configured_feature/sculk_gleam_extra.json#L2>)、[DDFeatures.java](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/java/com/kyanite/deeperdarker/world/DDFeatures.java#L16>)、[SculkGleamFeature.java](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/java/com/kyanite/deeperdarker/world/features/SculkGleamFeature.java#L21>)、[DDBlocks.java](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/java/com/kyanite/deeperdarker/content/DDBlocks.java#L204>)、[sculk_gleam.json](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/generated/assets/deeperdarker/blockstates/sculk_gleam.json#L1>)、[sculk_gleam.json](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/generated/assets/deeperdarker/models/block/sculk_gleam.json#L1>)、[sculk_gleam.png](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/resources/assets/deeperdarker/textures/block/sculk_gleam.png>)、[sculk_gleam.png.mcmeta](<https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/resources/assets/deeperdarker/textures/block/sculk_gleam.png.mcmeta#L1>)

## Mutant Monsters / 突变怪物

让玩家亲眼见证战利品孵化，避免远行时错过幼体出生。

**实现**：死亡计时达100，服务端检查生物掉落及近期玩家归属后产卵。初始年龄为60～99乘1200刻，爆炸伤害每点减80刻。倒计时≤0且同世界主人距蛋严格小于64格才孵化，尝试驯服并坐下，继承带电，移除蛋。

**扩展边界**：附属可在倒计时归零时向主人提示成熟。客户端带电标志控制闪电层；驯服事件被否决也会出壳。

**纹理**：实测蛋图64×32，亮绿 #26AD19、黄绿 #57BF1F 交错。

**模型**：四个盒体共用 UV 起点(0,0)，中央6×4×6，顶部收至2×1×2；整体放大1.5倍。

**动画与反馈**：雷击置带电；渲染器仅此时叠加闪电层，UV 两轴按 (tickCount+partialTick)×0.01 滚动。孵化进度由服务端倒计时控制。

**原创变体**：归巢铃：成熟后主人首次回到附近时响一次，提醒接走幼体。

**待验场景**：成熟带电蛋与主人相距64格时不孵；移至63格，下一刻仅出一只带电幼体，铃响一次。

依据 `15e00d5b8cac`：[MutantCreeper.java](<https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantCreeper.java#L313>)、[CreeperMinionEgg.java](<https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinionEgg.java#L46>)、[CreeperMinionEggModel.java](<https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/client/model/CreeperMinionEggModel.java#L19>)、[CreeperMinionEggRenderer.java](<https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/client/renderer/entity/CreeperMinionEggRenderer.java#L19>)、[creeper_minion_egg.png](<https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/resources/assets/mutantmonsters/textures/entity/creeper_minion_egg.png>)

## Moog’s Voyager Structures

制图师塔把搜刮转成下一段旅程，缓解探索完一座建筑后漫无目的的问题。

**实现**：结构集间距83、分离46，起始池按1.21～1.21.8选1_21_0底座。局部(10,47,10)接塔顶，(8,11,8)容器引用制图塔表。地图池单抽，五种目的地各权重1、空项5；另一池固定普通地图；首池抽中空项时只能得到普通地图。

**扩展边界**：附属新增目的地标签和独立战利品表；保留版本池，防止误用1.21.9底座或挤掉空权重。

**纹理**：顶层NBT含153块蓝色和104块绿色混凝土、74块白色染色玻璃；无专用方块贴图，像素尺寸未证实。

**模型**：底座22×48×21，塔顶22×10×21；刚性拼接，方块几何和UV由原版提供。

**动画与反馈**：数据包未见专属动画。旧版覆盖层按玩家所在结构触发进度提示，未检查登顶高度。若要提示登顶，须另加高度判定。

**原创变体**：测绘接力：持普通地图到塔顶校准，若附近没有目标则保留原图。

**待验场景**：在塔底和塔顶分别持图校准；仅顶部且有目标时换图，无目标时数量和原图不变。

依据 `ddbbcd88e0c0`：[cartographer_tower.json](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/worldgen/structure_set/cartographer_tower.json#L2>)、[cartographer_tower.json](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/worldgen/structure/cartographer_tower.json#L2>)、[temp.json](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/worldgen/template_pool/cartographer_tower/temp.json#L3>)、[top.json](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/worldgen/template_pool/cartographer_tower/top.json#L3>)、[base.nbt](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/structure/1_21_0/cartographer_tower/base.nbt>)、[top.nbt](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/structure/1_21_0/cartographer_tower/top.nbt>)、[cartographer_tower.json](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/loot_table/cartographer_tower.json#L159>)、[on_cathedral_maps.json](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/data/mvs/tags/worldgen/structure/on_cathedral_maps.json#L2>)、[pack.mcmeta](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/pack.mcmeta#L4>)、[cartographer_tower.json](<https://github.com/Moog-s-Mods/MoogsVoyagerStructures/blob/ddbbcd88e0c0f855c782c67da5db173e00984822/src/main/resources/ov_old/data/mvs/advancement/cartographer_tower.json#L13>)

## Better Archeology / 更好的考古

村民化石兼做展架和灯，让考古收藏在合成后仍可参与布展。

**实现**：空手交互由服务端开单槽菜单；容器缺失抛异常。setItem→setChanged 读取默认方块亮度，写入0～15的 inventory_luminance 并通知更新；注册时以该属性发光。换成另一种方块时掉落库存。

**扩展边界**：原逻辑读取物品对应方块的默认状态。附属展品若需按点亮属性或物品组件发光，应另设亮度规则。

**纹理**：村民化石贴图64×64，骨灰褐 #9E9180 与暗褐 #7F7566。

**模型**：0号模型左腿2×12×2，绕Y轴22.5°，北面UV为[1,6.5,0.5,9.5]，U方向反转。

**动画与反馈**：手持物随库存更新静态重绘，东向绕Y轴−90°、缩至一半，未使用分帧计时；世界为空则跳过。

**原创变体**：策展谜题：依图录让三座化石分别捧起指定展品，全部正确时亮起展厅标识。

**待验场景**：前两座正确，第三座放入指定萤石，检查手中物、亮度和标识；取走后标识熄灭，拆除不重复掉落。

依据 `11c6e42d8f72`：[ModBlocks.java](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/java/net/Pandarix/block/ModBlocks.java#L45>)、[VillagerFossilBlock.java](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/java/net/Pandarix/block/custom/VillagerFossilBlock.java#L50>)、[VillagerFossilBlockEntity.java](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/java/net/Pandarix/block/entity/VillagerFossilBlockEntity.java#L34>)、[FossilInventoryMenu.java](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/java/net/Pandarix/screen/FossilInventoryMenu.java#L20>)、[BAFabricClient.java](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/fabric/src/main/java/net/Pandarix/fabric/client/BAFabricClient.java#L33>)、[VillagerFossilBlockEntityRenderer.java](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/java/net/Pandarix/block/entity/client/VillagerFossilBlockEntityRenderer.java#L29>)、[villager_fossil.json](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/resources/assets/betterarcheology/blockstates/villager_fossil.json#L3>)、[villager_fossil_0.json](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/resources/assets/betterarcheology/models/block/fossils/villager_fossil_0.json#L3>)、[villager_fossil.png](<https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/resources/assets/betterarcheology/textures/block/fossils/villager_fossil.png>)

## YUNG’s Better Dungeons

僵尸地牢用不同的烛色、数量和明暗打破连续墓龛的重复感。

**实现**：壁龛池以权重20收录5号模板；处理列表依次执行花盆、蜡烛、壁龛处理器。蜡烛处理器仅匹配海泡菜，按位置取得随机源，改为1～4根蜡烛，10%概率点燃，保留位置和NBT；原海泡菜数量不决定根数。

**扩展边界**：附属应使用独立壁龛池和处理列表。共用处理器只认方块类型，会误替换本想保留的海泡菜。

**纹理**：原版无染色、白、灰、浅灰、棕、绿、紫、黑八种蜡烛；该模块无对应PNG，像素尺寸未证实。

**模型**：5号NBT尺寸2×1×1，(0,0,0)是最终转空气的拼图块，(1,0,0)是两株非含水海泡菜。无独立模型UV。

**动画与反馈**：点燃状态只在放置结构时决定。火焰动画交给原版，模组未设置周期闪烁或逐帧时序。

**原创变体**：守夜人暗号：专用壁龛用烛数表示岔路顺序，点亮正确顺序才显示藏室提示。

**待验场景**：同一房间放普通和暗号壁龛，普通烛不触发；暗号烛按错无提示，按对后仅显示一次。

依据 `6333a5fc695b`：[cubby_prop.json](<https://github.com/YUNG-GANG/YUNGs-Mods/blob/6333a5fc695ba001a905a376229ae10a01562dba/YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/template_pool/zombie_dungeon/cubby_prop.json#L51>)、[cubby_prop_5.nbt](<https://github.com/YUNG-GANG/YUNGs-Mods/blob/6333a5fc695ba001a905a376229ae10a01562dba/YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/structure/zombie_dungeon/cubby_prop/cubby_prop_5.nbt>)、[zombie_dungeon_cubby.json](<https://github.com/YUNG-GANG/YUNGs-Mods/blob/6333a5fc695ba001a905a376229ae10a01562dba/YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/worldgen/processor_list/zombie_dungeon/zombie_dungeon_cubby.json#L2>)、[StructureProcessorTypeModule.java](<https://github.com/YUNG-GANG/YUNGs-Mods/blob/6333a5fc695ba001a905a376229ae10a01562dba/YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/module/StructureProcessorTypeModule.java#L47>)、[CandleProcessor.java](<https://github.com/YUNG-GANG/YUNGs-Mods/blob/6333a5fc695ba001a905a376229ae10a01562dba/YUNGs-Better-Dungeons/Common/src/main/java/com/yungnickyoung/minecraft/betterdungeons/world/processor/CandleProcessor.java#L24>)

## Fabric Carpet

用羊毛分流统计农场产量：箱子装满会让长时间测量失真，漏斗计数器直接消耗样品，按颜色汇总每小时产量。代价是样品无法回收，同色生产线也无法分辨。

**实现**：hopperCounters 默认关闭。开启后，HopperBlockEntity_counterMixin 在 ejectItems 入口沿 FACING 查 WoolTool 的方块到染色映射；命中才逐槽把整叠数量记入对应 HopperCounter、清空槽位并返回成功。按 Item 汇总计数，同一物品的不同组件组合会合并。服务器加载世界时 resetAll(..., true)，首次入账才启钟；/counter red reset 则立即重启该色计时。

**扩展边界**：只做报表时直接读取颜色总数的差值，避免重复拦截漏斗输出。若要保留产物，应另在真实转移成功后按实际转移量记账。清单归入 1.21.1，但此 Fabric 标签的构建属性写的是 1.21，移植前须核实目标版本的注入位置与描述符。

**纹理**：本例以原版羊毛本身标识通道，没有计数器专用贴图。包中模组图标为 512×512，非透明像素高频色为灰色 #999993、#9D9D97；羊毛纹理的实际尺寸与主色须另查所用资源包。

**模型**：漏斗朝向与相邻方块决定通道，不生成仪表模型；漏斗、羊毛的几何与各面 UV 沿用游戏资源，当前快照没有本例的独立模型或 UV 坐标。

**动画与反馈**：没有逐帧动画。查询时取主世界游戏刻差，realtime 则取经过毫秒数除以 50，分母至少 1 刻；每小时率按数量乘 72000 再除以刻数计算。服务器掉速时，两种口径会分离。

**原创变体**：做一个双线对照看板：红、蓝两路同时采样，分别显示游戏时与墙钟时的增量；遇到重置则丢弃跨重置区间，避免把负差误报为停产。

**待验场景**：在隔离测试世界启用规则并清零，让两个朝向红羊毛的漏斗分别输出 3 和 5 个同种样品。待输出后查 /counter red，应合计 8 且两漏斗清空；再关规则投 1 个，样品应留在朝向羊毛的漏斗内。

依据 `e8ea8494b1a1`：[gradle.properties](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/gradle.properties#L4>)、[CarpetSettings.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/CarpetSettings.java#L366>)、[CarpetServer.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/CarpetServer.java#L96>)、[CarpetServer.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/CarpetServer.java#L125>)、[HopperBlockEntity_counterMixin.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/mixins/HopperBlockEntity_counterMixin.java#L42>)、[WoolTool.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/utils/WoolTool.java#L124>)、[HopperCounter.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/helpers/HopperCounter.java#L65>)、[HopperCounter.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/helpers/HopperCounter.java#L114>)、[HopperCounter.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/helpers/HopperCounter.java#L177>)、[CounterCommand.java](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/java/carpet/commands/CounterCommand.java#L23>)、[icon.png](<https://github.com/gnembon/fabric-carpet/blob/e8ea8494b1a16715eaef623261e7b5c9158230a6/src/main/resources/assets/carpet/icon.png>)

## Immersive Portals / 沉浸式传送门

同维度异形门框配对：两个开口朝向或大小不同，手填旋转和缩放容易错位。旧版辅助方块方案把门框轮廓当作匹配条件，让服务器推导空间变换。

**实现**：服务端 MixinFlintAndSteelItem_CVB 在点击辅助方块时，以相邻格调用 activatePortalHelper → portalHelper.perform。坐标映射为同维度 1:1；NetherPortalLikeForm 检查源框与并发生成，AbstractDiligentForm 遍历形状变体、排除原位自配并记录旋转与缩放。PortalHelperForm 要求框内为空气、两端边框为辅助方块；生成时清除源框内部和两端各自的 firstFramePos，派生原门、翻面门及两者的反向门，共四个实体。

**扩展边界**：该物品首次在客户端使用会提示弃用并推荐 /portal shape sculpt，此 Form 的 getCodec 直接抛异常，接入数据包前需另行实现编解码。新工具可借鉴轮廓匹配，提交前先预览候选。辅助方块分支即使激活失败也可能返回 SUCCESS，配对后要核对两端的门实体。

**纹理**：辅助框纹理为 16×16，非透明像素中深灰 #333333、#3F3F3F、#232323 分别占 30、23、22 像素。该纹理用于实体边框；门内景象另查门户渲染流程。

**模型**：空变体指向 portal_helper，物品继承该方块模型；父模型 block/cube_column 提供整方块几何，顶底 end 与四侧 side 绑定同一张图。本地未覆盖逐面 UV，具体朝向由父模型决定；门洞轮廓由世界中匹配到的方块布局决定。

**动画与反馈**：框贴图没有配套帧表。可观察顺序是请求生成、查找另一端、回调生成实体；等待区块时还有源框完整性检查。未找到匹配而走新建框分支时会放置不含角点的边框并通知附近玩家。全程耗时取决于区块就绪和匹配结果。

**原创变体**：设计一把测绘尺：先在两端标出对应上边和比例，遇到多个等价轮廓时让玩家指定目标，确认后才由服务器重新核对两框并建立连接。

**待验场景**：在同一已加载区域放两座内部为空气、内径 2×3 的完整辅助框，确保附近无其他候选。从第一座内侧激活，核对生成的一组四门实体及两端往返落点；另用缺边的源框对照，交互即使成功返回也不应创建这组门。

依据 `c655bc804055`：[MixinFlintAndSteelItem_CVB.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/peripheral/mixin/common/nether_portal/MixinFlintAndSteelItem_CVB.java#L28>)、[IntrinsicPortalGeneration.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/peripheral/portal_generation/IntrinsicPortalGeneration.java#L48>)、[IntrinsicPortalGeneration.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/peripheral/portal_generation/IntrinsicPortalGeneration.java#L100>)、[CustomPortalGeneration.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/core/portal/custom_portal_gen/CustomPortalGeneration.java#L245>)、[NetherPortalLikeForm.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/core/portal/custom_portal_gen/form/NetherPortalLikeForm.java#L38>)、[AbstractDiligentForm.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/core/portal/custom_portal_gen/form/AbstractDiligentForm.java#L22>)、[PortalHelperForm.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/peripheral/portal_generation/PortalHelperForm.java#L23>)、[PortalHelperItem.java](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/java/qouteall/imm_ptl/peripheral/PortalHelperItem.java#L23>)、[portal_helper.json](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/resources/assets/immersive_portals/blockstates/portal_helper.json>)、[portal_helper.json](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/resources/assets/immersive_portals/models/block/portal_helper.json>)、[portal_helper.json](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/resources/assets/immersive_portals/models/item/portal_helper.json>)、[portal_helper.png](<https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/src/main/resources/assets/immersive_portals/textures/block/portal_helper.png>)

## Farmer’s Delight / 农夫乐事

六格明火炉灶：不同时间放上的食物要各自熟成，玩家又希望不打开菜单就看见空位。炉面直接陈列食材，服务端为每格独立计时。

**实现**：NeoForge 本体的 AbstractStoveBlock.useItemOn 先尝试灭火或点火，再检查炉面遮挡与营火烹饪配方。客户端只消费交互，服务端 placeFood 找首个空格、记录配方时长并拆入 1 件。serverTick 优先处理遮挡掉料；点燃时非空槽逐刻加 1，到期重查配方、生成掉落物并清槽，配方消失则退回原料。熄火时进度逐刻减 2，最低为 0。

**扩展边界**：允许营火也能制作时，优先加 campfire_cooking 配方。若要求炉灶独占，需为炉灶单独设置配方类型及查询入口。扩容时同步修改格数、每格位置、存档进度数组和烟粒子定位，避免食物重叠或错槽。

**纹理**：未点燃时正面、顶面各 16×16；正面以暗褐 #190804、砖红 #7C4536 为主，顶面偏铁灰 #494848、#3F3E42。点燃后分别改用 16×96 和 16×64 的竖向帧带，侧面与底面不切换。

**模型**：两个模型都继承 minecraft:block/orientable_with_bottom，整方块的前、侧、顶、底 UV 由父模型提供。北、东、南、西分别绕 Y 轴转 0°、90°、180°、270°。渲染器将物品移至局部高度 1.02，随朝向旋转后绕 X 轴转 90°，按横向 0、±0.3 与纵向 ±0.2 排成三列两行，用 FIXED 显示物品。

**动画与反馈**：正面 6 帧，每帧 3 刻，不插值，18 刻循环；顶面 4 帧，每帧 8 刻，开启插值，32 刻循环。点燃后的客户端粒子刻还会对每个非空槽独立抽样，20% 概率冒出 3 粒烟。火焰循环与出餐倒计时无关。

**原创变体**：做一块余温烤盘：熄火后让不同材质的盘面以不同速度散热，临近完成的槽位冒出短促白汽。服务端只改变槽位进度，客户端根据进度区间显示提示。

**待验场景**：使用烹饪时长大于 20 刻的同一配方，先放一份，点燃烹饪 10 刻后再放第二份；随即熄火 3 个服务刻，预期两格分别剩 4、0 点进度。复燃后第一份应提前 4 刻掉出，两格各出一份且最终清空。

依据 `dd8b9b0bfec9`：[AbstractStoveBlock.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/AbstractStoveBlock.java#L67>)、[AbstractStoveBlock.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/AbstractStoveBlock.java#L127>)、[AbstractStoveBlock.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/AbstractStoveBlock.java#L214>)、[StoveBlock.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/StoveBlock.java#L35>)、[StoveBlockEntity.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/StoveBlockEntity.java#L15>)、[AbstractStoveBlockEntity.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/AbstractStoveBlockEntity.java#L64>)、[AbstractStoveBlockEntity.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/AbstractStoveBlockEntity.java#L95>)、[AbstractStoveBlockEntity.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/AbstractStoveBlockEntity.java#L157>)、[DefaultStoveRenderer.java](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/client/renderer/DefaultStoveRenderer.java#L29>)、[stove.json](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/generated/resources/assets/farmersdelight/blockstates/stove.json>)、[stove.json](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/generated/resources/assets/farmersdelight/models/block/stove.json>)、[stove_on.json](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/generated/resources/assets/farmersdelight/models/block/stove_on.json>)、[stove_front.png](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/resources/assets/farmersdelight/textures/block/stove_front.png>)、[stove_top.png](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/resources/assets/farmersdelight/textures/block/stove_top.png>)、[stove_front_on.png](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/resources/assets/farmersdelight/textures/block/stove_front_on.png>)、[stove_front_on.png.mcmeta](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/resources/assets/farmersdelight/textures/block/stove_front_on.png.mcmeta>)、[stove_top_on.png](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/resources/assets/farmersdelight/textures/block/stove_top_on.png>)、[stove_top_on.png.mcmeta](<https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/resources/assets/farmersdelight/textures/block/stove_top_on.png.mcmeta>)

## Epic Fight / 史诗战斗

按输入选择翻滚方向，分别控制第一人称镜头和旁观者看到的全身姿态，动作结束后恢复碰撞尺寸。

**实现**：EpicFightSkills 注册 roll，将前滚、后滚依次交给 DodgeSkill。客户端 gatherArguments 按纵向输入非负或负写入索引 0 或 1，并结合横向输入和镜头朝向计算 yRot。施放状态要求着地、可用技能、不在水中、不攀爬且未乘坐。executeOnServer 先取默认动作，若当前动作集提供非空 DODGE_ANIMATION 结果则替代，随后同步播放并设置模型朝向。

**扩展边界**：只调消耗时先查技能参数中的 consumption（本快照为 4.0）。需要动作集专属表现时再核对 DODGE_ANIMATION 扩展入口；该实现对非空结果会再次调用选择函数，因此应让它无副作用且同参同结果，不在其中扣资源或播放音效。

**纹理**：技能图标路径按类别和注册名拼接。dodge/roll.png 为 32×32，非透明像素以冷灰 #95959E、暗灰 #626269 为主；这些数值描述界面图标，玩家皮肤尺寸和颜色需查人形网格实际绑定的纹理。

**模型**：前滚绑定 Armatures.BIPED。entity/biped 的骨架列出 20 个关节，蒙皮网格按头、躯干、四肢和外层衣物等分成 12 个部件；260 组三维位置、321 组二维 UV，U、V 均落在 0～1。位置和 UV 数量不同，导出时应保留分离索引，不能按位置强行焊接纹理接缝。

**动画与反馈**：前滚注册的过渡参数为 0.1，时间 0 触发客户端翻滚音。普通 Root 轨有 9 个键，时间从 0 到 0.6333；第一人称 Root 仅 4 键，另有相机轨 0、0.1、0.2167、0.35、0.6333。动作刻在两端请求 0.6×0.8 的碰撞尺寸，结束事件恢复；实际播放时长要结合播放速率和动作切换实测。

**原创变体**：设计低眩晕翻滚：保留第三人称完整动作及服务端时序，仅重做第一人称相机轨，用短暂下沉和回正表达翻滚，让地平线保持稳定。

**待验场景**：两名玩家在平地测试，施放者装备翻滚、资源足够且不启用动作替换。分别向前、向后施放，旁观者应看到对应方向，动作结束后碰撞尺寸恢复；再于跳起离地时尝试施放，不应启动新翻滚。

依据 `48910370c04c`：[EpicFightSkills.java](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/registry/entries/EpicFightSkills.java#L48>)、[DodgeSkill.java](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/skill/dodge/DodgeSkill.java#L61>)、[Skill.java](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/skill/Skill.java#L503>)、[Animations.java](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/gameasset/Animations.java#L755>)、[DodgeAnimation.java](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/api/animation/types/DodgeAnimation.java#L40>)、[Armatures.java](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/gameasset/Armatures.java#L48>)、[Meshes.java](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/api/client/model/Meshes.java#L48>)、[roll.json](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/resources/data/epicfight/skill_parameters/roll.json>)、[roll.png](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/resources/assets/epicfight/textures/gui/skills/dodge/roll.png>)、[biped.json](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/resources/assets/epicfight/animmodels/entity/biped.json>)、[roll_forward.json](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/resources/assets/epicfight/animmodels/animations/biped/skill/roll_forward.json>)、[roll_forward.json](<https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/resources/assets/epicfight/animmodels/animations/biped/skill/pov/roll_forward.json>)

## Flowing Fluids

玻璃瓶取浅水：只认水源会让半池水无法利用，直接允许取水又会让一层水反复装瓶。怎样允许跨格凑量，同时避免失败时白白扣水？

**实现**：启用模组且允许水时，MixinBottleItem 把 BottleItem.use 的 SOURCE_ONLY 射线改为 ANY，装水声播放前调用 FFFluidUtils.collectConnectedFluidAmountAndRemove，水量下限 2、上限 3。起点足量就只扣该格；否则按随机方向扩展候选，检查邻格能否向当前格流入，候选列表超过 40 即停。扫描先积累待执行操作，凑不够便返回 0，取消装瓶并返回 PASS；够量才执行扣水并让原版继续。ANY 放宽射线命中范围，装瓶仍需通过原版的流体类型检查。

**扩展边界**：给不同容器分别配置最低量和目标量，保留先计算后执行的接口。若还须校验容器余量或区域权限，应在执行扣水操作前逐格确认；40 限制候选列表长度，搜索半径需另设条件。多版本预处理会切换注入目标和返回类型，移植前须按目标构建复核。

**纹理**：该快照未提供此交互专用的玻璃瓶、水瓶或水面贴图，实际尺寸与主色需查原版和资源包中绑定的纹理。

**模型**：交互沿用 BottleItem 和原版装瓶结果，只修改流体量。此包内没有相应自定义几何或面 UV；瓶口尺寸和液面 UV 需查实际加载的模型。

**动画与反馈**：以装水声调用前为分界：不足时提前返回，成功时先改水量再继续原交互。未见独立装瓶帧序列；后续水面变化由流体状态驱动，按状态更新时间观察水面。

**原创变体**：原创变体“蓄水刻度杯”：按实际取到的 2 或 3 单位显示两档刻度，倒回时只归还记录的量，避免把最低成交量误算成满杯。

**待验场景**：在封闭单格水池中分别预置 4、1、2 单位水，向下使用空瓶。应依次得到水瓶并余 1、保留空瓶且仍余 1、得到水瓶并清空；前两项对应包内测试，第三项补测恰好达到下限。

依据 `303ca9978de5`：[MixinBottleItem.java](<https://github.com/Traben-0/flowing_fluids/blob/303ca9978de56ad077028fb8f32c8cafca26dd86/src/main/java/traben/flowing_fluids/mixin/mixins/MixinBottleItem.java#L29>)、[FFFluidUtils.java](<https://github.com/Traben-0/flowing_fluids/blob/303ca9978de56ad077028fb8f32c8cafca26dd86/src/main/java/traben/flowing_fluids/FFFluidUtils.java#L540>)、[CauldronAndBottleTests.java](<https://github.com/Traben-0/flowing_fluids/blob/303ca9978de56ad077028fb8f32c8cafca26dd86/src/gametest/java/traben/flowing_fluids/gametest/CauldronAndBottleTests.java#L100>)

## Neo Origins

起源之球的延迟扣费：玩家想预览新起源，不应因关闭选择器损失道具、等级或既有职业；多人争抢唯一选项时也需要明确扣费时点。

**实现**：OrbOfOriginItem.use 在服务端按配置计算等级费用，生存玩家等级不足则拒绝；通过后仅标记 pendingOrbCommit 并打开 origin 层。handleCancelOrb 清除待提交标记。handleChooseOrigin 先校验层、可选项、起源存在性和唯一占用；冲突时重开选择器。通过后 commitOrbUse 撤销旧起源能力、清除该层，非创造模式扣等级并在背包查找一颗球扣除，再增加使用次数、重置进化并清标记；随后才调用 OriginChangeService.change。职业层不直接清空，但依赖旧起源的职业仍可能失效。

**扩展边界**：提交前再次核对会话对应层、球和等级。当前扣球方法找不到球时没有失败返回，且扣费发生在 change 之前。扩展时让扣费与变更共享一次确认结果，显式处理失败回滚并保留取消路径。

**纹理**：静态图实测 64×64，非透明像素以奶白 #FFF2D8、棕褐 #7B6242 为主；动态条 128×512，以淡黄 #FEFEDC、金褐 #C29D60 和橙红 #CF724F 为主。32×32 是模型声明的纹理尺寸，解析 UV 时需换算到对应 PNG 的像素坐标。

**模型**：模型共 19 个元素。静态块从 [6,12,8] 到 [10,16,12]，北面采 #1 的 [0,0,2,2]；同处 z=8 的 4×4 零厚平面以 #2 的 [0,0,4,4] 和 [0,4,4,8] 区分南北两面。构建属性指向 1.21.1，但模型自报 format_version 1.21.11，仅作几何证据，未验证客户端兼容性。

**动画与反馈**：动态条按默认方帧推得 4 帧，每帧 128×128；元数据指定每帧 8 tick，顺序循环一轮 32 tick。动画贴在局部平面上，重选是否获批另查服务端选择校验和提交结果。

**原创变体**：原创变体“分岔罗盘”：预览时并排列出将失效的职业条件和新能力，只在玩家确认、服务端复核通过后翻转指针并扣费。

**待验场景**：生存玩家持两颗球、足够等级和一个不依赖起源的职业，固定正数费用。先打开再取消，核对球数、等级和两个层均未变；再选择可用起源，应只扣一颗和一次费用，职业保留。

依据 `4363c0b8a9d2`：[gradle.properties](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/gradle.properties#L14>)、[OrbOfOriginItem.java](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/content/OrbOfOriginItem.java#L27>)、[NeoOriginsNetwork.java](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L455>)、[NeoOriginsNetwork.java](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L982>)、[NeoOriginsNetwork.java](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L1082>)、[NeoOriginsNetwork.java](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L2197>)、[NeoOriginsNetwork.java](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L2323>)、[orb_of_origin.json](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/resources/assets/neoorigins/models/item/orb_of_origin.json>)、[orb_of_origin.png](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/resources/assets/neoorigins/textures/item/orb_of_origin.png>)、[orb_of_origin_anim.png](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/resources/assets/neoorigins/textures/item/orb_of_origin_anim.png>)、[orb_of_origin_anim.png.mcmeta](<https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/resources/assets/neoorigins/textures/item/orb_of_origin_anim.png.mcmeta>)

## Minecraft Comes Alive Reborn / 虚拟人生重生

红色橡木摇篮：婴儿既能作为物品存放，也可能是乘客实体。怎样让物品离开玩家背包后仍会成长，且取回时不会因背包已满而丢失？

**实现**：CribEntity.interact 优先把村民乘客转给玩家，其他乘客占用时返回 PASS。空床可接收当前选中槽的 BabyItem，写入跟踪字段 BABY 后从背包移走；也可让玩家携带的婴儿村民转乘。取物在服务端寻找空槽，满包只提示，成功时先写入副本再清空 BABY。物品用 Baby 标签存取，tick 转发 inventoryTick；物品或乘客占用时 hurt 拒绝破坏。

**扩展边界**：新增托管家具时把物品槽与乘客设为互斥状态，分别处理持久化和交接。若支持副手，应明确按交互手读取并移走同一物品；当前实现读取的是选中槽。

**纹理**：实体渲染先画橡木框再叠红床，均为 88×60；非透明高频色分别为木黄 #B99558、砖红 #AC2922。背包图标另用两张 16×16，先铺暗红 #6B1213 的床，再叠浅木色 #CDAC6F 的框，顺序与实体合成不同。

**模型**：Crib 根部床板 19×2×25，UV 起点 (0,0)；Bars 用两张 0×11×23 和两张 17×11×0 的薄面，分别从 (0,4)、(46,49) 取样。Frame 长边为 2×1×21，左右镜像共用 (25,27)。床中物品按 FIXED 上移 0.05、绕 X 轴转 −90°、绕 Z 轴转 180°、缩至 0.75 倍。

**动画与反馈**：setupAnim 为空，未见周期摇摆。摇篮每 tick 把物品交给 inventoryTick，客户端直接返回，服务端仅在世界时间能被 100 整除时把 BABY_AGE 加 100；首次更新发生在放入后首个满足条件的物品刻，等待时长随放入时的世界时刻变化。

**原创变体**：原创变体“值守织带”：每到成长节点就改变床尾织带的一段纹样，取出后清空显示。纹样只读取婴儿物品的年龄，避免家具和物品各维护一份计时。

**待验场景**：在持续加载的摇篮放入年龄已知的婴儿物品，跨过一次世界时间百刻边界，填满背包后尝试取回，应提示且床中物品仍在；腾出一格再取，只有一份物品，年龄比放入时多 100，床已空。

依据 `9df834dcf832`：[CribEntity.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/entity/CribEntity.java#L69>)、[CribEntity.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/entity/CribEntity.java#L100>)、[CribEntity.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/entity/CribEntity.java#L131>)、[CribEntity.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/entity/CribEntity.java#L178>)、[BabyItem.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/item/BabyItem.java#L168>)、[CribEntityModel.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/client/model/CribEntityModel.java#L22>)、[CribEntityRenderer.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/client/render/CribEntityRenderer.java#L35>)、[CribEntityRenderer.java](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/client/render/CribEntityRenderer.java#L90>)、[oak.png](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/resources/assets/mca/textures/entity/crib/frames/oak.png>)、[red.png](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/resources/assets/mca/textures/entity/crib/beds/red.png>)、[red_oak_crib.json](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/generated/resources/assets/mca/models/item/red_oak_crib.json>)、[oak.png](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/resources/assets/mca/textures/item/crib/frames/oak.png>)、[red.png](<https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/resources/assets/mca/textures/item/crib/beds/red.png>)

## Exposure / 拾光定影

相片冲印台：手动加印需要停在原帧，红石批量冲印需要自动过片；途中撤纸、缺光或输出被占时，不能先扣材料再发现无处出片。

**实现**：LightroomMenu 的普通按钮调用 startPrintingProcess(false)；服务端 neighborChanged 在闲置且变化邻格有信号时传 true。canPrint 检查所选帧、纸张、输出槽、染料和光照，通过后设置 PRINTING。serverTick 每次重检，条件失效即停止并清零。完成时 printFrame 先写结果，再扣纸和所需染料、结算经验并调用 onFramePrinted；仅自动模式推进到下一帧，末帧则在可退卷时退卷。这里不含创造模式直印。

**扩展边界**：新冲印工艺应把耗时、染料和经验与 PrintingProcess 一并定义，沿用开工和执行期间的同一校验。若要支持暂停续印，须额外记录底片身份、帧号和工艺，恢复时核对三者一致后才沿用旧进度。

**纹理**：底、侧、正、顶及工作态正面和顶面均为 16×16。空闲正面以木棕 #3F281B、灰紫 #38373D 为主，工作时高频色变为近黑 #191A1A 和炭灰 #242327；顶面两态都保留 #29272A。

**模型**：两态均继承 minecraft:block/orientable_with_bottom，沿用父级方块几何及面 UV，子模型未定义独立元素或裁切坐标。工作态只替换 front 和 top，底面与侧面不变。方块状态按北、东、南、西分别绕 Y 轴旋转 0°、90°、180°、270°。

**动画与反馈**：PRINTING 在两套静态面之间切换，显示工作状态。耗时 T 来自工艺配置，折射条件下使用普通工艺时为 3T。每 tick 进度加一后返回，达到目标后的下一次有效 tick 才出片；每累计 55 tick 且剩余超过 12 tick 时补一次工作声，另有起止声。

**原创变体**：原创变体“接触印样台”：把连续几帧缩印到一张校样纸上。先预览可排入的帧数，整张输出成功后一次性推进对应帧数，中途失光时保留底片位置。

**待验场景**：装入至少两帧的已冲洗胶卷并备足光照、纸和染料。手动印第一帧应出一张且不换帧；再给一次红石脉冲，中途取纸应停机清零且不扣染料。补纸后重新触发，完成时只再出一张并选中第二帧。

依据 `6b757575c097`：[LightroomMenu.java](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/java/io/github/mortuusars/exposure/world/inventory/LightroomMenu.java#L171>)、[LightroomBlock.java](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/java/io/github/mortuusars/exposure/world/block/LightroomBlock.java#L116>)、[LightroomBlockEntity.java](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/java/io/github/mortuusars/exposure/world/block/entity/LightroomBlockEntity.java#L108>)、[LightroomBlockEntity.java](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/java/io/github/mortuusars/exposure/world/block/entity/LightroomBlockEntity.java#L227>)、[LightroomBlockEntity.java](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/java/io/github/mortuusars/exposure/world/block/entity/LightroomBlockEntity.java#L361>)、[LightroomBlockEntity.java](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/java/io/github/mortuusars/exposure/world/block/entity/LightroomBlockEntity.java#L455>)、[PrintingProcess.java](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/java/io/github/mortuusars/exposure/world/lightroom/PrintingProcess.java#L10>)、[lightroom.json](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/blockstates/lightroom.json>)、[lightroom.json](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/models/block/lightroom.json>)、[lightroom_printing.json](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/models/block/lightroom_printing.json>)、[lightroom_bottom.png](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/textures/block/lightroom_bottom.png>)、[lightroom_side.png](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/textures/block/lightroom_side.png>)、[lightroom_front.png](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/textures/block/lightroom_front.png>)、[lightroom_front_printing.png](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/textures/block/lightroom_front_printing.png>)、[lightroom_top.png](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/textures/block/lightroom_top.png>)、[lightroom_top_printing.png](<https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/common/src/main/resources/assets/exposure/textures/block/lightroom_top_printing.png>)

## Combat Roll / 战斗翻滚

翻滚要在按下时立即位移，让旁观者看清方向。动作和充能各有计时，下一次能否翻滚看剩余次数与逐格充能进度。

**实现**：客户端 MinecraftClientMixin.tryRolling 检查可用次数、落地和饥饿等条件，按液体与地面修正方向，addVelocity 后由 RollManager.onRoll 扣一次，发 RollPublish 并本地播放。ServerNetwork 用发送者 ID 向可接收且非本人的追踪玩家转发 RollAnimation，另在服务端设置无敌时长、增加消耗并触发 PLAYER_START_ROLLING。旁观端按 ID 找到玩家才调用 RollEffect.playVisuals。该接收方法未展示对本地冷却的复核。

**扩展边界**：附加音效先检查本地与旁观端共用的 RollEffect 路径，避免再广播一次。需要改变玩法的奖励可监听服务端开始事件，并在服务端独立验证触发资格、间隔与可用次数。

**纹理**：HUD 前景 arrow.png 为 13×13，非透明像素以 #FFFFFF、#F4F4F4 为主，便于着色；arrow_background.png 为 15×15，以 #222222、#2F2F2F 为主，背景透明度独立配置。

**模型**：翻滚轨道驱动现有玩家的头、躯干、双臂和双腿，不另建皮肤网格或 UV。HUD 两层平面居中相差 1 像素；前景高度 h=round(13×full)，源 UV 从 (0,13−h) 取 13×h，目标顶边同步下移，箭头从底部填充而不压扁。

**动画与反馈**：roll.json 非循环，beginTick=1、endTick=10、stopTick=13；躯干 pitch 在 1、2、3、5、7、10 帧间线性变化，第 5 帧约 3.09 弧度。播放速率取 endTick/roll_duration，默认 10/8=1.25，按 beginTick 正弦淡入。充能则由客户端 tick 累加 RECHARGE/20，达到 round(roll_cooldown×20) 的阈值才恢复次数。

**原创变体**：原创变体“余步”：最后一格消耗后，箭尾保留一道空心缺口；只有下一格实际恢复时才闭合并轻响一次，让关闭闪光的玩家也能识别可用时机。

**待验场景**：两名玩家互相可见，操作者仅有一格且已充满，在平地短按一次后立刻再按。预期本人和旁观者各播一次，第二次不位移；开启常显 HUD 后前景自底向上恢复，重新满格才可再次翻滚。

依据 `42f01cd64cd4`：[MinecraftClientMixin.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/mixin/MinecraftClientMixin.java#L65>)、[ClientPlayerEntityMixin.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/mixin/ClientPlayerEntityMixin.java#L17>)、[RollManager.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/internals/RollManager.java#L27>)、[ServerNetwork.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/network/ServerNetwork.java#L20>)、[ClientNetwork.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/client/ClientNetwork.java#L12>)、[RollEffect.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/client/RollEffect.java#L20>)、[AbstractClientPlayerEntityMixin.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/mixin/AbstractClientPlayerEntityMixin.java#L50>)、[ServerConfig.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/config/ServerConfig.java#L12>)、[HudRenderHelper.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/client/gui/HudRenderHelper.java#L37>)、[HudRenderHelper.java](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/java/net/combat_roll/client/gui/HudRenderHelper.java#L149>)、[roll.json](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/resources/assets/combat_roll/player_animations/roll.json>)、[arrow.png](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/resources/assets/combat_roll/textures/hud/arrow.png>)、[arrow_background.png](<https://github.com/ZsoltMolnarrr/CombatRoll/blob/42f01cd64cd4fad2324996b6b7909d478b448411/common/src/main/resources/assets/combat_roll/textures/hud/arrow_background.png>)

## EnhancedVisuals / 增强视觉

镜头上的雨滴如果始终同样密集，低头看路会被遮挡，抬头迎雨又缺少反馈。让俯仰角决定新增雨滴的数量，已经落下的雨滴各自淡出。

**实现**：VisualHandlers 注册 rain；EVEvents.clientTick 经 shouldTick 进入 VisualManager.onTick，更新旧视觉并调用已启用的 RainHandler.tick。玩家脚部或包围盒顶部所在位置有雨才计算俯仰系数和生成间隔，满足条件后 addParticlesFadeOut。EVRenderer 在 shader 和 overlay 之后画 particle；这是客户端屏幕效果，不向世界生成雨滴实体。

**扩展边界**：先用 amount、delay、lookUpFactor、lookDownFactor 限制密度。独立雨滴样式应沿 visuals/particle/名称/名称0 开始连续编号，首图确定宽高比；若要保护准星，建议只在雨滴选点时排除中心区域，不改所有视觉共用的渲染器。

**纹理**：drop0.png 为 64×64，非透明像素以 #FFFFFF、#FFFEFF、#FFFFFE 为主；RainHandler 给 VisualTypeParticleColored 的默认色是 RGB(41,76,149)，即 #294C95。核对最终颜色时，分开检查白色源图和蓝色着色参数。

**模型**：VisualManager 随机选屏幕偏移，按类型给出的尺度缩放宽高，雨滴范围为 0.1 至 0.5；只有类型允许且调用方请求时才随机旋转。VisualTypeTexture 用四顶点平面，左上 UV(0,0)、右下 UV(1,1)，整图采样，不依赖方块模型或骨骼。

**动画与反馈**：默认 delay=0、amount=1；仰视 −90° 时系数为 3，每次生成 3 滴，俯视 90° 时系数约 0.1，约一成概率生成 1 滴。每批透明度曲线从第 0 tick 的 1 到第 100 tick 的 0，Visual.tick 逐步取值，失效后移除；离开雨区重置生成计时，不直接清空旧滴。

**原创变体**：原创变体“檐下余雨”：从露天走到屋檐下时，仅让已有雨滴沿屏幕边缘下滑并缩小，回到露天前不补新滴；连续跨过屋檐不重复生成过渡层。

**待验场景**：开启雨滴且保持默认参数，在下雨的露天区域分别正仰视和正俯视各 100 个有效客户端 tick，分别累计新增雨滴数，排除之前生成的残滴。仰视应显著更多；进入完全遮雨处后不再新增，再等超过 100 tick 应无残滴。

依据 `82b2cd72ea2a`：[neoforge.mods.toml](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/resources/META-INF/neoforge.mods.toml#L8>)、[VisualHandlers.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/common/handler/VisualHandlers.java#L25>)、[EVEvents.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/common/event/EVEvents.java#L75>)、[RainHandler.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/common/handler/RainHandler.java#L19>)、[VisualManager.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/client/VisualManager.java#L39>)、[VisualManager.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/client/VisualManager.java#L127>)、[VisualTypeParticleColored.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/api/type/VisualTypeParticleColored.java#L29>)、[VisualTypeParticle.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/api/type/VisualTypeParticle.java#L14>)、[VisualTypeTexture.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/api/type/VisualTypeTexture.java#L69>)、[VisualTypeTexture.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/api/type/VisualTypeTexture.java#L123>)、[Visual.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/api/Visual.java#L53>)、[EVRenderer.java](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/java/team/creative/enhancedvisuals/client/render/EVRenderer.java#L127>)、[drop0.png](<https://github.com/CreativeMD/EnhancedVisuals/blob/82b2cd72ea2a87b58ec83e9288e485130b59eee8/src/main/resources/assets/enhancedvisuals/visuals/particle/drop/drop0.png>)

## PlayerRevive

合作救援中，施救者离开后是否仍在救、进度是否保留、伤者何时出局，必须有一致答案。用服务端的剩余时间和救援进度两条独立数值驱动双方提示。

**实现**：NeoForge 的 ReviveEventServer.playerDied 检查启用条件、绕过伤害及已有倒地状态，符合条件的首次死亡转入 startBleeding 并取消死亡。EntityInteract 检查队伍与物品条件后加入救援者。服务端 PlayerTickEvent.Pre 调 Bleeding.tick，清退超距者并累计进度；先判 revived，再判 bledOut。ReviveUpdatePacket 将 UUID 和状态 NBT 发给本人及追踪端，客户端找不到对应玩家就不应用。

**扩展边界**：多人救援按人统计可观察 ReviveStartEvent、ReviveCancelEvent、ReviveCompleteEvent；若只给伤者结算一次，应在服务端观察 PlayerRevivedEvent，不按每名协助者重复发放。距离、离开后清零和暂停倒计时先用已有配置。

**纹理**：救援界面用字体绘制，颜色 16579836（#FCFCFC）、行距 15，未见专用进度贴图。唯一 PNG playerrevive.png 是元数据指定的 512×512 标志，非透明像素主色 #965F41、#014000、#302872。可选后处理采样当前画面，尺寸随渲染目标变化。

**模型**：倒地时使用玩家原有几何和皮肤 UV，Bleeding.tick 按需强制 SWIMMING，客户端也设置该姿态；收到非倒地状态时设置 STANDING。可选 blobs2 将主画面写入 swap 后再回写，顶点着色器由投影坐标 xy×0.5+0.5 得出屏幕 UV，没有独立倒地网格。

**动画与反馈**：默认剩余 1200 tick；有人施救时默认暂停倒计时，每人每 tick 增加 1，门槛 100，未加速且无自救时一人需 100 tick。超过 3 格移除协助者，默认保留进度；倒地期间每 5 tick 发送更新。客户端剩余低于 400 tick 有高紧张音乐分支，音乐可关闭；未见专用骨骼关键帧。

**原创变体**：原创变体“接力救援”：施救者离开时只把保留进度画成灰色虚线，并显示倒计时已恢复；新队友接手后按服务端下一次有效进度转回实线，不在客户端预支救援值。

**待验场景**：双人生存服使用默认救援参数，让一人因非绕过伤害倒地。另一人近身交互，进度约 40 时退到 4 格外；等一次同步应见进度停止、时间继续减少。返回重新交互，累计达到 100 时恢复站立并撤销救援提示，不应再触发失血死亡。

依据 `94c790133e91`：[neoforge.mods.toml](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/resources/META-INF/neoforge.mods.toml#L8>)、[ReviveEventServer.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/server/ReviveEventServer.java#L34>)、[ReviveEventServer.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/server/ReviveEventServer.java#L90>)、[ReviveEventServer.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/server/ReviveEventServer.java#L192>)、[PlayerReviveServer.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/server/PlayerReviveServer.java#L46>)、[Bleeding.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/cap/Bleeding.java#L48>)、[Bleeding.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/cap/Bleeding.java#L103>)、[ReviveUpdatePacket.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/packet/ReviveUpdatePacket.java#L21>)、[PlayerReviveConfig.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/PlayerReviveConfig.java#L65>)、[PlayerReviveConfig.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/PlayerReviveConfig.java#L145>)、[ReviveEventClient.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/client/ReviveEventClient.java#L54>)、[ReviveEventClient.java](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/java/team/creative/playerrevive/client/ReviveEventClient.java#L176>)、[blobs2.json](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/resources/assets/playerrevive/shaders/post/blobs2.json>)、[blobs.vsh](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/resources/assets/playerrevive/shaders/program/blobs.vsh#L11>)、[playerrevive.png](<https://github.com/CreativeMD/PlayerRevive/blob/94c790133e9193389a9f14bc901995dc7de789f2/src/main/resources/playerrevive.png>)

## Embers and Icicles

脆冰若一踩就碎，玩家无从判断风险；每 tick 都加深裂纹，又会把短暂停留算成多次踩踏。用四级可见裂纹和重复触发间隔提示剩余承载次数。

**实现**：1.21.1 对应的回移资源包含 common。ModBlocks 注册 BrittleIceBlock，默认 age=0。stepOn 只在 ServerLevel 处理未被豁免的 LivingEntity，且本位置不能已有排期。slightlyMelt 在 age<3 时更新客户端状态并播放裂响；age=3 再触发则无掉落破坏。破坏后 propagateMelting 检查六个面邻居，对同种方块各推进一次，未碎的邻居安排延迟；该方法没有递归扩散。

**扩展边界**：只改变哪些生物可以安全通过时，向 does_not_break_brittle_ice 实体类型标签追加值，保留已有 frostbite。若设计不同承重等级，应同时核对 AGE 的范围、四个模型映射和邻格传播规则，避免新增数值没有对应外观。

**纹理**：brittle_ice_0 至 _3 均为 16×16。非透明像素中冰蓝 #92B9FE 从 98、90、65 降至 48 个，末级深蓝 #779AEB 达 51 个；#A1C3FF 保留亮部。四张独立纹理用不同的深色覆盖率区分开裂阶段。

**模型**：blockstates 将 age=0 至 3 分别映射到同尾号模型，均继承 minecraft:block/cube_all 并声明 translucent。六面通过 all 使用同一阶段的整张方形纹理，几何及面 UV 继承父模型，子模型不另写坐标。1.21.1 物品模型固定继承第 0 阶段。

**动画与反馈**：有效踩踏依次使 0→1→2→3→破坏，首次开裂在低于 26 的条件分支请求 24 个方块粒子。排期延迟 24 tick 用于阻止 stepOn 连续触发；要验证空置期间的状态，离开后等满 24 tick 再检查 age。邻格传播直接调用 slightlyMelt，不经过踩踏的排期检查。

**原创变体**：原创变体“回声冰桥”：在末级碎裂前，朝桥两端各亮起一条短裂纹，提示下一步会波及哪些面邻格；仅预告，不额外改变邻格承重值。

**待验场景**：并排放置两块 age=0 脆冰，普通玩家短踩第一块后离开，空置超过 24 tick 应停在 1。每次等排期结束再短踩，第四次有效踩踏后第一块消失且第二块变为 1；另用标签中的 frostbite 单独踩新冰，应保持 0。

依据 `f95ec7c66f06`：[build.gradle.kts](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/build.gradle.kts#L45>)、[ModBlocks.java](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/registry/ModBlocks.java#L32>)、[ModTags.java](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/registry/ModTags.java#L21>)、[BrittleIceBlock.java](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/block/BrittleIceBlock.java#L28>)、[BrittleIceBlock.java](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/block/BrittleIceBlock.java#L68>)、[does_not_break_brittle_ice.json](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/data/embers_and_icicles/tags/entity_type/does_not_break_brittle_ice.json>)、[brittle_ice.json](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/blockstates/brittle_ice.json>)、[brittle_ice_0.json](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/models/block/brittle_ice_0.json>)、[brittle_ice_1.json](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/models/block/brittle_ice_1.json>)、[brittle_ice_2.json](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/models/block/brittle_ice_2.json>)、[brittle_ice_3.json](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/models/block/brittle_ice_3.json>)、[brittle_ice.json](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/datagen/1.21.1/assets/embers_and_icicles/models/item/brittle_ice.json>)、[brittle_ice_0.png](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/textures/block/brittle_ice_0.png>)、[brittle_ice_1.png](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/textures/block/brittle_ice_1.png>)、[brittle_ice_2.png](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/textures/block/brittle_ice_2.png>)、[brittle_ice_3.png](<https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/assets/embers_and_icicles/textures/block/brittle_ice_3.png>)
