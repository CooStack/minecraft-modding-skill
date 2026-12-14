# 3.39 社区经验覆盖核对

2026-12-14。运行 `python -B -X utf8 scripts/mc_ideas.py -v coverage --json` 可重算；每本手册一行，`gaps` 为原始标题行号与标题。分母为 44 本项目手册全部二级标题，包括概览和未验证范围。每节有一条或更多有效定位的经验时只计一次。8 个深挖专题另计，不作为第 45 个模组。

项目手册 **768/795（96.60%）**，44 本均超过半数。深挖专题 **8/8**。777 条系统经验中有两条指向同一个 Tech Reborn 章节；24 条跨项目判断不加进分子。表中缺口缩写为主题，不表示对应模组缺少功能。无缺口也不表示已逐项验证过运行行为。

|手册|已归纳/全部|比例|未归纳章节主题|
|---|---:|---:|---|
|additional-enchanted-miner|19/19|100%|无|
|ae2|18/19|94.74%|阅读缺口|
|aether|19/20|95%|原创玩法测试及未读部分|
|anvilcraft|19/20|95%|待核对范围|
|bending|18/20|90%|版本概览；未逐项验证范围|
|better-archeology|16/17|94.12%|起始版本|
|carpet|17/18|94.44%|未覆盖与验证边界|
|cobblemon|17/17|100%|无|
|combat-roll|13/13|100%|无|
|create|20/20|100%|无|
|deeperdarker|19/20|95%|概览|
|embers-and-icicles|17/18|94.44%|未核对范围|
|enderio|17/17|100%|无|
|enderscape|18/19|94.74%|版本概览|
|energized-power|18/18|100%|无|
|enhancedvisuals|18/18|100%|无|
|epic-fight|19/20|95%|未核实范围|
|eternal-starlight|18/18|100%|无|
|exposure|18/19|94.74%|未读与未实测范围|
|farmers-delight|18/19|94.74%|待核对内容|
|flowing-fluids|16/18|88.89%|概览与安装；水工玩法验证与未读范围|
|frostiful|18/20|90%|概览与版本；原创玩法与未读范围|
|immersive-aircraft|17/18|94.44%|原创玩法验证与未读范围|
|immersiveportals|17/19|89.47%|版本、入口和范围；原创试验和未读范围|
|integrated-dynamics|16/16|100%|无|
|malum|17/17|100%|无|
|mekanism|18/19|94.74%|未核实范围|
|minecraft-comes-alive-reborn|18/18|100%|无|
|modern-industrialization|18/18|100%|无|
|moogs-voyager-structures|17/17|100%|无|
|mutant-monsters|20/20|100%|无|
|neo-origins|18/18|100%|无|
|occultism|18/18|100%|无|
|playerrevive|14/15|93.33%|未验证范围|
|pneumaticcraft-repressurized|18/19|94.74%|未阅读与验证范围|
|polyfactory|18/19|94.74%|未核对范围|
|roguelikedungeons|16/16|100%|无|
|spectrum|18/18|100%|无|
|techreborn|18/19|94.74%|未读部分与验证边界|
|theurgy|18/18|100%|无|
|toil-and-trouble|12/12|100%|无|
|twilight-forest|18/19|94.74%|未逐项核验范围|
|vampirism|19/19|100%|无|
|yungs-better-dungeons|15/16|93.75%|未核验范围|

## 解释限制

章节定位只说明能查到一条判断和一组验证预期。一个章节可能包含多个机制；同一个机制也可能在多个项目中出现。独立问题的实际召回另见[第一批](guide-339-holdout.md)和[第二批](guide-339-transfer.md)。真实交付成本和质量只按[已登记的对照规则](paired-briefs-v1.md)判断，不从本表推算。
