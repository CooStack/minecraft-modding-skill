# 按调用比较成本与质量

在开始同题对照时复制下方模板，每次独立运行填一条，保存为本地 UTF-8 JSON 数组。从技能目录执行 `python -X utf8 scripts/mod_cost.py runs.json`。用 `-` 代替文件名可读标准输入。加 `--json` 查看逐次调用、七阶段汇总和所有指标。脚本只读显式输入，不检索会话或账单。

```json
[
  {
    "id": "a1", "group": "A", "protocol": null, "billing": null, "skills": null,
    "complete": false, "wall_ms": null, "reworks": null,
    "installed": null, "flicker": null, "clipping": null, "recognized": null, "trials": null,
    "stuck": null, "client": null, "server": null, "missed": null, "known": null,
    "calls": [
      {"id": "c1", "stage": null, "agent": null, "input": null, "cached": null, "output": null,
       "tool_chars": null, "compactions": null, "retries": null, "ms": null, "fee": null}
    ]
  }
]
```

## 采集

- 每次运行的 `id` 唯一。`group` 取 `A` 或 `B`。`protocol` 填同条件记录的标识，关联题目、模型与推理档位、依赖模板、工具和客户端授权、时间预算、初始目录、缓存状态、其他技能配置、计量方式及评分表。只切换 Modding Skill，`skills` 另记实际加载的技能和版本。缺证据填 `null`，明确未加载填 `无`。历史用量、工具开发和新一轮模组制作分开建档。
- 每次模型请求记一行，`id` 为本轮唯一的可回查短标识。`stage` 按主要目的选设计、检索、建模、动画、代码、构建、验证之一。`agent` 取 `main` 或子智能体代号。每条只记本次增量，不把含子任务的汇总再次录入。`subcalls` 是子智能体调用次数。重试也独立记录，`retries` 对重试请求填 1，初次填 0。`compactions` 为归到本次的压缩次数。`ms` 为调用毫秒数，整轮实际经过的 `wall_ms` 单独计时，避免并行重叠。`reworks` 记返工轮次。
- 计数用非负整数，缺数据用 `null`，仅确认没有时填 0。`input` 已含缓存命中 `cached`，来源若只列未命中数，先加回已知命中数。总 Token 只加 `input` 和 `output`。`tool_chars` 只记录工具返回字符量供诊断，不能换算成 Token 或费用。`billing` 写明账单来源、币种、整数单位和计价规则版本，`fee` 填同单位的实际逐次费用。只有估值或整张账单时，逐次费用留空，另记估算假设或实付总额，不分摊。
- `complete` 只在确认主、子调用和重试均收齐后设为 `true`。空数组或未收齐时保留已知调用，整轮用量留空。已收齐时未出现的阶段按零次计。有未归类调用则停排阶段。单项缺失只影响依赖它的合计、比率和排名。缺一组或条件标识不一致、缺失时只看逐次结果。计价口径不匹配时不比较费用。

## 复测与判读

最小复测：将模板对象复制六份，分别用唯一的匿名 `id`，按 `AB / BA / AB` 执行三对，另一道题另存一份，反向 `BA / AB / BA`。每次从独立的同摘要快照开始，锁定相同的墙钟预算。记录实际开始、停止、触发上限或失败的原因，保留未交付的运行。超时不等于调用记录不全。评审者只拿打乱顺序的匿名材料，先封存判断，再按 `id` 回填；复核实际加载、调用对账、操作日志和交付物摘要后分题运行：

```text
python -X utf8 scripts/mod_cost.py fixed.json
python -X utf8 scripts/mod_cost.py open.json
```

不要把两题拼成一个数组。脚本只比对填写的标识，不校验加载证据、预算或匿名流程；实际条件不一致时隔离记录，缺证不得作技能归因。

`installed`、`client`、`server` 分别记安装、客户端和服务端验证结果，1 通过，0 失败，未测留空。仍遵守[客户端验证边界](../SKILL.md#verification-scope)。在相同镜头、帧和评审标准下记录可见闪烁 `flicker`、穿插 `clipping` 和无攻略卡点 `stuck` 的次数。盲看识招率为 `recognized / trials`，漏检率为 `missed / known`，分母分别是判读次数和独立确认的缺陷数。分母为 0 时比率缺失。

输出逐次结果及两组的中位数和范围。`--json` 中 `summary` 各组顺序为 `[中位数, 最小值, 最大值]`。按阶段中位数之差 **A−B** 的绝对值分别列 Token 和费用前三，忽略零差。假设出现 `tokens 检索 +40` 和 `A a1/c3=70`，表示检索阶段 A 的中位数多 40，其中 a1 的 c3 用了 70。每阶段每组最多展示三次最大调用，省略用 `…` 标记。逐次贡献可追查，不能据此断定因果。

先复查实测占比最高的调用。符号证据只在版本、依赖摘要、映射与查询目标相同的情况下复用，变化后重新查证。几何报告先看高风险部件与时间段，按需展开。用同题复测费用、漏检率和返工，复核物品美术、中文说明与时序检查。保留硬约束，不以单次差额推算固定开销或节省比例。
