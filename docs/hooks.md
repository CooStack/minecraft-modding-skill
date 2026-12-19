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

知识库仍是 Skill 原始文件。索引由 `mc_index.py` 自动提取 Markdown 章节和已标注经验，储存稳定 ID、单条来源路径/行号、摘要、版本/加载器标注、优先级和术语倒排记录。安装和运行只读取这个生成索引，不再每次解析全部 Markdown。修改来源后显式运行 `python -X utf8 scripts/mc_hook_manage.py build-index`。

Codex 通过 `UserPromptSubmit` 返回 `hookSpecificOutput.additionalContext`；DSH 通过 `agent/pre-step` 插入[独立召回消息](dsh.md)，不改用户原文。两者均使用本地检索，不调用模型或网络。

## 本地检索

核心先限制提示词长度，再用解释性中英文领域别名与意图词路由。关系表只做一层有限扩展，命中项可在调试输出中查看直接线索或扩展来源。项目检测只读取有界的 Gradle/Maven 配置与 mod 元数据，不运行 Gradle、不扫描源码。版本、加载器已知时过滤不适用卡片；提示词指定的迁移目标独立于当前项目环境。

先分清用户是在改向导，还是用向导开发。前者不把例题当委托；兼有独立开发要求时只处理后者。版本迁移优先读指明方向的目标段，不按最后一次出现选版本。纯对比不混拼两套环境。

SQLite 查询使用绑定参数。美术卡与 `mc_ideas.py` 共用委托检查：普通模型不自动推断有附着物，动画不自动推断要建模，单说“效果”既不代表特效也不代表药水。视觉形态与动态描述可以共同构成证据。先检查适用范围和排除项，再按完整线索、非重复证据与来源排序，扩展词不能冒充直接命中。系统案例不能只靠通用媒介名入选。同一 ID 只出现一次，同域第二条需有独立证据。DSH 自动召回不跨提问去重。预算上限 1500，可由请求及 `MC_HOOK_BUDGET` 降低；证据不足允许不推荐。

## 命中调试

调试输出必须留在 stderr 或显式 CLI JSON，不得污染宿主 stdout：

```powershell
python -X utf8 scripts/mc_hook_manage.py explain --prompt '服务器上 BlockEntity 存档丢失' --cwd .
python -X utf8 scripts/mc_hook_manage.py benchmark --iterations 50 --process-iterations 10
```

`explain` 显示直接/关联线索、候选来源、排序、排除原因、预算、令牌近似值和阶段耗时。看 `selected` 核实实际注入，不要把所有 `candidates` 当成已推荐。`matched` 为本次命中的线索，`expanded` 是别名或扩展，`related` 是关联来源。普通 Hook 调用只输出协议允许的上下文。

### 可选的反馈偏向

默认只用本次需求和工程上下文，不从历史聊天、展示次数或会话去重推断喜好。确有人工评价时，调用方可通过环境变量 `MC_HOOK_FEEDBACK` 传入 JSON 对象，键为 `explain` 或手查 `--json` 给出的卡片 `id`，值为 `[有用次数, 无用次数]`，例如 `{"0123456789ab":[3,1]}`（示意 ID）。不自动写回，取消该变量即恢复默认。仅接受非负整数，每项不超过十亿；无效项、超长输入不生效。

候选必须先适用。`relevance` 是需求相关分；`bias = (有用 − 无用) / (有用 + 无用 + 2)`，向中性收缩，`score = relevance + 2 × bias`。例如三次有用、一次无用的偏向为 0.3333，约加 0.67 分。它只微调已合格候选的顺序，不改变适用条件、版本要求或排除项，不能解释成正确率。跨需求反复入选的情况单独用离线评估集统计，不回灌为偏好。

## 维护

新增规则优先更新最接近的现有知识章节；经验卡遵循 `references/experience/index.md` 的「线索/判断/依据/边界/验证」格式。添加检索别名时改 `scripts/mc_hook.py` 中的 `DOMAINS` 或 `INTENTS`；关系归属改 `RELATED`/`CONDITIONS`，无需复制完整知识正文。运行 `build-index` 重新索引。通过 `--check` 校验当前生成库与所有来源的指纹。

固定质量样本放在 `tests/hook_quality.json`，运行 `python -X utf8 tests/test_hook_quality.py` 查看 Precision@5、Recall@5、隐含召回、意图识别、禁止域、误触发和上下文预算。分数是当前 70 个离线书面用例的度量，不能说明所有自然提示词的泛化能力。冷启动及宿主子进程成本由上述 `benchmark` 在本机实际测量，报告见 [quality.md](quality.md) 和 [DSH 验证](dsh.md#协议依据与验证边界)。

## 验证层级

- **单元测试**：测试分析、索引、项目识别、缓存、协议回退等局部契约。
- **协议夹具端到端测试**：使用真实插件入口/适配器与真实 Python 进程，模拟宿主交付的已验证数据形状；验证不能宣称为 DSH AgentLoop 真实派发。
- **真实宿主验证**：在隔离 Codex 用户目录中，本机 Codex CLI 0.177.4 成功接收用户级 `UserPromptSubmit` 并返回 `additionalContext`；未连接模型。
- **DSH 真实派发仍待验证**：本机 Desktop Host Cordis Inspect 确认运行时 `0.3.0-rc.1` 的事件协议，但 Inspect 不提供 AgentLoop 调度入口；必须在独立 DSH Profile 激活插件并观察新的模型请求后，才能把此项标记通过。

Codex 官方 Hook 概念/格式见 [Hooks](https://developers.openai.com/codex/hooks)，`hooks.json` 和 `[features].hooks` 见 [配置参考](https://developers.openai.com/codex/config-reference)。
