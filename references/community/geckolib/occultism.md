# Occultism：从同步职业到 GeckoLib 动画键

排查“能显示模型却不动”，先区分三个问题：哪个实体注册了控制器？当前职业选了哪套文件？该套文件里有没有谓词请求的键？例如，两个快照的 `foliot_worker` 都有完整的模型、纹理和动画文件，但没有 `attack`。职业回退并不检查动画键。

## 固定证据与复查入口

斜杠两侧的行号分别对应**旧版 / 默认分支**。官方仓库 [klikli-dev/occultism](https://github.com/klikli-dev/occultism)，均为 NeoForge。两份 `build.gradle:202` 均关闭该依赖的传递引入。

|代号|固定源码|构建声明|
|---|---|---|
|旧版|[version/1.21.1](https://github.com/klikli-dev/occultism/tree/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e) `ed24ee03c4d812411411e48a6b20fa2ba21b6a5e`|`gradle.properties:17,53-54`，MC 1.21.1，`software.bernie.geckolib:geckolib-neoforge-1.21.1:4.6.6`；加载元数据允许的版本范围为 `[4.5.5,)`。|
|默认分支|[version/26.1.2](https://github.com/klikli-dev/occultism/tree/42904fa1c474627000a944907f327b6074f7b784) `42904fa1c474627000a944907f327b6074f7b784`|`gradle.properties:11,29`，MC 26.1.2，`com.geckolib:geckolib-neoforge-26.1.2:5.5.1`。|

从技能根运行 `python -X utf8 scripts/mc_community.py card -m occultism -v 1.21.1`，另查 `-v head`。对照 SHA 后在研究仓库的 `research/community-cache/<sha>.zip` 去掉首层 `<sha>/`，或打开表中固定提交。Java 路径以 `src/main/java/com/klikli_dev/occultism/` 为根，类名省略 `.java`；资源根为 `src/main/resources/assets/occultism/`。搜索 `new AnimationController`，回到 `registerControllers` 确认实际 add，再从 `handlers/ClientSetupEventHandler` 找目标 renderer，最后在动画 JSON 的 `animations` 对象中按大小写查键。库自身的行为另查 [GeckoLib 指南](index.md)、[案例](cases.md) 与 [社区用法](../gecko-usage.md)。发行包依赖查实际解析结果，复用素材前另查授权。

## 注册与状态优先级

`registry/OccultismEntities:49-83,305,511-512 / 54-88,310,557-558` 给出实体工厂及伴侣注册；Afrit 走 lambda，伴侣由各自的 `ID` 和 `ENTITY_TYPE` 提供。`handlers/ClientSetupEventHandler:134-140,145,199-200,230 / 135-141,146,202-203,235` 逐一绑定下面十个实体和一个方块实体。实体渲染器按类名前缀加 `Renderer`（去掉 `Entity`），模型加 `Model`，分别在 `client/render/entity/`、`client/model/entity/`，但两个伴侣的模型和渲染器与实体同目录。复用 `DevilFamiliarEntity.AttackGoal` 的其他生物要按各自的 `registerControllers` 核对控制器。

两版每个宿主都以 `GeckoLibUtil.createInstanceCache(this)` 创建实例缓存，getter 返回同一字段。表中每格先列缓存行，再列注册、谓词与 getter；矩阵谓词另列。实体均直接实现 `GeoEntity`，仅一个 `mainController`，过渡参数默认 0，商人为 5。旧版构造传 `this`，谓词接 `AnimationState`；默认分支构造不传宿主，谓词接 `AnimationTest`。下表 `S` = `this.swinging`，`M` = 谓词的 `isMoving()`；从左到右第一个命中即返回，`循环` 表示显式 `thenLoop`，其余为 `thenPlay`，循环行为还需对照资源定义。`灵体/` 表示 `common/entity/spirit/`。

|宿主与直接父类|旧版|默认分支|选择顺序|
|---|---|---|---|
|`灵体/FoliotEntity`、`灵体/DjinniEntity`，各继承 `SpiritEntity`|各 48,106-123|各 53,111-128|S → 循环 attack；M → walk；否则 idle|
|`灵体/AfritEntity`，`SpiritEntity`|40,71-87|44,75-91|S → attack；M → walk；否则 idle|
|`灵体/MaridEntity`，`SpiritEntity`|42,68-84|47,73-89|同上|
|`灵体/AfritWildEntity` → `灵体/AfritUnboundEntity`，`Monster`|56,137-153|62,144-160|同上；注册字段 `AFRIT_WILD` → `AFRIT_UNBOUND`|
|`灵体/MaridUnboundEntity`，`Monster`|56,117-133|61,122-138|同上；两种 Monster 不经职业模型|
|`common/entity/familiar/DevilFamiliarEntity`，`FamiliarEntity`|72,174-200|72,191-217|S → attack；`isSitting()` → sitting 并 CONTINUE；M → walk；否则 idle|
|`灵体/demonicpartner/husband/DemonicHusband`，`DemonicPartner`|26,38-60|33,45-67|S → attack；`isInSittingPose()` → sitting；`isLying()` → lies；M → walk；否则 idle|
|`灵体/demonicpartner/wife/DemonicWife`，`DemonicPartner`|26,38-60|33,45-67|同上，但坐姿键为 **sit**|
|`灵体/wonderingtrader/WonderingTraderEntity`，原版 `WanderingTrader`|64,286-310|78,321-345|S → attack；M → 循环 walk；否则循环 idle。模组拼写是 **Wondering**。|
|`common/blockentity/StorageControllerBlockEntity`，`NetworkedBlockEntity` + `GeoBlockEntity`|91,210-214,663-669|99,256-260,707-713|`controller`，0，无条件循环 `animation.dimensional_matrix.new` 并 CONTINUE|

**触发与复位。** 使魔的内部 `AttackGoal` 在 231 / 251 调用主手 `swing`，谓词读取挥手状态。`灵体/demonicpartner/DemonicPartner:49-51,101,122-127 / 56-59,109,132-137` 继承 `TamableAnimal`，同步布尔 `IS_LYING` 默认 false，坐姿优先于躺姿。上述谓词都没有 STOP 分支，未见注册 `triggerableAnim`、调用 `triggerAnim` 或 `forceAnimationReset`。挥手结束后下次判断重新选姿态或移动键。连续挥手时记录片段是否从首帧重播，伤害时机另查服务端结算。商人类中未发现直接 `swing(...)`，需继续查挥手状态的写入点。

## 四种职业灵体怎样选资源

1. `灵体/SpiritEntity:327-337,405-410,536,567,624 / 306-316,363-374,496,529,570`：同步字符串 `JOB_ID` 初始为空，设置职业时写工厂 ID；存档保存 `spiritJob`，读回再设置职业。默认分支还能看到清空 ID 的分支。客户端模型按同步的职业 ID 选资源。
2. `registry/OccultismSpiritJobs:42-103`（两版）：客户端模型名由职业映射确定。`MANAGE_MACHINE → machine_manager`，`TRANSPORT_ITEMS → transporter`，`CLEANER → janitor`，多个粉碎职业共用 `crusher`。`client/model/entity/{Foliot,Djinni,Afrit,Marid}Model:30-35` 各自提供实体前缀。
3. `client/model/entity/DefaultedJobEntityModel:21-59 / 19-89` 遍历职业注册表，用注册键字符串索引，取 `factory.client().modelID()` 的命名空间，拼 `<实体>_<模型名>`。未知职业先选 `<实体>_worker`。旧版只检查 `GeckoLibCache.getBakedModels()` 是否含模型；默认分支按 `ModelData` 缓存模型、纹理、动画三文件是否都存在，缺任意一个回退 worker，Minecraft 实例为空则放行。文件存在性缓存独立于宿主动画缓存。该类未见重载时主动清空前者的逻辑；热替换无效时，可对比资源重载与冷启动的查询结果。
4. 旧版同类 65-100 直接从实体取三路径，用半透明渲染，按 `head`、`Head` 写头部角度。默认分支 93-115 将三项写入渲染状态，模型和纹理读票据，空值回退 worker；动画 getter **仍从实体重查**。`client/render/entity/OccultismGeoLivingEntityRenderer:22-45` 处理两个头骨名、可见时的半透明和不可见时的轮廓或跳过；使魔直接走 `GeoEntityRenderer`。

### 逐文件配对与缺键

两版各核对 21 个动画文件及同名模型和基础 PNG。令 `p=entity/<下列名称>`，矩阵例外 `p=dimensional_matrix`。旧版为 `geo/<p>.geo.json`、`animations/<p>.animation.json`；默认分支为 `geckolib/models/<p>.geo.json`、`geckolib/animations/<p>.animation.json`。纹理均为 `textures/<p>.png`，矩阵改用 `textures/block/dimensional_matrix.png`。表内按实体前缀分组，职业后缀用下划线连接。检查某职业能否触发动作时，对照上表谓词和下表片段键。

|资源名或前缀|实际键与缺口|
|---|---|
|`foliot_`|`farmer`、`lumberjack` 有 idle、walk、attack；`worker`、`crusher`、`janitor`、`otherrock_trader`、`otherstone_trader`、`sapling_trader`、`transporter` 有 idle、walk **无 attack**；最后一套还含谓词未选的 `idle_no_bag`。|
|`djinni_`|`worker` 有 idle、walk、attack；`gambler`、`machine_manager` 只有 idle、walk。worker 的 attack 标为 `hold_on_last_frame`，但 Java 请求 `thenLoop`，需结合控制器请求判断播放方式。|
|`afrit`、`marid` 及各自 `_worker`|无后缀给 Monster，worker 给职业回退；四套都有 idle、walk、attack，attack 标为 `hold_on_last_frame`。两套 Marid 另有未选的 `AttackAfrit`。见 `AfritWildModel:31-44 / AfritUnboundModel:30-38`、`MaridUnboundModel:31-39 / 30-38`。|
|`familiar_devil`、`demonic_husband`、`demonic_wife`|均有 idle、walk、attack，坐姿分别为 sitting、sitting、sit；两伴侣还有 lies。`DevilFamiliarModel:31-39 / 31-39`，伴侣各自 `Model:33-52 / 28-31`，旧版分别转 `Head`、`head`，新版使用默认实体模型及共享渲染器。|
|`wondering_trader`|旧版 `animations/entity/wondering_trader.animation.json:4` 仅 walk，缺 idle、attack；默认分支 `geckolib/animations/entity/wondering_trader.animation.json:4,48,91` 依次有 idle、attack、walk。|
|`dimensional_matrix`|只有 `animation.dimensional_matrix.new`，没有显式 loop 字段，循环由 Java 指定。|

## 手持物消失时先检查职业与骨骼的配对

以运输工为例。[职业注册第 48–49 行](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/registry/OccultismSpiritJobs.java#L48-L49) 把 `transport_items` 映射到 `transporter`。假设实体是 Foliot，已选中随附的 `foliot_transporter`，且主手有物品。下表列出此时两版实际查找的名字。

|快照|渲染器的选择|几何中的名字|静态结果|
|---|---|---|---|
|1.21.1|[第 49–59 行](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/FoliotRenderer.java#L49-L59) 对运输职业走 `arm_right`|[第 127 行](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/resources/assets/occultism/geo/entity/foliot_transporter.geo.json#L127) 为 `RARM`，全套骨骼中未见 `arm_right`|逐骨回调找不到这个名称，无法从这条分支取出主手栈。|
|默认分支|[第 58–75 行](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/FoliotRenderer.java#L58-L75) 先排除空栈，再把 `arm_right` 与右手显示上下文一起提交|[第 625 行](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/resources/assets/occultism/geckolib/models/entity/foliot_transporter.geo.json#L625) 已有 `arm_right`|附着名一致。最终位置仍受父骨 `Torso` 和显示变换影响。|

Djinni 还有另一种情况。默认分支[模型选择第 43–45 行](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/model/entity/DefaultedJobEntityModel.java#L43-L45) 可以退回 worker。[附着层第 58–72 行](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/DjinniRenderer.java#L58-L72) 仍读实体的职业 ID。机器管理和赌徒分别请求 `arm_right` 与 `arm_left`。如果这时选到 [djinni_worker](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/resources/assets/occultism/geckolib/models/entity/djinni_worker.geo.json#L143-L174)，它没有这两根骨骼，常规右手挂点为 `Rhand` 下的 `bone2`。可以记录职业 ID、最终模型路径、挂点名与栈是否为空，检验这一条件是否成立。

对照[逐段动画轨道](tracks.md)可以同时检查同一模型的动作。动画引用的骨骼全部存在时，Java 附着层仍可能单独找不到挂点。两者需要分开核查。

## 渲染层与观察者变体

- **手持物**：`client/render/entity/FoliotRenderer:43-77 / 48-108`，农夫、伐木、清洁选 `arm_left`，其他选 `arm_right`。`DjinniRenderer:42-80 / 48-105`，机器管理、赌徒、其他依次由 `RARM/LARM/bone2` 改为 `arm_right/arm_left/bone2`。`AfritRenderer` 与 `MaridRenderer` 各 40-53 / 46-83 使用主手栈和左手显示上下文，新版指定 `bone`。旧版逐骨查询，新版准备渲染数据后提交，空栈不提交物品。职业回退后，按真实职业选出挂点，再查回退模型中是否有该骨骼。
- **发光**：四种职业灵体、两种 Monster 和商人挂条件发光层。`client/render/entity/glowlayer/ConditionalGlowingGeoLayer:21-47 / 16-30`，旧版自选透明、轮廓等类型，新版派生自 `AutoGlowingGeoLayer`，发光资源不存在返回 null。发光纹理在职业三文件检查之外单独查询。
- **商人双形态**：`WonderingTraderRenderer:41-59 / 43-83` 与 `client/model/entity/WonderingTraderModel:64-93 / 30-38`。观察玩家有第三眼、护目镜或法杖之一时，缩放 1.2，隐藏 `common` 子树并显示 `other` 子树，否则反向。旧版模型递归 `setHidden`，缺根骨时提前返回；新版在渲染器中对骨骼快照递归 `skipRender`，同时处理 `head`、`head3`。与商人自身挥手和移动无关。
- **矩阵**：`registry/OccultismBlockEntities:37-40 / 38-41` 将普通、稳定、暗色、稳定暗色四块交给同一类型。实际注册 `client/render/blockentity/StorageControllerGeoRenderer:48-111 / 42-83`，同目录的 `StorageControllerRenderer` 未绑定到这四块。`client/model/tile/DimensionalMatrixModel:30-43 / 31-44` 从完整路径改为模型、动画短 ID，纹理仍是完整路径。渲染器上移 1.25，按时间算 HSB 颜色，旧版 `entityTranslucentCull`，新版 `entityTranslucent` 并返回 ARGB；这些显示变化不驱动存储状态。

以上为固定源码和随附文件的静态核对。遇到缺键，先查外部资源包覆盖和重载后的缓存，再按职业触发挥手、重播同名动画，结合日志和实际画面判断是报错、回退还是静止。
