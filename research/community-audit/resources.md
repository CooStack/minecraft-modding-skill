# 社区资源索引独立审查

## 功能发现

**路径未漏收，但按类别找、按内容判断会漏。** 在 44 个主项目、63 个独立分片的 269,286 个非目录路径（含源码）上，ZIP 相对路径集合与 SQLite `files.path` 双向差集均为 0。这里只比较清单指定的源码快照和范围，不覆盖未提交或构建时生成的资源，也不证明发行包完整。

### 1. 已入库但分类失真

- 15 个项目的 192 个 `.png.mcmeta` 可解析为对象却没有顶层 `animation`，仍全部归为动画，占 3,146 条动画记录的 6.1%。Create 1.21.1 `src/main/resources/assets/create/textures/misc/package_blur.png.mcmeta:2` 只有纹理设置，第 3 行是 `blur`。`index_mods.py:60` 先按后缀判定，未验内容。
- AnvilCraft 1.21.1 和 26.4 各有一条 `models` 下的动画被归为模型。1.21.1 `src/main/resources/assets/anvilcraft/models/block/celestial_forging_anvil_ring_big_ani.json:3` 有 `animations`；库里已提取一段时长 4、循环、4 骨的动画，但 `kind=model`。`index_mods.py:62` 与 `mc_community.py:48` 的精确过滤组合使动画查询漏掉它。
- 未设专类不等于分类错误。按 `assets/<命名空间>/<目录>/` 匹配，归为 `other` 的有 items 1,654 条（7 项目）、particles 444（21）、shaders 276（20）、atlases 45（17）、lang 1,739（41）、sounds 8,969（32）。均是目录内文件数，不是独立效果或事件数。Create `src/main/resources/assets/create/particles/air.json:2` 的纹理列表不能用资源摘要查到。`index_mods.py:78` 兜底，`mc_community.py:46` 仍可按路径找。

### 2. 已分类但细节不足

按 `issue` 优先分桶，空串表示未生成摘要，`{}` 表示生成了空对象；其余摘要仅说明存在字段，不保证足够。单位为分片内路径，项目数跨版本去重。

|类别|项目|总数|有字段|空串且无异常|空对象|异常|
|---|---:|---:|---:|---:|---:|---:|
|texture|44|40,920|40,889|0|0|31|
|model|35|44,232|43,459|719|51|3|
|animation|30|3,146|2,418|1|726|1|
|state|33|11,301|10,420|0|880|1|
|recipe|33|49,466|49,293|156|16|1|
|tag|36|9,944|0|9,944|0|0|
|data|41|38,477|0|38,477|0|0|

- 动画空对象分成上述 192 条元数据与 Epic Fight 534 条 JSON，不能重复相加。后者例 `src/main/resources/assets/epicfight/animmodels/animations/biped/combat/axe_airslash.json:2` 为单数 `animation` 数组，第 5、6 行为时间和变换。`index_mods.py:95` 只处理单数对象，108 行另查复数；此例无解析错误，却无法判断轨道和时序。
- 880 条方块状态空摘要对应 26 个项目的 multipart 记录。Create `src/generated/resources/assets/create/blockstates/acacia_window_pane.json:2` 为 `multipart`，`index_mods.py:112` 仅数 `variants`。没有记录条件、模型引用和旋转。模型类含 64 个 OBJ（5 项目），如 Create `src/main/resources/assets/create/models/block/blaze_burner/blaze_cage.obj`，第 163 行的解析白名单不含 OBJ，也不处理 tag、data。117 个 bbmodel（7 项目）已分类，不应说全部不支持。
- `index_mods.py:85` 只给不超过 1,048,576 像素的图计算颜色统计；第 87 行主色只计完全不透明像素。第 100 行只数显式 UV 面，第 102 行只留前八个纹理映射，不能据此还原 UV 或判断完整依赖。`mc_community.py:42` 查的是证据表，`index_mods.py:147` 和 161 行只向其写代码、构建和 Mixin 文本。路径命中后可核 ZIP 原文，见 `mc_community.py:61`、71、73、75 行的范围、16 MiB、UTF-8 和每行 480 字符限制。

### 3. 解析异常与发布可见性

非代码异常共 37 条。`index_mods.py:169` 保存异常类型，不保留错误位置；`publish.py:37` 将 `assets` 限定为纹理异常，故只计 31，另 6 条 JSON 错误不在这个计数内。第 64 行覆盖表只列 `parse`（代码）而非资源异常。不得由异常推断游戏必定加载失败。

