# 实体附着效果为何只在部分模型上显示——原版与 GeckoLib 渲染路径

MCBetterIce 的故障是：原版生物有冰壳，GeckoLib 企鹅已受冻，身旁有粒子，身上却没有冰壳。**先选一个正常个体和一个异常个体，沿同一帧找第一处分叉。** 本例的雾由客户端活体刻触发，冰壳要由模型渲染器提交。只接入原版活体渲染器会漏掉另一条路径。

适用于跟随可见模型表面的霜纹、铜锈、石化层、贴身护盾等。先查[工程与源码](../../agent-lookup-guide.md)，按实际依赖选下文对应路径；没有 GeckoLib 就沿工程已有的渲染器排查，不引入它。

## 诊断表：找第一处断点

用实体标识、观察者、帧或游戏刻和渲染通道关联记录。每行对照预期和实际；已找到分叉就先修那里。

| 现象 | 在哪里取证 | 怎样缩小范围 |
|---|---|---|
| 冻住了只有粒子 | 比较服务端效果、同步给跟踪者的值、客户端实际有效等级和该帧覆盖量 | 检查抵消、免疫、重入跟踪、隐身和消退。若本阶段只该有贴面，先看贴面；应出壳且进度已到再追提交。 |
| 原版正常但模组生物不显示 | 同时记实体类型、具体渲染器、状态类型和实际进入的方法描述符 | 沿客户端注册和替换分支追到最终接收者。逐一核对覆写、`super`、取消与提前返回；不要从状态类型推断注入命中。 |
| 附加层没走 | 分开计数：装层、逐帧提取、准备、主体与层提交、延迟回调 | 未装层查事件种类和注册时机；有层未提交查可见性、材质为空、缺模与层开关；已提交查队列是否实际消费。 |
| 进了回调却看不到 | 在最终顶点写出处记可见部件、有效面数、非退化顶点范围、透明度与主体的相对位置 | 空输出查隐藏树、几何类型与退化面；范围异常查单位、枢轴和姿态。 |
| 有可见几何，最终合成仍缺层 | 核实实际绘制批次、变体皮肤与 UV、遮罩、光照和材质 | 同机位分看主体、效果层与合成结果，逐项排查透明裁切、绕序与剔除、深度读写、混合及透明排序。 |
| 换机位冰壳漂移 | 固定实体转相机，再固定相机只转一个关节 | 全体漂查旧视图矩阵或重复世界平移；仅一肢漂查父链与盒旋转；另一只也定格查共享状态。轮廓稳定却闪烁则查共面、重复提交和透明交叠。 |

## 源码对照：MC 26.4 Fabric，GeckoLib 5.6

先对照工程解析的客户端类路径、映射、加载器变换和同版源码。这里用 26.4 原版官方名称、Fabric Loader 0.20.1、`com.geckolib:geckolib-fabric-26.4:5.6` 的源码包。与[上游快照](index.md)中的 5.6-alpha-1 分开。换版本或加载器重新定位注册、描述符、事件和调用顺序；没有独立状态或提交队列时，在实际取值和出顶点处做相同检查。

**分发。** `EntityRenderDispatcher.extractEntity` 按实体取渲染器，调用双参 `createRenderState`；`submit` 又按状态取渲染器，应用相对位移后调用 `renderer.submit`。两次都查实际实例。可在技能根用 `python -X utf8 scripts/mc_explain.py --version 26.4 'LivingEntityRenderer#submit' --mode source` 换入下列原版符号复查。

### 原版活体与铁傀儡裂纹

1. `EntityRenderers` 把 `EntityTypes.IRON_GOLEM` 绑定到 `IronGolemRenderer`，经 `MobRenderer` 继承 `LivingEntityRenderer`。`EntityRenderer.createRenderState(entity, partialTicks)` 调用无参工厂、提取和收尾。铁傀儡的提取先调父实现，再写裂纹档位；构造时添加的 `IronGolemCrackinessLayer.submit` 对可见且有裂纹的个体选损伤纹理，复用父模型。这是独立的贴面案例，不必改变轮廓。
2. `LivingEntityRenderer.submit:72` 设置根姿态，有主体材质才 `submitModel`；允许且存在附加层时才 `setupAnim` 并逐层提交。`ModelFeatureRenderer.prepareModel:25` 消费模型任务还会按提交状态重新 `setupAnim`，再 `renderToBuffer`。主体刚入队时共享模型可能仍是别的个体的姿势。
3. MCBetterIce 的 `SkinOverlayMixin` 在活体提取尾部读状态，在主体 `submitModel` 调用后提交通用贴面和冰壳；跳过该调用也会跳过这处注入。`IceShell.submit` 先用选定动画状态摆好 `EntityModel`，沿 `ModelPart` 收集可见 `ModelPart.Cube` 和局部矩阵，延迟回调配合本次提交的基矩阵绘制。另查 `FrozenStateMixin` 的父类返回点和 `FrozenModelMixin` 的延迟摆姿点。

