# 项目资产管理

工程资产先查再改。用户在 DSH 用 `/mc-assets 关键词`、`/mc-assets locate 资产名`、`/mc-assets status`、`/mc-assets history 资产名`、`/mc-assets dependencies 资产名`。智能体使用 `asset_manager({action, args, project?})`；`project` 是工作区内子工程相对目录，省略用当前工程。`list`、`search` 接受 `query`、`type`、`tag`、`namespace`、`status`、`limit`、`offset`；支持中文、英文、别名、文件路径与资源 ID。`inspect` 返回完整映射、验收依据和占用。重名时按返回的路径核对后再选 ID，不能猜第一个。工作单和资产均可从查询找回。

## 目录与接入

- 默认 `<工程>/mod-assets`。新源用 `filename` 按类型放入 `icons`、`textures`、`models`、`animations`、`gui`、`sounds`、`vfx`、`references`、`projects`、`evidence` 或 `deliveries`，按需建目录；已有文件用 `source` 或 `files` 原位引用，不另复制。逻辑路径均相对项目、用 `/`。游戏资源保留实际模块、源集、加载器、命名空间和后缀；运行目录只允许 `export`。正式版以 `published`、版本和摘要为准；`draft` 尚未发布，`registered` 只确认已有文件，尚未验收。
- 项目已有约定时在 `.mod-assets.json` 写映射，例如 `{"project":"tea","library":"mod-assets","categories":{"icon":"美术/图标","illustration":"设定集"}}`。跨项目共用库需用户配置 `library`、唯一项目名和指向同一目录的 `MC_ASSET_LIBRARY`，外挂文件用 `@library/相对路径`。不要直接切换已接入工程的库根、把库放入游戏资源或让两个工程共享同一项目键。外部库和原生导出还须在宿主、原工具授权范围内。
- `<库>/Temp/<工作单>/` 放选定的工作稿、草图和 `scratch` 过程文件。`.guide` 管理索引、恢复镜像、发布日志与按摘要压缩的版本正文。工程、原工具内部、运行目录、验收台账各保持自己的职责；不把整个资产库列入打包源集。不要编辑索引、搬动工作副本或用备份文件代替可编辑原件。
- 旧项目先 `scan`，只读查询不建库。核对 `added/moves/changed/missing/conflicts`。多个必须一起发布的文件先用同一条 `create` 加 `register:true` 原位登记，再重扫。`repair {plan}` 按当前扫描摘要登记剩余单件、修复可确认的同角色唯一移动和主索引；可附 `paths` 限定新增件。歧义或缺失保留现场。外改采纳须用户 `/mc-assets repair adopt=true`，采纳后仍待验。两份索引都不可读时 `scan` 仍列出原件；从可信备份恢复元数据后再核对，不能清空重建冒充新项目。整理迁移须先列出映射、冲突、影响、恢复方案并获授权。本工具不批量搬迁。

## 从查找至发布

按[统一审查](delivery-review.md)在首次改动前 `init`，同一验收任务始终使用指定的工程外 `--state`。DSH 从当前工作区和任务读取身份，不接收自行填写的用户权限、台账或评委清单。未加载 Host 时，在技能根使用下面的命令，动作与参数复用同一实现；`--args -` 从标准输入读取 **args 对象**。CLI 身份用 `--session` 和 `--agent` 记来源，勿把凭证放入报告或工程。无接管的独立流程需要自行初始化外部台账并传 `--state`。

```powershell
python -X utf8 scripts/asset_manager.py scan --root "$project"
python -X utf8 scripts/asset_manager.py search --root "$project" --query '茶印'
python -X utf8 scripts/asset_manager.py checkout --root "$project" --state "$review" --asset '茶印'
python -X utf8 scripts/mc_review.py status --state "$review"
```

1. `search / locate / inspect`。已有同一资产直接签出；确认确实缺少才 `create`。示例只示参数，正式路径按项目替换：

   ```json
   {"action":"create","args":{"name":"茶印","nameEn":"Tea seal","aliases":["印记"],"tags":["茶具"],"type":"icon","resourceId":"tea:seal","filename":"seal.pixel.json","exports":["src/main/resources/assets/tea/textures/item/seal.png"]}}
   ```

   `files:[{"role":"source","path":"..."}]` 可列任意数量的 `source`、`native`、`export`、`preview`、`evidence`。`dependencies` 填实际依赖的资产名或 ID；支持从资源文件识别部分引用。登记不改变原格式、编辑器版本或授权。`rename {asset,name}` 保留旧名和 ID。`archive` / `restore` 只改变归档状态，不删原件。
