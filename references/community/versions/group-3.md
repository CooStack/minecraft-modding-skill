# 社区源码对照：信号、结构、计数与烹饪

按 [清单](../manifest.json) 的提交读取本地 ZIP，均选 Fabric。下文 `J/` 代表 `src/main/java/`，`R/` 代表 `src/main/resources/`；资源摘要为文件内容的 SHA-256 前 12 位。共用源码的版本仍需分别验证运行兼容性，代码与美术资源分别核对许可。

## enderscape

1.21.1 `759383d4c3a4c35feb1073ef9343eb19b2862191`（排除 NeoForge 分支）；26.4 `6d1f0cb7b9dd08145c237858d0bfb51d50554bef`。

旧版 `J/net/bunten/enderscape/block/NebuliteBlock.java:6-15` 与新版 `J/net/penumbra/enderscape/block/NebuliteBlock.java:6-15` 的供能逻辑一致：`getMagniaPowerSignal` 不检查自身或邻块状态，纹理换帧时也固定返回 15。两版 `R/assets/enderscape/textures/block/nebulite_block.png`（`69844b036ad7`）及其 `.mcmeta`（`c1c7ac16294e`）均未变。代码 MIT，资产保留权利。

**原创思路**：设计一对恒定供能源与脉冲源，用自绘的常亮条纹和逐段熄灭的刻度区分信号类型。

## moogs-voyager-structures

1.21.1 `ddbbcd88e0c0f855c782c67da5db173e00984822`；26.4 `ddbbcd88e0c0f855c782c67da5db173e00984822`。选 Fabric 发行项，只比较共用数据包。

两版谷仓共用 `R/data/mvs/worldgen/structure_set/barn.json:2-14`：随机散布的间距、分隔值分别为 31、26，距原点下限为 150。`R/data/mvs/worldgen/structure/barn.json:2-10` 再指定起始池、地表高度图及地形高差限制。`gradle.properties:13` 只写 1.21，执行细节需分别查两版结构库。唯一 PNG 是模组图标 `R/assets/mvs/icon.png`（`ba964070a580`），谷仓外观沿起始池查结构模板。项目标注 MIT，图标与结构模板授权另核。

**原创思路**：让近郊粮站与远郊谷仓使用不同的距原点限制，再按地势选择装卸平台。

## carpet

1.21.1 候选 `e8ea8494b1a16715eaef623261e7b5c9158230a6`（待核）；26.4 `8ced7f34563541a1d18463237693dcd8f2a476b2`。

Fabric 旧标签 `1.4.147` 的 `gradle.properties:6,20` 均指向 1.21，`R/fabric.mod.json:36` 只给出 `>1.20.1` 的下限。新版 `gradle.properties:10` 明确为 26.4。待锁定 1.21.1 提交后再比较漏斗计数实现。两份归档的 `R/assets/carpet/icon.png` 摘要同为 `75e558e25d97`。代码标注 MIT，图标授权待核。

**补证思路**：先用 1.21.1 发行件的构建记录锁定源码提交，再对照 `J/carpet/helpers/HopperCounter.java`，以首次入料前的空闲时间检验吞吐率计时起点。

## farmers-delight-refabricated

1.21.1 `50c7eefaf2f73150d43ac582fa7b5423ba5a8f15`；26.4 `e3e94d5eabc0465455f50c2790eca292fb367fad`。仅比较 Fabric 移植版。

`J/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java` 旧版 218-231 行、新版 225-238 行：锅有热源和原料且配方可烹饪才推进；断火时已有进度每次回退 2，最低为零。新版把 `Level` 收窄为 `ServerLevel`，查配方时显式传入世界。两版 `R/assets/farmersdelight/models/block/cooking_pot.json` 摘要均为 `56f993803dc9`；新版新增 `R/assets/farmersdelight/items/cooking_pot.json:2-5` 指回方块模型。移植项目标注 MIT，模型来源与授权另核。

**原创思路**：为保温锅设计余热刻度，断火先消耗余热，再让烹饪进度回退。
