# 提示词知识注入架构

## 数据流

```text
SKILL.md + references/**/*.md + references/experience/systems/*.tsv
                         │  离线构建 / SHA-256 内容新鲜度
                         ▼
                assets/mc_hook.sqlite
                         │
     Codex UserPromptSubmit ─┤─ DSH Host agent/pre-step
                         ▼
             mc_hook.inject（每轮一次预算和去重）
               ┌─────────┴──────────┐
       mc_prompt_scope         mc_environment
       按委托绑定限制           有界工程探测
               └─────────┬──────────┘
                         ▼
         mc_recall：逐项取证 → 领域判定 → 版本过滤与排序
                         │
            分任务合并 → 按预算注入，故障时留空
```

`mc_index.py` 从技能的 Markdown 章节和经验卡提取索引，记录条目 ID、来源路径和行号、摘要、版本、加载器、优先级与术语倒排记录。安装和召回读取生成索引。修改来源后运行 `python -X utf8 scripts/mc_hook_manage.py build-index` 重建索引。`clear-cache` 清空工程探测和已推送记录；这两个操作都直接写入本地，传 `--dry-run` 会报错并停止。

Codex 通过 `UserPromptSubmit` 返回 `hookSpecificOutput.additionalContext`；DSH 通过 `agent/pre-step` 插入[独立召回消息](dsh.md)，不改用户原文。两者均使用本地检索，不调用模型或网络。

## 本地检索

`mc_prompt_scope.scoped_tasks` 为自动检索、手查和验收候选提供同一组语段。新的目标可以开启新任务，前置条件、无宾语的后续动作和独立的限制句保留与原对象的关系。比如“保存复测脚本”不触发存档知识，不能抹掉同轮另一件物品的存档故障；“制作声音并验收”中两个动作仍属于同一声源。提示词只影响候选，实际文件差异独立核实。

`mc_recall.analysis.plan` 为每项委托保留原始范围、正负线索、直接证据、关联来源和版本目标。领域判据读取同一组候选事实，不能改写其他任务的证据。单层关联仅在本项内扩展，不把前项的机器与另一项的菜单拼成同步需求。`analyze` 保留原七元组接口，汇总不参与语义推断。手查 `guide` 与 `experience` 各项独立打分，同条目取最佳独立结果。`guide` 保留原始分句编号，只有有效委托中的命中才参与覆盖；跨平台同名词及排除项仍列在 `unmatched` 供人工核对。

`scripts/dsh/task-contract.json` 定义两种语言共用的分段、动作、排除、名称和主题线索。`project-markers.json` 定义工程标记、按文件格式匹配的声明和探测限额。项目检测只读取有界的 Gradle/Maven 配置与模组元数据，不运行构建或递归搜索源码。版本、加载器已知时过滤不适用卡片；提示词指定的迁移目标独立于当前项目环境。

先分清用户是在改向导，还是用向导开发。前者不把例题当委托；兼有独立开发要求时只处理后者。全局禁用覆盖整轮；仅排除建模时，独立委托仍可检索。图标的题材不触发同名动态场景，禁参照作画不投递经验卡。

迁移先取指明方向的目标段。紧接的“并修复”“然后测试”可沿用这个目标；另行委托或明确回到旧工程时重新判定。有歧义或只在来源里出现的值，不用本地配置回填。多目标任务在 `explain` 的 `debug.tasks` 中分别列出，每条限版本或加载器的提示标注适用条件。

`mc_recall.index.Index` 在请求内按词和卡片 ID 复用原始行。按 SQLite 绑定参数和复合查询上限分批，每个词各取候选，各项分别执行范围过滤和打分。媒体卡与手查使用相同判定。先为各项委托选取相关结果，再按证据强度填入余量；同一 ID 只出现一次，同一适用范围内的同域追加结果需有独立证据。预算取请求值、`MC_HOOK_BUDGET` 和 1500 的最小值，证据不足可返回空结果。跨请求只沿用既有的工程指纹缓存和按会话去重协议，不复用评分或上轮文本。

## 命中调试

调试输出必须留在 stderr 或显式 CLI JSON，不得污染宿主 stdout：

```powershell
python -X utf8 scripts/mc_hook_manage.py explain --prompt '服务器上 BlockEntity 存档丢失' --cwd .
python -X utf8 scripts/mc_hook_manage.py benchmark --iterations 50 --process-iterations 10
```

