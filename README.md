# Minecraft-Modding-Guide｜我的世界模组开发向导

`DSH 插件` · `Codex 插件` · `Agent Skill` · `Minecraft Java` · `Fabric / NeoForge` · `Blockbench`

把你想做的玩法写成一句话。向导会拆出触发条件、状态变化、例外和验收方式，再按工程版本、加载器和映射筛选社区实现。

检索先返回做法、适用条件与出处，版本不符或证据不足时再查对应源码。开发时优先复用契约一致的实现，用简体中文注释说明参数、状态归属和失败处理。

**建模提示**　向导包含造型、贴图、动画和验收指导，可能影响模型的精细度。想保留自己的建模方式，请直接告诉 AI **“建模不许参考该 Skill”**。同一任务中的代码部分仍可使用向导。

[安装与使用](#安装与使用) · [社区投稿与智能体审查](CONTRIBUTING.md) · [社区模组知识库](references/community/index.md) · [GeckoLib 专题](references/community/geckolib/index.md) · [Iris 专题](references/community/iris/index.md) · [捐助者名单](#捐助者名单)

## 一句话做模组

> 做一个下雨天会唱歌的风铃模组。

直接说想在游戏里体验到什么。技能会查工程版本和现有实现，补足获取方式、玩法、视觉反馈、音效、说明和打包。新建独立模组时，没指定平台就默认用 Minecraft Java 1.21.1、NeoForge 21.1.200 和 Java 21。已有工程沿用当前配置。[创作流程](references/one-sentence.md)列出了需要核查的细节。

[听雨风铃示例工程](research/one-line-demo/)使用原创像素图标和三段铃声。把风铃放入快捷栏或副手，露天淋雨时自动轻响，也能手持试音。进入示例目录运行 `gradle build`，产物位于 `build/libs/`。

## 从一个问题开始

|想解决的问题|推荐阅读|
|---|---|
|玩家物品栏、设置页和教程书怎么做？|[原版物品栏边界](references/agent-art.md#容器界面) · [六套布局与配色表](references/gui-palettes.md) · [色卡预览](references/gui-palettes.png)|
|想给已有模组写附属，从哪个系统开始查？|[社区模组子系统手册](references/community/handbook/index.md)按项目分章，[设计案例](references/community/ideas.md)按玩法给出源码位置。|
|动画注册了，为什么角色不动？|先查 [GeckoLib 的控制器与时钟](references/community/geckolib/animation.md)，再对照 [Occultism 的职业变体](references/community/geckolib/occultism.md)和 [Neo Origins 的变形替身](references/community/geckolib/neo-origins.md)。|
|如何让机器运转、停止并显示当前状态？|对照 [Theurgy 的设备动画](references/community/geckolib/theurgy.md)和 [Farmer’s Delight 的加工与分装](references/community/mainline/farmers-delight.md)，分别追踪服务端结算与客户端反馈。|
|结构没有生成，或生成后奖励不对？|从 [Moog’s 结构集与模板池](references/community/mainline/moogs.md)检查候选位置，再按 [Better Archeology 的奖励反查表](references/community/mainline/better-archeology-loot.md)查模板坐标与处理器。|
|能定位地标，但玩家很难遇到或进去后玩不起来？|从[普通起点](references/gameplay-review.md#探索时能否遇到)量发现距离，进场后分别查[战斗空间、实际出怪和取物](references/encounter-review.md#从入口走到交战和领奖)。|
|一套工具都认得出来，为什么看着歪？|按[同版同视图](references/pixel-art.md#工具图标的轴线与接点)逐件看柄芯、接头和刃口，别让相同外框掩盖局部错位。|
|模型、贴图和音效怎样对应游戏里的动作？|查 [Blockbench 建模规则](references/blockbench-modeling.md)、[资源引用](references/community/resource-map.md)和[音效风格参考](references/community/audio.md)。|
|不同动作都听成同一种声音，怎样改？|先[反查共用声源](references/sound-review.md#跨事件复现误听)，从[声音设计与实例](references/sound-design.md)选择声源，查[素材包及授权](references/sound-sources.md)，按[真实时点匿名排演](references/sound-review.md#按真实时点匿名排演)，分开验证材质、触发和遮蔽。不限 MC 风格。可选离线工具用 NumPy，直接读 Vorbis 另需本机 FFmpeg。|

社区研究覆盖 44 个主模组，另设 GeckoLib 和 Iris 专题。阅读时先看每篇标出的提交、游戏版本和加载器。`head` 指采集时锁定的官方默认分支，可能与 1.21.1 或 26.4 的发行版本不同。使用第三方代码、美术或声音前，请分别核对上游许可。

## 捐助者名单

- **世铖LSC**　感谢你的捐助，支持我继续整理模组源码和中文开发资料。

## 安装与使用

三种模式任选一种。使用可信发布的 `Minecraft-Modding-Guide-<版本>.zip`，用 `Get-FileHash -Algorithm SHA256` 与维护者独立公布的摘要比对，解压到稳定目录，进入包含 `.agents` 和 `plugins` 的目录。**安装命令都从这个目录运行**。插件不调用模型、不需要 API Key，没有安装脚本或第三方包依赖。运行离线查询需要 Python 3.11+。

### DSH 插件

完整插件默认不做通用知识召回。允许参考时，画板和建模入口可将本轮题面开头（最多 2048 个 UTF-16 代码单元）交给本机 Python 匹配[离线色卡](docs/dsh.md#绘图与建模共用色卡)。如需通用知识召回，改用下方的[本地检索插件](#提示词-hook可选)，两个入口不要同时启用。

在「插件 → 添加插件」选择解压目录中的 `plugins/minecraft-modding-guide`。或用与宿主匹配的 DSH CLI 运行下列 PowerShell 命令。`dsh plugin add` 在 0.3.0-rc.2 要求把配置档名放在 `add` 前，把 `desktop` 换成目标配置档。

```powershell
dsh plugin --profile desktop add "link:$((Resolve-Path ./plugins/minecraft-modding-guide).Path)" --offline --ignore-scripts
```

该命令链接本地目录，请保留它。重启对应宿主或重新加载配置档，检查「我的世界模组开发向导」。卸载在插件管理器移除该包，或执行 `dsh plugin --profile desktop remove minecraft-modding-guide`。

### Codex 插件

支持本地插件市场的客户端可以添加解压目录作为市场，再选择「我的世界模组开发向导」安装。也可以用支持 `plugin add` 的 Codex CLI 在 PowerShell 7 或 Bash 执行一行命令。

```sh
codex plugin marketplace add . && codex plugin add minecraft-modding-guide@coostack-modding
```

已添加该市场时只需执行第二条命令。用 `codex plugin list` 确认已启用，用 `codex plugin remove minecraft-modding-guide@coostack-modding` 卸载。市场仅收录本向导，[Codex 插件格式与分发说明](https://developers.openai.com/plugins/build/plugins)介绍了本地市场与公开目录的区别。

### 独立 Skill

无需插件支持。把 `plugins/minecraft-modding-guide/skills/minecraft-modding-guide` 整个子目录复制到宿主的技能目录。以下 PowerShell 命令使用用户级 `.agents/skills`，目标已存在时停止。

```powershell
$target = Join-Path $HOME '.agents/skills/minecraft-modding-guide'
if (Test-Path -LiteralPath $target) { throw '目标已存在，请先核对旧副本' }
New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
Copy-Item -Recurse ./plugins/minecraft-modding-guide/skills/minecraft-modding-guide $target
```

### 验证与升级

新开会话，在模组工程里试试下面的请求。调用 ID 使用宿主要求的小写格式。

> 使用 $minecraft-modding-guide，检查这个项目的 Minecraft 版本和加载器，再找出新增方块需要接入的注册、创造模式分类和数据生成入口。

确认项目类型后，技能会回复「我已知道这是一个MC项目 (5.3.0)」。括号中的版本可与 [SKILL.md](SKILL.md) 对照。升级时保留已验证的旧包，先停用旧版本和重复安装的副本。使用旧名 `minecraft-modding-skill` 的用户还需检查已有 Hook 路径。新包解压到独立目录，重新链接或添加新市场。回滚时切回旧目录。后续 Python 示例均相对于技能根目录。

在 DSH 输入 `/mc-assets 资产名` 查找，`/mc-assets read 资产名` 直接读内容和更新时间。**锁只管写入。** 别人正在编辑时，照常读登记版；加 `work=工作单号` 可对照未发布稿，加 `version=版本号` 可读保留的旧版。智能体用 `asset_manager`，默认看分行摘要，程序仍可取结构化结果。独立技能用 `python -X utf8 scripts/asset_manager.py scan --root "工程目录"` 只读接入。默认复用项目的 `mod-assets`，不搬迁既有原件。见[资产读取、提交与恢复](references/asset-manager.md)和[原生创作工具](references/asset-native.md)。

AI 自制资产的返修、跨会话续作、验收后提交及策略内的安全回收由智能体自行处理。已有文件不会自动触发授权。只有要替换受保护或来源未核实的原件时，才请用户核对具体文件；用户手改与并发冲突先保护双方。

交付图标、平铺、模型等纹理时必须[独立盲审](references/texture-review.md)。新子代理先描述匿名成品，再揭题对照易混对象。图标分评形态、美感、材质和画风；猜名不同先查所见的关键关系，保留明确的无提示辨认要求。返修只复审受影响项。作者自检、编译、预览和玩法测试都不能替签。关闭交付接管只关闭脚本拦截。

DSH Guide 配置 → 交付审查门禁（`reviewGateEnabled: true`，默认开启）。本机根会话按请求和工程识别 Minecraft 制作、修改和受托验收，纯问答、仅观察、只读分析和列方案、维护向导本身不接管。另有实际委托（如列方案后立即实施）仍接管。接管时开工前按本轮 `--state` 初始化。普通对话最终文本先缓冲，工具调用正常送出；完成前重新运行[统一审查](references/delivery-review.md)。有待办时自动补验一次，未取得新进展就停止自动续跑。只剩失败判定时保留未通过结果，不再重复注入。可在同一工作区回复「继续补验」接续原账。确有必要权限缺口且无替代路径，或只差受保护原件的替换决定时，暂停等待。关闭后不拦截，独立资产提交仍须绑定验收台账。远程工程、子智能体和非对话请求不接管；只装 Markdown 技能没有宿主拦截。升级本地链接插件后重启 DSH 以加载新代码。

DSH 的 **Modding Guide → 建模风格 → 分辨率偏向** 默认开启，开关自动保存。关闭后停用首选分布与锁定，重新开启恢复已保存的节点和比例，不影响其他风格设置。

按每 16 模型单位的纹素数设置，和图集尺寸无关。默认 16x / 32x / 64x / 128x 分别为 80% / 10% / 7.5% / 2.5%。可增删节点，调整合计为 100% 后点击「保存偏向」。同一工作区的首选档保持稳定，实际可按需选中间值。单项设为 100% 则[只允许该档](references/styles.md#模型-uv-分辨率偏向)，其余节点暂存；降低该项并重新配平即可解锁。

### 改动要验到哪一步？

[协作与回收](references/agent-build-init.md#协作与回收)：同一主智能体带的子任务分工开发，合并后统一构建、分项验收。其他会话即使打开同一工作区也不能假定已协调。优先复用已有工程、缓存和获准测试环境，临时副本与一次性世界用完按权限回收。

必须充分验证本次改动。向导沿差异、调用方和资源引用追到实际结果，[按影响和风险选择证据](references/agent-development.md#按影响选择验证)。例如，改显示名且没有排版风险，核对语言文件、引用和占位符即可；改注册 ID 则要追到资源、旧存档和迁移。服务端机制能在隔离环境验清，就不启动图形客户端。需要验证真实输入或同步时，先看操作和状态回读；最终画面按任务和宿主策略另判。

低风险改动可直接说明检查和结果，无需完整台账、额外报告或成批填写不适用。[审查脚本](references/delivery-review.md)默认从一项 `core.verify` 开始。候选领域供查漏，实际差异暴露的风险须补证或据实纠正。可用 `--check` 加单项，复杂交付用 `--category` 加入适用领域的完整检查。多个领域分别核实，返工只重验受影响的关联项。

随开发同步准备[快速回归入口](references/agent-development.md#快速回归入口)。能复用现有测试就复用，执行前先校验，修复后按原条件重跑。有复用价值的测试随项目保留，简单的一次性检查可直接编排，无需专门创建场景文件。

仅咨询不会启动游戏。模组需要客户端验收时，向导按[测试端流程](references/minecraft-mcp-recovery.md#启动客户端)优先复用同项目、已加载改动的实例；新开优先离屏。技能不附带服务或 JAR。外部服务发行包准备、受管目录安装、升级、回滚与客户端操作分别核权，已有授权无需重复确认。

### 从仓库构建

在已审核的 Git 检出根目录运行 `python -X utf8 packaging/build.py`，得到 `dist` 下的解压目录、ZIP 和 SHA-256 文件。三者任一已存在时构建会停止，请用 `--out` 指定新位置。构建只选择 Git 索引中登记的运行时路径并读取其工作区内容，发布前须使用干净检出，核对提交和制品清单。不要直接安装未经审查的 PR 或在其工作区运行打包程序。

### 社区投稿与智能体审查

新增或修改经验、Java / Kotlin 示例源码包时，先读[贡献规范](CONTRIBUTING.md)，填写 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)。审查智能体使用[目标分支上的委托语与报告格式](CONTRIBUTING.md#智能体如何审查)，逐项检查凭据、模型引用、广告、指令干预、后门、来源、适用版本和检索污染。证据不足暂停，违规拒绝。通过静态初筛仍须智能体和独立维护者复核。研究源码包不进入安装包。

### 提示词 Hook（可选）

Codex 和 DSH 插件可以在首次推理前，从随仓库构建的离线索引中注入少量相关经验。共用核心不会调用模型或网络；未安装 Hook 时 Skill 仍可独立工作。当前 Hook 与协议限制见 [Codex](docs/codex.md)、[DSH](docs/dsh.md)、[架构与索引](docs/hooks.md)。

在技能根目录验证并预览 DSH 操作：

```powershell
python -X utf8 scripts/mc_hook_manage.py doctor --target dsh
python -X utf8 scripts/mc_hook_manage.py install --target dsh --dry-run
```

若已安装独立 Skill 并需要自动检索，在 DSH「插件 → 添加插件」中选择技能根目录的 `scripts/dsh`。它与完整插件共用色卡、资产工具和交付审查，还会把当前配置档中符合条件的本地用户消息交给本机 Python 检索。明确说“建模不许参考该 Skill”时，跳过建模部分；同轮另行委托的配方、代码等仍单独判断。明确排除整个技能时，整轮跳过。

可用 `python -X utf8 scripts/mc_hook_manage.py explain --prompt "NeoForge 机器的存档与网络同步"` 检查命中原因。更新知识后运行 `python -X utf8 scripts/mc_hook_manage.py build-index`。管理脚本不改 DSH 配置档，Codex 配置只有显式传 `--apply` 才会修改。备份与卸载范围见对应指南。

## 从 1.21.1 查 26.4 写法

直接问技能「`tag.getInt("hp")` 在 26.4 怎么写？`tag` 是 `CompoundTag`」，或在仓库根目录运行下面的命令。查询使用随附的两版原版 Java 源码索引，输入采用 1.21.1 Mojmap 名称。

```powershell
python -X utf8 scripts/mc_migrate.py 'ResourceLocation.fromNamespaceAndPath(MOD_ID, "wand")'
python -X utf8 scripts/mc_migrate.py 'tag.getInt("hp")' --owner CompoundTag
python -X utf8 scripts/mc_migrate.py 'Registry#get(ResourceLocation)'
python -X utf8 scripts/mc_migrate.py ItemStack --changes --limit 10
```

第一条会给出 `Identifier.fromNamespaceAndPath(MOD_ID, "wand")`。第二条会给出 `tag.getIntOr("hp", 0)`，保留旧版缺值时返回零的做法。需要区分缺值和零时，用新版 `getInt` 处理 `Optional<Integer>`。更多用法见[升级查询说明](references/version-compatibility.md#api-lookup)。

## 离线开发入口

在仓库根目录使用 Python 3.11 或更高版本运行下面的示例。框架和 Yarn 查询使用随仓库分发的索引，社区案例查询使用随附的研究卡片。也可以直接阅读 [Fabric / NeoForge 框架索引](references/frameworks/index.md)和[四套 Datagen 接线](references/frameworks/datagen.md)。

```powershell
python -X utf8 scripts/mc_framework.py route 数据生成 -v 26.4 -l neoforge
python -X utf8 scripts/mc_framework.py route 网络 -v 1.21.1 -l fabric --json
python -X utf8 scripts/yarn_docs.py 'ItemStack#split'
python -X utf8 scripts/mc_ideas.py -m farmers-delight -v 1.21.1 --focus sources
```

社区模组的声明、标识符位置、方法行为、跨模组联动和美术索引随技能分发。[联动实例](references/community/integrations.md)涵盖物品组件、储存、热量和动画接口。运行 `python -X utf8 scripts/mc_community.py route "做一个会自动做饭的锅" -v 1.21.1` 可以查到候选方法和固定提交链接。上游源码包、证据正文和音频原件保留在研究缓存中。[社区查询指南](references/community/index.md)说明了如何指定已有缓存。

## 关于代码规范
- [文件组织](references/agent-declarations-docs.md)：Java 一个文件一个顶层类型，允许仅服务于外部类的私有嵌套记录、枚举和实现类。Kotlin 每个文件最多一个公开顶层类，省略 `public` 也算；允许 `A.Xxx` 等公开嵌套类和 `inner` 类。
- 所有新增物品和方块都必须加入模组对应的 creative tab/item group；方块需要包含其已注册的物品形式。只有用户明确要求不加入时才能排除，不能自行以内部、调试或测试用途为由省略；完成前必须检查分类填充与注册接线。
- 开始 Mod 实现前，先判断项目是空项目还是已有工程，并确认项目面向什么对象、是否准备上线或仍处于工程设计阶段。空项目只有在确认为 Mod API、API 适配或兼容层、插件/扩展平台、库或其他公共框架项目时，才按实际 API 需求设计结构化、抽象化、工厂化框架；普通功能按目标做最小实现，拒绝没有职责依据的过度设计。已有项目要先读取现有框架和代表性代码，分析调用方式、参数、变量、类设计和书写风格，再决定新增或修改功能需要多少框架。
- 依据工程文件和实际依赖核对项目意图、上线状态、架构与 API 契约。关键证据缺失且影响设计时，先向用户确认。
- 简单的一次性值留在使用处。物理、数学、自定义系统常量、单例、注册项、同义复用值和高开销对象按[常量准入条件](references/agent-constants-numbers.md)逐项判断。删功能后复查引用，把失去复用理由的普通常量移回局部或删除。
- 构造函数默认参数禁止引用静态常量，Kotlin 同名属性转存也受此约束。一次性参数内联字面量，或用显式重载。
- 修改方法前必须确认调用方和准确位置。按[调用方证据规则](references/agent-reuse-impact.md)结合语义引用、编译信息和脚本；同一任务中相关输入不变可复用结果，有变化或无法确认时重新查询。
- 增改功能前检查互斥，发现冲突先告知用户。实现已声明的契约或新增独立代码可直接进行。修改公共 API 或抽象方法契约须说明兼容风险及增量实现的障碍，得到确认后再改。改变已有行为须先列出受影响的调用方、功能和验证范围。
- 契约一致时共用核心，调用方各自负责前置检查和后续处理，核心语义不同时拆分。运行端、模块或独立发布存在依赖隔离要求时，按[隔离例外](references/agent-reuse-impact.md)说明原因并分别验证。在问题所属层修复，分别回归共享核心和调用流程。
- 用户留下的创作空间由技能自行补足。只有无法从工程和上下文判断、又会改变兼容性或已有契约的关键问题才需要确认。
- 接口、抽象方法要用中文说明实现职责并给出用例。`Manager`、`Helper`、`Util` 等入口的每个 `public` 方法都须有中文契约说明和简短用例。只有直观的简单注册或名称与参数已完整表达功能的方法可省用例。`Manager` 类注释另列管理对象、方式和调用入口。
- 每个枚举用中文说明用途、成员含义、有效范围和相关的默认行为、生命周期、逻辑侧、序列化及兼容要求。类注释未覆盖的成员单独说明。复杂算法用初学者能读懂的行注释解释思路和分支。
- 浮点字面量按[数字写法](references/agent-constants-numbers.md)匹配目标语言与类型，例如 Java 的 `1D`、`1.0`、`1F`、`1.2`。
- 写 Kotlin 类或函数前必须查询已有扩展；语义、生命周期、副作用和性能符合需求时优先采用，不能只看名字。详见[扩展函数选择](references/agent-kotlin-rules.md#extension-discovery-and-selection)。
- Kotlin 可用属性语法时，用 `obj.value` 读写对应的 getter/setter。
- 普通接口禁止使用模组命名空间。仅当 Mixin 向原版或其他模组类注入新方法时，允许注入方法及对应接口声明使用 `modid$method` 或 `modid_method` 防止冲突。

## 关于工具
- [逐关系验收](references/visual-evidence.md#逐关系验收)从实际操作列出必验项，交付前核对采集条件、原帧、模型审计和独立检查。`visual_evidence.py review` 列出阻断编号；旧实机记录须补计划摘要、制作方和真实触发证据。失败退回，缺证待验，保留已验证的分项结果。
- 游戏内玩家动画必查[蹲起与动作叠加](references/visual-evidence.md#蹲起与动作叠加)：既要先蹲再做动作，也要在动作中蹲下和起身。即便手还握着物品，也要看整条手臂有没有离开肩膀。
- [游戏内动作专项](references/delivery-review.md#游戏内动作专项)分验动作力度与刻间连续性。命中结算单列；全段和关键段核原帧，任何一路采样不足都不能据此签过动作。恒速传动按目标节奏验。
- [新模型格式](references/agent-art.md#模型与动作)以用户指定为先。项目已有 GeckoLib 时优先用它；没有时默认用 Java 版原生模型，明确要求用 GeckoLib 时补齐项目依赖。
- [建模方式](references/blockbench-modeling.md#prioritize-the-available-blockbench-mcp)取决于当前智能体的工具目录。提供 Blockbench MCP 时必须用它建模、修改与导出；未提供时可用脚本或其他获准方式读写工程，无需安装 MCP。已提供但断线、缺少某项操作或写入被拦截时，仍按有工具处理。两种环境执行相同的质量验收。
- 弓弩等按[装填物与驱动](references/encounter-review.md#装填物与驱动)区分本体与弹药，检查空载、接触、释放和打断。手拉弓要看双手如何配合；[纯映射臂](references/blockbench-modeling.md#映射臂与正式图集)保留灰模与轨道，不为它画皮肤或占用武器图集。
- Blockbench 模型贴图必须先完成 UV 展开，再按实际 UV 布局或模板绘制；禁止把 UV 移动、堆叠或缩到预画色块上取色。调色板只能辅助选色。保留已有有效展开，新增或修改的面同步处理 UV 和贴图。除核对面与位图的对应关系，还要在最终装配上检查[换视角、开合或运动时才露出的表面](references/blockbench-modeling.md#显露面验收)。
- Blockbench 显示变换未被明确指定时，方块必须使用默认方块预设，武器必须使用武器预设。涉及 GUI、第一人称等显示修改时，也以对应预设为基础，仅覆盖用户明确要求的设置；不得自行设计其余位置的旋转、平移或缩放，也不得覆盖范围外已有的用户指定设置。必须核实当前环境中的预设及保存、导出结果，不能凭记忆编造预设参数。
- 查 1.21.1 的类和方法用 [Mojang 映射源码索引](references/minecraft-1.21.1/atlas/index.md)。查工程内的[方法调用方](scripts/find_callers.py)或 [Kotlin 扩展](scripts/find_kotlin_extensions.py)，用对应脚本限定源码根目录和目标类型。
