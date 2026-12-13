# 跨模组联动与附属开发

先从要实现的行为进入，再确定谁持有状态、谁提供接口、谁负责注册，以及未安装另一方时需要保留哪些功能。以下判断来自固定提交的静态阅读，测试项留给目标项目验证。

## 从调用方追到宿主

```text
python -X utf8 scripts/mc_community.py links ae2 -m enderio -v 1.21.1
python -X utf8 scripts/mc_community.py links geckolib -m neo-origins -v head
python -X utf8 scripts/mc_community.py links geckolib -m epic-fight -v 1.21.1
python -X utf8 scripts/mc_community.py links geckolib -m epic-fight -v head
```

`-m` 指导入方，位置参数是被引用项目的 ID。省略位置参数可以列出某个项目的多种联动。`url` 指向调用方引用，`host_url` 指向同版本标签下的宿主声明。主线分别锁定各自的默认分支，两个分支可能使用不同的游戏版本。`--sha` 只筛选调用方。先确认加载器、两端依赖版本和源码集，再对照实际发行包。

|返回值|读法|继续核对|
|---|---|---|
|`type`|完全限定类型名命中宿主声明。多处声明按一次导入计，全部列入 `candidates`|是否属于公开接口，构建是否包含该源码集，是否实际使用|
|`owner`|只定位了导入成员的所属类|查字段或方法的可见性、签名和重载|
|`wildcard`|通配符导入|在调用文件中找具体用到的类，再查宿主 `symbol`|
|`unresolved`|对应快照未定位到同名声明|核实缺失快照、包名变化、替代版本、可选分支或生成代码|

[联动索引](links.json)包含 20 组有方向的项目组合，按版本计 780 处显式导入和 6 处已核实的反射候选。其中 730 处命中类型、2 处只命中所属类、19 处是通配符、35 处未定位。覆盖九个宿主的自有包及 Neo Origins 的 GeckoLib 反射入口。可选加载、Mixin 字符串、注册名、通用物品标签、配方和数据包仍需独立查找。某项目随附的 Fabric API 或 AppleSkin 占位类不计作该项目提供的接口。

## 加工前后的物品数据

Exposure 在 [FillingBySpoutMixin 第 27–47 行](https://github.com/mortuusars/Exposure/blob/6b757575c097165fd7526185c86c8b4ba71b6391/neoforge/src/main/java/io/github/mortuusars/exposure/neoforge/mixin/create/FillingBySpoutMixin.java#L27-L47) 调整 Create 已经抽取出的结果列表。输入为胶卷才复制列表。找到第一个胶卷产物后，先存下产物上的装配进度，再应用输入物品组件，最后把进度还给产物。循环在首次命中后结束。

为有署名、染色或品质的半成品做附属时，先列出由原料继承的字段和由新工序产生的字段。测试普通输入、多个产物、无装配进度、旧进度与新进度冲突以及连续两道工序。这里的注入点依赖 NeoForge 版本的局部变量和调用位置，迁移前要核查实际宿主字节码。

## 用仓库库存驱动设备

[Theurgy 取物适配第 19–69 行](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/integration/occultism/impl/OccultismIntegrationImpl.java#L19-L69) 先检查 Occultism 是否已加载，再要求来源是映射库存、过滤器为允许列表。按列表顺序模拟提取，检查目的端过滤器并试插。真正插入后，用尝试数量减去余量计算扣除数。忽略组件匹配时，最终扣减使用实际取到的物品重新建键。一次成功后就返回。

这段逻辑中的真实插入在真实扣除之前。新设备接入会在回调中修改库存的第三方容器时，要单测模拟和实际结果不一致、只容纳部分、同品种不同组件和提取端失效。确认插入数与实际扣除数相等，避免重复出货。

逆向联动有不同用途。[Occultism 展示占卜结果第 13–40 行](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/integration/theurgy/TheurgyIntegration.java#L13-L40) 检查 Theurgy 加载状态，把指示距离限制到十格，并要求两端区块已加载且位于客户端。验证远处目标时分别记录真实目标和显示终点。关闭表现不应改变服务端判定。

## 网络节点什么时候可用

[Ender IO 对 AE2 的节点封装第 19–107 行](https://github.com/Team-EnderIO/EnderIO/blob/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/enderio-modded-conduits/src/main/java/com/enderio/modded_conduits/common/modules/appeng/ConduitInWorldGridNodeHost.java#L19-L107) 用 `main_node` 存节点数据，构造时暂存标签。调用 `loadMainNode` 前必须已有受管节点，否则抛异常。有暂存数据时加载一次再清空。`getGridNode` 在节点尚未创建时可以返回空。`clearMainNode` 还清除致密标记。

用 `callers loadMainNode` 查上游何时装配，再查卸载、移除、节点销毁和重新加入。读档后立刻查询、切换线缆类型、区块卸载和再次加载时，分别验证节点数量、网络可见性和连接类型。存盘编码与网络编码须独立核实。

## 热量适配要区分方向

PneumaticCraft 的 [PNC2MekHeatAdapter](https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/java/me/desht/pneumaticcraft/common/thirdparty/mekanism/PNC2MekHeatAdapter.java#L13-L52) 向 Mekanism 暴露一个热容，换算热阻并将传入热量乘以配置效率。[Mek2PNCHeatAdapter](https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/java/me/desht/pneumaticcraft/common/thirdparty/mekanism/Mek2PNCHeatAdapter.java#L23-L71) 读取对端第零个热容，对指定方块提高热阻，`addHeat` 只在正值分支向对端传入除以效率的量。两侧的符号约定和配置前提要从调用者查起。

测试端口方向、效率为零时是否还注册适配器、相邻两端谁驱动交换、负值路径和空闲状态。比较一次逻辑刻前后双方的温度和热容，防止同一对方块被两个系统重复结算。

## 区分动画库的直接调用与反射

Epic Fight 的 1.21.1 快照有 12 处导入能在 GeckoLib 4.9.6 找到类型。对两边各自的默认分支查询，同样的 12 处导入都没有对应类型。迁移须重新核对渲染器、骨骼对象和事件接口。详见 [Epic Fight 与 GeckoLib](geckolib/epic-fight.md)。

[Neo Origins 的变形动画](geckolib/neo-origins.md) 按顺序尝试两套包名，绑定时同时查找播放和停止方法。1.21.1 命中第一套，主线命中第二套，26.4 没有同标签的 GeckoLib 源码快照。测试库缺失、替身尚未生成、控制器名缺省、动作未注册和播放过程中切换形态。
