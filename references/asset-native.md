# 原生工作稿、导出和回执

先按[资产管理](asset-manager.md)用原名、别名、资源 ID 或路径查 `inspect`。续作沿用原生项目；首次接入用 `scan` 核对已有文件，确认属于同一件后按 `create` 的 `register:true`、`files:[{role,path}]` 原位登记。`source` 是可编辑源或分层快照，`native` 是由原生工具托管的文件，`export` 是正式输出，`preview` / `evidence` 分存预览与验收材料。只选本次要改的文件和联动输出一起 `checkout`。同名、同图或同摘要不能单独判定归属。

## 从原工具回到工作单

1. 读 `checkout.files` 的 `selected`、`role`、`path` 和 `copy`。`path` 是正式逻辑路径，普通文件写 `copy`；画板和 Blockbench 已绑定的导出目标预留空路径，尚未导出的项仍读正式版。托管源由原编辑器原位保存，**动笔前**查 `protectedNative`：AI 自制源直接续作。仅需修改其中列出的原件时，用 `native` 加 `prepareEdit:true`，在用户核对 `plan.inPlaceEdits` 并同意后再编辑；仅查看或只改输出时不要申请。原生工具需要相对路径时按**该工具的工作区**换算，不能把临时路径写进游戏配置。
2. 每次交接、导出或恢复先让当前原生工具读回工程和版本。用真实值替换示例占位符，将工作稿关联到本单：

   ```json
   {"action":"native","args":{"asset":"<资产ID>","work":"<工作单ID>","token":"<本次编辑凭证>","native":{"tool":"pixel_bench","project":"ink_gem","revision":7}}}
   ```

   `token` 只放在本次工具调用的 `args`。可在 `native` 附 `source`、`outputs`（相对路径、相对路径数组）和裁剪的 `receipt`；不传规划令牌、恢复凭证、登录信息、原图或整份会话。登记后用 `status` 查看工作稿。版本或文件变化要重读、重验；重报句柄或只改 AI 稿不会撤销同一单内未变原件的决定。
3. 首次绑定或旧稿重导，先用 `native` 返回的 `exportTargets` 按正式逻辑路径取未占用目标。目标已有草稿时，在 `args` 中加 `prepareExport:true` 再取新目标，旧稿保留，切勿继续用旧的 `copy` 或索要临时文件的覆盖授权。实际输出后核对路径、摘要、配套文件与同版回执，按[交付验收](delivery-review.md)核验，AI 自制稿由持锁者直接 `commit`。预演、排队中、部分成功、候选或失败的结果不能充当导出回执。工作中断按原工作单恢复，勿另建同名工程或直接覆盖外部改动。

DSH 的资产工具按本轮原生读写回执核对工程版本和变更后的输出。无该宿主时，`python -X utf8 scripts/asset_manager.py native --root <项目> --state <本轮验收目录> --args -` 从标准输入读取上例的 **args 对象**；CLI 只登记，不绘图、驱动编辑器或签发工具回执。

## 只读当前制作方式对应段落

**AI 像素绘画板。** 从第一笔就用当前会话的 `pixel_bench` / `pixel_draw` 实时创作。续作用 `list`、`context`，例如 `{"action":"context","project":"ink_gem"}`。`project` 用短 ID，`revision` 是非负整数，写入的 `base` 取最新版本；同稿串行，冲突重读，尊重选区、暂停、锁和用户候选裁决。不要扫描、编辑或搬运画板私有目录。

- 分层源用 `export` 的 `kind:"project"` 导出 `.pixel.json`；正式图片用 `kind:"png"` 原尺寸导出；帧动画用 `kind:"animation"` 并把 `.png` 和 `.png.mcmeta` 一起列入工作单。取最新 `exportTargets` 中的 PNG 目标，配套文件由画板按同名生成，核对两项都在本单内。放大预览单独保存。
- 每组先 `plan:true` 核对 `files`。若临时目标已有文件，先按上文换新目标并重新规划；空目标由 AI 以新 `operationId`、同版和画板规划令牌提交 `plan:false`。只在用户选择直接覆盖已有原件时才走画板自身的确认流程。正式回执可提取 `ok:true,project,revision,plan:false,files:[{path,bytes,sha256}]`，不保存令牌。

**Blockbench / 动画。** 已有工程用 `bb_list`、`bb_attach` 绑定原 UUID；已关闭的可信自包含源可用 `bb_load` 打开。重开如分配新 UUID，DSH 核对同一托管源的加载路径和原摘要后再用 `native` 关联。修改、预览和导出沿用同一标签。动笔前用 `bb_inspect({project,section:"summary"})` 核对保存状态、源位置与末行 `project=… revision=…`；修改后登记最新 `{"tool":"blockbench","project":"<工程UUID>","revision":"12"}`。只读回执不能采纳外改。托管目录默认 `blockbench-assets`，可由工作区 `blockbench.config.json` 的相对 `assetRoot` 指定。按“源工程”“保存位置”和“资产”回执登记 `.bbmodel`、`textures/` 下的贴图及实际托管的 `.animation.json`；不整体合并或自动清理目录。

- `bb_export` 锁定同版导出副本；主 `codec:"project"` 可用 `also` 带 `gecko_geometry`、`animations`、`texture`，也可按实际格式分别导出到已选 `copy`。多图显式选纹理；只在确认替换并持有匹配的原导出摘要时用 `ifMatch`。核对“已保存”行的路径、编码、字节数与 SHA-256；结构化回执可取 `project,revision,assets,data.savePath` 或 `data.saved:[{codec,path,bytes,sha256}]`。排队仅按原编号 `bb_status` 续查。
- 保留原生骨架、控制器和轨道，按[模型和动画](animation-authoring.md)复查烘焙后的实际输出。游戏路径按加载器、版本和消费者确定，例如 [GeckoLib 的资源根](community/geckolib/rendering.md#重载边界和失败语义)。GIF 预览与游戏动作文件分开保存。

**声音、其他编辑器与实机证据。** 原生项目用实际工具名、稳定的项目标识和可重查版本登记，分列授权声源、工程、混音稿、游戏声音与 `sounds.json`；按[声音复听](sound-review.md)核实解码和听感。独立音频或视频保留其原格式。实机只在获准且需要时按[媒体归档](minecraft-mcp-evidence.md)取证；`tool:"minecraft_mcp"` 的 `project` 取实际 `mediaId` 或 `originalMediaId`，版本用该件的实际摘要、录制编号或固定的归档标识。可提取 `receipt` 的 `media_id/record_id` 或 `mediaId/recordId`、`frames`、`coverage` 等，原始归档、机位、索引和缺帧情况在验收证据中保留。不要为登记重录。

## 文件检查的范围

扫描只列候选，保持原位置和原格式。资源文件 ID 保留前缀和后缀（如 `ink:textures/item/gem.png`），按模型、粒子、声音等已知字段关联；外部命名空间和动态选择回到实际加载器或显式依赖核实。提交检查非空、命名空间路径、已知 JSON 结构和部分媒体容器完整性；未知格式按实际工具验证。结构检查不能替代完整解码、游戏加载、原图盲审或动作与声音验收。
