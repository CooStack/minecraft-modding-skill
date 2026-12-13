# 社区模组版本对照：能源、采掘、酿造与地牢

按 [清单](../manifest.json) 选取 Fabric 样本，行号指向对应提交的源码归档。版本声明不能证明运行兼容。下列许可仅记录代码授权线索；模型、纹理、动画和图标的权利须另核，SHA-256 前缀只供比对。

## energized-power

Fabric 3.0.13 · 代码 MIT。1.21.1 `513ab170cff201c22f619cc93a5592bb55d50be0`；26.4 `411ebd685d3aa0c731a4cfdb07b7bc529aadd415`。

两版服务端都用太阳角的余弦修正天光，再按面板峰值折算发电量。`src/main/java/me/jddev0/ep/block/entity/SolarPanelBlockEntity.java` 中，1.21.1:135–151 调用 `getSunAngle`；26.4:136–152 按方块位置读取 `SUN_ANGLE`，先把度转成弧度。

在 `src/generated/resources/assets/energizedpower/` 下，旧版 `models/item/solar_panel_1.json:2` 通过父模型、新版 `items/solar_panel_1.json:2–4` 通过模型字段指向同一块模型 `models/block/solar_panel_1.json`（`4741498bc39b`）。**原创思路**：在面板界面叠画无遮挡预期曲线和实测曲线，帮助玩家判断是否要换位置。

## additional-enchanted-miner

选 Fabric，追踪三加载器共享的 `common` 层 · 代码 LGPL-3.0-only。1.21.1 `5bd754d770e026e6863a45cbf9acbfa1cd26735f`；26.4 `3e335893c25fbbe7341a93672a9e208cee1460d4`。

`common/src/main/java/com/yogpc/qp/machine/misc/FrameBlock.java` 中，1.21.1:74–109 在 `onRemove` 判断方块类型改变后触发连拆；26.4:78–111 改从 `affectNeighborsAfterRemoval` 进入。两版都按 26 个方向逐层搜索同类框架，但用六面邻接检查流体（旧版:35–37，新版:39–41），临水框架不加入拆除队列。

两版 `common/src/main/resources/assets/quarryplus/textures/block/frame.png` 字节相同（`3aeb364c1b87`）。**原创思路**：拆前用两种轮廓分别标记将移除的框架和因挡水而保留的节点，让玩家先看清连拆边界。

## toil-and-trouble

Fabric · 代码 MIT。1.21.1 `03b3e7ed731b6808f9917af83f249fe835a5a267`；26.4 **冲突候选** `bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe`，并非已核实的正式版提交。

1.21.1 的 `settings.gradle.kts:25` 明列 Fabric 与 NeoForge；候选来自 `heads/26.1`，同文件第 25–27 行只列 26.1、26.2、26.3。[发行记录](https://modrinth.com/mod/toil-and-trouble/version/iF5PX847) 虽标为 release，构建名却是 `1.6.4+26.4-rc-1-fabric`。因此无法据此对照正式版的炼药锅行为或动画。应先取得明确针对 26.4 正式版的 Fabric 发布标签与对应提交，核对构建矩阵和发布包中的版本约束，再逐项核查配方匹配顺序及动画元数据。

## roguelikedungeons

Fabric · 代码 GPL-3.0-only。1.21.1 `0b4c53ce3a4dbd37004c6261f297cde14d093c65`；26.4 `5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4`。

两版 `src/main/java/com/greymerk/roguelike/settings/dungeon/DungeonSettingsDefault.java:16–40` 都默认从 Y=50 排到 −50，每下降 10 格取下一项，越界时取首项或末项。第 31 行给 `CRUMBLED_MOSSY` 的 `addAtLeast` 参数从 2 降为 1；这是最低配置变化，不能断言实际生成必少一层。

两版 `src/main/resources/fabric.mod.json:16` 的图标路径从 `icon.png` 改为 `assets/roguelike/icon.png`，图像字节相同（`0301fd6e81dc`）；这不是房间纹理证据。**原创思路**：沿下行楼梯逐步增加墙面裂纹，让玩家在进入新楼层前预判下一层主题。
