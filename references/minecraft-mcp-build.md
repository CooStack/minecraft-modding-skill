# 建筑与协作模板

## 建造与蓝图

**入口**　Java 1.21.1 Fabric。按需预检 `world.survey`、`world.draw`、`fake_player.build`、`world.blueprint` 和取证能力。小编辑直接 `edit_preview(origin,ops)` → 核对完整预览 → `edit_run(planId)`，不生成临时文件。禁止模型逐块决策、外部循环逐点调用或重发整批。

**勘察**　后台任务用 `edit_query(x,y,z,survey={width,height,depth})` 从最小角向正方向扫描，体积最多 8192。`survey.heights[dz][dx]` 是范围内最高非空气格的绝对 Y。看 `materialIds` 对照 `materials`，`-1` 为空列，`-2` 为未加载。先确认范围、设施和允许替换的边界。

**自由组合**　`origin` 是世界原点对象 `{x,y,z}`，`ops` 中各项以 `op` 指明操作，坐标 `[x,y,z]` 相对原点。按序读取前面已画的内容或已有世界。只选需要的操作，选区名称限本次预览。绘图不支持方块实体。

| 意图 | 操作与边界 |
|---|---|
| 局部绘制 | `set(at,state)` 或 `fill(from,to,state)`。`hollow=true` 只画外壳。 |
| 地形调整 | `brush` 可单独用。给 `path`、`radius` 和 `mode`，选择 `raise`、`lower`、`level` 或 `smooth`。`mask` 只能缩小允许的天然地层范围。 |
| 山体或起伏地形 | `brush(mode="relief",base,path,radius)` 沿折线抬高到山脊相对标高，多笔取较高者。`base`、`path` 的 Y 和 `bands[].minY` 均相对 origin。需要有支撑的天然地表，可按高度递增配置 `bands:[{minY,surface}]`。 |
| 三维洞穴与回填 | `brush(mode="volume",path,radius,state)` 用单点做椭球或沿三维路径扫掠。`verticalRadius` 默认与水平半径相同。挖空用 `state="air"`，回填空气要显式 `mask:["air"]`。可选 `seed` 和 `roughness`。保护边界可能阻断通道，验收用洞内机位和空气回读。 |
| 一次换多组材料 | `replace(from,to,map)` 中 `map` 为旧状态到新状态的映射。完整状态优先于方块 ID，每格只查一次，可对调，不级联。单组也可用 `match` 和 `state`。 |
| 复用已有结构或相似组件 | `select(name,from,to,pivot?)` 可直接选世界结构。用 `copy`、`move` 的 `source` 和目标 `at`，或 `rotate` 原地顺时针旋转。副本可命名，默认跳过空气。 |
| 同族修订或局部变体 | `apply_patch(source,changes)` 默认 `scope="all"` 改同族，`one` 只改指定实例。每项 `at` 相对原型枢轴，填 `state`，可用 `expect` 核对原状态。独立选区不会自动归为同族。 |

**施工**　`capability_search(query="笔刷")` 等按当前授权给出片段，`method` 查完整契约，日常使用不需要翻 MCP 源码。内联 `ops` 省略 `budget` 自动预览所有页（最多 128 项、196608 个不同读写坐标），显式指定时未扫描完再保持同一 `origin` 和 `ops` 续页。天然材质掩码无法识别同材质建筑，先勘察边界。核对 `bounds`、材料、保护项、`previewComplete=true` 和 `canStart=true`。仅预览到此为止。获准施工才提交本任务 `planId`。已有大型蓝图用 `edit_blueprint_import_file` 传相对 MCP 项目根的 JSON 路径，可固定 `expectedSha256`，文件变化重做预览。旧端仅用实际支持的预览、`edit_start`、`edit_apply` 与分页 `edit_readback`。

- 普通施工省略 `actorId`，核对 `executor="editor"`。未结束用 `edit_run_status(waitMs=…)`，控制用 `edit_run_control`。
- 要求假玩家亲手放置时，`edit_run` 传本任务 `actorId`，核对 `executor="actor_goal"`、`goalState`、`actorPlacements`、`actorConsumed` 与 `actorSkipped`。服务端自动行走并右键放置，禁止降级为编辑器。仅在已加载区向空气格放置有可点击支撑的普通无状态完整方块。生存需可达平地。新版创造模式有飞行权限时可沿空旷通道换高度，按层施工，不会穿墙。先勘察支撑层、邻接格和通道。稳定沙面可用，侧面短草可保留，目标格有草仍需另行获准清理。生存先查[材料](minecraft-mcp-actors.md#初始化物品)，失败按占位、邻接、支撑、库存或可达性定位。

**成功判据**　核验终态 `completed`、`applied` 和 `checkedCount` 均覆盖计划总数、冲突为空、`verified=true`。分页时检查连续偏移、无重复坐标及每页 `chunkVerified`。预览、施工完成、状态验收和视觉效果分开报告。先看 `differenceCounts`、少量 `samples` 和 `semanticRules`，仅对疑点查 `reportPath` 指向的本地明细。

| 比较方式 | 可据此判断的范围 |
|---|---|
| `strict` | 默认完整解析状态和方块实体数据。原文 `rawMatch` 差异可能来自默认属性、排序或规范化。 |
| `semantic` | 限本次声明的动态规则，记录严格不符数。未声明的变化仍需检查。 |
| `specified_properties` | 仅方块及显式属性，另查未指定属性和方块实体数据。 |
| `block_type` | 仅方块类型。朝向、属性及数据需另行验收。 |

**恢复与清理**　同一后台任务只能开工一份计划。追加修改另开任务，保留旧任务到验收结束。排队查看原计划。冲突、超时或部分失败先记录已写范围、剩余量和最后动作，未知结果按[回执规则](minecraft-mcp-recovery.md#回执与清理)核对。取消只会停止后续操作。需要撤销时在原任务结束前按授权分批 `edit_undo`，检查冲突并重读原状态。`task_stop` 会清除该任务编辑历史。保留成品时先完成验收，释放临时区块、机位和任务，避免覆盖其他玩家的新修改。

## 多角色协作

**适用与能力**　Java 1.21.1 Fabric 有双角色和多路录制实机记录。多个独立智能体的调度、跨会话共享和模组同步仍需分别验证。预检各执行者实际权限、任务归属、角色能力及资源冲突。只有实际公开协作接口时才采用子任务路径。

**最短路径与判据**　同一后台任务的多个假玩家分别保存 `actorId`，区分职责、背包和目标。分工调度可用 `task_create_dependent`、`task_start`、`task_acquire_resource` 和 `task_set_phase`，依赖步骤用 `task_wait_phase` 有界等待。先完成前一阶段的世界回读，再发布阶段。独立任务分别持有各自的授权，限当前范围共享任务可见性，禁止传递令牌。以参与者各自的状态、交接数量、同一世界中的最终结果和时序验收。真实多人同步另需不同客户端的观察证据。

**恢复与清理**　资源申请失败、阶段超时或目标变化时暂停相关依赖，检查 `task_status` 和真实世界状态。只释放本任务资源，子任务按结果 `task_complete` 或 `task_cancel`，活跃游戏任务用 `task_stop`。核实其他任务仍可独立工作。
