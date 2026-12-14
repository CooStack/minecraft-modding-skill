# 在 DeepSeek Harness 中自动补充开发资料

本插件面向 DSH `0.3.0-rc.1` Host 插件协议。插件注册在当前配置档，因此会作用于该配置档中使用此 Host 的会话；**不支持项目级安装或只对一个工作目录启用**。管理脚本不会直接写入 DSH 配置档：安装、更新和卸载输出由用户或配置档插件管理器执行的步骤，`doctor` 仅检查本地文件与 Python 运行时。

插件详情页应从 `locale/zh.json`、`locale/en.json` 的 `meta.detail` 指向包内详情文档（中英文分别是 `docs/DETAIL.zh.md` 和 `docs/DETAIL.md`），两文档含一张本地无文字功能示意图。npm 插件包的 `files` 应包含 `docs`。详情页及描述需明确标示 Profile Scope 和本地运行要求：Skill 必须留在稳定、可信的位置；宿主必须能执行 Python 3.10 或更新版本；Windows 优先 `python`，其它系统优先 `python3`，可用 `MC_DSH_PYTHON` 指定不带参数的解释器路径。请核对最终安装包实际包含详情文档和图片。

## 安装

1. 将完整 Skill 放在稳定且可信的位置。插件从 `scripts/dsh/index.js` 相对定位上级目录下的 `mc_hook.py`，索引及原始知识位于 Skill 根目录。不要只复制插件目录；本地目录安装应保留这一层级关系。
2. 确认 DSH 桌面进程可找到 Python 3。桌面程序 PATH 可能与终端不同；必要时在启动 DSH 前设置 `MC_DSH_PYTHON` 为 Python 解释器路径。管理脚本不会改当前配置档，也不会帮用户安装解释器。
3. 在「插件 → 添加插件」中选择本地插件目录 `scripts/dsh`，或由配置档插件管理器安装该目录。确认 `@local/minecraft-modding-context` 已启用。该操作按当前配置档生效；若该档供多个项目或智能体使用，均可能触发本地检索。
4. 在本地会话中提交一个 Minecraft 开发问题，检查「上下文注入」来源列表是否出现 Minecraft 模组开发资料及来源定位，并确认用户消息文本未改变。未命中时不显示插件上下文。

## 生命周期与处理流程

插件在 `agent/pre-step` 中等待 `next()`，仅处理原始消息与准入结果中 ID 相同的用户文本。跳过子代理、远程会话、附件、工具结果和历史提示。通过 `workingDirectory` 读取本地项目位置，经标准输入向本地 Python 检索器发送文本。单纯排查 DSH、Skill 或 Blockbench MCP 工具不属于模组开发。范围判定使用启发式规则，可能漏掉含糊的短句。

命中时插入一条 `minecraft-modding-knowledge` 来源的独立 `recall` 消息，不属于 `runtime-context` 或系统指令，不修改用户原文。优先插到 `time-context` 之前；没有时间消息则放在 `skill-catalog` 之后；两者都没有则放到末尾。插件不补造宿主省略的条目。

同一准入结果已有该来源时不重复插入。每次新提问独立检索，不缓存上一轮文本。未命中、拒绝、取消、超时或检索失败均保留原决定。

## 协议依据与验证边界

协议按本机 DSH Desktop 的 Host Cordis Inspect 公开接口确认，运行时版本为 `0.3.0-rc.1`：

- `agent/pre-step` 为 waterfall；以 `prepend: true` 注册，等待下游完成后复制决定并插入消息，保留 `startsRequestSeries` 等字段。插件卸载时取消正在等待的检索。
- 适配器的宿主服务依赖由包声明的 `inject` 元数据登记；工作目录只通过 `workingDirectory.get(session)` 取得，远程标记通过 `workingDirectory.host(session)` 判断。
- `Runtime.getVersion` 返回 `0.3.0-rc.1`。插件包声明 `engines.dsh: ^0.3.0-rc.1`，最低支持范围以最终包清单为准。

当前公开 Inspect 能读取事件签名、模式和服务，但没有提供触发正在运行 AgentLoop 事件的调用接口。本仓库测试因此**不是**真实 DSH AgentLoop 分发测试：它通过协议形状的事件注册器调用插件的真实 `apply`/监听器，再在隔离临时目录中真正启动 Node 插件和 Python `mc_hook.py`，并使用隔离缓存与复制的知识索引。该测试覆盖插件到检索核心的端到端进程调用；它不能证明已安装 DSH 中的组合顺序、启用状态或真实用户消息行为。实际宿主验证仍需在独立测试配置档启用插件后检查模型请求。测试不修改当前桌面配置档。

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
