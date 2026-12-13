# Better Archeology：从遗迹方块追到刷取奖励

先看物品来源，再看刷取速度。相同的含化石泥土可以在结构放置时绑定不同的表；换一把刷子只会影响这里核查到的使用节奏和冷却路径，不能据此认定提高了稀有度。按表名查具体位置，请直接打开[两版奖励反查表](better-archeology-loot.md)。

|官方快照|构建目标|源码、资源根目录|
|---|---|---|
|[默认分支 f73d8d36](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/gradle.properties#L13)|26.3，不是 26.4|[common/src/main](https://github.com/Pandarix/BetterArcheology-MultiLoaded/tree/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main)|
|[历史快照 11c6e42d](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/gradle.properties#L13)|1.21.1|[common/src/main](https://github.com/Pandarix/BetterArcheology-MultiLoaded/tree/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main)|

## 先查结构放置

两份快照各有 25 项结构定义、3 个结构集、39 个模板池、17 个处理器列表。看到处理器不等于它必然被某座结构使用。先从结构的起始池查到实际池元素及其 `processors`，再核对模板内是否存在输入方块；若处理器没有命中，检查模板自身保存的方块实体数据。不要把结构集权重、模板池权重与掉落权重相乘，当作未经验证的世界生成率。

下面按默认分支 [worldgen/processor_list](https://github.com/Pandarix/BetterArcheology-MultiLoaded/tree/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/resources/data/betterarcheology/worldgen/processor_list) 中直接位于 `processors[].rules[]` 的规则查找 `block_entity_modifier`。表名相对 [loot_table/archeology](https://github.com/Pandarix/BetterArcheology-MultiLoaded/tree/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/resources/data/betterarcheology/loot_table/archeology)，运行时前缀是 `betterarcheology:archeology/`。注意目录拼作 `archeology`，原版表类型却拼作 `minecraft:archaeology`。

|处理器|输入与结果|绑定或核查边界|
|---|---|---|
|`desert_obelisk`、`sussand_desert`|原版可疑的沙子，输出 `dusted=0`|两者都追加 `desert_sand`，不是两种独立奖励。|
|`fossil_chicken`、`fossil_creeper`、`fossil_jungle`、`fossil_sheep`、`fossil_villager`、`fossil_wolf`|匹配 `betterarcheology:fossiliferous_dirt`，输出同种方块且 `dusted=0`|各自追加 `fossiliferous_dirt_` 加对应后缀。不能仅凭方块 ID 确定奖励。|
|`susdirt_taiga`、`susredsand_mesa`|分别匹配模组的 `suspicious_dirt`、`suspicious_red_sand`|分别追加 `taiga_dirt`、`mesa_red_sand`。|
|[sussand_underwater](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/resources/data/betterarcheology/worldgen/processor_list/sussand_underwater.json)|有两条涉及战利品的直接规则。其中一条把原版可疑的沙子改成含化石泥土。|这条规则写入 `fossiliferous_dirt_guardian`。不能只按处理器文件名查同名表，也不能把两条声明解释成每块抽两次。|
|`ruins_sand`|匹配 `minecraft:chest`，输出仍为箱子|追加 `chest_buried_ruins_sand`，这里没有给沙子指定刷取物。|
|`susgravel_plains`|匹配普通砂砾，转为可疑的砂砾|通过 `processors[].delegate.rules[]` 追加 `plains_gravel`，外层 `capped` 另有限额。|
|`catacombs`、`light_temple`、`temple_jungle`、`tumulus`|在上述直接规则层未找到战利品字段|继续查委托处理器和模板 NBT，不能由此断言没有奖励。|

### 普通砂砾、可疑的沙子与容器

默认分支的 [susgravel_plains](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/resources/data/betterarcheology/worldgen/processor_list/susgravel_plains.json) 由 `buried_ruins_sand` 和 `stonehenge_grassy` 两个池元素引用。内层 `random_block_match` 对 `minecraft:gravel` 使用 0.1 的概率，输出 `minecraft:suspicious_gravel`，`dusted=0`；外层 `limit=6` 是上限，不保证一定有六处。绑定的 [plains_gravel](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/resources/data/betterarcheology/loot_table/archeology/plains_gravel.json) 只抽一次：权重 6 的条目委托原版沙漠神殿考古表，另一个条目是 `artifact_shards`，未显式给权重。按默认权重 1，进入该表后直接抽中碎片的概率为 1/7。它不是一块原始砂砾最终产出碎片的概率。

两版 `underwater_0` 到 `underwater_3` 的模板池都指定 `sussand_underwater`。其两条规则各有独立输入：可疑的沙子转为含化石泥土并绑定守卫者化石表，木桶保留为木桶并绑定 `chest_underwater`。1.21.1 用 `Name`、`Properties` 表达方块状态；默认分支的含化石泥土改用 `id`、`properties`，木桶则直接写成字符串。移植时不能只改战利品 ID。

### 一块含化石泥土能刷到什么？

以 [fossil_chicken](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/resources/data/betterarcheology/worldgen/processor_list/fossil_chicken.json) 为例：输入是方块匹配，位置谓词为 `always_true`，`append_loot` 指向 [fossiliferous_dirt_chicken](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/resources/data/betterarcheology/loot_table/archeology/fossiliferous_dirt_chicken.json)。单池 `rolls=1`、`bonus_rolls=0`。头部和躯干各重 1，骨头和骨粉各重 2，总重 6。因此在这张原始表确实生效且未被改写时，一抽得到任意化石部件的概率为 **2/6，即 1/3**；指定头部是 1/6。一次抽取不会同时给出头部与躯干。这个数不包含遇到遗迹、抽到模板、模板生成方块或完成刷取的概率。

每版 `loot_table/archeology` 下都有 36 份文件，不能当成 36 种刷取奖励。默认分支的 `loot_catacombs_equipment`、`loot_catacombs_generic` 和 `sword_loot` 即使文件名不以 `chest_` 开头，类型仍是 `minecraft:chest`。确认表类型后还要看池的抽取次数、条目条件和函数。

## 加速为什么要改两个地方？

两版 `common/src/main/resources/betterarcheology.mixins.json:11–14` 都列出了物品、犰狳交互与方块实体三处混入。以下 Java 路径相对 `common/src/main/java/net/Pandarix/`。

1. **物品端决定何时尝试。** `item/BetterBrushItem.java:25–32` 从档位取得 `getBrushTickRate()`，使用动作仍为 `BRUSH`。两版 [BrushItemMixin:15](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/java/net/Pandarix/mixin/BrushItemMixin.java#L15) 都重定向 `onUseTick` 中的 `getUseDuration` 调用。设剩余时间为 `r`，档位间隔为 `s`，增强刷在 `r % s == 0` 时返回 `r + 4`，其他时候返回 `r`；普通刷仍调用原方法。这不是永久修改物品的最大使用时间。默认分支的 [BetterBrushTiers](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/java/net/Pandarix/util/BetterBrushTiers.java#L13) 分别读三种刷子的配置，返回 `Math.max(1, speed)`，因此从该路径取得的间隔不会为零。提示增幅用 `(10 / s - 1) × 100%` 计算并格式化为整数；间隔 3 对应约 +233%，不是缩短 233% 的用时。
2. **方块端调整下一次允许刷取的时间。** [默认 FasterBrushingMixin:19](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/common/src/main/java/net/Pandarix/mixin/FasterBrushingMixin.java#L19) 在 `brush` 调用 `unpackLootTable` 的位置注入。实际判断的是使用者 `getUseItem()`，不是单看回调参数中的物品。增强刷把现有 `coolDownEndsAtTick` 加上 `s - 10`。例如间隔 6 会把原截止时间提前 4 tick，并非设置为第 6 tick。异常仅记日志，没有主动取消原方法，也没有直接生成物品。
3. **移植时重新核对方法描述符。** [旧版 FasterBrushingMixin:17](https://github.com/Pandarix/BetterArcheology-MultiLoaded/blob/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/common/src/main/java/net/Pandarix/mixin/FasterBrushingMixin.java#L17) 目标接收 `Player`，默认分支的目标接收 `ServerLevel, LivingEntity, ItemInstance`。两边算式相同不表示旧注入点仍能命中。`try/catch` 在回调内部，无法修复混入装载阶段的描述符不匹配。

## 旁路与表现

- `ModItems.java` 默认分支 30–35、79–90，旧版 28–30、62–73：铁、钻石、下界合金刷耐久分别为 128、512、1024，最后一种耐火。注册监听器复用原版刷子的发射器行为，拿不到行为就警告并跳过；这不能证明发射器也具有玩家使用物品时的加速效果。
- `mixin/ArmadilloBrushingMixin.java` 默认分支 14–18、旧版 15–19：带 Fabric 平台限定，重定向 `mobInteract` 中的物品判定，以 `instanceof BrushItem` 代替精确物品比较。目标参数从 `Item` 变为 `Object`。这里检查的是刷子基类，不仅是本模组三种刷子；不能据此推断其他加载器采用同一条路径。
- `item/BetterBrushItem.java` 默认分支 35–44、旧版 34–45：旧版显式覆盖 `isEnchantable` 并添加速度提示；默认分支仅在间隔不等于 10 时添加提示且调用父类提示方法。提示百分比来自 `getSpeedFactor()`，刷取判定用的是 `getBrushTickRate()`，两者不要混作一个配置值。

上述结论来自两份官方源码及内置资源，不包含运行时数据包覆盖、模组整合后的最终注入顺序或客户端实际动画帧率。模板内已存的奖励坐标可在[反查表](better-archeology-loot.md)核对；其他方块状态及拼图连接见[结构模板索引](../media-nbt.md)。
