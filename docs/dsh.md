# 在 DeepSeek Harness 中使用 Guide 资产管理与自动检索

完整 Guide 和本地检索插件共用资产工具、命令和交付检查，选一种入口即可。插件注册在当前配置档，因此会作用于该配置档中使用此 Host 的会话；**不支持项目级安装或只对一个工作目录启用**。管理脚本不会直接写入 DSH 配置档：安装、更新和卸载输出由用户或配置档插件管理器执行的步骤，`doctor` 仅检查本地文件与 Python 运行时。

插件详情页应从 `locale/zh.json`、`locale/en.json` 的 `meta.detail` 指向包内详情文档（中英文分别是 `docs/DETAIL.zh.md` 和 `docs/DETAIL.md`），两文档含一张本地无文字功能示意图。npm 插件包的 `files` 应包含 `docs`。详情页及描述需明确标示 Profile Scope 和本地运行要求：Skill 必须留在稳定、可信的位置；宿主必须能执行 Python 3.10 或更新版本；Windows 优先 `python`，其它系统优先 `python3`，可用 `MC_DSH_PYTHON` 指定不带参数的解释器路径。请核对最终安装包实际包含详情文档和图片。

## 安装

1. 将完整 Skill 放在稳定且可信的位置。检索插件从 `scripts/dsh/index.js` 相对定位上级目录下的 `mc_hook.py`；资产工具需要同级的 `asset_manager.py`、`mc_assets/` 及验收脚本。索引、指导和检查表位于 Skill 根目录。不要只复制插件目录。
2. 确认 DSH 桌面进程可找到 Python 3.10 或更新版本。桌面程序 PATH 可能与终端不同；必要时在启动 DSH 前设置 `MC_DSH_PYTHON` 为解释器路径。
3. 在「插件 → 添加插件」中选择本地插件目录 `scripts/dsh`，或由配置档插件管理器安装该目录。确认 `@local/minecraft-modding-context` 已启用。该操作按当前配置档生效；若该档供多个项目或智能体使用，均可能触发本地检索。
4. 在本地会话中提交一个 Minecraft 开发问题，检查「上下文注入」来源列表是否出现 Minecraft 模组开发资料及来源定位，并确认用户消息文本未改变。未命中时不显示插件上下文。

## 用户入口：`/mc-assets`

在本地主会话的输入框中键入 `/mc-assets` 查看列表和提示。命令由 DSH 直接处理，结果显示在会话里，不占用一次模型问答。按 `help` 查看摘要。以下编号为示例，使用查询返回的资产 ID 或工作单号替换。

```text
/mc-assets 冰霜法杖
/mc-assets search type=texture tag=冬季 status=editing
/mc-assets search {"project":"资源 包","query":"霜 花","limit":10,"offset":0}
/mc-assets inspect a-123
/mc-assets locate a-123
/mc-assets dependencies a-123
/mc-assets history a-123
/mc-assets status
/mc-assets plan w-123
```

`search` 可按名称、别名、资源 ID、标签或路径找，`type` 和 `status` 分别筛分类与状态。列表有下一页时会给出可直接输入的命令。`locate` 列出原件、导出物、原生工程号及版本，`inspect` 另含依赖与占用情况。`status` 查看工作单、持有者和工作副本位置，`plan` 展开待提交文件、正式版和工作稿摘要。`project` 限当前工作区的相对子目录；路径或筛选值含空格时可用 JSON。

### 先看影响，再作决定

| 命令示例 | 确认后的作用 |
|---|---|
| `/mc-assets authorize w-123` | 批准当前工作单所列覆盖；发生修改后需重新核对。验收通过后仍需提交。 |
| `/mc-assets takeover w-123` | 保护已选工作稿、撤销旧凭据并挂起工作单，当前主会话可让智能体用 `recover` 恢复。 |
| `/mc-assets cleanup` | 核对后回收所列临时文件。限定工作单可加 `work=w-123`。 |
| `/mc-assets cleanup history=true` | 另含本工程可回收的历史正文；逐项检查版本与路径。 |
| `/mc-assets pin a-123 version=2 keep=false` | 取消固定，让该版本重新受保留策略管理。 |
| `/mc-assets configure {"historyLimit":10,"autoClean":false}` | 更新本工程的保留策略；也支持按字节设置 `maxBytes`。 |
| `/mc-assets repair adopt=true` | 先扫描再原位登记、更新可确认的移动并采纳外部修改。仅查看用 `scan`。 |

第一条命令只显示影响和本次计划。清单较长时按提示输入 `/mc-assets next 确认码`，看完再输入 `/mc-assets confirm 确认码`。不确认就不执行。确认码限当前会话、工程和任务，一次消费；另一份待确认计划会替代它。计划失效、插件重载或操作无完整回执时，先用 `status`、`plan` 或 `scan` 核实现场再决定，不盲目重放。不要把工作单凭据粘贴到这些用户命令中。

## 智能体入口：`asset_manager`

调用格式为 `{action, args, project?}`，例如 `{"action":"search","args":{"type":"project","query":"法杖"}}`。查询与用户命令共用同一后端。编辑先查资产，再 `checkout` 取得工作副本、工作单及凭据；修改所选副本，核对同版验收后用 `commit` 提交。`release` 加 `park:true` 可保留未完工作，跨会话恢复可用原恢复凭据或经用户保护接管。没有授权不得覆盖正式件。纯临时清理也须先预览再携未变化的 `plan`，历史清理只由用户确认。

