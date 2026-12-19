# 画面与性能证据

## 多机位录像

审查特效穿帮按[多机位要求](vfx-review.md#实机与逐项验收)布置机位。验证流畅性时 `camera_record_start` 显式传 `fps`，优先 60，按[连续运动](visual-evidence.md#连续运动)核实每路关键段实际至少 24 FPS。查原始归档，不能用 GIF 播放速度、每游戏刻一帧或多路帧数之和推断。多路抢占渲染时间时改为同条件分别录制。交付格式不降低内部验收要求。

**交付图**　先读 `testPlan.deliveryImages`。`auto` 按验收需要选择，`images` 只交付少量关键截图，`none` 仅用文字交付，必要时仍可内部取图验收。`gif` 要求用独立机位沿路径记录全过程。改动前先确认 `camera.record`、`camera_path_start` 和 `read_media_preview(format=gif)` 可用，缺少能力先报告，不擅自改成截图或文字。首帧就绪后再启动路径和目标动作，录至结果稳定。归档后凭 `mediaId` 读取 GIF，核对抽帧后各阶段是否可见，缺失时说明缺口，不把片段当作全过程。

**适用与能力**　Java 1.21.1 Fabric 同任务双机位、独立菜单和最近帧对照有实测。预检 `camera.capture`、`camera.record`、`read_archived_frames`，另按目的查路径、跟随或菜单适配。跨版本核实当前公开的图像参数。

**假玩家眼位**　1.21.1 Fabric 已实测。预检 `fake_player.view`。建独立机位后 `camera_rig_follow` 传 `cameraId`、`targetEntityId=player.entityId`、`targetUUID=player.playerUUID` 和 `perspective="eyes"`。核对 `tracking`、`followTargetUUID` 与试拍视线。眼位不带偏移、HUD 或手部，不支持远程快照。丢失跟踪先重查实体身份，勿切换真人视角。

**最短路径与判据**

1. 同一后台任务按用途分别 `camera_rig_create`，以不同 `cameraId` 区分。先 `camera_capture(source="world",cameraId=…)` 试拍，核对真实主体、视野、地形完整度和遮挡。区块接收、渲染完成及服务器加载分开检查。支持时设 `maxWidth`、`maxHeight` 或 `crop`，需要原图才用 `saveOriginal=true`，按 `originalMediaId` 取第 0 帧。
2. 每路 `camera_record_start` 确认首帧就绪，保存各自录制标识。按需要 `camera_rig_follow` 或 `camera_path_start`，路径至少两个递增关键帧且首帧 `tick=0`。覆盖目标动作前、中、后，保留末帧时间。每路 `camera_record_stop` 后核对 `list_archived_media`。原生响应可见 `record_id`、`media_id`，后续参数名按 Schema 使用 `recordId`、`mediaId`。
3. `read_archived_frames` 先取少量关键帧，支持时用 `layout="contact_sheet"` 拼图。对照另一路用重叠采样时间内的单个基准帧和 `compareMediaId`。报告实际帧率、漏采、刻差、时间差和可见范围。共享客户端按顺序渲染，最近帧有时间偏差。核对同一目标、世界、维度、代次及渲染会话。独立菜单另查 `actor_menu_capture` 或 `actor_menu_record_start` 与 `actor_menu_record_stop`。主画面只能证明主画面内容。

**恢复与清理**　首帧失败先查机位、区块、可见层及适配器。无重叠、帧缺失或菜单无法绘制时标明证据缺口。按活动状态逐路停止路径与录制，核实归档可读，再 `camera_rig_release`，检查 `camera_rig_list` 和任务清理回执。

## 性能检查

**适用与能力**　Java 1.21.1 Fabric 可查 `get_renderer_state`。性能结论需本次同负载采样。服务端耗时、资源占用或其他渲染后端以可用诊断能力为准。

**帧率测试**　按[启动规则](minecraft-mcp-recovery.md#启动客户端)选择帧率参数。采样前核对窗口状态、实际帧率上限和 VSync。常规运行的限帧结果不能用于推断最高帧率，录像 `fps` 也不能代替渲染帧率。

**最短路径与判据**　固定客户端版本、模组、分辨率、画质、视距、帧率上限、视角、场景负载和窗口状态。预热后设定同长的空闲与目标动作窗口，在相同时间点记录 `fps` 和 `frameTimeMs`。独立记录开启截图与录像的开销。报告样本数、时间范围、典型值、峰值及重复结果，附场景变化或输入回执。瞬时样本只支持对应时刻，录像采样率仅描述采集过程。

**恢复与清理**　暂停、区块编译、窗口切换、限帧或负载不一致时分组重测。缺少服务端指标就保留该项未知。仅在发现具体渲染问题后查[渲染诊断](minecraft-smoke.md)。停止采集，恢复获准临时修改的设置并复核，释放录像、机位和任务。
