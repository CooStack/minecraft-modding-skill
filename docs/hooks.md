# 提示词知识注入架构

## 数据流

```text
SKILL.md + references/**/*.md + references/experience/systems/*.tsv
                         │  离线构建 / SHA-256 内容新鲜度
                         ▼
                assets/mc_hook.sqlite
                         │
     Codex UserPromptSubmit ─┤─ DSH Host agent/pre-step → recall
                         ▼
                scripts/mc_hook.py
      意图与中英文线索 → 工程识别 → 检索/排序 → 有界注入
                         │
           fail-open：空内容，保持宿主正常接收
```

`mc_index.py` 从技能的 Markdown 章节和经验卡提取索引，记录条目 ID、来源路径和行号、摘要、版本、加载器、优先级与术语倒排记录。安装和召回读取生成索引。修改来源后运行 `python -X utf8 scripts/mc_hook_manage.py build-index` 重建索引。`clear-cache` 清空工程探测和已推送记录；这两个操作都直接写入本地，传 `--dry-run` 会报错并停止。

Codex 通过 `UserPromptSubmit` 返回 `hookSpecificOutput.additionalContext`；DSH 通过 `agent/pre-step` 插入[独立召回消息](dsh.md)，不改用户原文。两者均使用本地检索，不调用模型或网络。

## 本地检索

核心先限制提示词长度，再用解释性中英文领域别名与意图词路由。关系表只做一层有限扩展，命中项可在调试输出中查看直接线索或扩展来源。项目检测只读取有界的 Gradle/Maven 配置与 mod 元数据，不运行 Gradle、不扫描源码。版本、加载器已知时过滤不适用卡片；提示词指定的迁移目标独立于当前项目环境。

先分清用户是在改向导，还是用向导开发。前者不把例题当委托；兼有独立开发要求时只处理后者。版本迁移优先读指明方向的目标段，不按最后一次出现选版本。纯对比不混拼两套环境。

SQLite 查询使用绑定参数。美术卡与 `mc_ideas.py` 共用判定：附着物、建模和动画分别匹配；“效果”结合上下文区分药水和特效，例如形态加动态描述可触发特效。先筛适用范围和排除项，再按完整线索、非重复证据与来源排序。扩展词单列，系统案例须有通用媒介名之外的线索。每次提问独立检索，同一 ID 只出现一次，同域第二条需有独立证据。预算取请求值、`MC_HOOK_BUDGET` 和 1500 的最小值，证据不足可返回空结果。

## 命中调试

调试输出必须留在 stderr 或显式 CLI JSON，不得污染宿主 stdout：

```powershell
python -X utf8 scripts/mc_hook_manage.py explain --prompt '服务器上 BlockEntity 存档丢失' --cwd .
python -X utf8 scripts/mc_hook_manage.py benchmark --iterations 50 --process-iterations 10
```

`explain` 返回注入文本和调试信息。`candidates` 列出候选，`selected` 列出实际注入项，`matched` 是直接线索，`expanded` 是别名或扩展，`related` 是关联来源。可结合排序、排除原因、预算、令牌估算和阶段耗时排错。普通 Hook 只输出协议允许的上下文。

### 可选的反馈偏向

默认只用本次需求和工程上下文。确有人工评价时，调用方可通过环境变量 `MC_HOOK_FEEDBACK` 传入 JSON 对象，键为 `explain` 或手查 `--json` 给出的卡片 `id`，值为 `[有用次数, 无用次数]`，例如 `{"0123456789ab":[3,1]}`（示意 ID）。仅接受非负整数，每项不超过十亿；无效项、超长输入不生效。反馈由调用方维护，取消该变量即恢复默认。

章节改名或同名条目顺序变化时，先按来源和内容确认新旧条目对应，再用 `--json` 查新 ID，更新已有反馈的键。

先按适用条件、版本与排除项筛选，合格候选按 `score = relevance + 2 × bias` 排序。`relevance` 是需求相关分，`bias = (有用 − 无用) / (有用 + 无用 + 2)`。三次有用、一次无用时，偏向为 0.3333，约加 0.67 分。跨需求反复入选的情况仅用于离线统计。

## 维护

新增规则优先更新最接近的现有知识章节；经验卡遵循 `references/experience/index.md` 的「线索/判断/依据/边界/验证」格式。添加检索别名时改 `scripts/mc_hook.py` 中的 `DOMAINS` 或 `INTENTS`；关系归属改 `RELATED`/`CONDITIONS`，无需复制完整知识正文。运行 `build-index` 重新索引。通过 `--check` 校验当前生成库与所有来源的指纹。

运行 `python -X utf8 tests/test_hook_quality.py` 查看 `tests/hook_quality.json` 中 70 道回归题的 Precision@5、Recall@5、隐含召回、意图识别、禁止域、误触发和上下文预算。用 `benchmark` 测量本机冷启动及宿主子进程成本，报告见 [quality.md](quality.md) 和 [DSH 验证](dsh.md#协议依据与验证边界)。

## 验证层级

- **单元测试**：测试分析、索引、项目识别、缓存、协议回退等局部契约。
- **协议夹具端到端测试**：模拟宿主分发，调用插件入口、适配器和 Python 检索进程。
- **真实宿主验证**：在隔离 Codex 用户目录中，本机 Codex CLI 0.177.4 成功接收用户级 `UserPromptSubmit` 并返回 `additionalContext`；未连接模型。
- **DSH 真实派发仍待验证**：本机 Desktop Host Cordis Inspect 确认运行时 `0.3.0-rc.1` 的事件协议，但 Inspect 不提供 AgentLoop 调度入口；必须在独立 DSH Profile 激活插件并观察新的模型请求后，才能把此项标记通过。

Codex 官方 Hook 概念/格式见 [Hooks](https://developers.openai.com/codex/hooks)，`hooks.json` 和 `[features].hooks` 见 [配置参考](https://developers.openai.com/codex/config-reference)。
