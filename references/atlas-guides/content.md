# 内容系统：从注册到玩家拿到物品

适用 [1.21.1 Atlas](../minecraft-1.21.1/atlas/index.md) 和 [26.4 Atlas](../minecraft-26.4/atlas/index.md)。下文 `类:旧行/新行` 依次对应两版 Atlas 的源码包，均按各自 SQLite `meta` 核对过 SHA-256；1.21.1 不使用旧数据清单中的另一份补丁包。行号用于跳到方法，不是加载器扩展点。先确认项目映射、加载器和注册时机，再套用流程。

| 要实现的功能 | 首先找谁 | 最后由谁落实 |
|---|---|---|
| 新增可使用的物品 | `Items`、`Item.Properties`、`Item` | `ItemStack` 分派交互，模组创造栏负责展示 |
| 每叠独立的次数、模式 | `DataComponentType`、`PatchedDataComponentMap` | 栈持有改动，容器负责通知和同步 |
| 合成时保留输入属性 | `RecipeManager`、`RecipeHolder`、`CraftingInput` | `assemble` 产生新栈，`ResultSlot` 结算原料 |
| 按条件奖励或填箱 | `LootParams.Builder`、`LootContextParamSets` | `LootTable` 生成，`Inventory` 或 `fill` 接收 |
| 背包与机器互移 | `AbstractContainerMenu`、`Slot`、`ChestMenu` | `quickMoveStack` 路由，底层 `Container` 保存 |
| 查询、写入或限制附魔 | `Holder<Enchantment>`、`Enchantment` | `EnchantmentHelper` 选择组件并写回 |

## 1. 注册表：先确定要传的是键、引用还是值

- `Registries.ITEM` 标识注册表，`BuiltInRegistries.ITEM` 是实际的内建表。`ResourceKey<Item>` 把表和条目 ID 绑在一起；同名方块和物品仍是两条注册。`Holder<T>` 可用于标签、集合和引用比较，只有需要实例方法才取 `value()`。不要把临时数值序号当存档 ID。
- 按名称查可选值用 `Registry.getOptional`（`Registry:79/70`），结果是 `Optional<T>`，不是 `Optional<Holder<T>>`。旧版名称类型 `ResourceLocation`，新版 `Identifier`。旧版查引用可看 `Registry.getHolder(ResourceKey):143`；新版勿机械照搬旧名，需引用时从当前注册表的查找接口按键取。依赖缺失可恢复时走空值分支，必需条目缺失时报告表名和键。
- 新物品沿项目的注册事件或延迟注册入口创建一次。旧版 `Items:2125` 注册已构造的物品；新版 `Items:3078` 先 `properties.setId(id)` 再把属性传给工厂，`:3083` 用同一键注册。加载器若已经注入键，复用该流程。不要把原版静态初始化当作任意时刻都能写内建表的许可。
- 数据驱动的附魔等内容，保存稳定的键，在当前世界的注册表上下文解析引用。不要让上次世界或重载前的对象成为永久缓存。新增方块另查 `BlockItem` 注册和方块到物品的映射；新增物品及方块物品都要接入模组对应创造栏的实际填充回调，除非用户明确排除。能按 ID 取到不代表创造栏有条目。

## 2. 物品：分清定义、动作与这一叠的状态

| 场景 | 入口及源码 | 行为与选择 |
|---|---|---|
| 对方块使用 | `ItemStack.useOn:353/359` → `Item.useOn:131/193` | 位置、面、手与栈取自 `UseOnContext`。不接管时让后续交互继续，不能把所有点击都报成功。 |
| 手持使用 | `ItemStack.use:373/389` → `Item.use:140/204` | 1.21.1 返回 `InteractionResultHolder<ItemStack>`；26.4 返回 `InteractionResult`。迁移要同时调整调用方对动作结果与替换栈的处理。 |
| 持续使用完成 | `ItemStack.finishUsingItem:377/398` → `Item.finishUsingItem:155/229` | 返回使用后的栈。开始阶段只启动动作时，不要在开始和完成各扣一次；中断与完成分开处理。 |
| 取一部分 | `ItemStack.split:304/329`、`copyWithCount:538/597` | `split` 转移数量并缩小原栈；`copyWithCount` 构造指定数量副本，不扣库存。预览用副本，交付才扣减。 |
| 判断能否合并 | `ItemStack.isSameItemSameComponents:587/646`、`matches:560/619` | 前者比较物品和组件，不要求数量相等；后者还检查数量。仅物品相同不能证明可合并，仍须检查槽位规则和数量上限。 |

**例：一次点击消耗一次充能。** 在 `Item.Properties.component` 中设置新栈默认值；实际次数存到当前手上的栈，不写共享 `Item` 字段。服务端重新读值，零次直接拒绝，动作成功再写回。若允许堆叠，组件描述的是整叠，不是每个单位；需要逐件计数就限制堆叠，或先拆分再处理并为余物找去处。耐久物品先查 `Item.Properties.durability:360/431`，避免叠加冲突的最大堆叠配置。