### 普通与替换实体

`PolarMobs.PENGUIN` 对应的 `Penguin` 是活体，`PolarMobClient.initialize` 却将其绑定到 `PenguinRenderer` → `GeoEntityRenderer` → **`EntityRenderer`**。`PenguinPose` 继承 `LivingEntityRenderState`，并不会让渲染器经过 `LivingEntityRenderer`。同一注册表里的 `FrostCreeperRenderer` 反而继承原版 `CreeperRenderer`。按调用路径分组，不能按模组命名空间分组。

- **创建和提取。** 原版双参工厂标为 `final`，此发行包的 `geckolib.classtweaker` 将它标为 `extendable`。`GeoEntityRenderer:395–417` 自行创建、提取和收尾，未调用父类双参工厂，父方法的返回注入会漏掉它。企鹅覆写带关联对象的工厂返回 `PenguinPose`；其提取调用 Geo 父实现，再采样衔鱼等数据。Geo 父实现调的是 `EntityRenderer.extractRenderState`，另用自己的活体辅助方法与 `fillRenderState`，没有经过原版活体提取注入。
- **装层。** 从 `GeoRenderLayersContainer.getRenderLayers` 首次取层追到具体渲染器的 `fireCompileRenderLayersEvent`，再查 `GeckoLibEventsFabric:85,106`。在首次取层前订阅客户端事件，检查实际渲染器的层列表；重建后每个目标渲染器只装一次。案例入口是 `IceClient` → `GeoCoatingLayer.initialize`。分开核实下表两支，不把编译层事件当成逐帧回调。

| 渲染器与层事件（本版） | 沿 `fillRenderState` 追到层的 `addRenderData` |
|---|---|
| `GeoEntityRenderer` → `CompileEntityRenderLayersEvent.EVENT` | 参数为实体、`null`、状态、帧内进度。从 `animatable` 取实际活体。 |
| `GeoReplacedEntityRenderer` → `CompileReplacedEntityRenderLayersEvent.EVENT` | `:423–429` 传入动画代理和被替换实体。从 `relatedObject` 取原实体，不把代理当作效果持有者。 |

两支都核对实际对象为 `LivingEntity` 和目标状态兼容后才读效果。非活体、物品、盔甲、方块实体按自身契约处理。`GeoRendererInternals.fillRenderState:115` 先让渲染器、模型及各层补数据，再发状态事件、更新查询值并提取控制器状态。子类若跳过父实现，继续查它实际交给层的数据。

### 从骨骼求值到延迟绘制

`GeoEntityRenderer.submit` 进入 `GeoRenderer.performRenderPass:107`。预事件放行后，依次为 `preRenderPass` → 缩放与根姿态调整 → 层的 `preRender` 等准备 → 捕获模型矩阵 → 提交主体 → 逐骨挂件 → 层的 `submitRenderTask`。检查主体材质、`willRender`、缺模及各层自己的门槛。提交顺序和最终批次绘制顺序分开记录。

`RenderPassInfo.create:279` 先登记控制器求值，再登记 `adjustModelBonesForRender`。`renderPosed:213` 按需求值、应用快照，退出清理。主体 `submitCustomGeometry` 的回调稍后才画；存在逐骨任务时，`submitPerBoneRenderTasks` 就可能先调用 `renderPosed`。企鹅在 `preRenderPass` 登记头骨衔鱼，另有程序摆姿和幼体缩放。若等壳层出顶点才锁姿，鱼或主体已经用过另一帧姿势。

## 共用效果状态，按路径取几何

共用同一套同步后有效等级、可见性策略、覆盖进度、降级消退与厚度规则。按个体和时间采样，避免多机位或多层重复推进。案例可追 `FrostEffect.sync` → `FROST_STAGE` → `stage` / `visibleStage` → `SkinCoatings.extract`、`FrostCoverage`；`ColdMistMixin` 在活体刻另发雾。各渲染器从本帧取得实际变体皮肤、姿态、光照、覆盖纹理、遮罩和可见几何，明确哪些部件参与。不要把某档编号、过渡时长或厚度常量带到其他效果。

