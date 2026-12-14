# 动画序列看图与复查

已有 PNG 和渲染清单时，从技能根目录运行 [animation_sheet.py](../scripts/animation_sheet.py)。需要 Python 3.9+ 和 Pillow 10.1+。它只拼接本地画面，不启动应用、不上传图片。每次 `--out` 指定新目录。生成失败时，缺少 `index.json` 的目录不能用于验收。

## 先盲看完整动作

```text
python -X utf8 scripts/animation_sheet.py frames/manifest.json --out blind --blind --limit 3
python -X utf8 scripts/animation_sheet.py blind/index.json --reviewed 1 2 3 --note "P2 V2 #18 0.90s 左脚离地，疑似滑步。预计向前横扫。"
python -X utf8 scripts/animation_sheet.py blind/index.json
```

首条命令生成所有页，只列出本轮待看的文件。每轮取 1–5 张，默认最多 5 张。**盲看时只给观察者匿名 PNG 和命令摘要**。原目录、索引和几何报告会暴露动作、分组或风险。盲看页只用 V1、V2 等代称视角，隐藏招式名、版本与事件。首次看图先独立记下重心、脚底、关节、惯性、突然复位或可见穿插的时点。从蓄力停顿、加速、余势判断方向、范围与可躲时机，再对照实际命中。专测识招时另取命中前片段，避免后续画格泄露答案。

看完才用第二条命令填**实际看过**的整页页码和观察记录。每轮可附 `--seconds 12.4 --visual-tokens 830`，仅填实测值，缺失留空。重复看图单独计一轮，覆盖不重复累加。第三条命令只查询，不回填。建议同一索引串行记录。按 `p0001.png` 起的页码继续，直到输出无待审页。多视角以每 40 个采样为一段，同段依清单视角顺序排页，每格 256×256，从左到右、从上到下读。盲看和标注页的进度各自独立。

识招预测必须使用另一批未看过全片的观察者。用 `python -X utf8 scripts/animation_sheet.py frames/manifest.json --out cue --blind --before 0.9`，把示例秒数换成已核实的首次释放或命中时间。严格排除该时刻及之后的帧；只转交匿名页，不发命令、目录或索引。索引保留原始总帧数 `source_frames`，此处覆盖率只针对截取的区间。先封存回答，再看完整动作。比较修正前后时不得混用编辑器预览与导出逐轴回放。

## 关联风险并复查修正

```text
python -X utf8 scripts/animation_sheet.py frames/manifest.json --out marked
python -X utf8 scripts/animation_sheet.py frames/manifest.json --out check --focus 0.9 --crop side 96 32 352 288 --after fixed/manifest.json
```

- `sequence` 是全身序列。格下的 `#` 是按时间排序后从 0 开始的采样序号，秒数保留四位小数，精确值见索引。K、H、R、D 分别代表关键帧、实际命中、几何候选和加密采样。D 包括与上一帧间隔小于标称采样周期的额外采样。按秒对齐逻辑刻，20 TPS 下第 18 刻是 0.90 秒。不能把采样序号当作游戏刻。
- `zoom` 默认逐个放大带 `risks` 的时点。候选密集时可重复传 `--focus 秒数`，只放大选中的精确时点，未采样时报错。每视角一行，首格用框标出全身位置，后五格是中心与前后各两个**实际采样**。循环时跨接，非循环边界不足时显示 `Partial window`。各视角默认裁取中央一半边长，可按原图像素重复指定 `--crop 视角 左 上 右 下` 覆盖清单，左上为原点，右下不含。裁剪框固定为正方形，先确认包含目标和相邻结构。
- `compare` 将每个视角修正前后上下排列，沿用原裁剪框。焦点页眉的 BEFORE、AFTER 和各行的 R 分别取自对应版本。`none listed` 仅表示该帧未列候选，不能据此认定已解决。原版无风险也未指定焦点时，逐组对照全身。两份清单须同模型、片段、帧率、循环设置、相机参数和全部采样时刻。若改动关键帧时间，按两版时刻并集补渲染。核对两版 `revision`，同版重放只能作对照。检查原部件、相邻关节和整体轮廓，并另审修正版完整序列。
- `seam` 按末三帧、首三帧并排看循环接缝。动作切换需另对齐收招与下个起势。速度、闪面、运行时混合、代码驱动和玩家视角证据不足时，列明需连续播放、变角度或实机复核。遵守 [客户端验证边界](../SKILL.md#verification-scope)。

每个候选记录片段、页码、视角、帧号、秒数、部件与可见依据。分别标明可见、被遮挡、设计需要或待确认。修正后再写已解决、仍存在或待确认。几何候选本身不能证明画面有缺陷。

## 清单与追溯

清单用 UTF-8，以下只展示一帧。每帧包含所有视角的同尺寸正方形单帧 PNG，路径相对清单所在目录。`time` 为不重复的非负秒数。`key`、`hit`、`dense`、`risks`、`crops` 可省略。如提供 `digests`，按视角写原始 PNG 的 SHA-256。将几何报告的骨骼与方块编号填入对应**实际采样时间**的 `risks`，按区间逐帧关联，未覆盖的候选另列。相机字典由渲染端记录固定取景、投影、光照和背景。截帧完整性、镜头实际一致性及候选位置仍需从渲染记录和画面核实。

```json
{"model":"geometry.glider","revision":"rev-a","clip":"animation.glider.turn","fps":20,"loop":false,
 "cameras":{"side":{"yaw":90,"size":512}},"crops":{"side":[96,32,352,288]},
 "frames":[{"time":0.9,"key":false,"hit":true,"images":{"side":"side/0018.png"},"risks":["wing#2 → hull#1"]}]}
```

本地 `index.json` 中，`pages` 按页记录类型、视角、采样序号、时段、尺寸和图片摘要。用 `sources[0].frames[序号].images[视角]` 回查原图，修正版用 `sources[1]`。`manifest` 相对输出目录，跨盘时只保留文件名，结合 `sha256` 找回清单。`rounds` 保存每轮观察与成本，`build_seconds` 仅计本次拼图耗时。回填时核对所选页摘要。

`coverage` 按原清单中已审的全身序列格数占全部“采样 × 视角”的比例统计。`pending_ranges` 按视角列未审帧段，放大、接缝和对照页另按 `reviewed_pages` 查。比如两视角各 81 帧，审完第 1、2、5 页为 81/162，仍需第 3、4、6 页。即使全身序列达到 100%，还要报告采样缺口、未看细节页、剩余问题与实机待测项。
