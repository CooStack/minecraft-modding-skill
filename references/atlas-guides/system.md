# 系统功能配方：从请求到服务端状态，再到数据与显示

适用 [1.21.1 Atlas](../minecraft-1.21.1/atlas/index.md) 与 [26.4 Atlas](../minecraft-26.4/atlas/index.md)。下文 `类名:旧 / 新` 的数字是两份源码包中的 Java 行号，顺序固定为 1.21.1 / 26.4。两包 SHA-256 均与各自 SQLite `meta` 一致（前缀 `ace808c11f4d` / `16ddd963a1db`）。定位以该表为准，旧清单的缓存路径可能失效。26.4 为反编译源码，关注分支与调用，不照搬反编译器生成的强转。以下是原版行为和据此给出的实现建议；模组事件名、注册时机、处理线程仍取决于目标加载器。

## 网络：界面请求切换某个方块的模式

**拆成请求与结果。** 请求只带位置、期望模式和必要的版本号；服务端从连接取玩家，按玩家当前维度查对象。结果用服务端确认的模式更新显示。用“设为 A”代替“翻转”，避免同一请求重放两次恢复旧值；有并发编辑时还要检查版本号。

1. **确定路由。** `CustomPacketPayload.Type` 是载荷类型标识，`TypeAndCodec` 把类型与线格式绑定。旧版 ID 是 `ResourceLocation`，新版是 `Identifier`。类型对象本身不安装处理器；通过项目已有加载器入口在双方登记相同 ID、方向、阶段、字段顺序。只在游戏阶段需要的方块请求不要提前到配置阶段发送。
2. **约束解码。** 用 `StreamCodec` 组合各字段，读写位置、模式、版本的次序必须一致。短文本用 `ByteBufCodecs.stringUtf8(maxLength)`；列表用元素编码器的 `apply(ByteBufCodecs.list(maxSize))` 限制元素数，另限每项长度并核对载荷总字节数。模式序号要校验范围，跨版本稳定的协议不要依赖枚举重排后的序号。
3. **辨认丢包位置。** `ServerboundCustomPayloadPacket` 的原版分派表对未知 ID 使用 `DiscardedPayload.codec(id, 32767)`，`handle` 再委托 `ServerCommonPacketListener.handleCustomPayload`。这里的 32767 只用于发往服务端的未知载荷回退路径；模组包大小限制按实际方向和协议核对。未到业务回调先查注册表、阶段和方向，再查字节格式。
4. **切到正确线程。** 1.21.1 的 `PacketUtils.ensureRunningOnSameThread` 在异线程通过事件循环 `executeIfPossible` 转交，回调先问 `shouldHandleMessage` 再 `handle`。26.4 的服务端重载取 `server.packetProcessor()`，异线程调用 `scheduleIfPossible(listener, packet)`；监听器还须满足 `PacketProcessor.Handler`。两版异线程分支都抛 `RunningOnDifferentThreadException` 中止当前栈，不能捕获后继续改世界。加载器已派发到主线程时不要重复安排一次。
5. **执行前重验。** 检查连接、权限、距离、区块是否已加载、目标方块实体类型与当前菜单绑定；延迟处理还要验证玩家没有换维度。拒绝时不改状态，必要时回发权威快照。成功后将待保存的数据标脏，另向观察者同步新状态。

源码定位：`CustomPacketPayload:25–59 / 25–59`，`ServerboundCustomPayloadPacket:16–30 / 15–30`，`PacketUtils:17–38 / 13–24`，`ByteBufCodecs:230,334–388 / 298,429–489`。

## 命令：查询状态与管理员修改共用一个根节点

以 `/mode get` 和 `/mode set <value>` 为例。用 `CommandDispatcher<CommandSourceStack>` 注册 `Commands.literal` 根；把查询的 `executes` 放在 `get` 上，修改的 `requires` 放在 `set` 上，`Commands.argument` 的叶子再执行修改。把权限放到根会同时隐藏查询；即使过滤了建议列表，执行时仍须检查权限。

| 决策 | 1.21.1 | 26.4 |
|---|---|---|
| 对照原版管理权限 | `TimeCommand:13–16` 用 `source.hasPermission(2)` | `TimeCommand:62–65` 用 `Commands.hasPermission(CommandPermissionLevels.LEVEL_GAMEMASTERS)` 生成谓词 |
| 只允许玩家执行 | `CommandSourceStack:415` 的 `getPlayerOrException()` | 同名方法 `:397`；控制台要支持时改用显式目标，不要无条件取玩家 |
| 回执 | `sendSuccess`、管理广播、`sendFailure` 见 `:480–510` | `:460–506`，实例方法转交静态实现，另有 `sendSuccessAsServer` |

