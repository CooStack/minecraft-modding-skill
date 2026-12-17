# 启动、目标和故障恢复

## 启动客户端

**适用与能力**　消费项目 Java 1.21.1 Fabric 有受管安装和启动记录。其他版本与加载器以当前精确包为准，升级与回滚需服务单独支持。分别核对在线、配对授权和工程归属。仅当项目标识、运行目录与目标实例对应且授权有效时复用连接。别的工程在线或已配对不能代替本工程，归属不明时先核实，禁止自动换目标。仅在获准启动测试客户端后按 [启动规则](../SKILL.md#verification-scope) 操作。

**首次安装**　无已装包时，`operation=install` 的预检省略 `expectedCurrentSha256` 和 `expectedSha256`，核对返回的项目、目标路径、包状态、候选摘要和 `readyToRun`。首次写入只固定候选摘要。若工具在预检前强制要求不存在的摘要，核对同项目可用的原生接口与包装接口契约。没有可用预检时报告具体必填字段与接口版本，停止安装和启动，不传空串、占位摘要或其他工程的摘要。升级与回滚仍按下文校验双摘要。

**最短路径与判据**　`list_instances` 核对项目，再用 `request_mod` 或当前包装工具 `install=false` 预览。根据项目核对 `gameVersion`、`loader` 和 Gradle 任务实际工作目录 `runDir`。`runDir` 相对项目根，指向运行目录本身。原生接口使用返回的项目标识作 `expectedProjectId`。已有匹配安装可直接检查 `readyToRun`。缺包或版本不明时停在预检。收到 `available` 后依据本次授权或 `autoInstallRunClient=true` 固定预览的 `sha256` 为 `expectedSha256`，新建动作提交 `install=true`。使用原生自动授权时按 Schema 传 `automatic=true`。仅 `readyToRun=true` 后运行带校验脚本的准确任务。用 `list_instances` 对照实际加载器、版本、连接和配对。

**窗口模式**　将最新 `request_mod` 回执中 `testPlan.minecraftMcpBackground` 的布尔值以小写传给 `-PminecraftMcpBackground`。旧服务缺少该字段时核对同项目 `session_prepare` 的 `testPlan`，仅 `testDisturbance=offscreen` 传 `true`，隐藏静音启动。`auto`、`player`、`fakePlayer` 或无此设置均传 `false`，可见启动。后台任务和独立机位不要求隐藏窗口。字段冲突时先重新预检。不要自动切换已有窗口，也不能凭可见状态接管玩家。

**渲染帧率**　仅用户明确要求测试帧率时，在获准的 `runClient` 命令中追加 `-PminecraftMcpFpsTest=true`。此时无论窗口可见还是隐藏，均解除帧率上限并关闭垂直同步（VSync）。常规启动省略该参数，离屏时上限为 10 FPS，显示窗口时为 30 FPS。保留玩家偏好和录像采样帧率。

**恢复与清理**　核对 `paths` 的工作区、模组工程、MCP 项目、服务目录、Gradle 工作目录、安装目标、MCP Home、Broker Home 与 Skill 资源来源。路径未知或不一致时先查构建配置，按契约传 `gradleRunDir` 重新预览。目标在线、重复加载、未知来源、用户修改或摘要变化时停止写入。仅在受管、授权且目标客户端正常退出时，按预览操作 `upgrade` 或 `rollback`，提交 `expectedCurrentSha256`、`expectedSha256`、新动作和 `install=true`。核验备份、当前摘要及配置保留。清理任务后仅按授权正常退出本次启动的测试端。

## 创建或进入世界

**适用与能力**　Java 1.21.1 Fabric 单人建档、重进和权限变化有实机记录。需获准操作目标客户端菜单。新建和进入已有存档是两个独立意图。

**最短路径与判据**　按[技能表](minecraft-mcp-control.md#gui-技能表)查大纲与章节。用 `get_screen_components` 读取当前页和可用控件。创建时核对名称、模式和选项，按会话要求用 `screen_component_action` 操作或调用已验证的预设。进入已有世界仅选择用户确认的存档。跨页重读，核实目标世界、维度、未暂停状态和游戏刻推进。刷新工具并 `get_permission_status`，核对当前角色、OP 及服务端许可，随后申请世界内任务。

**恢复与清理**　重名、存档缺失、外部连接或覆盖提示超出授权时停下。加载中先确认当前页和世界状态，避免重复提交建档。菜单租约因换世界失效时检查回执和持有状态。只在用户授权时退出世界，保留存档。

## 异常恢复

**适用与能力**　Java 1.21.1 Fabric 有撤权和切换世界导致旧任务失效的实机记录。跨版本优先用 `get_action_receipt`、当前目标状态和只读回查。先取 `errorInfo.code`、`sideEffects`、`requiredAction`、`safeToReplay` 和 `nextAction`，旧服务只返回错误文本时保留原始原因。不要因 `retryable=true` 重发未确认的写入。

| 首个未满足条件 | 恢复路径与通过条件 |
|---|---|
| 离线、未配对、目标歧义 | `list_instances` 复核项目和原目标。仅在授权下配对。未确定目标时停止，不按显示名切换。 |
| 握手中、工具刷新中 | 对同一目标用 `session_prepare(waitMs=…)` 有界等待，核对工具和实际角色。旧常驻服务只报告已公开能力。 |
| `role_limited`、`server_denied`、`unsupported` | 核对允许的子集、请求角色、实际角色、服务端模组和许可，区分身份受限、世界拒绝和缺少适配器。 |
| `target_changed`、菜单、暂停 | 停止旧动作，重新选择原实例，重读世界、维度、代次和权限。暂停时需获准恢复。目标匹配后按新版本重新申请任务。 |
| 结果不明、部分生效 | 核对原动作回执与真实终态，确定已完成范围。仅对已确认未执行且可安全继续的剩余操作使用新动作。 |

## 回执与清理

- 每次按契约预存项目内唯一 `actionId`。断线用原 ID 查 `get_action_receipt`，核对原动作 `status`。已确认的脚本启动可从回执 `state_after.scriptId` 恢复，在原任务仍有效时 `script_status` 续查。批次中断先核整批与已返回的分步 ID，核实已生效范围。缺回执或 `UNKNOWN` 禁止重放。
- 先取证。分别核对请求是否接受、动作是否完成、目标是否达成，以新鲜状态验证结果。停止脚本和录像、关闭临时菜单、释放机位和临时角色，按授权处理编辑撤销和临时资源。后台任务 `task_stop`，独占输入 `release_control`，已结束的租约不重复释放。分别核实 `released`、`inputReleased`、`taskStop` 和 `serverCancellation`。后台未持有输入时 `inputReleased=null` 可标为不适用。缺少应有的确认则单列待核实。
- 复用记录可填 `版本与加载器 | 前置环境 | 必要能力与字段 | 操作 | 预期 | 实际回读 | 证据来源 | 恢复与清理 | 未覆盖`。效率比较需同版本、同权限、同初始条件。分别统计决策轮次、并行数、直接调用、内部批次、探索、重复、失败分类、人工介入和验收覆盖。区分环境等待、游戏推进、执行与恢复耗时。令牌用量、图片开销或时间不可测时写明缺口。去掉临时身份和私密信息。
