# 同条件画面与预警核对

只处理已有文件，不启动游戏、不操作桌面。遵守[客户端测试授权边界](../SKILL.md#verification-scope)。没有授权时，请用户提供对应画面、加载记录和服务端日志，先完成可独立核对的部分。`fixture` 是合成夹具，`offline` 是离线材料，`client` 只用于实际客户端记录；脚本校验所填证据的一致性，不能证明记录真实或玩家能读懂。

在技能根目录运行[视觉核对工具](../scripts/visual_evidence.py)。默认输出 JSON，保存在本地，只向评审提交差异、缺口和必要画面。退出码 2 表示输入无效或不可比，1 表示缺项或疑点，0 仅表示完成所选统计或检查。只有图像命令需要 Pillow 和 NumPy。

## 限色核对

只在目标规定离散色板时使用。从同次原速序列定位峰值，取未缩放、未调色的最终不透明 PNG。先验要求覆盖的全域，再以 `--roi 左 上 右 下` 复核各预期色块内部，右下不含。单色区只传该色，避免明暗颠倒仍满足整体色板。

```text
python -X utf8 scripts/visual_evidence.py palette peak.png --colors 000000 FFFFFF
python -X utf8 scripts/visual_evidence.py palette peak.png --colors 000000 --roi 40 50 80 100
```

默认逐通道精确匹配，每个所列颜色都须出现。仅按事先确定的显示误差和允许的边缘过渡设置 `--tolerance`（8 位通道偏差）和 `--max-other`（范围外像素占比），查清残色位置，不能看完结果再放宽。无 HUD 的独立机位仅核对其自身。另看真实构图与恢复，极少量命中不能证明色块成立。没有原帧只报告样本特征。

## 连续运动

判断流畅性时，每路用于下结论的原速录像实采须至少 **24 FPS**。快速短促变化优先用 60 FPS 或能力允许的更高采样，按实际需要缩短取证片段。取同一路连续原始采集时间戳，以有效帧间隔数除以首末相隔秒数，分别核对关键段与全段。排除重复使用的旧帧、补帧与插帧，保留真实渲染但内容相同的帧以查停顿。另查相邻帧时差与漏采，关键变化被跳过须补录。时间依据缺失或采样不足时，只报告可见现象。达标后仍需看原速回放，逐帧区分采集掉帧、实际运动突跳与刻意停顿。

固定视角与参照，按实际渲染顺序跟踪同一前缘或运动点，跨过刻内插值归零和同步更新。对预期单向的区间用 `python -X utf8 scripts/visual_evidence.py trace segment.json` 或等效检查。示例为合成数据。

```json
{"source":"fixture","direction":"increase","tolerance":0,"frames":[{"frame":7,"time":2.9,"value":8},{"frame":8,"time":3.1,"value":9},{"frame":9,"time":3.4,"value":10}]}
```

`frame` 用原渲染帧号，`time` 是驱动该段的合成时间，`value` 是同单位的观测值，`tolerance` 取测量误差。内收用 `decrease`。缺帧补采，时间倒退先对照同步值和本地插值，位移倒退再分清整体和表面运动。原速另查骤跳和卡顿。刻意回弹分段判断，往复运动不套单向约束。轨迹数据不能证明最终显示。

## 先排除环境干扰

1. 选用可复制的专用基准世界，两个独立实例分别用相同快照的不同副本，不复用私人存档、配置目录或运行日志。固定游戏、加载器、Java、渲染后端、资源包、光影、粒子档位与其他前置。主对照每边只保留一个目标和相同前置。两组同装、按键重名和引导事件冲突另记为兼容性观察。不要并发操作同一活动建模工程。
2. 仅有 JAR 时先比对目录。下面的命令核对顶层非隐藏 JAR 的文件名和 SHA-256；若有 Fabric 描述文件，也核对 ID 和版本，识别改名混装。不会跟踪嵌套依赖、启动器注入、解析其他加载器元数据或证明实际加载。人工核准 `common` 确实仅为允许的前置。缺少运行日志不能宣称加载成功。

```text
python -X utf8 scripts/visual_evidence.py mods left/mods right/mods --targets north.jar south.jar
python -X utf8 scripts/visual_evidence.py texture left/skin.png right/skin.png
```

3. 有实测时逐组核对本次日志，记录实际加载清单、物理分辨率、亮度、时间、按键绑定、一次按下前后反馈和画面变化。按键相同不等于路由冲突；独立检查是否误触另一功能。不能从窗口配置推断实际截图尺寸。相同世界标识、视角或材料来源无法确认时，标为缺证，不凑成一对。

## 明暗从哪里开始不同

在每个实例根目录放一份 `run.json`，同级为 `mods/` 和图像。下面为合成数据格式，不是观测结果。另一份换 `copy`、`target` 和各自的证据字段。`source: "client"` 还必须提供 `target_id` 以及 `loaded`（本次日志中模组 ID 到版本文本的映射，包含目标与公共前置）；工具检查目标存在、Fabric 版本匹配、除目标外加载表一致。`load_evidence` 指向对应日志行，`key_feedback` 写实际反馈，另留存原始日志供复核。

```json
{
  "source":"fixture", "copy":"north-copy", "target":"north.jar",
  "load_evidence":"合成清单，无加载日志", "key_feedback":"夹具，无按键观测",
  "view":{
    "baseline":"arena-v1", "game":"example", "loader":"example",
    "resolution":[1280,720], "gamma":0.5, "time":18000, "weather":"clear",
    "camera":"第一人称，局部坐标 0,2,12，朝向 180,0，FOV 70", "distance":12,
    "packs":"默认资源，无外部光影", "lighting":"月光，方块光 0，粒子全开",
    "phase":"第一阶段蓄力", "tick":18, "roi":[480,120,800,600]
  },
  "stages":{"texture":"skin.png", "base":"base.png", "glow":"glow.png", "post":"post.png"}
}
```

```text
python -X utf8 scripts/visual_evidence.py pair left/run.json right/run.json --delta 8
```

`view` 必须逐项相同；固定渲染帧的刻内插值、姿态、距离、天空光与方块光、投影、背景和扭曲状态。以快照标识或摘要表示 `baseline`，`time` 是世界时间，`tick` 是动作相对刻。`roi` 为同一矩形的左、上、右、下像素边界，右下不含。每个画面阶段提供完整 PNG，不拼接、不另行拉伸或提亮。`texture` 是未经渲染的原始底图；依次对照 `base` 基础渲染、`glow` 在其上加入发光层、`post` 再开启技能后处理。缺少独立阶段时只跑已具备的检查，不把发光遮罩当作合成画面，不把关扭曲当作关闭后处理。

`mean_delta` 为右减左；`first_screen_difference` 只在三个屏幕阶段中找绝对均值差首次达到 `--delta` 的阶段。阈值按本次同条件重复取景噪声预先约定，示例数值不是通用标准。`repeated_files` 为相邻画面文件摘要完全一致的项，检查是否拿到旧帧，也可能确实没有可见贡献。加 `--full` 查看清单、各图摘要、有效像素、RGB 通道均值和亮度均值、P10、中位数、P90。统计 8 位 sRGB 编码值 `0.2126R + 0.7152G + 0.0722B`，Alpha 大于零时每像素等权，分位数线性插值。底图统计整张图集，不按屏幕占比，不是物理光照；屏幕矩形包含背景，轮廓差异会改变结果。不能据均值直接归因或判定质量。

回看白天与夜间、近处与远处，分别记录手臂、面甲、预兆能否分离和首次看出差异的阶段。局部高光可抵消暗部，必要时固定更小区域复测。先查该阶段的纹理、光照、透明度、发光混合或后处理，再决定是否改动，保留夜间材质区别。只有同一对象同一渲染阶段的预期与实得画面需逐像素比较时，才使用[着色器差分工具](../scripts/compare_shader_images.py)。

## 波前与实际命中

按招式、阶段、采样时刻和渲染组合分表。分别记录危险波、假动作和成功反制后的运动方向，按项目真实机制命名 `variants`，不适用项单列理由。先盲看并填 `read`，再揭示 `variant`。观察者需说出真假、方向与应对方式；单帧不能判断方向时检查前后帧。关闭扭曲也要检查保底粒子、声音与姿势是否独立可辨。

| 招式与阶段 | 站位、高差、遮挡与视角 | 预警起始、蓄力顶点、可打断刻 | 同刻服务端半径、波前中心、粒子半径 | 实际命中与恢复刻 | 盲读、画面与日志索引 |
| --- | --- | --- | --- | --- | --- |
| 每种波形分别填 | 记录玩家脚底与波源 | 记录声音、姿态和地面提示 | 统一世界单位和时钟 | 区分预期与实测、未命中与缺证 | 记录误读和不可见原因 |

将每种波形在平地 `flat`、台阶 `step`、斜坡 `slope`、墙后 `wall`、近距 `near`、远距 `far` 分别核对扭曲开 `on`、关 `off`、重载资源后 `reload` 和改变分辨率后 `resize`。重复同一波、站位和时点，仅变被测条件；重载和改分辨率时也要复查关扭曲情形，可另跑一表。记录遮挡是否合理，缺提示不一定是错误。将未测渲染模组、后端及光影组合单列，另按[兼容矩阵](shader-compatibility.md#verification-matrix)复查。

```json
{
  "source":"fixture", "variants":["real-out","feint","return-in"], "tolerance":0.25,
  "rows":[{"variant":"real-out", "scene":"step", "mode":"off", "resolution":[1280,720],
           "tick":20, "distance":8, "height":1, "server":8, "center":7.9, "particles":null,
           "expected_hit":true, "hit":true, "read":"real-out", "proof":"合成样例 1"}]
}
```

```text
python -X utf8 scripts/visual_evidence.py wave wave.json
```

示例只填 1 行，预期 `missing: 71`、`flagged: 1`，退出码 1。`distance` 是水平距离，`height` 为有符号高差；`server` 为该刻服务端规则半径，`center` 和 `particles` 为同刻可见波前中心与保底粒子半径，单位均为格，不填屏幕像素。二者不可见填 `null` 并注明遮挡或缺证。按插值、测量误差和采样间隔约定 `tolerance`。`expected_hit` 根据该招式的窗口、宽度、高差、遮挡和免伤条件确定；`hit` 由独立服务端记录确认，未知时保留整行缺项，禁止用半径代算实测。`proof` 定位日志刻与画面帧。检查分辨率变化、真假或方向误读、预期与实际命中冲突、半径偏差和缺失。摘要最多列前五个缺项与疑点；补证后重跑。合法遮挡、设计延迟、伤害后沿或隔刻发射粒子，须逐一用原始证据解释。
