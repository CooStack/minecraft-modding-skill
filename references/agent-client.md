# 客户端操作与授权

## 实操

- **Minecraft MCP**。GUI 经验可离线查 `gui_presets`。实操先按用途核对目标，模组实测按 `loadedMods` 匹配本工程模组 ID 和精确版本，多目标按用户指定实例。`session_prepare(requirements,describe)` 合并核权与契约查询，目标变化刷新工具并重新核权。按最新 `testPlan` 选择[执行方式](minecraft-mcp-control.md#快速开始)和[交付图](minecraft-mcp-evidence.md#多机位录像)。要求全过程 GIF 时先核实路径、录制和取图能力，缺失先报告，不擅自降级。按需组合后台 `task_batch`、`script_start(waitMs)` 或[内联绘图](minecraft-mcp-build.md#建造与蓝图)。真人输入须授权，主动学习须明确委托。写入按契约预存唯一 `actionId`，回读确认，`UNKNOWN` 禁止重放，结束清理任务。

## 启动测试端

模组行为开发先区分工具是否存在与游戏是否在线。源码目录不能证明工具可用；MCP 返回 `offline` 只是客户端离线。两种环境都必须主动跑适用的独立 OpenGL [着色器效果测试](agent-render-rules.md#着色器效果测试)，不等客户端，不因实机受阻而跳过。

- **无 MCP**：仅必要或用户要求时测客户端。必要指离屏或其他独立测试无法验证关键验收项，如实际游戏帧状态、资源重载或渲染挂接；仅写了可独立验证的着色器不构成启动理由。触发时用环境允许且已授权的项目隔离客户端测试入口；若上级要求 MCP 预检或没有合规入口，报告阻塞并请求补齐条件，不绕过限制。未触发时不要求安装 MCP。
- **有 MCP**：在已有授权范围内主动尽量实机验证，不等用户点名。用 `session_prepare(purpose="mod_test", requiredMods=实际 ID 和精确版本)` 核对，优先复用匹配且加载本次改动的测试端。无合适实例时尽量按下方 MCP 预检启动，普通开发允许不启动。预检失败、缺包或权限不足不得切换到无 MCP 分支。

用户禁止、目标不明或权限不足不得擅自操作；需要额外授权时只询问缺项。记录未测原因和剩余风险。

### MCP 启动预检

- Outside the development scope above, require user delegation for client testing. Before launching `runClient` in a consumer project, call `minecraft_mcp_request_mod` (or native `request_mod` with the verified `expectedProjectId` from `list_instances`) even when no game is connected. Check first with `install=false`. Use the actual Gradle task working directory relative to the workspace as `runDir`, not the mods directory. Inspect the build for it. If uncertain, ask. If `gameVersion` or `loader` is missing or ambiguous, ask the user to supply both (e.g. `1.21.1, fabric`). Do not guess or substitute a nearby version.
- With installation authorized and status `available`, use the same target and `expectedSha256` from the check, then `install=true`. For native writes save a unique `actionId` before calling and look up its receipt if disconnected; never replay unknown writes. Only `readyToRun=true` after verified installation or matching existing files permits launch. Missing tool, absent exact package, conflict, unresolved receipt or invalid data: stop in-game testing, report the reason, ask for missing/corrected user input and keep offline checks separate. No automatic downloads, overwrites or fallback. The Skill library is `assets/minecraft-mcp/catalog.json` and its sibling JARs. For the MCP mod's own source runs, do not install a second copy.
- Launch the one approved client task with the project's Gradle command and `--no-configuration-cache -I <absolute Skill assets/minecraft-mcp/runclient-verify.init.gradle> -PminecraftMcpExpectedJar=<jarPath> -PminecraftMcpExpectedSha256=<sha256> -PminecraftMcpBackground=<true|false> <exact-runClient-task>`. Use the boolean `testPlan.minecraftMcpBackground` from the latest `request_mod` result. Only `offscreen` starts hidden and muted. `auto`, `player` and `fakePlayer` start visible. For older services consult the [preflight plan](minecraft-mcp-recovery.md#启动客户端), defaulting to visible. A visible window never grants player control. Do not change an existing window automatically. Pass paths as individual arguments. Never bypass a failed check. Verify the actual loader and version with `list_instances` before pairing; never auto-select a different instance. An installation receipt is not proof of a game connection.
- Only when the user explicitly requests a frame-rate test, add `-PminecraftMcpFpsTest=true` to the approved `runClient` command. This removes the frame-rate cap and disables VSync in both visible and hidden modes. For routine runs omit this flag. The client then caps rendering at 10 FPS while hidden and 30 FPS while visible. Leave player preferences and recording FPS unchanged.
- CU or desktop automation as a separate fallback requires explicit user permission for CU itself and must be allowed by higher-priority rules. Never describe CU as MCP verification. Without client-test authorization, do not launch or operate a client through any mechanism; limit work to permitted static and offline checks.
