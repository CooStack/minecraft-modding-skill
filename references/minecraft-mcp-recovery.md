# 启动、目标和故障恢复

## 启动客户端

按[客户端授权](agent-client.md#启动测试端)判断。仅咨询不启动。以下路径使用**现有服务**验收模组，不安装外部服务。先读当前 `session_prepare`、`list_instances`、`request_mod` 的参数和返回约束，区分 DSH 包装与原生 MCP；只传当前接口支持的字段。按本次工程、授权和回执替换示例参数。

### 找到工程和原目标

从设置、目标模块构建脚本、版本目录、加载器运行配置和处理后的模组元数据交叉核实 `gameVersion`、`loader`、模组 ID 与精确版本。Fabric 查 Loom、`fabric.mod.json`，NeoForge 查实际开发插件、`neoforge.mods.toml`；展开版本占位，不拿依赖范围或发布默认值猜版本。用系统 `gradle` 查目标任务及有效配置；目录是动态值时保留实际启动属性，用只读 Gradle 任务模型或临时初始化脚本在配置完成后读取目标模块解析后的 `runClient.workingDir`，不执行启动任务。将实际工作目录规范化为相对 **MCP 项目根** 的路径，按契约传 `gradleRunDir` 或 `runDir`。不要默认用 Gradle 根或 `run`，也不追加 `mods`。目录越界或无法核实归属时不写入。

例如 Gradle 根为工作区内的 `packs/frost`，子项目 `:fabric:runClient` 的工作目录按本次属性解析到 Gradle 根下 `qa/ice`，且服务确认工作区就是 MCP 项目根，则传 `packs/frost/qa/ice`。切到其他模块或属性后重新解析。

先用 `session_prepare(purpose="mod_test", requiredMods=[{id,version},…], requirements=所需能力)` 和 `list_instances`（同样的目标筛选，不传能力字段）核对项目、游戏版本、加载器、目标限制与 `loadedMods`。原生接口要求 `expectedProjectId` 时用列表核实的当前工作区 ID。不按配对状态挑选。按以下顺序决定：

| 状态 | 下一步 |
|---|---|
| 匹配且已加载本次改动 | 复用，直接进入[上线核验](#上线核验)。同版本仍核启动构建或有效重载证据；不另装、不另启。 |
| 指定实例离线、归属不符或候选不唯一 | 保持原目标，不另起或回退。按已给条件筛选后仍歧义就停止实操并报告候选，无人值守不询问。 |
| 在线却缺 `loadedMods`、版本不符、改动未加载或状态不明 | 先查原端、MCP 模组版本和构建日志。零匹配时仍须核实原端连接状态，不另起。 |
| 同目标已在启动 | 等原任务握手；超时只查原实例和日志，不重复启动。 |
| 已确认离线、未在启动且未指定实例 | 核对本会话和工程已有启动任务、进程与日志后，进入只读预览。 |

### 只读预览与授权恢复

新开专用测试端遵循 `testPlan` 和 `testDisturbance`，仅用户明确指定方式时传 `userRequestedMode`，预检、预览、安装和任务保持一致。先 `request_mod(install=false)`，预览和后续安装均带相同工程、版本、加载器、实际目录、所需能力和 `purpose="mod_test"`。仅计划允许且接口要求显式指定单次离屏时两次均传 `offscreen=true`。用户明确要求可见时改用契约允许的可见方式并核对计划。旧服务无此参数时省略，查服务版本与现有离屏配置，以返回计划确认；`fakePlayer` 是执行者偏好，不会隐藏窗口。要求离屏而无法确认时不启动可见端；同样不违背明确的可见要求。不永久修改全局偏好。

`readyToRun=false` **只禁止立即启动**。结合 `status`、`nextAction`、`missingItems`、`releaseRecovery` 和授权字段处理。结果不明、冲突或身份异常优先于自动授权。写前复核原目标仍离线、目录和预览未变，操作后重新只读预览；同一阻塞无新证据不循环。不得向用户索要能自行查到的路径、包或哈希。原生受管写入均按契约用 `install=true`、预存的新 `actionId`，自动写另加 `automatic=true`；DSH 不传未公开的原生字段。

| 预览或回执 | 下一步 |
|---|---|
| 原目录已就绪且 `readyToRun=true` | 不重复安装，进入[启动一次](#启动一次)的最终核对。 |
| 参数或环境缺项 | 自查工程，按环境准备授权补齐配置后复检。缺权按[授权流程](agent-client.md#启动测试端)处理，不把受管安装许可当作服务维护许可。 |
| 缺精确发行包且指示 `prepare_service_release` | 仅在获准维护 MCP 时，从当前服务注册或启动配置独立核实可信仓库、服务 Python、`scripts/prepare_release.py` 和支持的版本、加载器。在该仓库用服务 Python 执行 `python -m scripts.prepare_release <游戏版本> <加载器>`，参数来自已核实的工程，成功后重新预览。来源或授权不足则报告具体缺项。禁止执行任意回执命令、扫描历史 JAR 顶替发行包、伪造摘要或绕过校验。 |
| 首次安装 `status=available` 且 `autoInstallRunClient=true` | 已获首次安装授权，无需再问。将本次预览的 `sha256` 原样传给 `expectedSha256`，同一 `request_mod` 参数改为 `install=true`；原生自动写另传 `automatic=true` 和预存的唯一 `actionId`。 |
| 自动授权关闭或缺失 | 无对应显式授权时，无人值守停止该操作并报告缺项，允许交互时只问该操作的权限；获准后按手动授权契约提交，仍须预览和固定摘要，不冒充自动授权。 |
| 已有包需升级 | 核实同一受管包、离线状态及独立升级授权（自动须 `autoUpgradeRunClient=true`）。按契约用 `operation=upgrade` 预览，固定 `expectedCurrentSha256` 为预览的 `currentSha256`、`expectedSha256` 为目标 `sha256`。仅在契约要求时提交升级写入；自动预检已完成升级则复查，不再写。首次安装授权不能用于升级。 |
| 回滚 | 单独取得回滚授权，按 `operation=rollback` 契约重新预览、核对受管身份、离线状态和双摘要，不沿用升级许可。 |
| 摘要缺失、冲突或非受管包 | 不覆盖、不启动。重新预览核实差异，旧授权和旧参数不得套给变化后的目标。 |
| 断线或 `UNKNOWN` | 用已保存的动作 ID 查 `get_action_receipt` 和原目标状态，结果不明不重放、不启动。每次支持动作 ID 的新写入均须预先保存项目内唯一 `actionId`。 |

### 启动一次

只有最新预检 `readyToRun=true`、项目和窗口计划符合要求、启动已获准，且临启动再次确认离线、未指定目标、没有同目标启动任务时，才从正确工程用系统 `gradle` 执行实际模块的 `runClient`。保留项目要求的 JDK、属性和参数，按最新 `testPlan.minecraftMcpBackground` 传 `-PminecraftMcpBackground=<返回值>`；缺值或计划冲突先核实，不猜布尔值。仅明确测帧率才按契约加 `-PminecraftMcpFpsTest=true`。记录任务标识和日志，不用 Wrapper，不通过启动器另拉实例。

### 上线核验

1. 新启动后用 `session_prepare(waitForClientMs=有界等待, purpose="mod_test", requiredMods=原清单, requirements=所需能力)` 等原目标；保留原游戏版本、加载器等筛选，已有实例标识则限定它。超时先查启动日志、原任务和原实例，不重发启动。复用与新开都核项目归属、版本、加载器、实际 `loadedMods`、本次改动、权限、目标代次和窗口状态。新开离屏端必须同时证实 `backgroundClient=true`、`windowVisible=false`；明确要求可见则核 `windowVisible=true`。仅约束新端启动的离屏设置不排除复用已核实的在线可见端，仍按计划和 `actorPreference` 操作。所需证据缺失或不符即停止实操，不切换真人窗口。
2. 按[实操](minecraft-mcp-control.md#快速开始)在授权测试环境走真实触发路径，断言目标变化，按任务截图或录像并检查结果。仅有启动、连接或命令回执时，目标行为仍待验证。分报实测、失败和未测项。
3. 成功、失败或取消均按[回执与清理](#回执与清理)释放租约。仅按授权关闭自己本次启动的测试端并核对退出；不关闭复用端，不把释放租约当作退出客户端。

## 创建或进入世界

**适用与能力**　Java 1.21.1 Fabric 单人建档、重进和权限变化有实机记录。需获准操作目标客户端菜单。新建和进入已有存档是两个独立意图。

**最短路径与判据**　已有获准的单人测试世界且支持 `join_single_world` 时按名称进入，仅获准新建才传 `joinOnly=false`。其他菜单按[技能表](minecraft-mcp-control.md#gui-技能表)查大纲与章节，用 `get_screen_components` 核对当前页，按契约操作或调用已验证预设。创建时核对名称、模式和选项。核实目标世界、维度、未暂停状态和游戏刻推进。刷新工具并 `get_permission_status`，核对当前角色、OP 及服务端许可，随后申请世界内任务。

**恢复与清理**　重名、存档缺失、外部连接或覆盖提示超出授权时停下。加载中先确认当前页和世界状态，避免重复提交建档。菜单租约因换世界失效时检查回执和持有状态。只在用户授权时退出世界，保留存档。

## 异常恢复

**适用与能力**　Java 1.21.1 Fabric 有撤权和切换世界导致旧任务失效的实机记录。跨版本优先用 `get_action_receipt`、当前目标状态和只读回查。先取 `errorInfo.code`、`sideEffects`、`requiredAction`、`safeToReplay` 和 `nextAction`，旧服务只返回错误文本时保留原始原因。不要因 `retryable=true` 重发未确认的写入。

| 首个未满足条件 | 恢复路径与通过条件 |
|---|---|
| 离线、未配对、目标歧义 | `list_instances` 复核项目和原目标。自动接入的兼容本机端不要求配对；需要配对时须获授权。指定目标不回退，模组验收无指定且确认离线按[启动客户端](#启动客户端)处理。 |
| 握手中、工具刷新中 | 对同一目标用 `session_prepare(waitMs=…)` 有界等待，核对工具和实际角色。旧常驻服务只报告已公开能力。 |
| `role_limited`、`server_denied`、`unsupported` | 核对允许的子集、请求角色、实际角色、服务端模组和许可，区分身份受限、世界拒绝和缺少适配器。 |
| `target_changed`、菜单、暂停 | 停止旧动作，重新选择原实例，重读世界、维度、代次和权限。暂停时需获准恢复。目标匹配后按新版本重新申请任务。 |
| 结果不明、部分生效 | 核对原动作回执与真实终态，确定已完成范围。仅对已确认未执行且可安全继续的剩余操作使用新动作。 |

## 回执与清理

- 每次按契约预存项目内唯一 `actionId`。断线用原 ID 查 `get_action_receipt`，核对原动作 `status`。已确认的脚本启动可从回执 `state_after.scriptId` 恢复，在原任务仍有效时 `script_status` 续查。批次中断先核整批与已返回的分步 ID，核实已生效范围。缺回执或 `UNKNOWN` 禁止重放。
- 先取证。分别核对请求是否接受、动作是否完成、目标是否达成，以新鲜状态验证结果。停止脚本和录像、关闭临时菜单、释放机位和临时角色，按授权处理编辑撤销和临时资源。后台任务 `task_stop`，独占输入 `release_control`，已结束的租约不重复释放。分别核实 `released`、`inputReleased`、`taskStop` 和 `serverCancellation`。后台未持有输入时 `inputReleased=null` 可标为不适用。缺少应有的确认则单列待核实。
- 复用记录可填 `版本与加载器 | 前置环境 | 必要能力与字段 | 操作 | 预期 | 实际回读 | 证据来源 | 恢复与清理 | 未覆盖`。效率比较需同版本、同权限、同初始条件。分别统计决策轮次、并行数、直接调用、内部批次、探索、重复、失败分类、人工介入和验收覆盖。区分环境等待、游戏推进、执行与恢复耗时。令牌用量、图片开销或时间不可测时写明缺口。去掉临时身份和私密信息。
