# 音效素材来源索引

本索引为[声音创作](sound-design.md)与[验收](sound-review.md)提供游戏、影视和录音社区的候选来源与加工线索，音色按作品目标选择。除注明实际文件的条目外，只核对页面内容与许可。制作前再核对所用版本，声音质量按具体片段听评。

## 按缺口选能力

新制或换源先[联网取材、加工再听](sound-design.md#拿什么做)。下列网站与工具可替换，索引不能代替实际检索和试听。核对实际版本的输入输出、算力、许可、费用和外发范围，不凭资料页调用付费服务、上传声音或开放远程控制。

- **找质地**：按激励动作与受力物查找，分别记录仅参考和实际取样的部分，成品嵌入与原始分轨交接分开核权。没有合适素材才考虑自行合成，复听时同样检查非预期橡皮筋弹响。
- **剪辑与换源**：已有工作站可用原生工程、[REAPER 脚本](https://www.reaper.fm/sdk/reascript/reascript.php)或 [Pedalboard](https://github.com/spotify/pedalboard) 等处理分支。只需对照时直接导出同起点 WAV，交给[离线排演](sound-review.md#按真实时点匿名排演)，无需转换整个工程。
- **寻找误读**：可让能接收音频的评审者先自由描述。已有 [earshot](https://github.com/Leonxlnx/earshot) 等分析工具时，可用候选解释对比或时间定位找疑点，记录模型、选项和分歧。核对项目来源，不按同名包盲装。标签相似度不能替代听者对质感或好坏的判断。

## 按用途找素材

| 用途 | 可定位的素材包 | 可试的加工方向 |
|---|---|---|
| 界面、按键与反馈 | Kenney [Interface Sounds](https://opengameart.org/content/interface-sounds)，100 个独立 OGG，页面称已归一音量，含点击、吸附、窗口切换与确认声。另有 [Calculator Button Sounds](https://opengameart.org/content/calculator-button-sounds-8-keypad-sfx)，8 个按键、数字反馈、错误与清除声，WAV/OGG。 | 按动作区分按下、释放、悬停、成功和拒绝。尝试调整瞬态、音高与尾音，让高频点击在连续操作时不刺耳。计算器包从代码合成，适合用来比较不同合成波形和包络。 |
| 冲击、碰撞、脚步与材质 | 可查 Kenney [Impact Sounds](https://kenney.nl/assets/impact-sounds)。OpenGameArt [100 CC0 SFX #2](https://opengameart.org/content/100-cc0-sfx-2) 列有脚步、玻璃、金属与木材撞击、物件声，以及机器、工地、街道和水声循环。[Medieval Weapon Impacts](https://opengameart.org/content/medieval-sound-effects-weapon-impacts) 提供多种冷兵器碰撞命名例。 | 先分开瞬态、主体和空间尾音，再用材质、重量、距离和动作速度重组。脚步可按地面与步态做变体，冲击可保留轻重层级。武器包页面引用原作者许可声明且其旧站已不易访问，发布前应再核对该包的具体文件许可。 |
| 拟音、机械、液体与日常物件 | OpenGameArt [General Household Sound Effects](https://opengameart.org/content/general-household-sound-effects) 列有水沸腾、风扇、家电、鼠标、餐具等录音。Freesound [Logan’s CC0 Sounds: Early Work](https://freesound.org/people/loganzsound/packs/42375/) 是 45 段 Foley、现场录音和一般设计素材，页面列有敲金属、门、玻璃及生活声。 | 机械事件可拆成启动、稳定循环、负载变化和停止，循环需试听首尾接缝。拟音可尝试近远、干湿、软硬表面与不同录音视角的对照，再决定是否分层。 |
| 自然与环境氛围 | OpenGameArt [CC0 Background Ambience](https://opengameart.org/content/cc0-background-ambience) 是自然及其他环境声的集合页。[Nature Sounds Pack](https://opengameart.org/content/nature-sounds-pack) 是声音设计师发布的自然声包。BBC [Sound Effects Archive](https://sound-effects.bbcrewind.co.uk/) 可按类别搜索大量历史录音，包括自然、机器与环境声。 | 先比较声源距离、空间反射和环境底噪，再决定分层或循环。改变天气与距离时保留声源身份，并验收循环边界、过密频段和长时间聆听疲劳。BBC 可作为非商业研究与听感参考，商用需取得对应许可。 |
| 魔法、战斗与科幻界面 | OpenGameArt [150 Combat Sound Effects](https://opengameart.org/content/150-combat-sound-effects) 含魔法、近战、远程与爆炸，CC0，附许可清单。实际合辑混有 44.1 kHz 单/双声道和 48 kHz 双声道 WAV，混剪前逐文件核对，按真实采样率转换。[Dark Sci-Fi Audio Pack](https://opengameart.org/content/dark-sci-fi-audio-pack) 含氛围音乐及胜利、悬停、标题界面声，CC0。 | 按实际需要处理蓄能、释放、命中与消散，避免长声掩盖阶段差别。科幻提示声可区分系统状态和危险程度，长氛围与短 UI 声分别检查循环、余响和播放优先级。多作者合辑应保留包内许可清单及原作者信息。 |
| 影视预告式冲击与高设计感效果 | Pixabay 的 [DESCENT Trailer Hit](https://pixabay.com/sound-effects/descent-trailer-hit-organic-massive-trailer-sound-effect-405927/) 是可定位的预告片冲击例。Sonniss [#GameAudioGDC 音效档案](https://sonniss.com/gameaudiogdc/) 汇集游戏音效厂商的年度样本，覆盖游戏、影视和互动项目常见素材。 | 可研究低频主体、短促撞击、反向吸气和混响尾部如何形成不同尺度。先按画面动作和情绪选层，控制尾音与低频叠加，避免只靠更响来制造重量。 |

## 英文检索词

可用下列短语加目标材质、距离或情绪搜索素材站，找到候选后逐条核对许可。

| 要找的声音 | 可用检索词 |
|---|---|
| 界面 | `UI sound effects CC0 buttons switches clicks`、`calculator keypad SFX CC0` |
| 冲击与脚步 | `foley impact sound pack CC0 metal wood`、`footsteps surface sound effects CC0` |
| 拟音与机械 | `mechanical start stop loop field recording sound effects`、`door mechanism foley CC0` |
| 自然环境 | `nature ambience field recording CC0 rain wind water`、`loopable outdoor ambience sound effects` |
| 魔法与科幻 | `magic spell sound effects pack CC0`、`sci-fi ambient loop SFX CC0`、`sci-fi UI system sounds CC0` |
| 影视设计 | `cinematic trailer impact sound effect license commercial`、`whoosh riser hit sound design` |

## 许可与打包边界

- **优先看具体文件和当日条款。** Kenney [官方许可说明](https://kenney.nl/support)称其资源页资产为 CC0，可用于商业项目且无需署名。Interface Sounds 的 OpenGameArt 条目列明 100 个 OGG 和可选署名。Freesound 的上述特定包页面标为 CC0，但这不能推广为 Freesound 全站许可。OpenGameArt 的集合页也可能汇集多位作者，逐个打开具体条目检查许可、署名和额外说明。
- **CC0 与 CC BY 分开记账。** CC0 通常允许修改、商用和再分发且无需署名。Nature Sounds Pack 作者说明可分享、改编并希望署名，仍须核对正式许可字段。使用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 时必须按要求署名，保留作者、来源链接、许可链接及修改说明。
- **按实际发布用途核许可。** Pixabay 的[许可摘要](https://pixabay.com/service/license-summary/)允许免费使用、改编且通常不要求署名，但禁止按基本不变的独立内容出售或分发，最终以完整许可为准。ZapSplat [Standard License](https://www.zapsplat.com/license-type/standard-license/)允许嵌入游戏、影视等成品，免费账户需合理署名，并限制独立音频转交、音库分发和 AI 训练。模组中随动作使用的声音与单独供人取用的素材包，要分别按成品嵌入和素材再分发条款判断。技术上能从游戏包提取文件，本身不足以判定许可禁止。
- **Sonniss 条款按下载日定版。** [许可原文](https://sonniss.com/gdc-bundle-license/) Version 2.0 自 2026-08-27 起允许成品项目内同步商用与修改，但未获书面许可不得将原声或重设计后的声效作为声音素材、音库或资源包提供给他人，也不得用于开发、训练或增强 AI 技术。不将其录音收进技能或评测库。更早下载适用当日[历史条款](https://sonniss.com/gdc-bundle-license/previous-versions/)。记录下载日期和当时许可副本。
- **BBC RemArc 有商业限制。** BBC [许可原文入口](https://sound-effects.bbcrewind.co.uk/licensing)说明可用于个人、教育项目或另行取得许可。商用模组未取得商业授权前，只把它用作研究参考，不要打包原声。

对随模组分发的每个外部素材，记录素材包或单条目 URL、作者、许可版本与核查日期、是否修改、成品内文件位置及适用的嵌入或再分发条款。已明确获准的用途正常推进。发布形态确有歧义时，先看完整条款或换权利明确的来源，需要保留该来源时再向许可方确认。

## 本次核查边界

页面核查日期为 2026-12-21。核对了 Kenney 官方支持页、OpenGameArt 与 Freesound 的具体条目、BBC 官方档案及许可入口、Pixabay 许可摘要、ZapSplat 标准许可，以及 Sonniss 当前与历史许可页。网络页面会更新，下载前仍应保存具体条款和来源记录。本索引不替代逐文件权利审查或法律意见。
