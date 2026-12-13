# Farmer’s Delight：锅里有菜为什么取不出来？

官方 `head` 和 `1.21.1` 指向同一提交 [dd8b9b0bfec9](https://github.com/vectorwing/FarmersDelight/tree/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259)。[构建配置](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/gradle.properties) 明确指定 Minecraft 1.21.1。本篇不包含 Fabric 移植，不把这份实现当作 26.4。以下行号均指该提交。

## 先看九个槽位

[CookingPotBlockEntity:64](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java#L64) 把同一份库存分成四区。最重要的区分是：**槽 6 有成品就说明锅内有餐食；槽 8 为空只说明当前没有可从该槽提取的成品。**

|槽位|作用|检查点|
|---|---|---|
|0–5|原料|`hasInput` 只查这六格。成功结算时逐个非空槽减一，不是每轮清空整组。|
|6|锅内餐食 `MEAL_DISPLAY_SLOT`|既是显示内容也是实际库存。下一锅是否能继续煮，先查这里能否容纳结果。|
|7|盛装容器 `CONTAINER_SLOT`|盛装时才消耗，不能代替食材，也不是原料余物的接收槽。|
|8|输出 `OUTPUT_SLOT`|分装后才进入；堆叠余量和物品兼容性决定能否继续转出。|

按菜品、工具、掉落物或配方 ID 搜索时，打开[烹饪与切制配方反查表](farmers-delight-recipes.md)。每一行都链接到该提交的原始 JSON。

### 漏斗接在哪一面？

能力注册见 100–122 行，实际读写限制见 [CookingPotItemHandler:24](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/inventory/CookingPotItemHandler.java#L24)。查询面为 `UP` 时返回构造方向为 `UP` 的处理器；其他查询面，包括空查询面，返回构造方向为 `DOWN` 的处理器。处理器内部把空方向视为顶部，但注册回调没有为此构造空方向处理器。

|查询面|允许插入|允许提取|常见误判|
|---|---|---|---|
|上方|0–5 原料|0–5 原料|上方并非只进不出。双向管道可能抽走尚未结算的原料。|
|水平侧面、下方及该回调的空查询面|7 容器|8 输出|看得到槽 6 也不能用这个包装器直接取走锅内餐食。|

`getSlots`、`getStackInSlot`、`getSlotLimit` 和 `isItemValid` 直接委托给底层库存。只看这些返回值无法推断某方向允许读写哪些槽。应模拟 `insertItem` 和 `extractItem`：被拒绝时，前者原样返回来物，后者返回空栈。即使槽 7 接受了来物，是否能盛装这道菜仍要看 `isContainerValid`。

### 热源隔一层能不能用？

[HeatableBlockEntity:19](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/HeatableBlockEntity.java#L19) 先查正下方一格。如果命中 `HEAT_SOURCES`，有 `LIT` 属性就直接返回其值，没有就返回真。这里的直接返回很重要：即使该方块同时也是导热体，熄灭时也不会再向下找第二个热源。

第一格不是热源，且设备不要求直接受热、第一格属于 `HEAT_CONDUCTORS` 时，才检查正下方第二格。第二格也要命中热源并满足点燃条件。不横向搜索，也不沿多层导热体递归。接口的 `requiresDirectHeat()` 默认返回 false；其他实现是否覆盖要另查。

## 一轮加工如何结算

1. **匹配。** [CookingPotRecipe:100](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/crafting/CookingPotRecipe.java#L100) 收集非空原料，要求数量与配方原料项数相同，再调用 `RecipeMatcher.findMatches`。多放一种原料会破坏匹配。两个相同原料项也不能只靠同一格堆两个来满足。`assemble` 返回配方输出的副本，不负责扣料。
2. **推进或降温。** [cookingTick:209](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java#L209) 先检查热源和输入，再经 `quickCheck` 查配方并调用 `canCook`。没有热源、缺原料、找不到配方或锅内容不下结果时，进度按 `clamp(cookTime - 2, 0, cookTimeTotal)` 回退。若进度原为 7，连续两次回退后是 3，不是立即清零。`canCook` 在 279–300 行还排除世界为空、组装结果为空等情况；该处检查的是槽 6，不是先要求槽 7 有碗。
3. **到时才扣料。** [processCooking:303](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java#L303) 先将 `cookTime` 加一并从当前配方取总时长，未到阈值即返回。到时清进度，记录配方提供的输出容器，复制或累加锅内成品，按配方 ID 登记一次使用，随后遍历六个原料槽处理余物并各扣一件。余物走物品自带的 crafting remainder 或 69–84 行的覆盖表，例如汤碗、玻璃瓶、空桶。336–343 行从锅朝向逆时针一侧抛出余物，不直接送进容器槽。
4. **同一刻还会尝试分装。** 224–236 行独立于上面的加热分支，所以锅内已有餐食时，失去热源也不妨碍分装。没有容器需求的餐食走 `moveMealToOutput`；需要容器的走 `useStoredContainersOnMeal`。两条路径都会设置库存变化标记，因此仅观察到 `inventoryChanged` 不能证明本刻真的转出了一份。

### 分装阻塞与手持取餐

[转出与容器验证:412](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java#L412) 中，自动分装的数量受锅内份数、有效容器数和输出剩余空间三者限制。假设已有 5 份，容器 3 个，输出可继续堆叠 2 份，则本轮转出 2 份，留下 3 份和 1 个容器。输出为空时用 `split` 建立新栈，非空时还要满足合并条件。不需要容器的路径不扣槽 7。

- `doesMealHaveContainer` 同时考虑配方容器和餐食自带的合成余物。`getContainer` 在没有显式容器时可返回餐食的余物；`isContainerValid` 却要求已记录的 `mealContainerStack` 非空，并用 `ItemStack.isSameItem` 对照来物。诊断附属配方时要检查 [CookingPotRecipe 构造器:39](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/crafting/CookingPotRecipe.java#L39) 产生的实际容器，不要只看 JSON 有没有写 `container`。
- `useHeldItemOnMeal` 要求手持容器有效且槽 6 非空，成功时扣一个容器并直接分出一份，失败返回空栈。这条方法没有先从槽 8 抽取的步骤。若手取成功而管道取不到，优先检查输出库存及访问面。
- 520–528 行给槽 6 的 handler 上限至少为 64。这个上限不能直接套在槽 8 或每一份餐食上，也不能取代 `canCook` 和分装方法各自的容量判定。

### 配方容器与取餐经验

`CookingPotRecipe:39–55` 优先采用配方显式给出的非空容器；没有时，取输出物的 `getCraftingRemainingItem()`；两者都没有才设为空。`containerOverride` 另存配方原始值。164–176 行编码时使用原始值，因此 JSON 里没有 `container` 不能推出成品不需要容器。省略 `cookingtime` 时为 200 tick，省略 `experience` 时为 0，配方书分类默认为 `MISC`。

[CookingPotResultSlot:26](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/container/CookingPotResultSlot.java#L26) 拒绝玩家向结果格放物。普通 `remove` 累计实际可取数量，`onTake` 和 `onQuickCraft` 都会进入 `checkTakeAchievements`。该方法将本次移除数交给 `onCraftedBy`，服务端另调锅的 `awardUsedRecipes`，随后将移除数归零。后者按锅已记录的配方次数计算，不是简单按这次取走几份来发经验。自动化包装器只调用底层 `extractItem`，没有直接走这个菜单回调，不能据此认定每次漏斗提取都发放玩家经验。

### 保存、经验与视觉反馈

完整存档见 151–178 行，写入库存、进度、总时长、容器、自定义名称和配方次数；489–510 行的更新标签及物品组件则走不同路径。`writeMeal` 只保留餐食所在格，`getDroppableInventory` 明确跳过这一格。核查搬走锅后是否重复掉落时，应把物品组件中的餐食与普通散落库存分开核对。

[经验结算:346](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/CookingPotBlockEntity.java#L346) 按配方 ID 累加烹饪次数，不按端出了多少碗计数。发奖时回查配方管理器，已找不到的 ID 在 `ifPresent` 处跳过；经验取次数乘经验值的整数部分，再按小数部分概率补一。`awardUsedRecipes` 在发奖后清空计数；仅调用生成经验的辅助方法不等于已经清账。

`animationTick` 241–258 行只以加热为入口，分别用 0.2 和 0.05 的独立随机判定产生气泡与蒸汽。没有配方时也可能冒泡，两者同刻出现也不矛盾。判断是否生产应观察 `cookTime`、槽 6 与原料扣减。

## 砧板的工具与多结果

[CuttingBoardBlockEntity:92](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/block/entity/CuttingBoardBlockEntity.java#L92) 在没有世界或处于插置工具状态时返回失败。`getMatchingRecipe` 把存放物和本次工具一起封装为 `CuttingBoardRecipeInput`，命中后还会检查工具。对应 [CuttingBoardRecipe:53](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/crafting/CuttingBoardRecipe.java#L53) 同时测试两者，所以缓存查不到配方并不能单独证明材料错了。

**预览不是实际掉落。** `assemble` 和 `getResultItem` 只返回首个结果或其副本。加工走 98–106 行的 `rollResults`，传入世界随机源和校验过的时运等级；方块实体逐个复制结果，向朝向逆时针一侧生成物品。匹配回调在遍历结果后继续执行耐久、反馈和提取逻辑，没有以结果列表非空为额外前提。服务端调用工具损耗 1 点的逻辑；有玩家才记使用统计，服务端玩家另触发进度和余量提示。每次从槽 0 提取一件，方法返回的是是否匹配，不是掉落实体数。

**插置与加工分开。** 174–200 行先模拟插入判断能否添加。雕刻展示只接收特定工具类型，插入成功才设置 `isItemCarvingBoard`；普通添加与加工都会检查这个标志。`removeItem` 清除标志并尝试提走整槽，存档键是 `IsItemCarved`。检查自动化时另看 70–75 行直接暴露的库存能力，不要假定它一定通过玩家交互方法。

**音画顺序。** 149–171 行用加工前的存放物发送 5 个物品粒子。配方显式音效优先，后续分支包含剪切声、模组刀声、方块自身破坏声和木材破坏声。刀声的音量与音高为 0.8、1.0，方块及木材破坏声为 1.0、0.8。音效在提取原料之前选择；排查错误声音时同时记录工具、板上物和配方音效字段。

### 时运与多件副产物

[ChanceResult:16](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/crafting/ingredient/ChanceResult.java#L16) 对省略的 `chance` 取 1。先把候选件数设为结果栈数量，再循环同样多次；每次 `random.nextFloat() > chance + 配置加成 × 时运等级` 就减一件。这里的加成是相加，不是把数量乘上时运等级。阈值达到 1 后不会再扣件；阈值恰为 0 时，严格大于比较仍会保留随机值恰为 0 的那次。所有件数都扣光才返回空栈。`CuttingBoardRecipe:98–106` 分别处理各结果项，过滤空栈，不在多个结果中择一。

以[野生卷心菜](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/generated/resources/data/farmersdelight/recipe/cutting/wild_cabbages.json)为例，种子没有写概率，黄色染料是两件、每件 0.5。无时运时按独立均匀抽样近似，获得 0、1、2 件染料的概率依次是 25%、50%、25%，不能解释为一半次数掉两件、另一半什么都不掉。[砂砾](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/generated/resources/data/farmersdelight/recipe/cutting/gravel.json)则返还砂砾，另有一件燧石按 0.1 判定；燧石没出现不等于配方没命中。

**扩展配方的边界。** [CuttingBoardRecipe:161](https://github.com/vectorwing/FarmersDelight/blob/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/src/main/java/vectorwing/farmersdelight/common/crafting/CuttingBoardRecipe.java#L161) 要求 `ingredients` 只有一项，工具另写在 `tool` 中。`result` 超过四项会报错，这个上限限制条目数而非每项件数。这里没看到对空结果列表的对称检查，但预览调用 `getFirst()`，因此自定义配方应提供至少一项。音效为可选字段，条件加载与概率抽取是不同阶段。

## 配方范围与复查

官方归档内 `data/farmersdelight/recipe/` 的 JSON 按顶层 `type` 去分类：`farmersdelight:cooking` 28 份、`farmersdelight:cutting` 106 份，另有 `food_serving` 与 `dough` 各 1 份。`create:*` 的 12 份和 `immersiveengineering:*` 的 16 份属于其他处理器，不能计入锅和砧板；文件存在也不代表可选条件成立或所有配方在当前整合包中启用。

复查时先按下列命令找类和归档相对路径，再用同一提交核对调用方。这里只核对静态实现，未实测重载、跨模组物流、客户端预测或最终配方注册数。

```text
python -X utf8 scripts/mc_community.py symbol CookingPotBlockEntity -v head -m farmers-delight
python -X utf8 scripts/mc_community.py refs processStoredItemUsingTool -v 1.21.1 -m farmers-delight
python -X utf8 scripts/mc_community.py file /recipe/ -v head -m farmers-delight
```