**执行契约。** 从 `context.getSource()` 取执行上下文；相对位置和维度按上下文解析，不能默认是主世界。先验证参数和目标，再调用与网络入口共用的状态修改逻辑。查询用 `sendSuccess(() -> message, false)`，需要通知管理员的变更可传 `true`，全服广播须另行处理。消息供应器可能不求值，状态修改必须放在供应器外。`sendFailure` 只负责信息反馈，失败路径还要停止执行并按命令契约返回或抛语法异常。

**核对命令的整数返回值。** 若供 `/execute store result` 使用，预先定义整数是查询值还是成功变更数。旧版 `TimeCommand:53–67` 的查询返回查询值，设置后取当前维度日内时间（`% 24000`）；新版 `:159–189,255–256` 有游戏时间、时钟、时间线等查询，`wrapTime` 对长整型取模 `2147483647L` 再转整数。按所选时钟的实际取模规则核对存入值，聊天中显示的长整型时间另查。

## 服务端调度：回主线程、延迟 N tick、后台计算

| 需求 | 实现顺序 | 易错点 |
|---|---|---|
| 从工作线程提交世界修改 | 用所属 `MinecraftServer.execute` 提交一个短任务，任务内重新解析目标 | 已在合适线程时可能直接执行；调用前先建立好任务依赖的状态 |
| 下一 tick 或冷却到期 | 选定服务器或维度的 tick 回调，记录 `due = now + delay`，在同一时基 `now >= due` 时取出一次再执行 | 每维度回调会多次进入；全服任务只处理一次。明确暂停、卸载、重启是否计时 |
| 大量计算 | 主线程复制不可变输入，后台只计算，完成后用 `execute` 回交，比较请求代次并丢弃旧结果 | 不跨线程持有可变世界对象；主线程不能 `join` 一个还要回主线程才能完成的任务 |

`BlockableEventLoop.execute:89–95 / 98–105` 的判据是 `scheduleExecutables()`。旧版入队走 `tell(wrapRunnable(...))`，否则直接 `run()`；新版先包装，再选 `schedule` 或 `doRunTask`。递归调用 `execute` 可能立即执行，需要延迟时按到期 tick 调度。`MinecraftServer.shouldRun:832 / 869` 两版都是 `task.getTick() + 3 < tickCount || haveTime()`：有预算即可提前运行；无预算时，任务年龄超过三 tick 才满足放行条件。实际完成时间还取决于队列和执行耗时。

定位卡顿时区分 `pollTaskInternal:843 / 880` 的事件循环与区块任务，以及 `tickServer:901 / 943` 到 `tickChildren:993 / 1073` 的模拟工作。26.4 还可见单独的 `tickConnection:1144`；网络仍有响应时，另查世界模拟的 tick 是否推进。计时若需跨重启，持久化任务标识和所选时基的到期值，不序列化闭包或依赖本次进程的 tick 计数。

## 数据生成：按资源 ID 生成一批 JSON

1. 在目标生成包上用 `DataGenerator.PackGenerator.addProvider` 提供工厂，接收 `PackOutput`。给 `DataProvider.getName()` 一个稳定且在该包内唯一的名字。两版都会先把提供器 ID 加入集合并检查重复；另查各提供器的实际输出路径是否冲突。
2. 选择数据包或资源包目标，再按消费者实际读取的目录创建 `PackOutput.PathProvider`。例如自定义数据目录 `modes`、ID `demo:machines/slow` 应落到 `data/demo/modes/machines/slow.json`。传给 `json` 的 ID 不含目录前缀和 `.json`。旧版 `json(ResourceLocation)` 直接拼路径；新版 `json(Identifier)` 改写路径后解析，另有 `json(ResourceKey<?>)` 转取 `identifier()`。
3. `run(cache)` 内若注册表查询尚未完成，先用 `thenCompose` 接续查询结果。每条调用 `DataProvider.saveStable(cache, lookup, codec, value, path)`，汇总所有写出 future 后返回 `CompletableFuture.allOf(...)`。不要用 `thenApply` 留下嵌套 future 或先返回已完成的空结果。26.4 的纯数据还可用不带 lookup 的 `saveStable(cache, codec, value, path)`。
4. 排查漏文件时按顺序看：提供器是否启用、是否被版本缓存跳过、输出 ID 是否冲突、编码是否失败、日志是否出现 `Failed to save file to`。两版 `saveStable` 的编码调用 `getOrThrow()`，而后台写入捕获并记录 `IOException`，所以 future 正常结束仍需核对目标文件。

