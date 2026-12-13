# 炼药锅配方与起源能力排查

这里按默认分支的固定提交追踪交互和状态变化。Toil and Trouble（`toil-and-trouble`）取 `26.1` 分支，Neo Origins（`neo-origins`）取 `master`。分支名不能证明某个发行包包含这些实现。下文只核对源码，未运行模组。

## Toil and Trouble

### 想做投料仪式，为什么有的材料入锅就返回物品

这份源码里能定位到炼药锅交互和配方，没有找到独立的仪式调度器。先看投料当次是否已结算。手持物品使用方块会调用 `insert`。掉落物进入锅内时还有服务端和 `tickCount > 10` 两个限制，传入的玩家与手均为空。见 [BrewingCauldronBlock 83–120](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/BrewingCauldronBlock.java#L83-L120)。

1. `INSERTING` 先拿单个物品栈和当前锅液查询，输入的加热标志固定为 `false`。配方检查物品及其组件是否相同，再测试锅液。相同物品带不同组件时，先查这一项。见 [CauldronModEvents 68–93](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java#L68-L93) 和 [InsertingRecipe 33–40](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/recipe/InsertingRecipe.java#L33-L40)。
2. 当前液位加配方增量必须落在 0 到 3。通过后写入新内容，无玩家或非创造玩家扣一件，再交付产物并更新液位。玩家原手已空时直接放回手中，否则调用 `addItem`。无玩家时从方块侧面弹出。液位归零会换回原版空锅。见 [CauldronModEvents 79–90](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java#L79-L90)、[CauldronModEvents 145–155](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java#L145-L155) 和 [BrewingCauldronBlock 168–178](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/BrewingCauldronBlock.java#L168-L178)。
3. 未命中或液位越界都会继续尝试 `tryHardcodedRecipe`。走到普通投料分支时才复制一件交给方块实体，返回 `PASS_TO_EMPTY_HAND` 就跳过该处扣料。见 [CauldronModEvents 134–142](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/core/CauldronModEvents.java#L134-L142) 和 [CauldronBlockEntity 151–170](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L151-L170)。

### 锅里有材料，进度反复归零却没有产物

先区分计时条件与配方条件。锅下方的方块标签决定实际受热状态。关闭全局 `requiresHeat` 可以让非空锅在冷却时继续计时，具体 `BrewingRecipe` 仍能要求加热，并且只检查第一个物品和锅液。加热时另用 `heatAmplification` 乘以时长并转为整数。只有 `progress > maxProgress` 才尝试结算，等于阈值时仍会递增。失去必要热源会跳过计时分支，那里没有清零操作。见 [CauldronBlockEntity 343–366](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L343-L366) 和 [BrewingRecipe 38–43](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/recipe/BrewingRecipe.java#L38-L43)。

`brew` 先查 `BREWING`，命中后替换锅液并立即返回。随后才有机会查 `ALCHEMY`，它将物品结果交给更新函数，再请求液位归零。两者都未命中时，单件材料还可能进入特殊处理。更新函数先清空原材料列表，再写入结果列表，所以用第一件材料匹配普通酿造时也要检查其余材料的去向。见 [CauldronBlockEntity 172–217](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L172-L217) 和 [CauldronBlockEntity 224–249](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L224-L249)。

全部落空时 `brew` 返回原状态和 `false`，调用方仍清零进度，材料可留待下轮。空手操作会取出列表首项，不能据此推断计时也会重置。排查重载后的差异时同时检查库存、进度、最大进度和锅液。方块实体将它们写入存档，更新标签也来自保存数据。见 [BrewingCauldronBlock 95–112](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/BrewingCauldronBlock.java#L95-L112)、[CauldronBlockEntity 252–254](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L252-L254) 和 [CauldronBlockEntity 71–128](https://github.com/cassiancc/Toil-and-Trouble/blob/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L71-L128)。

### 旧配方出现 DIPPING，或旧存档缺少锅液

- 在 `v1.4.3` 的 [CauldronBlockEntity 205–219](https://github.com/cassiancc/Toil-and-Trouble/blob/208c9b7fb6fff92ccf79592a3b07fc80c7fbfea0/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L205-L219) 中，`BREWING` 后面还有独立的 `DIPPING` 查询。默认分支命中酿造即返回，下一项查询为 `ALCHEMY`。迁移时要重新检查重叠配方的优先级。标签源码含版本预处理分支，这里只比较查询顺序。
- `1.21.1` 分支的 [CauldronBlockEntity 98–107](https://github.com/cassiancc/Toil-and-Trouble/blob/03b3e7ed731b6808f9917af83f249fe835a5a267/src/main/java/cc/cassian/cauldrons/blocks/entity/CauldronBlockEntity.java#L98-L107) 用 `CompoundTag` 读锅液，对解码结果直接取值。默认分支用 `ValueInput`，读取不到锅液时回退到 `CauldronContents.EMPTY`。两处对缺失数据的处理不同。

**26.4 记录单独排除。** Toil and Trouble 的这条记录带有 `warning`，构建矩阵只查到 26.3，26.4 发行记录带 RC 标记。它与默认分支恰好共用 `bb3f1d74`，不能用这次源码核查证明 26.4 正式版兼容性。

## Neo Origins

### 数据包重载后找不到能力，日志却没报未知类型

[NeoOrigins 309–316](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/NeoOrigins.java#L309-L316) 依次注册能力数据、兼容加载器和起源数据监听器。先在 [PowerDataManager 105–125](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java#L105-L125) 确认资源已读成 JSON，再看 [PowerDataManager 136–175](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java#L136-L175) 的预处理。组合能力和含多个修饰符的属性能力可能已经展开，排查时要一起跟踪生成的子项 ID。

[PowerDataManager 179–238](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java#L179-L238) 会跳过保留路径、非对象、缺少 `type` 或不满足 `required_mods` 的条目。类型解析成功后还要查 `PowerTypes`。查不到且属于兼容加载器处理的 Route B 类型时，这里会跳过未知类型警告并继续下一项。此时应核对后续兼容加载结果。

对原生类型，[PowerDataManager 461–470](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java#L461-L470) 移除模组门槛字段，注入 `_power_id`，再调用类型自己的 codec。`resultOrPartial` 可以记录错误又提供部分结果，判断是否收录应看 `target.put`。父项成功进入 `loaded` 才合并捕获的嵌套能力和链接，否则回滚捕获范围。最后发布只读映射。定位时把这张定义表与玩家实际获得的能力分开检查。

### 重新登录后，一项曾经关闭的能力又生效了

登录恢复在 [PlayerLifecycleEvents 239–264](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/event/PlayerLifecycleEvents.java#L239-L264) 先核对全局授予，再调用 `KeylessToggleRelease.release`，随后分发 `onLogin`。若关闭状态在登录前后不同，先查以下三步。

1. [KeylessToggleRelease 28–56](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/service/KeylessToggleRelease.java#L28-L56) 遇到能力受抑制的玩家会直接返回。它保留前六个主动技能槽和首个职业槽，筛出占用技能槽、支持开关、已关闭却未分到键位的 `OffFlagToggle`。需要持续支付代价的能力会跳过。
2. [KeylessToggleRelease 58–78](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/service/KeylessToggleRelease.java#L58-L78) 先收集即将清除的旧键。其他共用旧键且仍关闭的能力会先把关闭标记写入自己的 ID，再清除候选项自身与旧键的标记。两个能力共用旧键时，应分别检查它们的独立 ID。
3. 登录路径先同步注册表和命名按键，再调用 `syncToPlayer`。[NeoOriginsNetwork 1458–1463](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L1458-L1463) 转到 [NeoOriginsNetwork 1487–1500](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L1487-L1500)，服务端收集玩家能力开关、能力标签和授予层，发给该玩家。[NeoOriginsNetwork 655–660](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/network/NeoOriginsNetwork.java#L655-L660) 将处理排入队列，[ClientActivePowers 35–46](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/client/ClientActivePowers.java#L35-L46) 用新集合整体替换三份客户端数据，并重建穿行黑名单。若服务端标记正确而客户端显示陈旧，可按发送内容、接收参数、替换后的集合逐处比对。

### 同一份能力定义在其他分支出现不同结果

`1.21.1` 的 [PowerDataManager 172–188](https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java#L172-L188) 对 `starting_equipment` 先移除原项，再按物品栈展开。展开异常时该处分支记录失败。`master` 在多修饰符展开后就进入收集阶段，不能假定此处会产生同样的子项。

Neo Origins 自己的 `26.4` 分支另有 [PowerDataManager 261–275](https://github.com/CyberDay1/NeoOrigins/blob/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java#L261-L275) 和 [PowerDataManager 119–125](https://github.com/CyberDay1/NeoOrigins/blob/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/java/com/cyberday1/neoorigins/data/PowerDataManager.java#L119-L125)。加载后检测到 `ultimine` 会发出缺少集成的警告。提示文本仍写着 26.2，只能据此确认该提交的警告逻辑，不能推断外部依赖在 26.4 的发布状况。
