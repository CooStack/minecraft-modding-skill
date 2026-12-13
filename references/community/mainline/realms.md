# 永恒星光、Enderscape 与幽匿深域的传送和环境条件

查传送问题时，先记下当前维度、目标维度和触发对象。建门、进入传送状态、选择目的地、寻找出口各有独立返回点。下文按三个官方仓库分别追踪，行号固定到采集时的提交。未启动游戏，涉及外部事件与其他模组共同加载的结果仍需验证。

## 永恒星光的门面为何消失

默认分支 `1.21.1-arch` 与 1.21.1 清单指向 `e5e69ccb113b`。在 [ESPortalBlock 第 133–145 行](https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/block/ESPortalBlock.java#L133-L145)，从给定框架位置先尝试 X 轴，失败后再试 Z 轴，首个有效方向立即填充门面。两者都失败时返回 false。[Validator 第 225–252 行](https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/block/ESPortalBlock.java#L225-L252) 从 2 到 10 递增尝试尺寸参数。方块状态 `SIZE` 的声明范围更宽，查合法门框时应看验证器实际尝试的范围。

[邻居更新与中心方块第 64–108 行](https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/block/ESPortalBlock.java#L64-L108) 沿门所在平面检查左右和上下四邻。遇到不符合框架标签或相邻门面条件的方块时，当前格返回空气。只有中心格创建方块实体并获得对应 ticker。调查者在边缘格拿不到方块实体时，先查 `CENTER` 属性。`enablePortalShader` 决定动态渲染与普通模型的选择，传送检测由 `entityInside` 单独调用 `canUsePortal(false)`。

## 永恒星光能建门但没有返程

[目的地与停留时长第 197–222 行](https://github.com/LeoMinecraftModding/eternal-starlight/blob/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/common/src/main/java/cn/leolezury/eternalstarlight/common/block/ESPortalBlock.java#L197-L222) 的 `canActivatePortal` 接受任意维度开关，或者要求当前维度就是配置的返程维度。`getPortalDestination` 从永恒星光出发时读取返程配置，从其他地方出发则选永恒星光。如果目标标识与当前相同，直接返回 null。随后要求服务器和目标世界存在，并且平台旅行事件通过，才进入 `ESTeleporter.getPortalInfo`。

例如允许任意维度激活时，玩家可从一个与返程配置不同的维度进入。回程仍按配置选世界。停留时长还取决于实体类型，普通玩家为 80 tick，具有无敌能力的玩家为 1 tick，非玩家为 0。排查首要证据是实际的 `returnDimensionKey()` 和事件返回值。

## Enderscape 显示操作已处理，玩家却留在原地

默认分支 `26.1` 的 [LodestoneTeleportation 第 186–216 行](https://github.com/Penumbra-MC/Enderscape/blob/d5bb71f37dc0169d79f56e906d6f65ac84b823eb/src/main/java/net/penumbra/enderscape/item/component/LodestoneTeleportation.java#L186-L216) 在物品符合要求且方块是磁石时，把当前维度和坐标组成 `GlobalPos` 写进追踪组件并播放绑定声。之后使用物品时重新构造上下文，遇到首个失败条件就结束。检查全部通过，实际传送仍可能失败，此时转入落点不安全的反馈。

[检查表第 31–63 行](https://github.com/Penumbra-MC/Enderscape/blob/d5bb71f37dc0169d79f56e906d6f65ac84b823eb/src/main/java/net/penumbra/enderscape/item/LodestoneTeleportationCheck.java#L31-L63) 按以下顺序执行。

1. 确认正在服务端执行，再查磁石绑定与旅行条件。
2. 比较坐标缩放，检查距离，随后检查燃料费用与实体尺寸。
3. 最后验证落点安全。修复一个输入问题后，排在后面的失败信息才有机会显示。

缺少失败提示组件的检查返回 `CONSUME`。有提示组件时会播放失败声，玩家还会收到覆盖提示和 20 tick 冷却。发送 `ITEM_INTERACT_FINISH` 事件后，失败处理函数本身也返回 `SUCCESS_SERVER`。判断玩家有没有完成移动，需要同时查传送调用的返回值和落点。该检查类在 [26.4 标签](https://github.com/Penumbra-MC/Enderscape/blob/6d1f0cb7b9dd08145c237858d0bfb51d50554bef/src/main/java/net/penumbra/enderscape/item/LodestoneTeleportationCheck.java#L31-L63) 与默认分支逐字节相同，调用它的传送组件有改动。[1.21.1 旧分支](https://github.com/Penumbra-MC/Enderscape/blob/759383d4c3a4c35feb1073ef9343eb19b2862191/src/main/java/net/bunten/enderscape/item/LodestoneTeleportationCheck.java) 使用 `net.bunten` 包名。

## Enderscape 折跃门结构出现，出口却没有写入

[EndGatewayFeatureMixin 第 32–58 行](https://github.com/Penumbra-MC/Enderscape/blob/d5bb71f37dc0169d79f56e906d6f65ac84b823eb/src/main/java/net/penumbra/enderscape/mixin/level/EndGatewayFeatureMixin.java#L32-L58) 在 `place` 开头注入。它先放置折跃门，只有配置的 `getExit()` 有值且当前位置的方块实体类型正确时，才传入出口坐标和精确落点标记。之后照常放上下基岩、水平四向的楼梯和顶部底部装饰，并设置回调返回值为真。因而整个结构出现时，仍然需要分开确认 `getExit` 和 `getBlockEntity` 的结果。另一版本的[对应注入点](https://github.com/Penumbra-MC/Enderscape/blob/6d1f0cb7b9dd08145c237858d0bfb51d50554bef/src/main/java/net/penumbra/enderscape/mixin/level/EndGatewayFeatureMixin.java)文件内容有差异，需按目标提交复查。

## 幽匿深域里的照明和火焰为何不同

该项目默认分支 `fabric-1.20.x-2.0.0s` 比清单的 1.21.1 实现更早。[DDUtil 第 190–195 行](https://github.com/KyaniteMods/DeeperAndDarker/blob/2d5a93082a5dd7931838826907ce902a8d55c09f/src/main/java/com/kyanite/deeperdarker/util/DDUtil.java#L190-L195) 仅在方块读取对象为 `Level`、维度为 Otherside、方块没有 `SCULK_LIGHT_SOURCES` 标签时，把原亮度除以 8 后向上取整。原值 15 在该方法里得到 2，原值 8 得到 1。其他路径保持原值。实际照明还要检查调用点是否经过这个方法。

[SculkFireBlock 第 76–89 行](https://github.com/KyaniteMods/DeeperAndDarker/blob/2d5a93082a5dd7931838826907ce902a8d55c09f/src/main/java/com/kyanite/deeperdarker/content/blocks/SculkFireBlock.java#L76-L89) 在下方方块不属于当前维度的 `infiniburn` 时尝试转为灵魂火。进入该分支后，Otherside 的单次命中概率为 1/8，其他维度为 1/16。延迟函数取 30–39 tick，计算时间时需要同时考虑是否真的调度到了该格。

## 幽匿深域的 1.21.1 传送要分加载器查

|加载器|从哪里找入口|能确认的条件|
|---|---|---|
|Fabric|[DeeperDarker 第 64–75 行](https://github.com/KyaniteMods/DeeperAndDarker/blob/0b46b30a162d827455c8f707d30afad4dcfbc35c/src/main/java/com/kyanite/deeperdarker/DeeperDarker.java#L64-L75)|向 Custom Portal API 注册自定义框架测试器，以强化深板岩为框，使用 `HEART_OF_THE_DEEP` 激活，指定 `forcedSize(8,4)` 与目标 `otherside`。具体检测和传送时序还要查外部 API。|
|NeoForge|[OthersidePortalBlock 第 121–129 行](https://github.com/KyaniteMods/DeeperAndDarker/blob/a9b965615c16b9aa935b1a62fc5b2c6dbecb223c/src/main/java/com/kyanite/deeperdarker/content/blocks/OthersidePortalBlock.java#L121-L129)|从主世界进入 Otherside，其他来源选主世界。拿不到目标世界就返回 null。根据两维度的缩放关系变换 X、Z，保留 Y，再由目标边界约束坐标，交给 `OthersideTeleporter.getExitPortal` 寻找出口。|