- 身份、工作区、审查目录和已核实的独立委派由 Host 提供。工具不接受自行声明的用户、调用者或审查目录。受接管的任务先按本轮指定的 `--state` 初始化，工具的 `project` 要和台账工程一致。只读会话可查、不可提交；远程工作区拒绝，受限进程按 DSH 沙箱执行，不自动升级权限。
- 交付检查按实际写入回执关联本轮主代理和受委派者。在工程外的本轮台账目录，`writes.jsonl` 仅追加绝对路径、提交后 SHA-256（删除为 `null`）、代理名和根会话 ID。`write`、`edit`、`apply_patch` 使用已完成的文件效果，核对实际字节；不解析 Shell 命令、聊天或失败文案来猜归属。缺少可靠回执的变化继续按工程差异检查。
- 画板与 Blockbench 仍走各自原生工具。`native.jsonl` 只保存可核实的工程标识、版本、归属和导出文件摘要；不保存笔画、模型正文、图片、提示词或密钥。画板导出需正式成功回执，BB 导出核对本次请求的目标、格式与版本；排队时用同一会话的 `bb_status` 查原编号。缺失或截断的回执请回到原生工具核对，不以转述代签。
- 工作稿已通过检查但尚未发布时，`candidateReady=true`，普通 `gate` 仍以 `complete=false` 提示待提交。若只差覆盖授权，按提示用用户命令核对并确认后回复「继续补验」。关闭交付接管会清除本轮绑定，不再拦截答复或追加本轮回执；资产查询仍可用。无接管时可走独立 CLI 的 `--state` 流程，DSH 工具的发布仍限已绑定任务。

## 自动检索的生命周期

插件在 `agent/pre-step` 中等待 `next()`，仅处理原始消息与准入结果中 ID 相同的用户文本。跳过子代理、远程会话、附件、工具结果和历史提示。通过 `workingDirectory` 读取本地项目位置，经标准输入向本地 Python 检索器发送文本。单纯排查 DSH、Skill 或 Blockbench MCP 工具不属于模组开发。范围判定使用启发式规则，可能漏掉含糊的短句。

命中时保留用户原文，另插入一条 `source.kind=minecraft-modding-knowledge`、`source.form=recall` 的参考消息。优先插到 `time-context` 之前；没有时间消息则放在 `skill-catalog` 之后；两者都没有则放到末尾。

同一准入结果已有该来源时不重复插入。每次新提问独立检索，不缓存上一轮文本。未命中、拒绝、取消、超时或检索失败均保留原决定。

## 协议依据与验证边界

按 DSH Desktop `0.4.0-rc.1` 的 Host Cordis Inspect 与该版包内契约核对：

- `agent/pre-step` 为 waterfall；以 `prepend: true` 注册，等待下游完成后复制决定并插入消息，保留 `startsRequestSeries` 等字段。插件卸载时取消正在等待的检索。
- 适配器的宿主服务依赖由包声明的 `inject` 元数据登记；工作目录只通过 `workingDirectory.get(session)` 取得，远程标记通过 `workingDirectory.host(session)` 判断。
- `tools.register` 注册智能体工具；有 `commands` 服务时通过 `commands.register` 提供原生人机命令。没有交互命令面板的宿主无法执行这条用户命令。`subagents.rootOf/namesOf` 确认委派身份，`tools/result` 读取最终结构化结果；`sandboxPolicy.resolve` 与 `sandbox.confine` 按调用核实进程策略。
- 普通工具和查询不能批准人工动作。只有命令处理器在主会话验证计划和确认码后调用固定确认入口，普通 `--host` JSON 不能自签 `user:true`。这是 Guide 入口的权限边界；具有操作系统级文件和任意代码执行权限的本地程序仍须受外部账户或进程隔离约束。宿主旧版本的兼容范围以最终包清单和实际接口为准。

仓库测试以隔离的事件注册器调用实际 `apply` 和监听器。`node --test scripts/dsh/test/assets.test.js` 覆盖两种入口、真实 Python 工作单和验收、确认与恢复、过期摘要、已知写入与未知回执。命令面板展示、真实受限进程和原生编辑器的现场联动仍需在获准的独立测试配置档中核实。

## 管理命令

在 Skill 根目录运行：

```powershell
python -X utf8 scripts/mc_hook_manage.py doctor --target dsh
python -X utf8 scripts/mc_hook_manage.py install --target dsh --dry-run
python -X utf8 scripts/mc_hook_manage.py update --target dsh --dry-run
python -X utf8 scripts/mc_hook_manage.py uninstall --target dsh --dry-run
```

管理器先检查并核对知识索引、包文件和 Python 可执行文件。默认是 dry-run；`--apply` 只会让 Codex 适配器执行获准的 Codex 配置变更。DSH 适配器始终只输出配置档插件管理器的人工步骤，不会静默改当前 DSH 配置。

## 手动降级方式

若当前配置档不允许安装插件，可在 Skill 根目录单次调用共享检索器，将生成的资料自行提供给模型。`cwd` 指向现存 Minecraft 工程目录，`session_id` 应按会话更换：

```powershell
@{prompt='Fabric 1.21.1 自定义实体注册'; cwd=(Get-Location).Path; session_id='manual-demo'; host='dsh'} | ConvertTo-Json -Compress | python -X utf8 scripts/mc_hook.py
```

手动方式没有 DSH 生命周期集成；指定相同会话 ID 时共享缓存仍会去重。禁用插件不移除历史记录。
