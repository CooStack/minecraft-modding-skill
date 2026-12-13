# Minecraft Java 社区模组候选集

第一阶段：检索、去重、导出。仅收录能关联公开 Git 且有开放代码许可依据的候选；不收录只有公开仓库但代码保留权利的项目。未逐个深读源码、启动 Minecraft 或修改运行时 skill。

## 请先读哪份

| 文件 | 用途 |
|---|---|
| [LIST.md](LIST.md) | 人读总表：按科技、魔法、冒险、机制分组，包含发行、Git、Stars、B 站直链，以及模型贴图和附属开发入口。 |
| [index.tsv](index.tsv) | Agent 先按版本、类别、关键词、资源种类和附属入口筛选。不需把 JSONL 全部读进上下文。 |
| [catalog.jsonl](catalog.jsonl) | 主数据：一行一个游戏模组，用 `id` 获取完整证据。 |
| [summary.json](summary.json) | 统计、模式版本、官方游戏版本与取样时间。 |

## 口径

- 依据 [Mojang 官方版本清单](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json) 锁定 Java 1.21.1、26.1、26.1.1、26.1.2、26.2、26.3、26.4。**不**用 `26.x` 兜底，不从文件名或其他版本倒推；兼容项取自 Modrinth 版本 API 或 CurseForge 单文件记录。无结果表示这一轮未收录证据，不是全网无版本。
- 以 Modrinth 按版本、分类、关注数发现候选；抽查 CurseForge，并用 Git 仓库 Star 补充人气。优先保留玩法、特效或附属价值明确的高 Star 模组；新版可有低 Star 的代表样本。GitHub 和 GitLab 记各自的值，不挪用下载数，不加总移植仓库，不把未取到的 Star 填成零。数据不是全网榜单或兼容实测。
- 针对每个平台项目、游戏版本和加载器，优先选 Release，再选 Beta、Alpha，同频道取最新。`coverage` 的 `prerelease_only` 是说已核实的 Mod 构建频道，不是游戏尚未正式发行。同一版本在两个 loader 上可能各是 Release 和 Beta，按 `variants[].releases` 分别判断。
- 同一项目跨版本只保留一行；确认是移植的农夫乐事合并展示，内部保留两条独立 `variants`、独立 Git、版本和指标。不同功能的附属或独立分支不因名字相近自动合并。
- 源码、模型、纹理分别看许可。Create、AnvilCraft、Enderscape 等只进入代码参考，未授权的素材不索引。进入 `asset_refs` 的是核过目录与许可证的参考入口，不表示逐件清权，也不表示仓库含 Blockbench 工程。Iron’s Spells ’n Spellbooks、Ars Nouveau、Better Combat 和许可证据冲突的 EvilCraft 不列入候选。视频只作玩法观察；无视频或版本未确认时保留缺失值。

## Agent 读取协议

- `id` 是主键；`category` 是主分类；`priority: featured` 是优先阅读建议；`tags` 用于跨分类检索；`study_question` 是下一轮的追踪目标，不是已验证的实现结论。
- `coverage` 是模组家族的精确版本概览。定版时必须进入 `variants`：先定位平台项目，再取 `releases[].coverage[游戏版本]` 中的加载器与对应 `channel`、`mod_version` 和 `evidence_url`。不要从概览推断某个加载器也有正式版。
- `variants[].source` 用于定位 Git、Star 来源和已取到的默认分支。**默认分支不是发行源码的锚点**；实际研究时要从对应发行反查具体 tag、commit 或源码包，然后找许可证和符号。`variants[].license` 含代码许可、证据 URL 与范围说明；`listing_label` 是平台标签，不替代仓库条款。
- `asset_refs` 只返回已核实的模型／贴图目录与许可入口；缺失表示本次没有纳入已核实资源。后续采集应保存具体路径、commit、来源和署名。只读已授权资源，不将模型数据或贴图拷入本数据集。
- `addon_route` 区分公开 API 入口线索、项目文档、数据包入口和待定位的扩展点。它不是兼容性保证；`verified_compatibility` 为 false 时，先按精确 Mod 版本核实依赖坐标、加载器、稳定契约与边界。纯配方／标签可先查数据驱动做法，不必读内部实现或直接上 Mixin。
- 第二阶段先按 `id` 定点读源；记录玩法输入→状态更新→玩家反馈、扩展点或模型纹理制作方式、准确版本、文件与符号、许可证和验证边界。只把核实过且可迁移的方法摘要写进 skill，不整包搬运第三方实现。本阶段不安装、不同步运行时 skill。

维护输入为 [curation.tsv](curation.tsv) 和 [build_catalog.py](build_catalog.py)。生成器使用调查时临时下载的项目 API 与发行 API 响应，不要求消费方运行；日常检索直接用导出文件。