## 3. 数据组件：编码、默认值、差量和回滚

1. 先检查 `DataComponents` 是否已有同语义类型；自定义时注册共享 `DataComponentType<T>`。值要有稳定的相等性，用不可变值替换旧值，避免多个栈共享可变集合而绕过变化检测。
2. `persistent(Codec)` 定义持久化；`networkSynchronized(StreamCodec)` 指定网络编码。两版 `DataComponentType.Builder.build:74/72` 在未给流编码时从普通 Codec 派生带注册表上下文的流编码；两者都未提供会报 `Missing Codec for component`。仅有流编码不等于能存盘；仅给普通 Codec 也不等于只保存在服务端。
3. 用 `stack.get(type)` 区分缺失，用 `getOrDefault` 处理缺失但不写回。`set` 写本栈覆盖值，`remove` 可以屏蔽物品原型的默认值。要恢复某一默认值，应从原型取值再设置，原型没有才移除。不要用一次全补丁恢复清掉无关的命名或附魔。
4. `PatchedDataComponentMap.restorePatch:116/125` 会清空现有差量再恢复快照，并非合并。`ItemStack.applyComponentsAndValidate:685/793` 先保存旧补丁，再应用并校验，校验失败恢复旧补丁。方法返回 `void`，不能把调用结束当作写入成功；关键结果需回读。它不会回滚你已经扣掉的其他物品。

排错顺序：重进后丢值先查持久化和容器保存；只有显示不更新查流编码、槽位变化通知和同步；同名物品不能合并先比较组件，尤其是显式移除默认值、名称和附魔。不要为解决合并问题丢弃所有差量。

## 4. 配方：匹配、预览与扣料分开

**选路线。** 既有有序配方能表达形状和固定结果时直接用数据；结果依赖输入组件时再考虑自定义组装。`RecipeType` 决定机器查询哪组配方，`RecipeSerializer` 决定如何解码定义，`RecipeHolder` 保留具体配方身份。新增序列化器不等于机器会查询新类型。

| 检查点 | 1.21.1 | 26.4 |
|---|---|---|
| 定义解码 | `RecipeSerializer:9` 是接口 | `RecipeSerializer:7` 是持有 `MapCodec` 和标记为弃用的 `StreamCodec` 的记录；`Recipe:22` 按注册的序列化器分派 |
| 匹配 | `Recipe:21` 的 `matches(input, level)` | `Recipe:29` 同样接收输入和世界 |
| 构造结果 | `Recipe:23` 的 `assemble(input, HolderLookup.Provider)` | `Recipe:31` 的 `assemble(input)`，`ShapedRecipe:70` 用 `result.create()` |
| 重复查询 | `RecipeManager.createCheck:174`，检查器接收 `Level` | `RecipeManager.createCheck:169`，检查器接收 `ServerLevel` |
| 容器余物 | `ResultSlot:66` 调 `RecipeManager.getRemainingItemsFor` | `ResultSlot:80` 查匹配配方并调用其 `getRemainingItems`，不能假设仍在通用 `Recipe` 上 |

**例：把输入的自定义名称带到成品。** 从实际格子构造 `CraftingInput`，用 `RecipeManager.getRecipeFor`（`:77/105`）按类型查 `Optional<RecipeHolder<…>>`。没命中就清空预览。命中后调用 `value()` 上的组装方法，为成品创建独立栈，仅复制允许继承的名称，别连输入耐久、数量和容器内容一起迁移。`matches` 和预览可多次执行，不要在其中扣料或发奖励。

玩家取走时重新确认输入与输出空间；参照 `ResultSlot` 按裁剪后的输入坐标映回原网格，再扣对应原料、处理剩余容器。能回原格就回原格，否则入背包或处理溢出。机器自有结算不要再调用一次工作台扣料。高频机器可按实例复用检查器，不要把上次产物当作下次匹配结果。重点检查偏移摆放、重复预览、Shift 连取、满背包和数据重载。

## 5. 战利品：先选上下文，再决定生成还是填箱