`DataGenerator:33–49,76–79 / 55–71,86–89` 等待提供器结果后应用 `HashCache` 更新，最后执行 `purgeStaleAndWrite`。使用与手写资源隔离的专用生成目录，避免清理过期产物时误删工作文件。`DataProvider:38–59 / 62–106` 经 `CachedOutput.writeIfNeeded` 交付字节与哈希；`PackOutput:45–50 / 49–58` 决定最终路径。

## 序列化：一份领域对象，按边界选编码器

| 场景 | 选择与顺序 |
|---|---|
| 普通配置 JSON | `Codec<T>.parse(JsonOps.INSTANCE, json)` 读，`encodeStart(JsonOps.INSTANCE, value)` 写。先处理 `DataResult` 错误，再替换当前配置；失败保留旧值并报告资源 ID |
| 普通 NBT | 同一领域 `Codec` 配 `NbtOps.INSTANCE`。用真实目标格式做往返，不能只验证 JSON 文本相同 |
| 含动态注册表引用 | 用当前 `HolderLookup.Provider.createSerializationContext(parentOps)` 包装 JSON 或 NBT 操作，再交给同一个 `Codec`。注册表重载后重新取得上下文；缺条目与缺上下文分开报错 |
| 网络高频字段 | 用显式 `StreamCodec`，对字符串、列表单独限长；若需要注册表解析，使用带注册表的缓冲区，不把普通 `ByteBuf` 强转 |

**例：保存模式配置。** 将 `name` 设为必填，把有明确旧数据兼容含义的 `enabled` 设为可选并给默认值，数值范围在解码阶段校验。按“缺可选字段、错误字段类型、未知注册表 ID、正常往返”分别验证。执行层在应用模式前另查玩家权限。

**从持久化编码器桥接网络。** `ByteBufCodecs:273–299 / 365–395` 中，旧版 `fromCodec(codec)` 默认创建 2097152 字节的 NBT 计量器；新版可见 `fromCodec(codec, accounter)` 以及 `fromCodec(ops, codec)`，后者返回供 `apply` 组合的操作。两版 `fromCodecWithRegistries(codec)` 处理注册表上下文，新版默认走 `NbtAccounter::defaultQuota`。`Trusted` 分支使用 `unlimitedHeap`，不要给不可信输入使用。分别核对 NBT 计量额度、网络帧限制和业务集合上限。

源码定位：`HolderLookup:38 / 65–66`，`DataProvider:38–41 / 62–77`。生成期间允许编码失败明确终止，运行时读用户资源则应保留错误上下文，不要无条件对所有结果 `getOrThrow()`。

## 数学工具：位置、方向、角度与插值

| 任务 | 直接做法 | 对照与陷阱 |
|---|---|---|
| 世界坐标转所在格 | 每轴使用 `Mth.floor`；`-0.2` 应落在 `-1` | `Mth:60–65 / 70–74`；直接转整数会向零截断 |
| 半径筛选 | 对非负半径用 `distanceToSqr(point) <= radius * radius`，不含边界则改 `<` | `Vec3:97–114 / 125–142` 的近距判断是严格小于；比较时距离和半径都取平方 |
| 从 A 朝 B 移动 | 计算 `B.subtract(A)`，判断是否已到达，再 `normalize()` 并按步长缩放；禁止越过目标时步长不超过剩余距离 | `Vec3:67–69 / 87–89` 按**长度**判零，阈值分别为 `1.0E-4` 和 `1.0E-5F`，小于才返回 `ZERO`。长度 `0.00005` 在两版结果不同 |
| 夹角与侧向 | 两个非零单位向量点积表示夹角余弦；求角前将浮点误差夹到 `[-1,1]`。叉积生成垂直方向 | `Vec3:72–78 / 92–98`；交换叉积顺序会反向，平行时要选备用轴 |
| 朝向跨越 ±180° | `Mth.rotLerp(t, from, to)` 按包裹后的角差插值；`179°` 到 `-179°` 的中途应接近 `180°` | `Mth:563–567 / 620–624`；不要普通线性插到 `0°`，也不要传弧度 |

**迁移时最容易静默出错的是 `clampedLerp`。** 三个参数类型相同，编译器看不出顺序错误。起点 10、终点 20、进度 0.25 时：

- 1.21.1 `Mth:109–123`：`Mth.clampedLerp(10.0, 20.0, 0.25)` 得 12.5。
- 26.4 `Mth:102–116`：`Mth.clampedLerp(0.25, 10.0, 20.0)` 得 12.5。若沿用旧顺序，进度被读为 10，直接返回第三个实参 0.25。

移植时另核对进度小于 0、等于 0、等于 1、大于 1 四个边界。两版钳制的是进度，不要为了修正参数顺序而把起终点按数值大小排序，否则反向动画会改变方向。
