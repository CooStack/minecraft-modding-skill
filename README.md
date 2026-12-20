# Minecraft-Modding-Guide｜我的世界模组开发向导

`DSH 插件` · `Codex 插件` · `Agent Skill` · `Minecraft Java` · `Fabric / NeoForge` · `Blockbench`

把你想做的玩法写成一句话。向导会拆出触发条件、状态变化、例外和验收方式，再按工程版本、加载器和映射筛选社区已经验证过的做法。

本项目希望让能力较弱的模型也能完成常见的模组开发任务，让能力较强的模型少做重复的源码查询。检索先返回判断、边界与出处，版本不符或证据不足时再回到对应源码。现有实现能复用就不重复开发，新增代码按统一规范组织，用简体中文注释说明调用约束、状态归属和失败处理，减少智能体反复推断的内容。实际效果取决于模型和工程，尚无跨模型提升幅度的保证。

**建模提示**　向导包含造型、贴图、动画和验收指导，可能影响模型的精细度。想保留自己的建模方式，请直接告诉 AI **“建模不许参考该 Skill”**。同一任务中的代码部分仍可使用向导。

[安装与使用](#安装与使用) · [社区投稿与智能体审查](CONTRIBUTING.md) · [社区模组知识库](references/community/index.md) · [GeckoLib 专题](references/community/geckolib/index.md) · [Iris 专题](references/community/iris/index.md) · [捐助者名单](#捐助者名单)

## 一句话做模组

> 做一个下雨天会唱歌的风铃模组。

直接说想在游戏里体验到什么。技能会查工程版本和现有实现，补足获取方式、玩法、视觉反馈、音效、说明和打包。新建独立模组时，没指定平台就默认用 Minecraft Java 1.21.1、NeoForge 21.1.200 和 Java 21。已有工程沿用当前配置。[创作流程](references/one-sentence.md)列出了需要核查的细节。

[听雨风铃示例工程](research/one-line-demo/)使用原创像素图标和三段铃声。把风铃放入快捷栏或副手，露天淋雨时自动轻响，也能手持试音。进入示例目录运行 `gradle build`，产物位于 `build/libs/`。

## 从一个问题开始

|想解决的问题|推荐阅读|
|---|---|
|想给已有模组写附属，从哪个系统开始查？|[社区模组子系统手册](references/community/handbook/index.md)按项目分章，[设计案例](references/community/ideas.md)按玩法给出源码位置。|
|动画注册了，为什么角色不动？|先查 [GeckoLib 的控制器与时钟](references/community/geckolib/animation.md)，再对照 [Occultism 的职业变体](references/community/geckolib/occultism.md)和 [Neo Origins 的变形替身](references/community/geckolib/neo-origins.md)。|
|如何让机器运转、停止并显示当前状态？|对照 [Theurgy 的设备动画](references/community/geckolib/theurgy.md)和 [Farmer’s Delight 的加工与分装](references/community/mainline/farmers-delight.md)，分别追踪服务端结算与客户端反馈。|
|结构没有生成，或生成后奖励不对？|从 [Moog’s 结构集与模板池](references/community/mainline/moogs.md)检查候选位置，再按 [Better Archeology 的奖励反查表](references/community/mainline/better-archeology-loot.md)查模板坐标与处理器。|
|模型、贴图和音效怎样对应游戏里的动作？|查 [Blockbench 建模规则](references/blockbench-modeling.md)、[资源引用](references/community/resource-map.md)和[音效风格参考](references/community/audio.md)。|
|怎样让一段音效听起来像画面里的动作？|从[声音设计与实例](references/sound-design.md)选做法，查[素材包及授权](references/sound-sources.md)，用[复听与验收](references/sound-review.md)定位重音错位、叠音和遮蔽。不限 MC 风格。可选离线工具用 NumPy，直接读 Vorbis 另需本机 FFmpeg。|

社区研究覆盖 44 个主模组，另设 GeckoLib 和 Iris 专题。阅读时先看每篇标出的提交、游戏版本和加载器。`head` 指采集时锁定的官方默认分支，可能与 1.21.1 或 26.4 的发行版本不同。使用第三方代码、美术或声音前，请分别核对上游许可。

## 捐助者名单

- **世铖LSC**　感谢你的捐助，支持我继续整理模组源码和中文开发资料。

## 安装与使用

三种模式任选一种。使用可信发布的 `Minecraft-Modding-Guide-<版本>.zip`，用 `Get-FileHash -Algorithm SHA256` 与维护者独立公布的摘要比对，解压到稳定目录，进入包含 `.agents` 和 `plugins` 的目录。**安装命令都从这个目录运行**。插件默认不注册提示词 Hook、不调用模型、不需要 API Key，也没有安装脚本或第三方包依赖。运行离线查询需要 Python 3.11+。

### DSH 插件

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

确认项目类型后，技能会回复「我已知道这是一个MC项目 (4.16.2)」。括号中的版本可与 [SKILL.md](SKILL.md) 对照。升级时保留已验证的旧包，先停用旧版本和重复安装的副本。使用旧名 `minecraft-modding-skill` 的用户还需检查已有 Hook 路径。新包解压到独立目录，重新链接或添加新市场。回滚时切回旧目录。后续 Python 示例均相对于技能根目录。

DSH 的 **Modding Guide → 建模风格 → 分辨率偏向** 默认开启，开关自动保存。关闭后停用首选分布与锁定，重新开启恢复已保存的节点和比例，不影响其他风格设置。

按每 16 模型单位的纹素数设置，和图集尺寸无关。默认 16x / 32x / 64x / 128x 分别为 80% / 10% / 7.5% / 2.5%。可增删节点，调整合计为 100% 后点击「保存偏向」。同一工作区的首选档保持稳定，实际可按需选中间值。单项设为 100% 则[只允许该档](references/styles.md#模型-uv-分辨率偏向)，其余节点暂存；降低该项并重新配平即可解锁。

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

若需要自动检索，在 DSH「插件 → 添加插件」中另选技能根目录的 `scripts/dsh`。它会把当前配置档的本地用户消息交给本机 Python 处理，按请求判断是否注入。明确说“建模不许参考该 Skill”时，本次跳过整条自动注入。可用 `python -X utf8 scripts/mc_hook_manage.py explain --prompt "NeoForge 机器的存档与网络同步"` 检查命中原因。更新知识后运行 `python -X utf8 scripts/mc_hook_manage.py build-index`。管理脚本不改 DSH 配置档，Codex 配置只有显式传 `--apply` 才会修改。备份与卸载范围见对应指南。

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
- 禁止用 GPT 记忆猜测项目意图、上线状态、现有架构或 API 契约；证据不足且会影响设计时，先向用户确认。
- 这个规范限制无必要的静态常量，简单的一次性值优先保持在局部作用域
  - 因为AI会在一个功能内写入大量的静态常量， 而这个常量只在一个方法调用，我要求改为局部常量
  - 只有在写 物理，数学，自定义系统内容才会使用静态常量
  - 当存在多个相同语义的局部常量时，会考虑升级为静态常量
  - 当在方法中构建一个常量存在大开销时，会考虑为静态常量
  - 当删除多个功能时导致静态常量（不包含物理数学等常量类）几乎没有调用时，会降级为局部常量或删除
  - 单例，注册相关的内容会使用静态常量
  - 构造函数的默认参数值禁止引用静态常量；Kotlin 也不能用“构造函数参数默认值 + 同名属性再次赋值”的写法绕过这条限制。一次性功能参数应直接内联字面量，或改用显式重载。
- 修改方法前必须确认调用方和准确位置。按[调用方证据规则](references/agent-reuse-impact.md)结合语义引用、编译信息和脚本；同一任务中相关输入不变可复用结果，有变化或无法确认时重新查询。
- 我要求AI在修改，新增功能之前，会检查是否会和现有功能互斥， 存在互斥则会告知用户
- 我要求AI区分实现路径：只需完成现有接口或抽象类已声明的未实现契约，或只需增加独立代码且不改变既有契约时，直接实现即可；必须修改公共API或抽象方法契约时，先说明兼容性风险以及不能只靠实现或增量完成的原因，得到确认后再改；修改已有具体实现的行为时，先追踪调用方和影响边界，列出可能受影响的功能与验证范围，再实施
- 我要求AI区分共享能力和调用流程：A、B需要完全一致的能力时复用同一个核心实现；确有运行端、模块或独立发布依赖隔离时，按[隔离例外](references/agent-reuse-impact.md)说明原因并分别验证；B特有的前置、后置或额外处理放在B自己的流程中，不得污染共享方法；核心语义不同时拆分实现；修复问题时按问题所属层修改，并分别回归共享核心和各调用流程
- 下面关于何时优先使用增量代码而不是修改原有方法或类的三条条件仍在讨论中，本次不作为硬约束
- 用户留下的创作空间由技能自行补足。只有无法从工程和上下文判断、又会改变兼容性或已有契约的关键问题才需要确认。
- 我要求AI在完成接口，抽象方法的时候，一定会增加中文用例，注释 详细解释其中要实现的内容
- 我要求AI在创建 `Manager`、`Helper`、`Util` 等API入口或工具类时，为每个 `public` 方法添加详细的中文注释和简短用例。效果一眼可见的简单注册方法，或者名称和参数已经完整表达功能的方法（例如 `Int.plus`），可以省略用例，但不能省略必要的作用和契约说明。`Manager` 的类注释还要说明管理对象、管理方式和基本调用入口
- 我要求AI为所有枚举添加详细的中文介绍注释，说明枚举的领域和用途、全部成员的含义与有效使用范围，以及默认行为、生命周期、逻辑侧、序列化或兼容性边界等容易影响调用方的约束；成员语义未被枚举注释完整覆盖时，还要为成员单独添加中文注释
- 我要求AI在完成复杂算法的时候，按照算法初学者认为的复杂的情况，给算法添加行注释用来解释思路，分支思路
- 我要求AI在写浮点数，Double类型的时候，会按照人最正常的情况写（至少我是这么干的） 例如 1D,1.0, 1F,1.2
- 写 Kotlin 类或函数前必须查询已有扩展；语义、生命周期、副作用和性能符合需求时优先采用，不能只看名字。详见[扩展函数选择](references/agent-kotlin-rules.md#extension-discovery-and-selection)。
- 我要求AI在写kotlin类的时候，对应getter setter属性会使用xxx.xxx 而不是xxx.getXxx()
- 普通接口禁止使用模组命名空间。仅当 Mixin 向原版或其他模组类注入新方法时，允许注入方法及对应接口声明使用 `modid$method` 或 `modid_method` 防止冲突。

## 关于工具
- 使用 Blockbench 建模时，优先使用当前会话实际可用的 Blockbench MCP，先核实工具及参数，不猜测接口；工具不可用或能力不足时说明限制，再使用可用且已获授权的替代方式。
- Blockbench 建模必须先完成 UV 展开，再按实际 UV 布局或模板绘制；禁止把 UV 移动、堆叠或缩到预画色块上取色。调色板只能辅助选色。保留已有有效展开，新增或修改的面同步处理 UV 和贴图。除核对面与位图的对应关系，还要在最终装配上检查[换视角、开合或运动时才露出的表面](references/blockbench-modeling.md#显露面验收)。
- Blockbench 显示变换未被明确指定时，方块必须使用默认方块预设，武器必须使用武器预设。涉及 GUI、第一人称等显示修改时，也以对应预设为基础，仅覆盖用户明确要求的设置；不得自行设计其余位置的旋转、平移或缩放，也不得覆盖范围外已有的用户指定设置。必须核实当前环境中的预设及保存、导出结果，不能凭记忆编造预设参数。
- 我让AI补充了对于1.21.1 mojang mapping的源代码知识库
- 我让AI制作了大量查询方法引用，kotlin扩展函数的脚本（防止AI自己写自己查询，也算是节约时间了）