1. 服务端取得当前表和 `ServerLevel`，用 `LootParams.Builder` 描述触发场景。箱子看 `LootContextParamSets.CHEST:22/42`，位置 `ORIGIN` 必需，触发者 `THIS_ENTITY` 可选。不要把其他场景的参数一股脑塞进来。旧版 `withParameter:83` 使用 `LootContextParam`，新版 `:61` 使用 `ContextKey`；`create` 对应 `LootContextParamSet` 与 `ContextKeySet`。先排除缺必需键、带入未允许键，再怀疑概率。
2. `LootPool.addRandomItems:97/93` 先验池条件，抽取次数为 `rolls.getInt + floor(bonusRolls.getFloat × luck)`，每次从展开后的正权重候选选择。`getWeight(luck)` 也接受幸运值。多个池各自运行；条目权重不是全表百分比。例：同一次只有权重 1 和 3 的两个有效候选时，前者占 1/4；条件筛掉另一个就不再是 1/4。
3. 要自己发放用 `LootTable.getRandomItems`，常规路径经过 `createStackSplitter:61/66`，不要把 `getRandomItemsRaw` 当同义方法。要填已有容器用 `LootTable.fill:145/146`，先保证可用空槽；不能假定已有栈会自动腾出空间。不要先抽一次奖励再调用 `fill`，那是两次生成。
4. 查不到预期物品时，依次核对表键、上下文、池条件、实际抽数、有效权重、函数改写、接收容器容量。仅观察最终背包无法区分没抽到和没放进去。

## 6. 背包与菜单：定义槽位区间，按实际转移量结算

`Inventory` 是玩家库存，`Container` 保存格子，`Slot` 把一个底层格子暴露给菜单，`AbstractContainerMenu` 管理菜单编号、点击和同步。屏幕只负责交互展示。菜单槽号取决于 `addSlot` 顺序，不等于底层库存编号；两端顺序和数量必须一致。`stillValid` 校验访问条件，方块菜单可参考 `AbstractContainerMenu:70/95` 的 `ContainerLevelAccess` 重载。

**实现 Shift 点击。** 从 `ChestMenu.quickMoveStack:81/75` 起读。箱子有 `N = 行数 × 9` 格时，箱子到玩家走 `[N, slots.size())` 逆序，玩家到箱子走 `[0, N)` 正序。机器应拆出输入、燃料、输出各区间，输出槽不要包含在任何自动写入区间。

- `moveItemStackTo:594/652` 的上界不包含在内，最后一个参数改变遍历方向。先合并已有同物品同组件的栈，再找允许放入的空槽。特别注意已有栈合并路径不能依赖空槽的 `mayPlace` 检查拦截；输入限制要体现在路由中。`true` 表示发生过移动，不保证源栈已空。
- 移动前复制原栈；失败或数量不变返回 `ItemStack.EMPTY`，成功后清空耗尽的源格或标脏剩余栈。特殊结果槽按其取出回调执行奖励与扣料，避免漏调或双调。`broadcastChanges:167/196` 用于同步变化，不代替容器持久化。
- 直接发放看 `Inventory.add:226/252`，调用后检查传入栈剩余量，不要按原数量再次发放。需要原版回包与溢出处理时看 `placeItemBackInInventory:279/305`；26.4 多出 `Prediction` 参数，按调用场景选择，不照搬旧版单参调用。

最小检查：目标全满时源不变；目标还差 2 个满栈、源有 5 个且无空槽时源剩 3 个；组件不同时不合并；输出槽已有同类物品时也不能反向塞入；关闭菜单后临时输入有归属。

## 7. 附魔：有效附魔、书中储存与兼容性是三件事

1. 从当前注册表按键取得 `Holder<Enchantment>`。读实际生效等级用 `EnchantmentHelper.getItemEnchantmentLevel:50/48`，读取 `DataComponents.ENCHANTMENTS`；旧版第二参数是 `ItemStack`，新版是 `ItemInstance`。附魔书显示有附魔但此处读到零，先检查是否读错组件。
2. 合成或转移用 `getEnchantmentsForCrafting:77/75`，通过 `getComponentType` 对附魔书选择 `STORED_ENCHANTMENTS`，普通物品选择 `ENCHANTMENTS`。书上存储的附魔不能直接视为装备生效效果。
3. `Enchantment.canEnchant:191/185` 检查支持物品；`isPrimaryItem:135/129` 还涉及主选范围。`areCompatible:172/166` 排除相同引用并检查双方的互斥集合。升级同一种附魔要单独处理，不能把它当作两个不同附魔做兼容判断。再核对等级上限和实际装备槽，能写入不代表效果会触发。
4. 增量修改用 `EnchantmentHelper.updateEnchantments:55/53`，从已有组件创建 `ItemEnchantments.Mutable`，回调后转成不可变值写回。缺目标组件时先查 `canStoreEnchantments`，不要假定回调必执行。`setEnchantments:73/71` 替换整个目标集合，不会自动保留其他附魔；上述写入工具不能代替业务上的适用性、互斥和等级校验。

**例：合成时从书转移一个附魔。** 从书的合成视图取目标等级，检查成品支持范围、已有同类等级和其余互斥项，在新成品栈上增量更新；失败时不消耗书。成功后由唯一的取出流程扣料。验证普通物品、附魔书、缺组件、同类升级、互斥、满背包六种分支，分别观察预览和实际交付。
