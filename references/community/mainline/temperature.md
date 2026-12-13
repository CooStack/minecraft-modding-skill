# 温度、湿身与冻结

玩家淋湿后更冷，沿 Frostiful 的环境温度和抗寒属性查。吃下冰柱后出现冻结图标，沿 Embers and Icicles 的状态效果查。僵尸在细雪里发抖还要另看转换计时。三处分别读 Thermoo 温度点、原版冻结刻数和实体自己的倒计时。

## Frostiful

默认分支 `26.1.x` 的快照 `6ec9f264` 以 Minecraft 26.1.2 和 Thermoo 10.1.6 为构建目标。[版本属性 L18–35](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/gradle.properties#L18-L35) 和 [公共模块依赖 L41–41](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/build.gradle#L41-L41) 给出坐标。下文的湿度指实体湿身程度，环境摄氏度、实体温度点和归一化温度比例各有用途。

### 同一片雪地里，为什么湿身后降温快，偶尔又没有降温

[初始化 L110–113](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/Frostiful.java#L110-L113) 接入两组 Thermoo 事件。[湿身回调 L34–61](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/SoakingEffects.java#L34-L61) 检测到 Scorchful 就跳过注册，旁观者贡献零。其余实体把淋雨、接触水或装水炼药锅、没入水下三项相加，再扣除光照和着火带来的干燥量。[分项计算 L64–96](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/SoakingEffects.java#L64-L96) 在水下加的是最大湿身刻数，开启光照干燥后扣的是方块光等级整除四的结果。这些值合成一次增量，最终湿度范围由依赖处理。

[环境温度回调 L40–70](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/ServerPlayerEnvironmentTickListeners.java#L40-L70) 对旁观者返回零，从环境组件取温度记录，缺失时取默认值。[摄氏度换算 L107–122](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/ServerPlayerEnvironmentTickListeners.java#L107-L122) 在高于冷阈值时返回零，等于阈值时已经进入降温公式。仅当结果为负且玩家湿身时才乘湿身倍率并转为整数。结果为零、玩家仍冷且环境至少 15 °C 时，回调改为返回一个升温点。

再看 [变温许可 L73–98](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/ServerPlayerEnvironmentTickListeners.java#L73-L98)。正增量直接返回 `DEFAULT`。非正增量先检查玩家刻数是否到达配置间隔，再检查温度比例是否低于下限。任一不通过都返回 `FALSE`，披风也无法绕过。通过后，穿指定披风返回 `TRUE`，其余玩家在配置或游戏规则关闭时返回 `FALSE`，否则交回默认处理。两个回调分别提供候选值和许可。要判断其他监听器怎样合并结果、湿身变化在哪一刻可见，以及体温怎样保存和同步，还需查对应 Thermoo 实现。

### 躲进屋后仍会变湿，抗寒何时恢复

[注入清单 L18–18](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/resources/frostiful.mixins.json#L18-L18) 中的 [生物刻末尾 L57–65](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/mixins/entity/LivingEntityMixin.java#L57-L65) 只在服务端依次执行霜冻束缚、积雪、湿身抗寒检查。[降雪判定 L55–80](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/system/SnowAccumulationSystem.java#L55-L80) 检查脚下和包围盒顶部，任一点符合降水、露天、高度图和群系降雪条件就逐刻积雪，受配置上限约束。

离开降雪区后，[融雪 L32–52](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/system/SnowAccumulationSystem.java#L32-L52) 在有积雪附件时先减一，再给 Thermoo 加两个湿身刻，余量不大于零就移除附件。因此最后一份雪也会打湿实体。这条直接写入路径没有经过前面的 Scorchful 注册判断。

紧接着，[湿身抗寒修正 L29–67](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/survival/system/SoakedFreezingSystem.java#L29-L67) 在配置开启、已经湿身、尚未施加惩罚且实体不忽略冰水时，向存在的环境抗寒属性添加总量乘法修正 `-1`。干燥且标记仍为真时移除修正并清标记。中途关闭配置会跳过整个检查，不能指望这次调用清理旧修正。

[附件定义 L44–54](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/registry/FDataAttachments.java#L44-L54) 为积雪刻数声明整数持久化和面向所有跟踪者的变长整数同步。已施加惩罚的布尔标记只初始化为假，修正本身也是临时的。[客户端滴水 L62–112](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/client/mixin/PlayerMixin.java#L62-L112) 根据湿身比例随机显示，还受 Scorchful、旁观、显示选项和上次水下状态限制。没有水滴时仍应检查服务端湿身值。

在 Minecraft 1.21.1 的 `2.4.0+1.21.1` 中，[Fabric 组件 L99–119](https://github.com/TheDeathlyCow/frostiful/blob/c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa/src/main/java/com/github/thedeathlycow/frostiful/entity/component/SnowAccumulationComponent.java#L99-L119) 把标记保存在组件字段，用 `addTransientModifier`。对应 `2.4.0+1.21.1-neoforge` 的 [NeoForge 附件 L108–126](https://github.com/TheDeathlyCow/frostiful/blob/bba89c9ef66c2fcdcd1de9948937d24342586547/src/main/java/com/github/thedeathlycow/frostiful/entity/attachment/SnowAccumulationComponent.java#L108-L126) 接收实体参数，用 `addOrUpdateTransientModifier`。追踪旧版重复施加问题时应从各自的积雪组件进入，默认分支才把这段逻辑拆给独立系统和布尔附件。

### 接触发热地衣后，为什么方块冷了，体温却没继续上升

[接触与放热 L74–110](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/block/SunLichenBlock.java#L74-L110) 要求地衣高于冷态且接触者是生物，[接触过滤 L146–154](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/block/SunLichenBlock.java#L146-L154) 排除旁观、创造玩家和火焰免疫实体。客户端创建粒子。服务端尝试添加持续时间取自配置、放大等级为热级减一的 [WARMING 效果 L43–48](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/registry/FMobEffects.java#L43-L48)，随后把方块换成保留原属性的冷地衣。换块没有检查添加效果的返回值。

[效果准入 L67–76](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/mixins/entity/LivingEntityMixin.java#L67-L76) 先检查能否冻结，只有通过这一分支后才会因无法过热而拒绝升温。即使成功获得效果，[升温条件 L33–46](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/entity/effect/WarmingMobEffect.java#L33-L46) 也只在实体温度点严格小于 `-10` 时调用父类，否则返回假。[每刻升温 L29–60](https://github.com/TheDeathlyCow/frostiful/blob/6ec9f264c6fc36662c830b56e9c9399a2db1a974/common/src/main/java/com/github/thedeathlycow/frostiful/entity/effect/TemperatureChangingMobEffect.java#L29-L60) 用最低温度的相反数乘以 `0.05 / 20`、放大等级加一和配置倍率，向上取整后以主动热源调用 Thermoo。这里的 `-10` 与环境温度回调里的摄氏度阈值不能互换。

## Embers and Icicles

默认分支 `main` 与目录中 1.21.1、26.4 对应的 `v1.1.1` 都锁在 `f95ec7c6`。能核实的差异来自同一提交的条件源码和资源选择。[Fabric 旧目标 L1–3](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/versions/1.21.1-fabric/gradle.properties#L1-L3) 指定 1.21.1，[Fabric 新目标 L1–2](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/versions/26.4-fabric/gradle.properties#L1-L2) 指定 `26.4-rc-2`，正式版兼容性仍待验证。[依赖坐标 L225–225](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/build.gradle.kts#L225-L225) 按加载器和游戏版本拼接 Asphodel API，[版本属性 L19–19](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/gradle.properties#L19-L19) 给出 1.4.3。

### 吃下冰柱后，冻结图标还在，冻结刻数却停了

Fabric 的 [默认物品组件事件 L106–110](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/fabric/FabricEntrypoint.java#L106-L110) 只在初始化时开启 `edibleIcicles` 才注册修改。[冰柱消费效果 L80–94](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/events/CommonEvents.java#L80-L94) 在 1.21.1 通过食物属性附加概率为一的效果，在 26.x 通过可消费组件添加效果。两者传入的 2400 都是效果持续刻数。

低于 26.4 的分支使用 [自注册冻结效果 L16–30](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/registry/ModEffects.java#L16-L30)。[效果准入 L30–45](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/freezing/LivingEntityMixin.java#L30-L45) 拒绝给冻结免疫类型添加此效果。已获得效果的实体每刻进入 [冻结更新 L18–33](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/effect/FreezingMobEffect.java#L18-L33)，只有 `canFreeze()` 允许时才把冻结刻数加一，并限制到该实体的冻结阈值。[着火检查 L19–34](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/burning/EntityMixin.java#L19-L34) 在着火时把许可改为假，效果更新仍返回真。这解释了持续时间和冻结进度为什么可以分开变化。

还要区分解冻路径。[细雪与解冻写入 L13–37](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/freezing/InsideBlockEffectTypeMixin.java#L13-L37) 在 1.21.1 包装 `aiStep` 的两处写入，第一处改为添加一刻效果，第二处只有没有冻结效果才执行原写入。26.x 中低于 26.4 的分支另在上面的 `aiStep` 判断里把持有效果也视作处于细雪。到 26.4 条件分支，效果引用切到 `MobEffects.FREEZING`，自定义效果类受 [版本条件 L1–11](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/effect/FreezingMobEffect.java#L1-L11) 限制。旧版每刻加一的实现不能直接用来预测新目标。这条消费路径使用实体效果和冻结刻数，未见单独保存或同步的湿度、体温字段。

### 为什么僵尸离开细雪就停止发抖，读档后又能继续转换

先确认 [资源选择 L45–53](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/build.gradle.kts#L45-L53)。低于 26.4 的构建纳入 [通用回移清单 L19–24](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/common/embers_and_icicles.backport.mixins.json#L19-L24)，同时列出僵尸逻辑与客户端渲染。26.4 使用 [空清单 L1–7](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/backport/26.4/embers_and_icicles.backport.mixins.json#L1-L7)。以下描述限于回移实现。

[僵尸刻末尾 L95–128](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/backport/ZombieMixin.java#L95-L128) 跳过客户端、已死亡、禁用 AI、关闭转换和没有目标类型的实体。[转换阈值和目标 L35–79](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/backport/ZombieMixin.java#L35-L79) 把普通僵尸转为 Frostbite，把尸壳或溺尸转为普通僵尸。这里直接读 `isInPowderSnow` 字段，仅持有冻结效果并不能启动转换。

接触计数达到 140 时，服务端将倒计时设为 300 并置转换标记。从下一次仍在细雪中的检查开始，先减一，严格小于零才 [执行转换 L131–147](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/backport/ZombieMixin.java#L131-L147)。离开细雪会把接触计数设为 `-1` 并清标记。再次进入时首刻从 `-1` 加到零，不能把两个阈值简单相加当成固定耗时。

[存取进度 L149–180](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/backport/ZombieMixin.java#L149-L180) 把接触计数写入 `FreezingTime`，把转换剩余时间写入 `FrostbiteConversionTime`，无对应进度时写 `-1`。1.21.1 的 `CompoundTag` 分支要求剩余时间键是数值且大于 `-1` 才恢复。26.x 回移分支用 `ValueInput`，缺失时取 `-1` 并显式清标记。即使已恢复，下次检查离开细雪仍会取消。

[转换附件 L18–52](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/registry/ModAttachments.java#L18-L52) 只在布尔值改变时写入，Fabric 用 `syncWith`，NeoForge 用 `sync`。[客户端读取 L17–33](https://github.com/cassiancc/Embers-And-Icicles/blob/f95ec7c66f06c98609b3b6643a912a3b33842923/src/main/java/cc/cassian/effects/mixin/backport/client/AbstractZombieRendererMixin.java#L17-L33) 在 1.21.1 补上 `isShaking` 返回值，在 26.x 回移分支设置渲染状态的 `isConverting`。客户端凭这个标记能显示抖动，无法从中读出还剩多少刻。

以上按锁定归档静态核查，未运行上游构建或客户端。条件源码显示各目标预期选择的实现，实际注入命中和跨端到达顺序仍需对应构建验证。
