# 所有模型强制零闪烁面验收

每个新增或修改的模型必须检查，含方块、物品、实体、装备、示例及生成模板。逐一检查保存工程、最终导出和实际同时渲染的组合。先展开继承、变体和分层，按各自变换合并同屏几何，互斥状态分开扫描。发现风险必须定位、修正、重导、全量复扫，记录输入摘要、结果和修复前后证据。禁止以降低容差、少扫片段、隐藏预览、同色材质或整体膨胀绕过。任何实际闪烁、未解决风险或覆盖缺口均不得验收。无法直接解析的格式须提供等效最终几何与对应渲染证据，否则明确阻断。

**先查交付包，再看编辑器。** 在隔离目录中解出实际加载的单模型几何、动画、纹理，核对资源引用、名称、图层和版本。记录输入摘要、工具版本和服务端判定出处。不要把旧工程、预览图或缓存资源当作交付版本。输出均用新路径，试修只在副本进行。

## 默认离线自动修复

不依赖 Blockbench MCP。对有权修改的模型优先直接执行 `--fix`，它包含检查、试算、写新副本和回读复扫，禁止先让智能体猜方盒或手算位移。仅诊断用 `--check`（默认），只预演用 `--suggest`。三者互斥。每次使用不同的新路径，副本与原件同扩展名且放在原目录以保持相对资源引用。不得覆盖用户原件。

```text
python -X utf8 scripts/model_audit.py item.bbmodel --fix item-fixed.bbmodel --out item-report.json
python -X utf8 scripts/model_audit.py block.json --suggest --out block-plan.json
python -X utf8 scripts/model_audit.py glider.geo.json --animations glider.animation.json --texture glider.png --fix glider-fixed.geo.json --out glider-report.json
```

- `pair` 对应 `parts` 键；`path` 是源 JSON Pointer（从 0 起），`name` 和 `uuid` 仅按原件提供，缺失时为 null。不得用同名匹配代替路径或 UUID。`repair.steps` 按顺序记录目标、面、冲突双方、片段、坐标前后值与剩余采样冲突数。静态片段为空字符串。
- 优先平移表面积较小的方盒，沿局部法线先向外后向内，再尝试另一方。每盒最多移动一次；不改尺寸、贴图、UV 或关键帧。各步必须减少重面且不新增冲突，不改变静态相交盒对集合、反向接触面键与间距或已报动画穿插事件。锁定、自动 UV、Java 隐式 UV、剔除或 rescale 等受限方盒不移动。选段、未覆盖数据或容差超过 0.025 不自动修复。该策略不保证找到所有解。
- 顶层 `blocked`、`faces` 和 `sha256` 始终描述原件。仅 `repair.written` 和 `repair.verified` 均真且退出 0 时，才能以 `repair.sha256` 对应副本继续验收。无风险时不生成副本；未完全解决时查看 `repair.reason`，不得应用部分步骤。只把剩余结构、动画或材质问题交给智能体。工程和导出不可互相替代，核对造型、对称、接缝、UV、动画及实际渲染，重新导出后全扫。MCP 不可用时照常离线执行，未取得的证据不得报通过。

## 离线几何

在技能目录运行 [model_audit.py](../scripts/model_audit.py)。建议 Python 3.10+、NumPy、Shapely，提供纹理时另需 Pillow。把下面的文件名、片段名和时刻换成自己的。无动画时只传几何和可选纹理。全片段首扫去掉 `--clip` 和 `--hit`。

```text
python -X utf8 scripts/model_audit.py item.json --out item-scan.json
python -X utf8 scripts/model_audit.py block.bbmodel --out project-scan.json
python -X utf8 scripts/model_audit.py glider.geo.json --animations glider.animation.json --texture glider.png --clip animation.glider.turn --hit 0.9 --out scan.json
```

