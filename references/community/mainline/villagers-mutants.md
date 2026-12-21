# 村民为什么留下，变异生物怎样出现

## Minecraft Comes Alive Reborn 的官方主线

`minecraft-comes-alive-reborn` 的默认分支为 `1.21.1`。下文沿用提交 `13493367`，另把同一游戏版本的发布标签 `7.8.2+1.21.1` 单独列出，方便排查旧存档。

### 同一句话为什么让两位村民扣掉不同的好感

[对话动作 70–78](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/resources/data/dialogue/Actions.java#L70-L78)先改心情，再把带正负号的数值交给 `rewardHearts`。[奖励处理 299–322](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/ai/brain/VillagerBrain.java#L299-L322)先按玩家取记忆，数值为零就返回。负值会触发负面反馈，性格为 `SENSITIVE` 时再把损失翻倍。普通村民收到 −3 会扣 3 点，敏感村民会扣 6 点。两者的互动疲劳都只增加 1。处理末尾还会用最终数值再改一次心情，核对好感变化时应直接查该玩家的记忆记录。

同一个村民分别记住每名玩家。[按玩家查找 165–175](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/ai/brain/VillagerBrain.java#L165-L175)用 UUID 字符串定位子标签，缺失时创建记录。[好感和疲劳的修改方法 50–71](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/ai/Memories.java#L50-L71)会回调大脑，[更新记忆 148–154](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/ai/brain/VillagerBrain.java#L148-L154)复制原标签、替换该玩家的记录，再交给 `setTrackedValue`。[记录内容 91–101](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/ai/Memories.java#L91-L101)还包括对话类型和上次见面时间。

排查重登后数值变化时，先区分互动事件和记录本身。正负反馈由事件广播，数据管理器则通过[实体追踪数据 36–46](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/util/network/datasync/CDataManager.java#L36-L46)访问参数，并在[参数读写 93–100](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/util/network/datasync/CDataManager.java#L93-L100)中与 NBT 互转。村民在[保存 1557–1569](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/VillagerEntityMCA.java#L1557-L1569)和[加载 1483–1502](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/VillagerEntityMCA.java#L1483-L1502)时调用它。收到反馈后，再对照客户端的追踪数据和下次加载的值。

#### 历史标签对 UUID 的处理不同

外层索引和内层 `playerUUID` 要分开检查。[主线读取 27–40](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/ai/Memories.java#L27-L40)对非空记录直接调用 `getUUID`。[发布标签读取 28–57](https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/entity/ai/Memories.java#L28-L57)还接受字符串形式，遇到格式错误的字符串或缺少有效 UUID 会返回 `null`。[标签写入 118–128](https://github.com/Luke100000/minecraft-comes-alive/blob/9df834dcf8320213cd060ef014531d7b1492bcf6/common/src/main/java/net/conczin/mca/entity/ai/Memories.java#L118-L128)仍用 `putUUID`。这项差异只涉及内层记录，迁移旧档时还要核对外层索引和实际存储格式。

### 临时村民为什么在交易结束后留下并失去职业

村民在[周期更新 693–703](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/VillagerEntityMCA.java#L693-L703)中检查离开时间。[倒计时 1653–1662](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/VillagerEntityMCA.java#L1653-L1662)仅在剩余时间为正且没有交易时递减。归零时，有伴侣就留下。没有伴侣时，逐条检查玩家记忆，只要一次抽出的随机数小于对应好感就留下。抽取上界取自 `marriageHeartsRequirement`，所以低于这个值也有机会留下。两项都没有通过就移除实体。剩余时间以 `DespawnDelay` 随村民保存和恢复。

留下的村民把职业设为 `NONE`。[职业入口 319–325](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/VillagerEntityMCA.java#L319-L325)更新村民数据，[变更处理 349–356](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/entity/VillagerEntityMCA.java#L349-L356)先调用父类，职业变更时由服务端重新选衣服并更新家谱，新职业为 `OUTLAW` 时跳过这两步。原本就无业的村民不会因这次设置再次换装。

家谱显示异常时可直接核对节点。[职业更新 134–144](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/server/world/data/FamilyTreeNode.java#L134-L144)把注册键转为字符串并标记脏数据。[节点读取 68–75](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/server/world/data/FamilyTreeNode.java#L68-L75)会读 `profession`，但[节点保存 455–472](https://github.com/Luke100000/minecraft-comes-alive/blob/1349336790f6286388b956ca7f067744e5f3ea0d/common/src/main/java/net/conczin/mca/server/world/data/FamilyTreeNode.java#L455-L472)只写入身份、亲属和婚姻等字段，未写该键。重载后分别检查村民本体的职业和家谱节点的 `profession`，再查是否有其他路径重建家谱职业。

## Mutant Monsters 的默认分支

`mutant-monsters` 的 `main` 在 `b1f3fb60` 只有发布资料、图片、许可和仓库维护文件，没有模组实现源码。[版本维护表 1–5](https://github.com/Fuzss/mutant-monsters/blob/b1f3fb60b839f900ea554d46ae97deef4aa35131/versions.json#L1-L5)将 `1.21.1` 标为 `maintained`。下面两条路径均来自官方 `1.21.1` 分支的 `15e00d5b`，核对发行包时需定位该包对应的提交。

## Mutant Monsters 官方 1.21.1 源码

### 看见灵体后为什么没有出现变异生物

[Chemical X 的效果入口 22–45](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/effect/ChemicalXMobEffect.java#L22-L45)在服务端检查目标是否为符合条件的 `Mob`，排除首领、配置表中的转化结果类型及两种特殊实体。通过时只生成 `SkullSpirit`。灵体在[距离平方小于 1 时附着 160–181](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/SkullSpirit.java#L160-L181)，若目标缺失或死亡则移除自身。

[附着倒计时结束 99–133](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/SkullSpirit.java#L99-L133)后，服务端才查[转化表 47–55](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/effect/ChemicalXMobEffect.java#L47-L55)。幼体和没有霉运效果的猪直接返回空，其余目标也要有配置映射。存在映射时，四种随机结果里有三种会调用 `convertTo`。只有返回了新实体才会设置持久保留标志。没有映射、随机未通过或转化返回空，都不会由这个灵体继续重试。

跨存档排查时，可核对[附着标志、剩余时间和两个 UUID 185–205](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/SkullSpirit.java#L185-L205)。加载后灵体会[按目标 UUID 找回实体 91–100](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/SkullSpirit.java#L91-L100)，只有拿到存活目标才能继续。仅有目标标识时，先查目标所在区块和实体是否已加载。

### 小苦力怕蛋为什么到期仍未孵化

[变异苦力怕死亡结算 314–324](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/mutant/MutantCreeper.java#L314-L324)在服务端检查生物掉落规则、最近伤害它的玩家和归属计时。通过后才生成蛋。[构造方法 46–65](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinionEgg.java#L46-L65)记录这名玩家的 UUID，继承带电状态，把初始倒计时设为 60 到 99 之间的整数乘以 1200 个游戏刻。

[服务端每刻检查 164–175](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinionEgg.java#L164-L175)先递减 `Age`。即使数值已经小于等于零，也必须能在当前世界找到主人，且距离平方严格小于 4096。恰好相距 64 格仍会等待。只要蛋继续更新，后续游戏刻还会检查距离。[存档读写 239–270](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinionEgg.java#L239-L270)保留 `Age`、`Owner` 和 `Charged`，重载后可据此区分倒计时未结束和找不到主人。

[孵化方法 109–129](https://github.com/Fuzss/mutant-monsters/blob/15e00d5b8cacfffeafc484a28743897ba03cec13/Common/src/main/java/fuzs/mutantmonsters/world/entity/CreeperMinionEgg.java#L109-L129)创建幼体，再次查找玩家。只有找到玩家且驯服回调没有否决时，才驯服并命令幼体坐下。带电状态传递、加入世界和移除蛋都在该条件之外。因此幼体已经出现却没有被驯服时，应检查驯服回调和第二次玩家查找。
