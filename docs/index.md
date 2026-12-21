# 离线经验索引

在技能根目录运行 `python -B -X utf8 scripts/mc_index.py` 重建，运行 `python -B -X utf8 scripts/mc_index.py --check` 只检查。两者成功时输出卡片数。构建只依赖 Python 标准库和仓库内脚本，不访问网络。修改来源或生成逻辑后需重新构建再发布。

输入为 `SKILL.md`、`references` 下全部 Markdown 和 `references/experience/systems/*.tsv`。经验沿用 `mc_ideas.system_cards` 的手册定位校验，摘要保留判断、边界和验证。源码图谱和社区笔记优先级较低，用于定位目标项目中需要核实的实现。构建前后均核对相对路径和内容指纹，忽略 CRLF 与 LF 的差别。临时数据库关闭后在同目录原子替换 `assets/mc_hook.sqlite`，失败保留旧库。`check()` 只读检查，指纹不一致时抛出 `ValueError`，缺库或数据库错误由 SQLite 报告。

Windows 读取端在事务结束后调用 `connection.close()` 释放 SQLite 文件句柄。共享冲突时构建器最多重试 5 次（合计等待 1.55 秒），持续冲突则报错并保留旧库。关闭占用该库的读取器后重新构建。

`cards` 记录相对路径 `source`、从 1 开始的 `line`、标题和摘要。`id` 取结构键 SHA-256 的前 12 位：Markdown 用相对来源、标题和同标题序号，系统经验用手册归属、章节标题和同章序号。改写正文、移动行号或更换 TSV 分片不会改变身份；改标题或调整同章条目次序可能改变身份。`hash` 是摘要、适用范围、线索和索引正文的 SHA-256，内容更新时可用于失效旧缓存。相同摘要与适用范围只收一次。

`priority` 越大越优先；`versions` 和 `loaders` 按空格切分后匹配完整的小写词，空串表示通用。优先使用版本目录或文件名中的游戏版本；分支名、通配范围和技能自身版本不作为游戏版本。缺乏版本依据的 API 导航标为 `unknown`，不得当作通用规则。版本或加载器不明时只选对应字段为空的记录。

`cards.hints` 保留小写化后的完整线索。Markdown 经验卡只按全部标注线索入索引，验证示例、依据专名和词内片段不能触发卡片。美术卡从 `source` 索引读取后，按本次委托关系匹配，不要求用户说出标注的第一个词。普通文档及系统经验分片另支持字片发现，英文保留完整标识符并 `casefold()`，中文取连续 2 至 4 字；系统案例自动排序还要复核完整线索。

`terms` 用 `(term, weight DESC, id)` 主键支持按词限量读取。同一卡片中相同词只保留最高权重。查询时使用绑定参数，例如：

```sql
SELECT c.source, c.line, c.summary
FROM terms AS t JOIN cards AS c USING (id)
WHERE t.term = ? AND c.versions = '' AND c.loaders = ''
ORDER BY t.weight DESC, c.priority DESC, c.id LIMIT 5;
```