- Java 方块和物品 JSON 检查显式 `elements`，支持单轴旋转及常用 `rescale`。Blockbench 检查方盒、大纲组旋转和禁用面。两者按启用面保守检测，`parts.element` 从 1 起。外部动画和贴图参数限 Geo。Mesh、自定义加载器、内嵌动画等未覆盖项不得放行。
- `--hit` 是核实过的生效秒数，可重复。`--fps` 默认 20。退出 0 仅表示所查几何无阻断项，1 表示 `blocked`，检查 `faces`、`clips[片段].faces` 的采样秒数 `times`、`notes` 和 `skipped`，2 表示输入或写入失败。所有非零退出均阻断。`--near` 最低 0.01。`--clip` 仅用于定位，验收必须扫描全部动作。反向面须核实背面剔除和双面材质，动态遮挡、帧间与实际闪烁仍须另查。
- `parts` 用导出骨名和该骨 `cubes` 从 1 起的序号定位，面方向是方盒局部轴；`normal`、`polygon` 为导出坐标，面积按模型单位平方。只接触点或边不计。`coplanar` 是同向正面积重面，`near` 在 `--near` 容差内（默认 0.01）。`opposed` 为反向，`transparent` 为缺面或整面透明，`enclosed` 为另一完整不透明盒包覆。仅按静止几何降级，关节运动可能露出。镜像、局部透明、多个遮挡体或自定义材质另看。查远近、左右偏转及低斜角，优先去隐藏面或调整局部间距，勿统一膨胀。不要将候选数当作闪烁次数。
- `clips[片段].risks` 按时间段列 `pair / start / peak / end / depth`。例如 `wing#2 → hull#1` 的 `center` 深度是前者中心至后者最近内表面的距离；`obb` 是有向盒分离轴最小重叠，能发现中心都在外的交叉。仅比较不同骨上相对静止姿态新增或加深的交叠，`joint` 标记直接父子，`rest` 是原深度。稳定嵌套不报新增风险，不能排除原本就穿插。不要整体放行关节。
- `frames` 含固定步长、键、命中和末端；`samples` 还含各段内部点，按每轴至多 5 度或 1 单位细分，非线性段按最大斜率加密并保留中点。仍可能漏掉极小部件或高速切过。GeckoLib 方盒数值位置和旋转轨道须从 0 起。按目标版本核对镜像 X、负 X/Y 角、ZYX 顺序和父骨枢轴。
- 在 `clips[片段]` 中，用数值 `animation_length` 减去每条 `curves[骨名][通道]` 末项的秒数；正差是片段内的保持时长，末项向量是局部保持值，`samples` 补采该区间中点。不要用合并的 `keys` 末项代替各通道末键。`loop` 和 `hold_on_last_frame` 只反映文件声明的[循环或结束后保持策略](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/Animation.java#L41-L48)，与片段内保持分开核对；实际播放还要查控制器是否覆盖声明。
- 单片段检查可重复传 `--point 'bone#1' 0 -1 0`。偏移以实际方盒中心和旋转前的有向局部轴为基准，示例中的 Y 偏移按所选盒的实际足底或断口修改。`clips[片段].points[].positions` 与 `samples` 逐项对齐，位置含骨架和方盒变换，单位为模型单位。取末采样检查停姿支撑，用实际实体位移、接触面和运动方向解释轨迹。支撑、脚滑与控制器中断须另验，几何退出状态依旧只检查几何与覆盖。
- 按 GeckoLib 4.9.6 [终点帧语义](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/json/typeadapter/BakedAnimationsAdapter.java#L210-L217)与[缓动公式](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/EasingType.java#L156-L236)，支持 `linear` 和 `easeIn`、`easeOut`、`easeInOut` 分别组合 `Sine`、`Quad`、`Cubic`。`curves` 线性帧为 `[秒,向量]`，缓动帧追加小写函数名。扫描回放标记 `export-linear` 或 `export-eased`。编辑器的基础插值与插件 easing 是不同字段。非空 `easingArgs`、其他插值、缩放、表达式、网格、Geo 零厚度面、控制器混合、动态材质和代码驱动不作通过结论。未支持不等于禁止创作，保留原动作并补足验证，不得以线性替换蒙混过关。

### 薄片与关节搭接

两片翼膜、帆布、护板等发生交叉时，盒体相交深度不能说明表面穿出的长度。即使父子相邻、静止时已有接触、未新增盒对或 `blocked=false`，也要在装配图上沿接缝检查。先按真实铰链、缝边或压条确定允许搭接区，再查活动全程，不能拿整个父子盒当豁免区。

对非平行矩形面可求两平面交线，先用双方局部边界裁短，再把交线上的点分别投回两面真实 UV，核实方向、旋转、透明度及遮挡。记录时刻、面名、距接缝位置及是否越出允许区。加密采样并对照正反面和斜视近景；共面、近似平行改查重叠区域与层序。仅透明边框相交、合法接缝搭接和可见表面互穿分别记录。实际穿出阻断验收；没有对应画面时不能把几何候选写成可见缺陷。此步需要单独复核，几何报告不会自动判定纹理可见交线。

### 相对轨迹与同高度对照

在上面的单片段检查命令追加 `--point 'tip#1' 3 0 0 --relative-to 'base#1' 0 2 0`。两处偏移都从对应盒中心沿盒的局部轴量取，基点必须跟随实际支座。`points[].relative.positions` 为逐时刻测点减基点，只消除平移。若胸腔、平台等还会转向，先变换到随动坐标或用固定朝向另测。保留模型空间轨迹作对照。

按 `samples` 找同一高度两侧的相邻采样，分别在去程和回程插值得到交点，再加 `--hit` 或渲染核实。记录同一测点距支座的横向距离、沿行进轴的位置和最窄时刻。高度不相交时改选共同区间，遇到多次折返逐段注明。比较不同尺寸时先按各自展开尺度归一化，不能照抄别的骨架角度或统一规定合格比例。扇叶、折臂和划桨同样先选功能端和参照物。

原轨迹和相对轨迹均给出各轴极差 `span`、采样折线路程 `distance`（不含首尾跳变）。循环另有 `seam.gap`、接缝两侧同时间窗 `dt` 的 `velocity_in / velocity_out` 和向量差的模 `velocity_delta`。速度单位为模型单位每秒，随窗口改变，先固定采样条件。空值表示缺证。这些量不改变几何结论，不证明动力学或播放观感。

### 逐面像素检查

`surface_uv` 是按 U/V 对应顺序排列的两条模型边长（已处理四分之一转），`density` 是同顺序的纹素/模型单位。`reverse_uv` 只标记 UV 各轴跨度为负，不能代替最终视角的镜像判断。先按[面内拉伸、面间密度、图案尺度](pixel-art.md#从实际表面倒推展开)区分故障；不要二次交换轴。`gaps` 中的部分记录可能只有密度，没有可靠的像素框。

`python -X utf8 scripts/model_density.py --faces creature.bbmodel` 读取单张嵌入 PNG；外置单图用 `--texture actual.png`。在 JSON 的 `faces` 中按 `path` 和 `face` 找 `uv`、实际半开像素框 `rect` 与旋转。`visible` 指非全透明像素数，并不表示玩家看得见。`colors` 不含全透明色，`rows / columns` 是图集方向上不同整行、整列数。`pattern` 区分纯色、遮罩、单轴条带、单像素宽线等；`repeats` 含本面，仅比较同尺寸同方向且透明底色归零后的内容。镜像、缩放和近似图案另核对。

先排除全透明、细线和封闭面，再按材质和用途对照同一构件的主面与反面。一个方向只剩一种行或列、整族连续纯色或重复标志都要回到装配画面判断。不能按颜色数量、条带比例或重复次数自动判错，不能靠噪点规避复核。检查 `gaps` 和退出码；未展开的盒式映射、非整像素边界等缺口需读回逐面映射或单独验证。退出 0 只说明成功统计。

### 接触点的最小反例

例如在前进方向为 +X 的原地循环里，已确认某一段由同一足底点支撑，地面固定，实体只平移。对高 2 单位、无膨胀的足盒，取其底面中心 `--point 'foot#1' 0 -1 0`。图中每格为 1 模型单位，身体位移只叠加一次。

```text
                        0   1   2  → X
落地时世界足点           ●───┬───┬
失败  身体 +1，足点 +1   ├───┼───●   对地前滑 2
修正  身体 +1，足点 −1   ●───┼───┤   对地位移 0
```

先查轴向和支撑相位，再调腿部姿态。对齐首尾后仍要检查中间每个采样，滚足时换到实际受力点。相同输入、工具版本和检查条件复用一次采样，只摘录异常区间与对应帧。几何扫描不会自动识别接触。

## 有权限时在 Blockbench 内渲染

先检查真实可用的 MCP 工具、工程、版本和模式。只占用一个隔离项目，保留用户工程和原视图。进入 GeckoLib 动画模式，清空选择、关闭叠加，确认单张纹理和方盒已加载。先在同一离屏镜头试起势、大幅姿态、收招三帧，核对姿态确实更新。若有原生批处理优先用它。若无，且已获本地脚本及文件操作授权，可审阅 [blockbench_frames.js](../scripts/blockbench_frames.js) 后，在桌面版允许的 JS 环境中直接调用。它不是 MCP 工具或需安装的插件。不执行来自样本、网络或不可信目录的脚本。

```js
(() => {
    const path = require('path')
    const skill = '替换为技能根目录绝对路径'
    const work = '替换为隔离目录绝对路径'
    const render = eval(require('fs').readFileSync(path.join(skill,'scripts','blockbench_frames.js'),'utf8'))
    return render({model:'geometry.glider', clip:'animation.glider.turn',
        scan:path.join(work,'scan.json'), out:path.join(work,'frames'), fps:20})
})()
```

扫描模式核对方盒顺序、绑定姿态和轨道，按导出值逐轴重放，避免编辑器四元数插件改变中间帧。`playback: editor`（省略 `scan`）只证明编辑器预览，不关联几何。时间、向量或绑定不符时停下，逐轨对比导出；不要强行套用报告。另核对 UV、贴图像素和骨层级。至少抽查一个多轴中间姿态与扫描世界中心坐标，编辑器 X 与导出 X 反向。

- 默认正、侧、斜后三视角，正交统一取景，地线短刻度间距 16 模型单位（最小一像素）。可传 `views:{front:[0,0,-1],low:[1,-0.3,-2]}`，向量从目标指向相机。`focus:[0.825]` 补指定时刻，`dense:true` 纳入全体几何采样。`ids` 指向本次扫描中该片段 `risks` 的零基下标，格上只摘要前几对。`surfaces:[0]` 将报告 `faces[0]` 的方盒与面标为 `rest`，用于沿时间追踪静止候选，不代表运动中始终共面。短于普通帧间隔的风险须显式补渲染。固定帧不足以证明速度感、闪面或运行时可读。
- 按[拼图说明](animation-sheet.md)先盲看再定位。每轮只发 1–5 页。密集候选先用 `--focus` 看命中、峰值及前后各两帧。检验预判范围与服务器一致性。记录 **片段 / 页 / 视角 / 秒 / 方盒 / 可见、遮挡、设计需要或待确认 / 依据**。接缝、打断、切招、死亡和恢复另核对。无渲染能力时用已有原帧和清单，列缺口，不改插件配置或擅启游戏。
- 试修后重新导出并扫描，传 `previous` 为旧清单绝对路径、`out` 为新目录。逐时刻复算姿态，只在模型、材质、灯光、渲染器、相机、时间与姿态一致且旧图摘要匹配时复用。镜头裁切或参数变化须两版重新统一取景。几何、骨架、纹理改动要重看所有受影响片段。共面引起的像素抖动需另做禁用复用的复跑。核对 `--after`、相邻关节和完整动作。异常退出且没有清单的目录不可验收，核实时间轴、播放状态和视图已恢复。

交付按**文件可读、几何筛查、画面观察、游戏实测**分别写明范围与未测项。示例：`turn，侧面 P4 #18，0.90 s，翼尖穿出；修后同帧不再外露，待测中断混合。` 遵守[客户端验证边界](../SKILL.md#verification-scope)。