`explain` 返回注入文本和调试信息。先看 `tasks` 中各项的 `direct`、`exclusions`、`inferred`、`targets` 和 `scope`，再查 `candidates` 与实际注入的 `selected`。`matched` 是直接线索，`expanded` 是别名或扩展，`related` 是关联来源。可结合排序、排除原因、预算、令牌估算和阶段耗时排错。普通 Hook 只输出协议允许的上下文。

### 可选的反馈偏向

默认只用本次需求和工程上下文。确有人工评价时，调用方可通过环境变量 `MC_HOOK_FEEDBACK` 传入 JSON 对象，键为 `explain` 或手查 `--json` 给出的卡片 `id`，值为 `[有用次数, 无用次数]`，例如 `{"0123456789ab":[3,1]}`（示意 ID）。仅接受非负整数，每项不超过十亿；无效项、超长输入不生效。反馈由调用方维护，取消该变量即恢复默认。

章节改名或同名条目顺序变化时，先按来源和内容确认新旧条目对应，再用 `--json` 查新 ID，更新已有反馈的键。

先按适用条件、版本与排除项筛选，合格候选按 `score = relevance + 2 × bias` 排序。`relevance` 是需求相关分，`bias = (有用 − 无用) / (有用 + 无用 + 2)`。三次有用、一次无用时，偏向为 0.3333，约加 0.67 分。跨需求反复入选的情况仅用于离线统计。

## 维护

新增规则优先更新最接近的现有知识章节；经验卡遵循 `references/experience/index.md` 的「线索/判断/依据/边界/验证」格式。维护入口按变化类型划分：

| 变化 | 维护位置 | 验证重点 |
|---|---|---|
| 领域身份和别名 | `scripts/mc_recall/domains.json` 的 `channel`、`terms` | 专项首词定位卡片，新增别名不换首词；`context` 要求关系证据，`scope: model` 指建模专属 |
| 关联领域 | 同一条声明中的 `related` 与 `with` | `related` 列单项补查目标，`with` 以同一委托内另一个直接命中领域为键。关联不递推，不能穿过排除范围 |
| 共用意图 | `mc_recall/terms.py` 的 `INTENTS` | 操作意图与所操作的对象分别取证 |
| 领域证据 | `engineering`、`gameplay`、`scenarios`、`sound`、`form`、`motion`、`effects` 等模块 | 同一词换对象或用途时的反例；不把案例对象名加入全局例外 |
| 卡片身份、来源或构建 | `mc_recall/cards.py`、`mc_index.py` 和知识正文 | 重新 `build-index` 后运行 `python -B -X utf8 scripts/mc_index.py --check` |
| 准入与工程边界 | `dsh/routing.js`、`dsh/workspace.js`、`mc_environment.py` 和共享契约 | 不带检索插件的门禁也须独立可用；双端同目录对照，防止越过仓库 |

查询词典或排序策略调整本身不改变索引内容。索引保留完整卡片、版本和来源哈希，不展开低于检索下限的正文片段。验证组合、引述、否定、缓存和领域迁移用 `python -B -X utf8 -m pytest tests/test_recall_plan.py tests/test_mc_environment.py`，宿主入口用 `node --test scripts/dsh/test/*.test.js`。

运行 `python -X utf8 tests/test_hook_quality.py` 查看 `tests/hook_quality.json` 中 70 道回归题的 Precision@5、Recall@5、隐含召回、意图识别、禁止域、误触发和上下文预算。用 `benchmark` 测量本机冷启动及宿主子进程成本，报告见 [quality.md](quality.md) 和 [DSH 验证](dsh.md#协议依据与验证边界)。

## 验证层级

- **单元测试**：测试分析、索引、项目识别、缓存、协议回退等局部契约。
- **协议夹具端到端测试**：模拟宿主分发，调用插件入口、适配器和 Python 检索进程。
- **真实宿主验证**：在隔离 Codex 用户目录中，本机 Codex CLI 0.177.4 成功接收用户级 `UserPromptSubmit` 并返回 `additionalContext`；未连接模型。
- **DSH 真实派发仍待验证**：本机 Desktop Host Cordis Inspect 确认运行时 `0.3.0-rc.1` 的事件协议，但 Inspect 不提供 AgentLoop 调度入口；必须在独立 DSH Profile 激活插件并观察新的模型请求后，才能把此项标记通过。

Codex 官方 Hook 概念/格式见 [Hooks](https://developers.openai.com/codex/hooks)，`hooks.json` 和 `[features].hooks` 见 [配置参考](https://developers.openai.com/codex/config-reference)。
