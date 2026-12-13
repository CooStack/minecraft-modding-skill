# 气压机器与飞行载具的运行状态

这里对照的是本地已校验的源码归档。PneumaticCraft: Repressurized 默认分支为 `1.21`，Immersive Aircraft 默认分支为 `1.21.1`。分支名不是发布版本。以下都是静态源码观察，没有运行上游代码或游戏。

## PneumaticCraft: Repressurized

### 压缩机不再装填燃料，管网仍然有压力

[压缩机服务端更新 97–134 行][compressor] 先计算每刻产气量。只有红石控制允许且剩余燃烧量不足时，才从燃料槽取得熔炼燃烧时间并替换容器或扣除一件物品。消耗既有燃烧量的判断独立于这个装填分支，因此关闭红石许可不会立刻停掉这一轮燃烧。剩余量够本刻消耗时，产气先累入浮点缓冲，再把整数部分交给 `addAir`，同时调用产气加热钩子。方块 `ON` 使用严格的大于判断，而产气可以在燃烧量恰好等于消耗量时发生。没有连接的气路时，压缩机把泄漏方向设为自身朝向。燃烧余量和最大燃烧量分别通过 `burnTime` 和 `maxBurn` 保存并读取，见[存取 196–211 行][compressor-save]。

[气处理器更新 126–145 行][air-tick] 在服务端先补入从物品组件还原的待恢复气量，再执行分压。[分压和邻接发现 295–340 行][spread] 只选连通且压力严格更低的相邻或额外处理器。以本机和这些邻居的总气量和总容积计算各邻居按容积分配的目标气量，目标差值小于零时不回流。实际转移再受对应连接的每次分配上限约束，接收端加多少，供给端就扣多少。这是逐处理器更新，不是发现整个管网后一次性求平衡。气室主阀还能将附属阀并入邻接发现，见[附属阀接入 160–168 行][valves]。

### 气室有配方却不出货

[服务端气室更新与配方重算 189–223 行][chamber] 检查泄漏，只有多方块尺寸非零才继续刷新显示用的四分之一档压力、重算并处理配方。重算先匹配物品槽而不考虑压力，找不到配方时尝试合并物品堆。输入处理器的内容变更会标记下次重算，见[输入变更 744–750 行][dirty]。

[配方执行 346–370 行][craft] 用实测压力判断工作门槛。正压要达到或超过阈值，负压要等于或低于阈值，阈值恰为零不进这两个分支。满足压力后先模拟产物插入，模拟失败便不进入实际制作。即使输出没放进去，代码也会在遇到第一个压力合格的配方后结束本刻扫描。检查输出堵塞要看产物栈是否有未插入余量，不能只看压力提示。见[输出处理 405–413 行][output]。

## Immersive Aircraft

### 空锅炉、低油与无人乘坐是三种不同状态

[发动机更新 124–189 行][engine-tick] 在服务端按油门目标、载具燃油属性和配置倍率计算并消耗燃料，随后仅在载具有乘客时补燃料和通知驾驶员。每轮扣减所有存有燃料的锅炉，非整数余量用随机判定处理，见[燃料扣减 224–234 行][consume]。[补充逻辑 264–298 行][refuel] 逐个扫描锅炉槽。缓存未超过目标时优先取物品燃烧时间，必要时改走流体补给，两者都没有正燃烧时间就结束该槽本次补给。物品被耗尽时换上剩余容器。驾驶员的低油和空油通知由上一次燃料状态抑制重复提示。无人乘坐时服务端把正油门目标归零，并把通知状态重置为 `NEVER`。

### 桨转起来、飞机开始运动和存档恢复不是同一件事

[油门与有效功率 300–344 行][power] 中的 `ENGINE` 是同步目标而非当前功率。正油门需要燃料利用率大于零，归零不受此限制。客户端本地操作者改变目标时发出网络消息。服务端用仍有燃料的锅炉比例计算利用率，低油时再乘以 `0.75`，实际功率是插值后的发动机转速量乘利用率的平方根。配置关闭燃料消耗、创造飞行员免燃料或无锅炉时，利用率直接返回 `1`。[发动机更新 124–145 行][spin] 还会在不支持水下运转时把入水目标压到原来的十分之一，客户端单独更新螺旋桨旋转量。

[飞行器更新 72–116 行][aircraft] 在地面衰减横滚，在空中由平滑横向输入和入水程度计算横滚。速度出现 `NaN` 时会被清零。`convertPower` 另行把已有速度向飞行方向插值，不能把螺旋桨的客户端动画当成速度来源。保存时，[同步字段的默认值 115–122 行][sync] 中的油门默认是零，而[发动机存取 371–387 行][save] 只额外保存并恢复各锅炉的 `Fuel0` 等缓存，没有在这对钩子里保存油门、螺旋桨插值或提示历史。这个结论限定于发动机自身加写的字段，不等同于载具基类没有保存别的状态。

## 与历史归档的差异

- PneumaticCraft 的 `tags/8.2.24` 固定在 `74ae220c0a8bc37de8562567bbf2d5653b89110c`。与默认分支 `0206d0095c7a18e130f549629481e1cd084a51ba` 比较，本文的气处理器、压缩机与气室阀源码未变化。核实的一项独立差异在 GUI 按钮消息编码，旧版使用 [通用 UTF-8 编码器 38–40 行][old-button]，默认分支改为 [显式限制为 256 的 UTF-8 编码器 38–40 行][new-button]。这项修改不证明上述气压或加工行为改变。
- Immersive Aircraft 的 `tags/1.7.0+1.21.1` 与默认分支都锁定 `7690eb782e8ca3d652a628c8ef74018722f64b0e`。按归档相对路径比较的 Java 文件内容一致，所以这两个样本没有可归因于版本的差异。此结论不外推到其他历史标签或平台的运行表现。

[compressor]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/block/entity/compressor/AirCompressorBlockEntity.java#L97-L134
[compressor-save]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/block/entity/compressor/AirCompressorBlockEntity.java#L196-L211
[air-tick]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/capabilities/MachineAirHandler.java#L126-L145
[spread]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/capabilities/MachineAirHandler.java#L295-L340
[valves]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java#L160-L168
[chamber]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java#L189-L223
[dirty]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java#L744-L750
[craft]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java#L346-L370
[output]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/block/entity/processing/PressureChamberValveBlockEntity.java#L405-L413
[engine-tick]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L124-L189
[consume]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L224-L234
[refuel]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L264-L298
[power]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L300-L344
[spin]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L124-L145
[sync]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L115-L122
[save]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/EngineVehicle.java#L371-L387
[aircraft]: https://github.com/Luke100000/ImmersiveAircraft/blob/7690eb782e8ca3d652a628c8ef74018722f64b0e/common/src/main/java/immersive_aircraft/entity/AircraftEntity.java#L72-L116
[old-button]: https://github.com/TeamPneumatic/pnc-repressurized/blob/74ae220c0a8bc37de8562567bbf2d5653b89110c/src/main/java/me/desht/pneumaticcraft/common/network/PacketGuiButton.java#L38-L40
[new-button]: https://github.com/TeamPneumatic/pnc-repressurized/blob/0206d0095c7a18e130f549629481e1cd084a51ba/src/main/java/me/desht/pneumaticcraft/common/network/PacketGuiButton.java#L38-L40