2. `checkout {asset}`，或 `checkout {assets:[...],paths:[...]}` 一次取得必须同时发布的资产组。`paths` 可只提取本次有改动的逻辑文件。单件签出时可用 `addFiles:[{role,path}]` 预留新输出，或用 `dependencies:[...]` 指定完整的新显式依赖，均在同版提交后生效。返回 `work`、`token`、`resumeKey`、基准版本、`files[].copy`、`scratch`。同组一个持有者；其他任务只读正式版。用 [原生制作与回执](asset-native.md) 保留画板实时过程、Blockbench 托管、动画、声音与证据的原工作流。原生稿有未提交自动保存时按登记的正式版本引用，不使用工作路径当正式件。
3. 续期 `renew {work,token,ttl}`，秒数 1–86400，默认一小时。主代理 `delegate {work,token,agent,assets}`，子代理使用获委派的真实名字，在同一 `work` 内另行签出相应资产。各自保管凭证。无资产修改的代码任务可用 `track {title,paths}` 开单，写入前登记实际文件；主子追加路径用 `track {work,paths}`。宿主记录能核对的写入，脚本、生成器和运行环境另查实际差异。核准后用 `track {work,finish:true}` 登记非资产文件的同版已验变更；资产提交也会核对对应记录。只验未改的既有原件时用 `track {title}` 开单，`sync --file` 逐项明确文件，核验后 `track {work,assets,finish:true}` 回填同版结论，不改字节、不另起版本。
4. 过程产物放在 `scratch`，用 `scratch {work,token,path,kind}` 登记，路径相对此目录，`kind` 区分 `creation/evidence` 和可再生的 `preview/test/cache`。临时联调先 `plan {work:对方工作单}`，再 `link {work,token,otherWork,asset,plan}` 固定所用版本。正式提交前替换为已确认依赖、`unlink {work,token,asset}` 后重验。不能用临时依赖绕过发布顺序。
5. `status {work}` 看修改和持有者，`plan {work}` 逐文件核对基准、当前值、工作摘要和覆盖清单。使用正式逻辑路径给候选做[验收](delivery-review.md)，按需记录逐项证据。提交前 `gate --candidate` 不替代交付。需要覆盖时由用户 `/mc-assets authorize 工作单号` 浏览计划并确认；交互终端用 `authorize --work 单号 --args '{"plan":"当前摘要"}'` 核对并手动确认。摘要变化须重审。不要代替用户确认。
6. `commit {work,token,summary}` 复核租约、正式字节、候选、验收、依赖和权限并发布。源改动而某项无需更新导出时，必须核对原输出并在 `unchanged` 中按路径写明依据。失败先读 `status`，保留双方，不盲重放。提交成功后锁释放，`history {asset}` 查版本。回到原台账执行普通 `gate`，核对 `pending` 为空、`complete` 为真。工作单提交使用同文件系统的排他链接和恢复日志，需本地文件系统支持；其他程序读取运行目录前须等发布完成。

## 中断、接管和清理

- `release {work,token}` 不丢弃未提交修改。要暂停用 `park:true`。崩溃时先看 `status`，如有中断发布先不带单号 `recover`，再按 `recover {work,asset}` 接续已挂起或已过期的组。跨会话附 `resumeKey`，新持有者取新的工作路径和凭证。没有恢复凭证或需接管有效锁，由用户 `/mc-assets takeover 单号` 逐页核对后确认，先保护未提交稿，成功后原凭证失效，当前主代理再恢复。用户外改与基准冲突时先挂起并保留双方；用户核对扫描结果并确认采纳后，或他单已发布新版时，`recover` 加 `rebase:true` 取得最新正式副本，按 `priorDrafts` 手工比对合并，重新验收和授权。不会自动用旧稿覆盖新稿。
- `cleanup` 默认预览清单和 `usage`；分类、版本为逻辑字节，版本正文以 `objects` 的实际压缩字节计，未登记临时文件也计入工作单。用户 `configure {historyLimit,maxBytes,autoClean}` 调策略。默认最多额外保存五个普通旧版的压缩正文，已满先保留摘要，不自动删除历史；`pin {asset,version}` 显式保留可用正文。旧版可用 `checkout {asset,version}` 提取后作为新候选验收。原生托管工程按工具原历史恢复。`maxBytes:0` 表示不设上限；限额不足时不再提取或发布，不删除未完成稿来腾空间。
- 普通回收仅处理明确登记、摘要未变、无占用或引用的可再生产物及已确认有同版原件的工作副本。请求 `cleanup {apply:true,plan}` 前展示准确清单，重新核对影响。用户 `/mc-assets cleanup history=true` 可查看并确认回收符合策略的历史正文，记录仍保留。不得自动清理唯一可编辑原件、明确保留的版本、未核销证据、受引用文件、未完成创作或编辑器私有文件。不能确认归属时保留。