- **贴面**：沿主体 UV 和已摆姿的可见面输出霜纹、裂纹或铜锈，核对皮肤切换、遮罩、层次和深度偏移。只改表面时保留原轮廓。
- **贴合外壳**：禁止用整模放大或碰撞箱替代贴合外壳。逐盒增厚时核对原始尺寸与烘焙顶点的单位、预膨胀、镜像、法线及绕序。此版 `GeometryCube.bake:47` 保留模型单位的 `size`，顶点已换成格并计入膨胀；原版也要查 `Cube` 原始边界与实际面的位置。用同单位的真实局部边界求中心，区分单侧厚度和总增量。例如边长 `d > 0`、每侧厚度 `t`，可绕盒中心按轴缩放 `(d + 2t) / d`。增厚后的点再绕盒自身枢轴旋转，沿父子链和当前根变换到画面；幼体缩放只算一次。
- **可见性**：原版 `visible=false` 跳过子树，`skipDraw` 只跳自身；`visit` 时另核祖先。Geo 快照的 `isHidden` 与 `areChildrenHidden` 分判，隐藏自身时仍可能要传递父变换。对空面、零厚度翼片单独决定贴面、专门构面或排除，避免除零和伪造封口。非方盒网格查其蒙皮顶点、轮廓或专用几何接口，不能仅遍历方盒后宣称全覆盖。

## 只锁姿态，保持渲染更新

1. 先确定效果是否要求定格。要锁时按**实体、这次锁定和模型代次**保存。在根调整完成、主体和挂件消费前取局部根；若当前矩阵为 `基矩阵 × 局部根`，基矩阵可逆时用其逆左乘当前矩阵。下一帧用新基矩阵乘保存的局部根，同步法线。位置、相机、光照、覆盖与消退继续更新。
2. 在控制器和程序调整之后、首个消费者之前保存或恢复骨骼局部平移、旋转、缩放及相关隐藏标志，包含当时静止的骨骼。案例 `GeoFrozenPose.apply` 在层准备期处理根并追加骨骼更新器；核对后续层是否还改姿。原版还要覆盖延迟重新摆姿。停一个控制器可能漏掉程序动画；停止整条渲染会丢掉主体和层。
3. 让主体、挂件和壳读同一姿态。延迟任务保留本次值副本或有生命周期保证的帧数据，用回调传入的基姿态；不回读正在变化的实体或上一只的共享模型。只重画所需几何，不重放整套挂件、监听器和其他层。成对恢复栈与临时骨骼，异常退出也清理。
4. 同属锁定的档位切换应按设计延续姿态，跨出锁定范围要释放，即使贴面还在消退。用状态变更或客户端刻覆盖视野外解除（案例 `FrozenPose.releaseIfThawed`）；死亡、移除、换世界清理，重新冻结重新采样。换模型或资源重载后丢弃旧骨骼引用，按新模型重建。

## 最小回归矩阵与证据

每条实际路径各选一个代表；有替换渲染器或绕过父方法的覆写时单列。每组同框放一个未受影响的同类，对调远近和提交先后。用下表记录预期、观察和缺口。

| 条件 | 观察重点 |
|---|---|
| 未触发 → 低阶段 → 完全覆盖 | 对照同步值与贴面、出壳时点；同类对照无染色、无串姿。 |
| 锁定档间切换 → 降级 → 解除 | 挂件只出现一次；按规则保姿或恢复，厚度和消退跟进。再试离屏解除、死亡、重冻、资源重载。 |
| 近远、侧背、俯仰换机位；转头、屈肢、幼体与变体 | 查轮廓、腋下和关节漏面、漂移、闪烁、隐藏树与皮肤遮罩。运动中改变光照，按[画面证据](../../visual-evidence.md)复看最终合成。 |

**迁移正例**：机械兽受击后出现沿甲片转动的护盾，只有一种模型缺层。复用命中与消退状态，对照两种渲染器的层入口和甲片几何；若护盾随动作，保留动画。**反例**：护盾只在屏幕边缘显示受击方向，追 HUD 的观察者坐标和合成，不遍历实体骨骼。

**案例证据截至本次整理**（MCBetterIce 工程内 `build/geo-ice-evidence/`，未随向导分发）：

- **源码**：上述注册、继承与方法体解释了仅注入原版路径时为何漏层。当前案例源码已另接 Geo 层。
- **编译与离线顶点**：`full.log` 记录 `classes` 成功；`baked.log` 的 `checkGeoProbe` 通过，企鹅与隼的壳顶点分别为 384/384、600/600。另有盒旋转和局部中心、父子可见性、相机相对锁姿、双实例、解冻、模型替换和清理断言。计数是这批烘焙模型的夹具结果，换模型按其可见几何重算预期。
- **实机**：最终游戏画面尚未核验。层事件实际命中、遮挡与透明合成、运动中贴合和同框表现仍待按矩阵复查。