- PNG：Spectrum 28、Vampirism 2 条 `UnidentifiedImageError`，PneumaticCraft 1 条 `OSError`。其中 29 个无法识别的文件仍有 PNG 签名，Vampirism 另有一个空文件。二进制不虚构行号。例 `src/main/resources/assets/pneumaticcraft/textures/patchouli/electrostatic_compressor.png`。
- 对 ZIP 字节重新做严格 JSON 解码：Ender IO 1.21.1 `enderio/src/main/resources/assets/enderio/textures/block/smelter_front_active.png.mcmeta:10` 第 8 列数组尾逗号；Integrated Dynamics 非冲突 1.21.1 `src/main/resources/assets/integrateddynamics/blockstates/part_extradimensional_reader.json:10` 第 2 列及同根 `models/item/` 下 `crystalized_chorus_brick_stairs.json`、`crystalized_menril_block_stairs.json`、`crystalized_menril_brick_stairs.json` 均第 4 行第 1 列有额外数据。Spectrum 的 `raw/wip/recipes/fusion_shrine/spectral_shard.json` 为空，解析位置 1:1，是工作稿而非发行资源证据。

### 4. GeckoLib 与相似格式

在 `.java`、`.kt` 逐行去首尾空白，以 `import software.bernie.geckolib` 起始的文件每个只计一次。76 个文件分布于 Occultism 35、Theurgy 38、Epic Fight 3。前两者分别有 21/21、5/2 份几何/动画文件；Epic Fight 有导入不等于其自定义动画是 GeckoLib 格式。此法不检测全限定调用或传递依赖，不推断依赖版本。

Occultism 1.21.1 `src/main/java/com/klikli_dev/occultism/client/model/entity/AfritWildModel.java:29` 导入 `DefaultedGeoModel`，第 39 行返回 `entity`，第 44 行使用纹理资源。对照 `src/main/resources/assets/occultism/geo/entity/afrit.geo.json`，摘要为 15 骨、18 立方体、64×64 图集但仅 8 个骨名；同资源根 `animations/entity/afrit.animation.json` 有 idle、attack、walk，attack 的 loop 是字符串 `hold_on_last_frame`，不可强转布尔。文件同名只是定位线索，不替代对资源定位器、控制器和贴图实际绑定的验证。

在模型、动画及 assets 内可解析的 JSON 类文件中，1,341 份 `minecraft:geometry` 均归模型，1,247 份首个几何体超过 8 骨。1,082 份动画类有非空 `animations` 字典，672 份超过 6 段，均来自 Cobblemon。`index_mods.py:104` 只取首个几何体，第 106、111 行只取前 8 骨名和前 6 段样本；缺父子关系、pivot、逐面 UV、关键帧、插值及事件映射。Cobblemon `common/src/main/resources/assets/cobblemon/bedrock/npcs/animations/trainer_generic.animation.json:3` 共 10 段；同一 bedrock 根 `generic/posers/substitute.json:7` 也有复数键。该项目另有 626 条 `other` 含此字典，不能一概当独立动画片段文件。Spectrum `raw/models/kindling.geo.json:3` 亦为相似结构。**格式、素材位置和库导入应分开计量。**

## 复核口径与技能合规

`references/community/manifest.json` 共 70 行记录，保留 `id == project` 且 `status != 冲突`，排除两条 Refabricated 移植和两条冲突，保留待核和共用数据包，66 条记录按 `(sha, scope)` 去重为 63。核对 `research/community-cache/<sha>.sqlite` 的 `meta(sha,digest)` 与清单一致，未重新计算归档哈希。按 `research/community-mods-2026-12-13/publish.py:32` 使用 scope 前缀；按同目录 `index_mods.py:143` 去掉 ZIP 首层目录，忽略目录项，逐分片比较路径集合。不同提交同路径分别计；包括 raw、测试及生成目录，不按内容去重。查询脚本为 `scripts/mc_community.py`。以下只读查询逐片执行，参数为 scope 加 `%`；实例按路径查对应 ZIP，行号自 1 起。

```sql
SELECT kind, CASE WHEN issue<>'' THEN issue WHEN detail='' THEN '空串'
                  WHEN detail='{}' THEN '空对象' ELSE '有字段' END AS bucket,
       count(*) FROM files WHERE path LIKE ? GROUP BY kind,bucket;
```

以上是索引功能和证据边界，不是对主模组或技能的违规判定。仅作静态核查，未运行上游代码、构建或游戏；未修改运行时技能，未触发安装副本同步。清单的版本线索不是兼容性背书，资源可定位也不代表许可复制，例如清单第 23 行单列 Create 资源权利保留。
