# 社区项目资源图谱

93 个分片，351688 条记录，1932180 条引用，245172 条有候选，24448 条异常或未支持。

按项目和提交定位；同提交同范围只计一次。HEAD 指采集时的默认分支快照，目标版本按发布记录定位提交。索引保留测试、生成目录和工作稿；确认资源是否随包发布时查发行包，使用前另核文件许可。

从研究仓库根目录运行（运行时技能副本不含归档与附加索引）：

```text
python -X utf8 research/community-mods-2026-12-13/resource_links.py build
python -X utf8 research/community-mods-2026-12-13/resource_links.py find create --kind state --limit 5
python -X utf8 research/community-mods-2026-12-13/resource_links.py find occultism --feature clip --name attack --limit 5
python -X utf8 research/community-mods-2026-12-13/resource_links.py find occultism --path src/main/resources/assets/occultism/geo/entity/afrit.geo.json --pointer /minecraft:geometry/0/bones
```

可加 `--sha` 提交前缀、`--issues`、`--offset`。精确路径返回完整内容、引用与模型父链；`--pointer` 是内容内的 JSON Pointer。二进制仅保留路径、字节数、解析状态或图像统计。颜色计 RGBA，主色仅全不透明。OBJ 读 vt 与 f；Java 模型读 elements/faces，未声明 UV 不补造；几何读全部 minecraft:geometry；动画读 animations、animation 或 bbmodel 的 animators/keyframes，循环值、事件和插值不改写。

引用以 JSON 指针或代码行定位。父模型、模型及纹理按 assets 命名空间查找，缺省 minecraft；空目标表示本片未定位或仅标识符，# 变量需结合父链。命中多条路径时需另查资源包优先级。GeckoLib 只计显式导入源码；locator_candidate 按定位器字面量和路径给出候选，实际加载须核对资源返回值、控制器和注册调用。

`--feature` 选 `bone`（几何骨或动画目标）、`clip`、`track`、`keyframe`、`uv`，`--name` 精确匹配原名或时间。返回指针后用 `--path` 和 `--pointer` 取值。指针统计显式字段，实际帧数需按运行时展开规则计算。Epic Fight 的 time 与 transform 按数组下标对照。`epic_meta` 记录蒙版、拖尾等配置，单独列在轨道统计之外。`--issues` 包含未解析的 OGG、NBT 等及非游戏辅助文件；排查损坏资源时按文件类型复核解码错误。

静态绑定核例（Occultism `ed24ee03c4`，源码根 `src/main/java/com/klikli_dev/occultism/`）：`handlers/ClientSetupEventHandler.java:137` 将 AFRIT_WILD 注册给 AfritWildRenderer；`client/render/entity/AfritWildRenderer.java:34` 构造 AfritWildModel；`client/model/entity/AfritWildModel.java:34` 传入 afrit，39 行返回 entity，44 行调用 getTextureResource。`common/entity/spirit/AfritWildEntity.java:137,145,148` 注册控制器并选择 attack、walk、idle。与 `animations/entity/afrit.animation.json` 三段吻合；`geo/entity/afrit.geo.json` 和 `textures/entity/afrit.png` 是默认路径候选，仍须按该版本库的路径规则与资源包覆盖复核。

## Additional Enchanted Miner / QuarryPlus · `additional-enchanted-miner` · 26.4·声明线索

`3e335893c25fbbe7341a93672a9e208cee1460d4`，范围 `/`。645 路径，2236 引用行，其中 168 本片候选；24 解析异常或未支持。

`data` 236；`texture` 130；`advancement` 69；`recipe` 69；`model` 52；`other` 34；`items` 21；`state` 18；`lang` 9；`tag` 5；`atlases` 1；`build` 1

- parent 候选：`common/src/generated/resources/assets/quarryplus/models/block/chunk_marker.json` 的 `/parent` → `quarryplus:block/marker_post` → `common/src/generated/resources/assets/quarryplus/models/block/marker_post.json`
- model 候选：`common/src/generated/resources/assets/quarryplus/blockstates/adv_pump.json` 的 `/variants/working=false/model` → `quarryplus:block/adv_pump` → `common/src/generated/resources/assets/quarryplus/models/block/adv_pump.json`
- texture 候选：`common/src/generated/resources/assets/quarryplus/models/block/adv_pump.json` 的 `/textures/bottom` → `quarryplus:block/adv_pump_bottom` → `common/src/main/resources/assets/quarryplus/textures/block/adv_pump_bottom.png`
- state 入口：`common/src/generated/resources/assets/quarryplus/blockstates/solid_fuel_quarry.json`，`{"bytes":1348,"fields":1,"variants":12}`
- model 入口：`common/src/main/resources/assets/quarryplus/models/block/ref.json`，`{"bytes":3900,"fields":3,"elements":3,"index_uv":18,"uv":18}`
- recipe 入口：`fabric/src/generated/resources/data/quarryplus/recipe/filter_module.json`，`{"bytes":583,"fields":4}`
- tag 入口：`common/src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":137,"fields":1}`
- data 入口：`fabric/src/gameTest/resources/data/quarryplus/gametest/structure/empty.snbt`，`{"bytes":26251,"fields":26251}`

## Additional Enchanted Miner / QuarryPlus · `additional-enchanted-miner` · 1.21.1·声明线索

`5bd754d770e026e6863a45cbf9acbfa1cd26735f`，范围 `/`。419 路径，1396 引用行，其中 156 本片候选；23 解析异常或未支持。

`texture` 130；`advancement` 69；`recipe` 69；`model` 65；`other` 40；`state` 18；`data` 12；`lang` 9；`tag` 5；`atlases` 1；`build` 1

- parent 候选：`common/src/generated/resources/assets/quarryplus/models/block/chunk_marker.json` 的 `/parent` → `quarryplus:block/marker_post` → `common/src/generated/resources/assets/quarryplus/models/block/marker_post.json`
- model 候选：`common/src/generated/resources/assets/quarryplus/blockstates/adv_pump.json` 的 `/variants/working=false/model` → `quarryplus:block/adv_pump` → `common/src/generated/resources/assets/quarryplus/models/block/adv_pump.json`
- texture 候选：`common/src/generated/resources/assets/quarryplus/models/block/adv_pump.json` 的 `/textures/bottom` → `quarryplus:block/adv_pump_bottom` → `common/src/main/resources/assets/quarryplus/textures/block/adv_pump_bottom.png`
- state 入口：`common/src/generated/resources/assets/quarryplus/blockstates/solid_fuel_quarry.json`，`{"bytes":1348,"fields":1,"variants":12}`
- model 入口：`common/src/generated/resources/assets/quarryplus/models/block/waterlogged_marker_common.json`，`{"bytes":6149,"fields":2,"elements":5,"index_uv":30,"uv":30}`
- recipe 入口：`fabric/src/generated/resources/data/quarryplus/recipe/filter_module.json`，`{"bytes":869,"fields":5}`
- tag 入口：`common/src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":137,"fields":1}`
- data 入口：`common/src/generated/resources/data/quarryplus/loot_table/blocks/solid_fuel_quarry.json`，`{"bytes":491,"fields":4}`

## Additional Enchanted Miner / QuarryPlus · `additional-enchanted-miner` · HEAD·26.4

`76869f49fe88dd1cb49012d6819f6a35521e7336`，范围 `/`。653 路径，2244 引用行，其中 168 本片候选；28 解析异常或未支持。

`data` 238；`texture` 130；`advancement` 69；`recipe` 69；`model` 52；`other` 40；`items` 21；`state` 18；`lang` 9；`tag` 5；`atlases` 1；`build` 1

- parent 候选：`common/src/generated/resources/assets/quarryplus/models/block/chunk_marker.json` 的 `/parent` → `quarryplus:block/marker_post` → `common/src/generated/resources/assets/quarryplus/models/block/marker_post.json`
- model 候选：`common/src/generated/resources/assets/quarryplus/blockstates/adv_pump.json` 的 `/variants/working=false/model` → `quarryplus:block/adv_pump` → `common/src/generated/resources/assets/quarryplus/models/block/adv_pump.json`
- texture 候选：`common/src/generated/resources/assets/quarryplus/models/block/adv_pump.json` 的 `/textures/bottom` → `quarryplus:block/adv_pump_bottom` → `common/src/main/resources/assets/quarryplus/textures/block/adv_pump_bottom.png`
- state 入口：`common/src/generated/resources/assets/quarryplus/blockstates/solid_fuel_quarry.json`，`{"bytes":1348,"fields":1,"variants":12}`
- model 入口：`common/src/main/resources/assets/quarryplus/models/block/ref.json`，`{"bytes":3900,"fields":3,"elements":3,"index_uv":18,"uv":18}`
- recipe 入口：`fabric/src/generated/resources/data/quarryplus/recipe/filter_module.json`，`{"bytes":583,"fields":4}`
- tag 入口：`common/src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":137,"fields":1}`
- data 入口：`fabric/src/gameTest/resources/data/quarryplus/gametest/structure/empty.snbt`，`{"bytes":26251,"fields":26251}`

## Applied Energistics 2 / 应用能源 2 · `ae2` · HEAD·main

`79b485a26e273c5c30a031ba847dc4ffe626b811`，范围 `/`。3313 路径，12708 引用行，其中 2550 本片候选；36 解析异常或未支持。

`texture` 660；`recipe` 556；`model` 551；`advancement` 407；`other` 377；`items` 364；`data` 125；`state` 102；`tag` 85；`animation` 37；`lang` 35；`particles` 6；`texture_meta` 4；`sounds` 2；`atlases` 1；`build` 1

- parent 候选：`src/generated/resources/assets/ae2/models/block/controller_block_conflicted.json` 的 `/parent` → `ae2:block/controller_block_lights` → `src/main/resources/assets/ae2/models/block/controller_block_lights.json`
- model 候选：`src/generated/resources/assets/ae2/ae2/parts/cable_anchor.json` 的 `/model/model` → `ae2:part/cable_anchor` → `src/main/resources/assets/ae2/models/part/cable_anchor.json`
- texture 候选：`src/generated/resources/assets/ae2/models/block/cell_workbench.json` 的 `/textures/bottom` → `ae2:block/generics/bottom` → `src/main/resources/assets/ae2/textures/block/generics/bottom.png`
- state 入口：`src/generated/resources/assets/ae2/blockstates/me_chest.json`，`{"bytes":17609,"fields":1,"multipart":72}`
- model 入口：`src/main/resources/assets/ae2/models/item/color_applicator_colored.json`，`{"bytes":32040,"fields":6,"elements":45,"index_uv":220,"uv":220}`
- animation 入口：`src/main/resources/assets/ae2/textures/item/quantum_entangled_singularity.png.mcmeta`，`{"bytes":787,"fields":1,"frames":41}`
- particles 入口：`src/generated/resources/assets/ae2/particles/crafting.json`，`{"bytes":49,"fields":1}`
- recipe 入口：`src/generated/resources/data/ae2/recipe/shaped/not_so_mysterious_cube.json`，`{"bytes":404,"fields":4}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":2887,"fields":1}`
- data 入口：`src/generated/resources/data/ae2/loot_table/blocks/quartz_cluster.json`，`{"bytes":1095,"fields":3}`

## Applied Energistics 2 / 应用能源 2 · `ae2` · 1.21.1·声明线索

`ef54477d756dca07800904777b3b4b1f400f4bcb`，范围 `/`。3018 路径，11057 引用行，其中 2307 本片候选；30 解析异常或未支持。

`model` 685；`texture` 657；`recipe` 556；`advancement` 407；`other` 338；`data` 107；`state` 102；`tag` 79；`animation` 37；`lang` 35；`particles` 7；`texture_meta` 4；`sounds` 2；`atlases` 1；`build` 1

- parent 候选：`src/generated/resources/assets/ae2/models/item/16k_crafting_storage.json` 的 `/parent` → `ae2:block/crafting/16k_storage` → `src/generated/resources/assets/ae2/models/block/crafting/16k_storage.json`
- model 候选：`src/generated/resources/assets/ae2/blockstates/16k_crafting_storage.json` 的 `/variants/formed=false/model` → `ae2:block/crafting/16k_storage` → `src/generated/resources/assets/ae2/models/block/crafting/16k_storage.json`
- texture 候选：`src/generated/resources/assets/ae2/models/block/cell_workbench.json` 的 `/textures/bottom` → `ae2:block/generics/bottom` → `src/main/resources/assets/ae2/textures/block/generics/bottom.png`
- state 入口：`src/generated/resources/assets/ae2/blockstates/chest.json`，`{"bytes":14657,"fields":1,"multipart":72}`
- model 入口：`src/main/resources/assets/ae2/models/item/color_applicator_colored.json`，`{"bytes":32040,"fields":6,"elements":45,"index_uv":220,"uv":220}`
- animation 入口：`src/main/resources/assets/ae2/textures/item/quantum_entangled_singularity.png.mcmeta`，`{"bytes":787,"fields":1,"frames":41}`
- particles 入口：`src/main/resources/assets/ae2/particles/lightning_arc_fx.json`，`{"bytes":42,"fields":1}`
- recipe 入口：`src/generated/resources/data/ae2/recipe/shaped/not_so_mysterious_cube.json`，`{"bytes":558,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":2884,"fields":1}`
- data 入口：`src/generated/resources/data/ae2/loot_table/blocks/mysterious_cube.json`，`{"bytes":1914,"fields":3}`

## The Aether / 天境 · `aether` · 1.21.1·声明线索

`04875348b64822eb5c5dcd344cbc9dddfb39e06f`，范围 `/`。3616 路径，12023 引用行，其中 3191 本片候选；137 解析异常或未支持。

`texture` 965；`model` 819；`recipe` 373；`data` 367；`advancement` 343；`tag` 335；`state` 131；`other` 104；`lang` 80；`sounds` 74；`particles` 9；`texture_meta` 9；`atlases` 3；`animation` 2；`build` 1；`shaders` 1

- parent 候选：`src/generated/resources/assets/aether/models/item/aerogel.json` 的 `/parent` → `aether:block/aerogel` → `src/generated/resources/assets/aether/models/block/aerogel.json`
- model 候选：`src/generated/resources/assets/aether/blockstates/aerogel.json` 的 `/variants//model` → `aether:block/aerogel` → `src/generated/resources/assets/aether/models/block/aerogel.json`
- texture 候选：`src/generated/resources/assets/aether/models/block/aerogel.json` 的 `/textures/all` → `aether:block/construction/aerogel` → `src/main/resources/assets/aether/textures/block/construction/aerogel.png`
- state 入口：`src/main/resources/assets/aether/blockstates/aerogel_wall.json`，`{"bytes":10081,"fields":1,"multipart":39}`
- model 入口：`src/generated/resources/assets/aether/models/block/potted_berry_bush.json`，`{"bytes":6075,"fields":4,"elements":10,"index_uv":13,"uv":13}`
- animation 入口：`src/main/resources/assets/aether/textures/block/miscellaneous/aether_portal.png.mcmeta`，`{"bytes":49,"fields":1}`
- particles 入口：`src/main/resources/assets/aether/particles/aether_portal.json`，`{"bytes":249,"fields":1}`
- recipe 入口：`src/generated/resources/data/aether/recipe/swet_banner.json`，`{"bytes":1235,"fields":4}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":1458,"fields":1}`
- data 入口：`src/main/resources/data/aether/structure/gold_dungeon/island.nbt`，`{"bytes":101616,"fields":0}`

## The Aether / 天境 · `aether` · 1.21.1·声明线索

`0febf5a1e95c880372e1101f9fad28f0c185e898`，范围 `/`。3656 路径，12187 引用行，其中 3191 本片候选；138 解析异常或未支持。

`texture` 965；`model` 819；`recipe` 389；`data` 367；`advancement` 359；`tag` 341；`state` 131；`other` 106；`lang` 80；`sounds` 74；`particles` 9；`texture_meta` 9；`atlases` 3；`animation` 2；`build` 1；`shaders` 1

- parent 候选：`src/generated/resources/assets/aether/models/item/aerogel.json` 的 `/parent` → `aether:block/aerogel` → `src/generated/resources/assets/aether/models/block/aerogel.json`
- model 候选：`src/generated/resources/assets/aether/blockstates/aerogel.json` 的 `/variants//model` → `aether:block/aerogel` → `src/generated/resources/assets/aether/models/block/aerogel.json`
- texture 候选：`src/generated/resources/assets/aether/models/block/aerogel.json` 的 `/textures/all` → `aether:block/construction/aerogel` → `src/main/resources/assets/aether/textures/block/construction/aerogel.png`
- state 入口：`src/main/resources/assets/aether/blockstates/aerogel_wall.json`，`{"bytes":10081,"fields":1,"multipart":39}`
- model 入口：`src/generated/resources/assets/aether/models/block/potted_berry_bush.json`，`{"bytes":6075,"fields":4,"elements":10,"index_uv":13,"uv":13}`
- animation 入口：`src/main/resources/assets/aether/textures/block/miscellaneous/aether_portal.png.mcmeta`，`{"bytes":49,"fields":1}`
- particles 入口：`src/main/resources/assets/aether/particles/aether_portal.json`，`{"bytes":249,"fields":1}`
- recipe 入口：`src/generated/resources/data/aether/recipe/swet_banner.json`，`{"bytes":1235,"fields":4}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":1458,"fields":1}`
- data 入口：`src/main/resources/data/aether/structure/gold_dungeon/island.nbt`，`{"bytes":101616,"fields":0}`

## The Aether / 天境 · `aether` · HEAD·1.21.1-develop

`e07d30e16fbd0f09cc067b39594035e395dcf996`，范围 `/`。3618 路径，12027 引用行，其中 3191 本片候选；137 解析异常或未支持。

`texture` 965；`model` 819；`recipe` 373；`data` 367；`advancement` 343；`tag` 337；`state` 131；`other` 104；`lang` 80；`sounds` 74；`particles` 9；`texture_meta` 9；`atlases` 3；`animation` 2；`build` 1；`shaders` 1

- parent 候选：`src/generated/resources/assets/aether/models/item/aerogel.json` 的 `/parent` → `aether:block/aerogel` → `src/generated/resources/assets/aether/models/block/aerogel.json`
- model 候选：`src/generated/resources/assets/aether/blockstates/aerogel.json` 的 `/variants//model` → `aether:block/aerogel` → `src/generated/resources/assets/aether/models/block/aerogel.json`
- texture 候选：`src/generated/resources/assets/aether/models/block/aerogel.json` 的 `/textures/all` → `aether:block/construction/aerogel` → `src/main/resources/assets/aether/textures/block/construction/aerogel.png`
- state 入口：`src/main/resources/assets/aether/blockstates/aerogel_wall.json`，`{"bytes":10081,"fields":1,"multipart":39}`
- model 入口：`src/generated/resources/assets/aether/models/block/potted_berry_bush.json`，`{"bytes":6075,"fields":4,"elements":10,"index_uv":13,"uv":13}`
- animation 入口：`src/main/resources/assets/aether/textures/block/miscellaneous/aether_portal.png.mcmeta`，`{"bytes":49,"fields":1}`
- particles 入口：`src/main/resources/assets/aether/particles/aether_portal.json`，`{"bytes":249,"fields":1}`
- recipe 入口：`src/generated/resources/data/aether/recipe/swet_banner.json`，`{"bytes":1235,"fields":4}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":1458,"fields":1}`
- data 入口：`src/main/resources/data/aether/structure/gold_dungeon/island.nbt`，`{"bytes":101616,"fields":0}`

## AnvilCraft / 铁砧工艺 · `anvilcraft` · 26.4·声明线索

`32111936ddebf5cf24136c21834f408444af019f`，范围 `/`。9336 路径，80092 引用行，其中 8345 本片候选；52 解析异常或未支持。

`advancement` 1785；`recipe` 1749；`texture` 1479；`model` 1417；`data` 795；`items` 581；`other` 513；`tag` 454；`state` 419；`animation` 52；`shaders` 41；`lang` 15；`particles` 8；`bbmodel` 7；`sounds` 7；`build` 6；`texture_meta` 6；`atlases` 2

- parent 候选：`src/generated/resources/assets/anvilcraft/models/block/black_cement_cauldron.json` 的 `/parent` → `minecraft:block/template_cauldron_full` → `src/main/resources/resourcepacks/transparent_cauldron/assets/minecraft/models/block/template_cauldron_full.json`
- model 候选：`src/generated/resources/assets/anvilcraft/blockstates/advanced_comparator.json` 的 `/variants/attachment=down,facing=east,input=false,mode=hysteresis,powered=false/model` → `anvilcraft:block/hysteresis_comparator` → `src/main/resources/assets/anvilcraft/models/block/hysteresis_comparator.json`
- texture 候选：`src/generated/resources/assets/anvilcraft/models/block/berry_cream_block.json` 的 `/textures/all` → `anvilcraft:block/berry_cream_block` → `src/main/resources/assets/anvilcraft/textures/block/berry_cream_block.png`
- state 入口：`src/generated/resources/assets/anvilcraft/blockstates/advanced_comparator.json`，`{"bytes":32326,"fields":1,"variants":192}`
- model 入口：`src/main/resources/assets/anvilcraft/models/block/celestial_forging_anvil_assembly.json`，`{"bytes":263571,"fields":9,"elements":512,"index_uv":2588,"uv":2588}`
- animation 入口：`src/main/resources/assets/anvilcraft/models/block/celestial_forging_anvil_ring_big_ani.json`，`{"bytes":1224,"fields":2,"animations":1,"index_clip":1,"bones":4,"index_bone":4,"index_track":4,"index_keyframe":15}`
- bbmodel 入口：`src/main/resources/assets/anvilcraft/models/title/model.bbmodel`，`{"bytes":1005200,"fields":10,"elements":68,"index_uv":408,"uv":408}`
- particles 入口：`src/main/resources/assets/anvilcraft/particles/white_smoke.json`，`{"bytes":249,"fields":1}`
- recipe 入口：`src/generated/resources/data/anvilcraft/recipe/multiblock_conversion/large_laser.json`，`{"bytes":8509,"fields":3}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":13595,"fields":1}`
- data 入口：`src/main/resources/data/anvilcraft/stellar_tracks.json`，`{"bytes":160762,"fields":24}`

## AnvilCraft / 铁砧工艺 · `anvilcraft` · HEAD·releases/1.21/1.6

`664c3477fb12450da41bd2948b5a484cd5131b66`，范围 `/`。8909 路径，76594 引用行，其中 8057 本片候选；67 解析异常或未支持。

`model` 1771；`advancement` 1693；`recipe` 1652；`texture` 1464；`data` 768；`other` 530；`tag` 434；`state` 419；`shaders` 70；`animation` 52；`bbmodel` 16；`lang` 13；`texture_meta` 9；`particles` 7；`sounds` 7；`build` 4

- parent 候选：`src/generated/resources/assets/anvilcraft/models/block/black_cement_cauldron.json` 的 `/parent` → `minecraft:block/template_cauldron_full` → `src/main/resources/resourcepacks/transparent_cauldron/assets/minecraft/models/block/template_cauldron_full.json`
- model 候选：`src/generated/resources/assets/anvilcraft/blockstates/advanced_comparator.json` 的 `/variants/attachment=down,facing=east,input=false,mode=hysteresis,powered=false/model` → `anvilcraft:block/hysteresis_comparator` → `src/main/resources/assets/anvilcraft/models/block/hysteresis_comparator.json`
- texture 候选：`src/generated/resources/assets/anvilcraft/models/block/berry_cream_block.json` 的 `/textures/all` → `anvilcraft:block/berry_cream_block` → `src/main/resources/assets/anvilcraft/textures/block/berry_cream_block.png`
- state 入口：`src/generated/resources/assets/anvilcraft/blockstates/advanced_comparator.json`，`{"bytes":32422,"fields":1,"variants":192}`
- model 入口：`src/main/resources/assets/anvilcraft/models/block/celestial_forging_anvil_assembly.json`，`{"bytes":263013,"fields":9,"elements":512,"index_uv":2588,"uv":2588}`
- animation 入口：`src/main/resources/assets/anvilcraft/models/block/celestial_forging_anvil_ring_big_ani.json`，`{"bytes":1224,"fields":2,"animations":1,"index_clip":1,"bones":4,"index_bone":4,"index_track":4,"index_keyframe":15}`
- bbmodel 入口：`src/main/resources/assets/anvilcraft/models/title/model.bbmodel`，`{"bytes":1005200,"fields":10,"elements":68,"index_uv":408,"uv":408}`
- particles 入口：`src/generated/resources/assets/anvilcraft/particles/overseer_trail.json`，`{"bytes":238,"fields":1}`
- recipe 入口：`src/generated/resources/data/anvilcraft/recipe/multiblock_conversion/large_laser.json`，`{"bytes":8509,"fields":3}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":13612,"fields":1}`
- data 入口：`src/main/resources/data/anvilcraft/stellar_tracks.json`，`{"bytes":160762,"fields":24}`

## AnvilCraft / 铁砧工艺 · `anvilcraft` · 1.21.1·声明线索

`fec2f2000b826b5d53a68440addee3460994ba79`，范围 `/`。8905 路径，76593 引用行，其中 8057 本片候选；64 解析异常或未支持。

`model` 1771；`advancement` 1693；`recipe` 1652；`texture` 1464；`data` 767；`other` 528；`tag` 433；`state` 419；`shaders` 70；`animation` 52；`bbmodel` 16；`lang` 13；`texture_meta` 9；`particles` 7；`sounds` 7；`build` 4

- parent 候选：`src/generated/resources/assets/anvilcraft/models/block/black_cement_cauldron.json` 的 `/parent` → `minecraft:block/template_cauldron_full` → `src/main/resources/resourcepacks/transparent_cauldron/assets/minecraft/models/block/template_cauldron_full.json`
- model 候选：`src/generated/resources/assets/anvilcraft/blockstates/advanced_comparator.json` 的 `/variants/attachment=down,facing=east,input=false,mode=hysteresis,powered=false/model` → `anvilcraft:block/hysteresis_comparator` → `src/main/resources/assets/anvilcraft/models/block/hysteresis_comparator.json`
- texture 候选：`src/generated/resources/assets/anvilcraft/models/block/berry_cream_block.json` 的 `/textures/all` → `anvilcraft:block/berry_cream_block` → `src/main/resources/assets/anvilcraft/textures/block/berry_cream_block.png`
- state 入口：`src/generated/resources/assets/anvilcraft/blockstates/advanced_comparator.json`，`{"bytes":32422,"fields":1,"variants":192}`
- model 入口：`src/main/resources/assets/anvilcraft/models/block/celestial_forging_anvil_assembly.json`，`{"bytes":263013,"fields":9,"elements":512,"index_uv":2588,"uv":2588}`
- animation 入口：`src/main/resources/assets/anvilcraft/models/block/celestial_forging_anvil_ring_big_ani.json`，`{"bytes":1224,"fields":2,"animations":1,"index_clip":1,"bones":4,"index_bone":4,"index_track":4,"index_keyframe":15}`
- bbmodel 入口：`src/main/resources/assets/anvilcraft/models/title/model.bbmodel`，`{"bytes":1005200,"fields":10,"elements":68,"index_uv":408,"uv":408}`
- particles 入口：`src/generated/resources/assets/anvilcraft/particles/overseer_trail.json`，`{"bytes":238,"fields":1}`
- recipe 入口：`src/generated/resources/data/anvilcraft/recipe/multiblock_conversion/air.json`，`{"bytes":8509,"fields":3}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":13612,"fields":1}`
- data 入口：`src/main/resources/data/anvilcraft/stellar_tracks.json`，`{"bytes":160762,"fields":24}`

## Bending · `bending` · 1.21.1·声明线索

`37b3659288861b06871efbdfb023eab0e3f6546a`，范围 `/`。18 路径，7 引用行，其中 0 本片候选；7 解析异常或未支持。

`other` 17；`texture` 1


## Bending · `bending` · HEAD·master

`3bff037cfadfa79abec410cdb94beb13f9ae0d15`，范围 `/`。18 路径，8 引用行，其中 0 本片候选；7 解析异常或未支持。

`other` 17；`texture` 1


## Better Archeology / 更好的考古 · `better-archeology` · 1.21.1·声明线索

`11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1`，范围 `/`。703 路径，9923 引用行，其中 646 本片候选；60 解析异常或未支持。

`data` 232；`model` 183；`tag` 86；`texture` 67；`state` 48；`advancement` 32；`recipe` 29；`other` 12；`lang` 11；`sounds` 2；`animation` 1

- parent 候选：`common/src/main/resources/assets/betterarcheology/models/item/archeology_table.json` 的 `/parent` → `betterarcheology:block/archeology_table` → `common/src/main/resources/assets/betterarcheology/models/block/archeology_table.json`
- model 候选：`common/src/main/resources/assets/betterarcheology/blockstates/archeology_table.json` 的 `/variants//model` → `betterarcheology:block/archeology_table` → `common/src/main/resources/assets/betterarcheology/models/block/archeology_table.json`
- texture 候选：`common/src/main/resources/assets/betterarcheology/models/block/archeology_table.json` 的 `/textures/0` → `betterarcheology:block/archeology_table/archeology_table_front` → `common/src/main/resources/assets/betterarcheology/textures/block/archeology_table/archeology_table_front.png`
- state 入口：`common/src/main/resources/assets/betterarcheology/blockstates/cracked_mud_brick_stairs.json`，`{"bytes":6822,"fields":1,"variants":40}`
- model 入口：`common/src/main/resources/assets/betterarcheology/models/block/fossils/sheep_fossil_0.json`，`{"bytes":32844,"fields":8,"elements":52,"index_uv":312,"uv":312}`
- animation 入口：`common/src/main/resources/assets/betterarcheology/textures/block/radiance_totem.png.mcmeta`，`{"bytes":47,"fields":1}`
- recipe 入口：`common/src/main/generated/resources/data/betterarcheology/recipe/archeology_table.json`，`{"bytes":395,"fields":5}`
- tag 入口：`common/src/main/resources/data/betterarcheology/tags/worldgen/biome/collections/taigas.json`，`{"bytes":2604,"fields":2}`
- data 入口：`common/src/main/resources/data/betterarcheology/structure/temple_jungle.nbt`，`{"bytes":57590,"fields":0}`

## Better Archeology / 更好的考古 · `better-archeology` · HEAD·26.3.x

`f73d8d36a1f7cb21e05b3bb75addcafde5c78956`，范围 `/`。776 路径，10121 引用行，其中 695 本片候选；60 解析异常或未支持。

`data` 252；`model` 175；`tag` 90；`texture` 66；`items` 57；`state` 48；`advancement` 32；`recipe` 29；`lang` 12；`other` 12；`sounds` 2；`animation` 1

- parent 候选：`common/src/main/resources/assets/betterarcheology/models/item/archeology_table.json` 的 `/parent` → `betterarcheology:block/archeology_table` → `common/src/main/resources/assets/betterarcheology/models/block/archeology_table.json`
- model 候选：`common/src/main/generated/resources/assets/betterarcheology/blockstates/rotten_door.json` 的 `/variants/facing=east,half=lower,hinge=left,open=false/model` → `betterarcheology:block/rotten_door_bottom_left` → `common/src/main/generated/resources/assets/betterarcheology/models/block/rotten_door_bottom_left.json`
- texture 候选：`common/src/main/generated/resources/assets/betterarcheology/models/block/rotten_door_bottom_left.json` 的 `/textures/bottom` → `betterarcheology:block/rotten_door_bottom` → `common/src/main/resources/assets/betterarcheology/textures/block/rotten_door_bottom.png`
- state 入口：`common/src/main/resources/assets/betterarcheology/blockstates/cracked_mud_brick_stairs.json`，`{"bytes":6822,"fields":1,"variants":40}`
- model 入口：`common/src/main/resources/assets/betterarcheology/models/block/fossils/sheep_fossil_0.json`，`{"bytes":32844,"fields":8,"elements":52,"index_uv":312,"uv":312}`
- animation 入口：`common/src/main/resources/assets/betterarcheology/textures/block/radiance_totem.png.mcmeta`，`{"bytes":47,"fields":1}`
- recipe 入口：`common/src/main/resources/data/betterarcheology/recipe/penetrating_strike_from_identifying.json`，`{"bytes":311,"fields":3}`
- tag 入口：`common/src/main/resources/data/betterarcheology/tags/worldgen/biome/collections/taigas.json`，`{"bytes":2604,"fields":2}`
- data 入口：`common/src/main/resources/data/betterarcheology/structure/temple_jungle.nbt`，`{"bytes":57590,"fields":0}`

## Fabric Carpet · `carpet` · HEAD·master

`17e1bcafdffaa9e2ed2fdc080a896f85e98a88c5`，范围 `/`。75 路径，0 引用行，其中 0 本片候选；34 解析异常或未支持。

`other` 66；`lang` 6；`texture` 3


## Fabric Carpet · `carpet` · 26.4·声明线索

`8ced7f34563541a1d18463237693dcd8f2a476b2`，范围 `/`。75 路径，0 引用行，其中 0 本片候选；34 解析异常或未支持。

`other` 66；`lang` 6；`texture` 3


## Fabric Carpet · `carpet` · 1.21.1·待核

`e8ea8494b1a16715eaef623261e7b5c9158230a6`，范围 `/`。61 路径，0 引用行，其中 0 本片候选；21 解析异常或未支持。

`other` 53；`lang` 5；`texture` 3


## Cobblemon / 方块宝可梦 · `cobblemon` · HEAD·main

`5aba9a9c58f657037e336151589ef5fed2e11421`，范围 `/`。30472 路径，245562 引用行，其中 9570 本片候选；5305 解析异常或未支持。

`data` 8029；`texture` 7171；`sounds` 3441；`model` 3015；`other` 2470；`geometry` 1307；`recipe` 1118；`animation` 1080；`advancement` 837；`poser` 790；`tag` 636；`state` 524；`lang` 30；`shaders` 11；`build` 6；`atlases` 4；`texture_meta` 2；`particles` 1

- parent 候选：`common/src/main/resources/assets/cobblemon/models/block/antidote_1.json` 的 `/parent` → `cobblemon:block/full_heal_1` → `common/src/main/resources/assets/cobblemon/models/block/full_heal_1.json`
- model 候选：`common/src/main/resources/assets/cobblemon/blockstates/aguav_berry.json` 的 `/multipart/0/apply/model` → `cobblemon:block/berries/planted` → `common/src/main/resources/assets/cobblemon/models/block/berries/planted.json`
- texture 候选：`common/src/main/resources/assets/cobblemon/models/block/antidote_1.json` 的 `/textures/texture` → `cobblemon:block/decorative/antidote` → `common/src/main/resources/assets/cobblemon/textures/block/decorative/antidote.png`
- state 入口：`common/src/main/resources/assets/cobblemon/blockstates/monitor.json`，`{"bytes":14461,"fields":1,"variants":128}`
- model 入口：`common/src/main/resources/assets/cobblemon/models/block/berries/mago_mature.json`，`{"bytes":26059,"fields":4,"elements":45,"index_uv":270,"uv":270}`
- geometry 入口：`common/src/main/resources/assets/cobblemon/bedrock/pokemon/models/0890_eternatus/eternatus.geo.json`，`{"bytes":87432,"fields":2,"bones":151,"index_bone":151,"cubes":566,"index_uv":566,"uv":566,"index_track":55}`
- animation 入口：`common/src/main/resources/assets/cobblemon/bedrock/pokemon/animations/0006_charizard/charizard.animation.json`，`{"bytes":915848,"fields":2,"animations":34,"index_clip":34,"bones":2040,"index_bone":2040,"index_track":2377,"index_keyframe":9239}`
- particles 入口：`common/src/main/resources/assets/cobblemon/particles/snowstorm.json`，`{"bytes":22,"fields":1}`
- recipe 入口：`common/src/main/resources/data/botanypots/recipe/crop/cobblemon/plant/hearty_grains.json`，`{"bytes":1867,"fields":8}`
- tag 入口：`common/src/main/resources/data/cobblemon/tags/block/habitat_mimics.json`，`{"bytes":11953,"fields":1}`
- data 入口：`common/src/main/resources/data/cobblemon/showdown.zip`，`{"bytes":11619603,"fields":0}`

## Cobblemon / 方块宝可梦 · `cobblemon` · 1.21.1·声明线索

`b79dbcca802e10fb7eda89c568a874f7891a2d28`，范围 `/`。29997 路径，244909 引用行，其中 9570 本片候选；4843 解析异常或未支持。

`data` 8021；`texture` 7171；`model` 3015；`sounds` 2972；`other` 2483；`geometry` 1307；`recipe` 1119；`animation` 1080；`advancement` 838；`poser` 788；`tag` 625；`state` 524；`lang` 30；`shaders` 11；`build` 6；`atlases` 4；`texture_meta` 2；`particles` 1

- parent 候选：`common/src/main/resources/assets/cobblemon/models/block/antidote_1.json` 的 `/parent` → `cobblemon:block/full_heal_1` → `common/src/main/resources/assets/cobblemon/models/block/full_heal_1.json`
- model 候选：`common/src/main/resources/assets/cobblemon/blockstates/aguav_berry.json` 的 `/multipart/0/apply/model` → `cobblemon:block/berries/planted` → `common/src/main/resources/assets/cobblemon/models/block/berries/planted.json`
- texture 候选：`common/src/main/resources/assets/cobblemon/models/block/antidote_1.json` 的 `/textures/texture` → `cobblemon:block/decorative/antidote` → `common/src/main/resources/assets/cobblemon/textures/block/decorative/antidote.png`
- state 入口：`common/src/main/resources/assets/cobblemon/blockstates/monitor.json`，`{"bytes":14461,"fields":1,"variants":128}`
- model 入口：`common/src/main/resources/assets/cobblemon/models/block/berries/mago_mature.json`，`{"bytes":26059,"fields":4,"elements":45,"index_uv":270,"uv":270}`
- geometry 入口：`common/src/main/resources/assets/cobblemon/bedrock/pokemon/models/0890_eternatus/eternatus.geo.json`，`{"bytes":87432,"fields":2,"bones":151,"index_bone":151,"cubes":566,"index_uv":566,"uv":566,"index_track":55}`
- animation 入口：`common/src/main/resources/assets/cobblemon/bedrock/pokemon/animations/0006_charizard/charizard.animation.json`，`{"bytes":915848,"fields":2,"animations":34,"index_clip":34,"bones":2040,"index_bone":2040,"index_track":2377,"index_keyframe":9239}`
- particles 入口：`common/src/main/resources/assets/cobblemon/particles/snowstorm.json`，`{"bytes":22,"fields":1}`
- recipe 入口：`common/src/main/resources/data/botanypots/recipe/crop/cobblemon/plant/hearty_grains.json`，`{"bytes":1867,"fields":8}`
- tag 入口：`common/src/main/resources/data/cobblemon/tags/block/habitat_mimics.json`，`{"bytes":11953,"fields":1}`
- data 入口：`common/src/main/resources/data/cobblemon/showdown.zip`，`{"bytes":11619603,"fields":0}`

## Combat Roll / 战斗翻滚 · `combat-roll` · HEAD·26.2

`21ea9cbdb45b4abca4408c3a90bb2587b3711b29`，范围 `/`。38 路径，17 引用行，其中 0 本片候选；7 解析异常或未支持。

`lang` 12；`other` 11；`texture` 7；`data` 3；`sounds` 3；`animation` 1；`tag` 1

- animation 入口：`animations/roll.blend`，`{"bytes":1825368,"fields":0}`
- tag 入口：`common/src/main/resources/data/minecraft/tags/enchantment/non_treasure.json`，`{"bytes":113,"fields":1}`
- data 入口：`common/src/main/resources/data/combat_roll/enchantment/acrobat.json`，`{"bytes":727,"fields":9}`

## Combat Roll / 战斗翻滚 · `combat-roll` · 1.21.1·声明线索

`42f01cd64cd4fad2324996b6b7909d478b448411`，范围 `/`。40 路径，17 引用行，其中 0 本片候选；7 解析异常或未支持。

`lang` 12；`other` 11；`texture` 8；`data` 3；`sounds` 3；`animation` 1；`build` 1；`tag` 1

- animation 入口：`animations/roll.blend`，`{"bytes":1825368,"fields":0}`
- tag 入口：`common/src/main/resources/data/minecraft/tags/enchantment/non_treasure.json`，`{"bytes":113,"fields":1}`
- data 入口：`common/src/main/resources/data/combat_roll/enchantment/acrobat.json`，`{"bytes":727,"fields":9}`

## Create / 机械动力 · `create` · HEAD·mc1.21.1/dev

`1526635fb69afb525577c13479fd3a4ca90032fb`，范围 `/`。9737 路径，49493 引用行，其中 14079 本片候选；320 解析异常或未支持。

`model` 2719；`recipe` 1882；`data` 1582；`texture` 1296；`advancement` 1148；`state` 643；`tag` 185；`other` 105；`lang` 62；`obj` 39；`sounds` 39；`animation` 13；`particles` 13；`bbmodel` 4；`shaders` 3；`atlases` 2；`build` 1；`texture_meta` 1

- parent 候选：`src/generated/resources/assets/create/models/block/acacia_window_pane_noside.json` 的 `/parent` → `create:block/connected_glass_pane/noside` → `src/main/resources/assets/create/models/block/connected_glass_pane/noside.json`
- model 候选：`src/generated/resources/assets/create/blockstates/acacia_window.json` 的 `/variants//model` → `create:block/acacia_window` → `src/generated/resources/assets/create/models/block/acacia_window.json`
- texture 候选：`src/generated/resources/assets/create/models/block/acacia_window.json` 的 `/textures/side` → `create:block/palettes/acacia_window` → `src/main/resources/assets/create/textures/block/palettes/acacia_window.png`
- state 入口：`src/generated/resources/assets/create/blockstates/belt.json`，`{"bytes":48518,"fields":1,"variants":320}`
- model 入口：`src/main/resources/assets/create/models/block/track/cross_diag_template.json.donotload`，`{"bytes":15069,"fields":0}`
- animation 入口：`src/main/resources/assets/create/textures/block/saw_reversed.png.mcmeta`，`{"bytes":76,"fields":1}`
- bbmodel 入口：`src/main/resources/assets/create/models/item/extendo_grip/extendo_grip.bbmodel`，`{"bytes":18171,"fields":10,"elements":23,"index_uv":138,"uv":138}`
- particles 入口：`src/main/resources/assets/create/particles/soul.json`，`{"bytes":1856,"fields":1}`
- recipe 入口：`src/generated/resources/data/create/recipe/sequenced_assembly/precision_mechanism.json`，`{"bytes":1752,"fields":6}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":17240,"fields":1}`
- data 入口：`src/generated/resources/data/create/worldgen/configured_feature/striated_ores_overworld.json`，`{"bytes":21074,"fields":2}`

## Create / 机械动力 · `create` · 1.21.1·声明线索

`ac0c444d9828da3453ae8cc65338e8de063286fb`，范围 `/`。9736 路径，49889 引用行，其中 14079 本片候选；317 解析异常或未支持。

`model` 2719；`recipe` 1885；`data` 1579；`texture` 1296；`advancement` 1150；`state` 643；`tag` 183；`other` 104；`lang` 62；`obj` 39；`sounds` 39；`animation` 13；`particles` 13；`bbmodel` 4；`shaders` 3；`atlases` 2；`build` 1；`texture_meta` 1

- parent 候选：`src/generated/resources/assets/create/models/block/acacia_window_pane_noside.json` 的 `/parent` → `create:block/connected_glass_pane/noside` → `src/main/resources/assets/create/models/block/connected_glass_pane/noside.json`
- model 候选：`src/generated/resources/assets/create/blockstates/acacia_window.json` 的 `/variants//model` → `create:block/acacia_window` → `src/generated/resources/assets/create/models/block/acacia_window.json`
- texture 候选：`src/generated/resources/assets/create/models/block/acacia_window.json` 的 `/textures/side` → `create:block/palettes/acacia_window` → `src/main/resources/assets/create/textures/block/palettes/acacia_window.png`
- state 入口：`src/generated/resources/assets/create/blockstates/belt.json`，`{"bytes":48518,"fields":1,"variants":320}`
- model 入口：`src/main/resources/assets/create/models/block/track/cross_diag_template.json.donotload`，`{"bytes":15069,"fields":0}`
- animation 入口：`src/main/resources/assets/create/textures/block/saw_reversed.png.mcmeta`，`{"bytes":76,"fields":1}`
- bbmodel 入口：`src/main/resources/assets/create/models/item/extendo_grip/extendo_grip.bbmodel`，`{"bytes":18171,"fields":10,"elements":23,"index_uv":138,"uv":138}`
- particles 入口：`src/main/resources/assets/create/particles/soul.json`，`{"bytes":1856,"fields":1}`
- recipe 入口：`src/generated/resources/data/create/recipe/sequenced_assembly/precision_mechanism.json`，`{"bytes":1752,"fields":6}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":17240,"fields":1}`
- data 入口：`src/generated/resources/data/create/worldgen/configured_feature/striated_ores_overworld.json`，`{"bytes":21074,"fields":2}`

## Deeper and Darker / 幽匿深域 · `deeperdarker` · 1.21.1·声明线索

`0b46b30a162d827455c8f707d30afad4dcfbc35c`，范围 `/`。2182 路径，8675 引用行，其中 2028 本片候选；178 解析异常或未支持。

`model` 559；`recipe` 373；`data` 343；`advancement` 236；`texture` 210；`tag` 145；`state` 144；`sounds` 74；`other` 49；`lang` 37；`animation` 10；`atlases` 1；`build` 1

- parent 候选：`src/main/generated/assets/deeperdarker/models/block/blooming_stem.json` 的 `/parent` → `deeperdarker:block/stem` → `src/main/resources/assets/deeperdarker/models/block/stem.json`
- model 候选：`src/main/generated/assets/deeperdarker/blockstates/ancient_vase.json` 的 `/variants//model` → `deeperdarker:block/ancient_vase` → `src/main/resources/assets/deeperdarker/models/block/ancient_vase.json`
- texture 候选：`src/main/generated/assets/deeperdarker/models/block/bloom_button.json` 的 `/textures/texture` → `deeperdarker:block/bloom_planks` → `src/main/resources/assets/deeperdarker/textures/block/bloom_planks.png`
- state 入口：`src/main/generated/assets/deeperdarker/blockstates/polished_sculk_stone_stairs.json`，`{"bytes":6782,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/deeperdarker/models/block/flowers.json`，`{"bytes":3569,"fields":2,"elements":11,"index_uv":22,"uv":22}`
- animation 入口：`src/main/resources/assets/deeperdarker/textures/block/echo_leaves.png.mcmeta`，`{"bytes":74,"fields":1}`
- recipe 入口：`src/main/resources/data/deeperdarker/recipes/farmersdelight/cutting/blooming_stem.json`，`{"bytes":651,"fields":6}`
- tag 入口：`src/main/generated/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":3501,"fields":1}`
- data 入口：`src/main/generated/data/deeperdarker/worldgen/processor_list/ancient_temple_degradation.json`，`{"bytes":20174,"fields":1}`

## Deeper and Darker / 幽匿深域 · `deeperdarker` · HEAD·fabric-1.20.x-2.0.0s

`2d5a93082a5dd7931838826907ce902a8d55c09f`，范围 `/`。3295 路径，12616 引用行，其中 3376 本片候选；240 解析异常或未支持。

`model` 1001；`data` 532；`texture` 469；`recipe` 343；`advancement` 320；`state` 216；`tag` 200；`sounds` 82；`lang` 72；`animation` 35；`other` 11；`particles` 9；`shaders` 3；`atlases` 1；`build` 1

- parent 候选：`src/main/generated/assets/deeperdarker/models/block/blooming_stem.json` 的 `/parent` → `deeperdarker:block/stem` → `src/main/resources/assets/deeperdarker/models/block/stem.json`
- model 候选：`src/main/generated/assets/deeperdarker/blockstates/acid.json` 的 `/variants//model` → `deeperdarker:block/acid` → `src/main/generated/assets/deeperdarker/models/block/acid.json`
- texture 候选：`src/main/generated/assets/deeperdarker/models/block/acid.json` 的 `/textures/particle` → `deeperdarker:block/acid_still` → `src/main/resources/assets/deeperdarker/textures/block/acid_still.png`
- state 入口：`src/main/generated/assets/deeperdarker/blockstates/sculk_tissue_brick_stairs.json`，`{"bytes":29460,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/deeperdarker/models/block/warden_backtank/item.json`，`{"bytes":7307,"fields":5,"elements":15,"index_uv":81,"uv":81}`
- animation 入口：`src/main/resources/assets/deeperdarker/textures/block/corruption_soul_fire_0.png.mcmeta`，`{"bytes":394,"fields":1,"frames":32}`
- particles 入口：`src/main/resources/assets/deeperdarker/particles/corruption_soul.json`，`{"bytes":455,"fields":1}`
- recipe 入口：`src/main/generated/data/deeperdarker/recipes/shadow_crystal_block.json`，`{"bytes":708,"fields":4}`
- tag 入口：`src/main/generated/data/minecraft/tags/blocks/mineable/pickaxe.json`，`{"bytes":4660,"fields":2}`
- data 入口：`src/main/resources/data/deeperdarker/structures/castle/paths/castle_1.nbt`，`{"bytes":96792,"fields":0}`

## Deeper and Darker / 幽匿深域 · `deeperdarker` · 1.21.1·声明线索

`a9b965615c16b9aa935b1a62fc5b2c6dbecb223c`，范围 `/`。2471 路径，9477 引用行，其中 2167 本片候选；212 解析异常或未支持。

`model` 649；`recipe` 389；`data` 373；`texture` 275；`advancement` 264；`tag` 178；`state` 149；`sounds` 82；`lang` 66；`other` 26；`animation` 18；`atlases` 2

- parent 候选：`src/generated/resources/assets/deeperdarker/models/block/blooming_stem.json` 的 `/parent` → `deeperdarker:block/stem` → `src/main/resources/assets/deeperdarker/models/block/stem.json`
- model 候选：`src/generated/resources/assets/deeperdarker/blockstates/ancient_vase.json` 的 `/variants//model` → `deeperdarker:block/ancient_vase` → `src/main/resources/assets/deeperdarker/models/block/ancient_vase.json`
- texture 候选：`src/generated/resources/assets/deeperdarker/models/block/bloom_button.json` 的 `/textures/texture` → `deeperdarker:block/bloom_planks` → `src/main/resources/assets/deeperdarker/textures/block/bloom_planks.png`
- state 入口：`src/generated/resources/assets/deeperdarker/blockstates/polished_sculk_stone_stairs.json`，`{"bytes":6574,"fields":1,"variants":40}`
- model 入口：`src/generated/resources/assets/deeperdarker/models/item/ancient_compass.json`，`{"bytes":4515,"fields":3}`
- animation 入口：`src/main/resources/assets/deeperdarker/textures/block/echo_leaves.png.mcmeta`，`{"bytes":74,"fields":1}`
- recipe 入口：`src/main/resources/data/deeperdarker/recipe/compatibility/farmersdelight/cutting/blooming_stem.json`，`{"bytes":636,"fields":6}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":3583,"fields":1}`
- data 入口：`src/generated/resources/data/deeperdarker/worldgen/processor_list/ancient_temple_degradation.json`，`{"bytes":19534,"fields":1}`

## Embers and Icicles · `embers-and-icicles` · 1.21.1·声明线索, 26.4·声明线索, HEAD·main

`f95ec7c66f06c98609b3b6643a912a3b33842923`，范围 `/`。1318 路径，5917 引用行，其中 885 本片候选；234 解析异常或未支持。

`recipe` 249；`sounds` 223；`advancement` 214；`data` 204；`model` 138；`tag` 105；`items` 81；`texture` 49；`state` 34；`other` 16；`build` 2；`lang` 2；`particles` 1

- parent 候选：`src/main/backport/common/assets/embers_and_icicles/models/block/icicle_down_base.json` 的 `/parent` → `embers_and_icicles:block/template_icicle` → `src/main/backport/common/assets/embers_and_icicles/models/block/template_icicle.json`
- model 候选：`src/main/backport/1.21.1/assets/embers_and_icicles/models/item/frostbite_spawn_egg.json` 的 `/overrides/0/model` → `embers_and_icicles:item/frostbite_spawn_egg_legacy` → `src/main/backport/1.21.1/assets/embers_and_icicles/models/item/frostbite_spawn_egg_legacy.json`
- texture 候选：`src/main/backport/1.21.1/assets/embers_and_icicles/models/item/frostbite_spawn_egg.json` 的 `/textures/layer0` → `embers_and_icicles:item/frostbite_spawn_egg` → `src/main/backport/common/assets/embers_and_icicles/textures/item/frostbite_spawn_egg.png`
- state 入口：`src/main/backport/common/assets/embers_and_icicles/blockstates/polished_calcite_brick_stairs.json`，`{"bytes":6894,"fields":1,"variants":40}`
- model 入口：`src/main/backport/common/assets/embers_and_icicles/models/block/template_icicle_base.json`，`{"bytes":3411,"fields":4,"elements":7,"index_uv":8,"uv":8}`
- particles 入口：`src/main/backport/common/assets/embers_and_icicles/particles/freezing.json`，`{"bytes":245,"fields":1}`
- recipe 入口：`src/main/datagen/26.3/data/embers_and_icicles/recipe/brewing/splash_potion_long_freezing_dragon_breath.json`，`{"bytes":414,"fields":4}`
- tag 入口：`src/main/backport/common/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":1023,"fields":3}`
- data 入口：`src/main/backport/26.3/data/embers_and_icicles/worldgen/feature/ice_cave_ore_redstone.json`，`{"bytes":7353,"fields":2}`

## Ender IO / 末影接口 · `enderio` · 1.21.1·声明线索

`4c482da69e76f2b46bfeeac64ef0ac277c318eaa`，范围 `/`。6828 路径，31611 引用行，其中 2336 本片候选；16 解析异常或未支持。

`recipe` 1254；`model` 1134；`advancement` 995；`data` 931；`state` 828；`other` 739；`texture` 645；`tag` 177；`lang` 70；`animation` 43；`sounds` 6；`build` 4；`particles` 1；`unknown_meta` 1

- parent 候选：`enderio/src/generated/resources/assets/enderio/models/block/energetic_photovoltaic_module_base.json` 的 `/parent` → `enderio:block/photovoltaic_cell_base` → `enderio/src/main/resources/assets/enderio/models/block/photovoltaic_cell_base.json`
- model 候选：`enderio/src/generated/resources/assets/enderio/blockstates/advanced_capacitor_bank.json` 的 `/variants//model` → `enderio:block/advanced_capacitor_bank` → `enderio/src/generated/resources/assets/enderio/models/block/advanced_capacitor_bank.json`
- texture 候选：`enderio-modded-conduits/src/generated/resources/assets/enderio/models/item/basic_chemical_filter.json` 的 `/textures/layer0` → `enderio:item/basic_chemical_filter` → `enderio/src/main/resources/assets/enderio/textures/item/basic_chemical_filter.png`
- state 入口：`enderio/src/generated/resources/assets/enderio/blockstates/dark_steel_door.json`，`{"bytes":4302,"fields":1,"variants":32}`
- model 入口：`enderio/src/main/resources/assets/enderio/models/block/fluid_tank_body.json`，`{"bytes":21553,"fields":4,"elements":58,"index_uv":236,"uv":236}`
- animation 入口：`enderio/src/main/resources/assets/enderio/textures/block/conduit/ender_fluid.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- particles 入口：`enderio/src/main/resources/assets/enderio/particles/range_particle.json`，`{"bytes":48,"fields":1}`
- recipe 入口：`enderio/src/generated/resources/data/enderio/recipe/sag_milling/aluminum_ore.json`，`{"bytes":774,"fields":5}`
- tag 入口：`enderio/src/generated/resources/data/c/tags/block/glass_blocks/fused_quartz.json`，`{"bytes":13237,"fields":1}`
- data 入口：`enderio/src/generated/resources/data/enderio/loot_table/chests/alloy_loot.json`，`{"bytes":3478,"fields":3}`

## Ender IO / 末影接口 · `enderio` · HEAD·1.21.1

`ff72695a7ab226d301fe76db7bf47195f9c591ef`，范围 `/`。6828 路径，31611 引用行，其中 2336 本片候选；16 解析异常或未支持。

`recipe` 1254；`model` 1134；`advancement` 995；`data` 931；`state` 828；`other` 739；`texture` 645；`tag` 177；`lang` 70；`animation` 43；`sounds` 6；`build` 4；`particles` 1；`unknown_meta` 1

- parent 候选：`enderio/src/generated/resources/assets/enderio/models/block/energetic_photovoltaic_module_base.json` 的 `/parent` → `enderio:block/photovoltaic_cell_base` → `enderio/src/main/resources/assets/enderio/models/block/photovoltaic_cell_base.json`
- model 候选：`enderio/src/generated/resources/assets/enderio/blockstates/advanced_capacitor_bank.json` 的 `/variants//model` → `enderio:block/advanced_capacitor_bank` → `enderio/src/generated/resources/assets/enderio/models/block/advanced_capacitor_bank.json`
- texture 候选：`enderio-modded-conduits/src/generated/resources/assets/enderio/models/item/basic_chemical_filter.json` 的 `/textures/layer0` → `enderio:item/basic_chemical_filter` → `enderio/src/main/resources/assets/enderio/textures/item/basic_chemical_filter.png`
- state 入口：`enderio/src/generated/resources/assets/enderio/blockstates/dark_steel_door.json`，`{"bytes":4302,"fields":1,"variants":32}`
- model 入口：`enderio/src/main/resources/assets/enderio/models/block/fluid_tank_body.json`，`{"bytes":21553,"fields":4,"elements":58,"index_uv":236,"uv":236}`
- animation 入口：`enderio/src/main/resources/assets/enderio/textures/block/conduit/ender_fluid.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- particles 入口：`enderio/src/main/resources/assets/enderio/particles/range_particle.json`，`{"bytes":48,"fields":1}`
- recipe 入口：`enderio/src/generated/resources/data/enderio/recipe/sag_milling/aluminum_ore.json`，`{"bytes":774,"fields":5}`
- tag 入口：`enderio/src/generated/resources/data/c/tags/block/glass_blocks/fused_quartz.json`，`{"bytes":13237,"fields":1}`
- data 入口：`enderio/src/generated/resources/data/enderio/loot_table/chests/alloy_loot.json`，`{"bytes":3478,"fields":3}`

## Enderscape · `enderscape` · 26.4·声明线索

`6d1f0cb7b9dd08145c237858d0bfb51d50554bef`，范围 `/`。4777 路径，19806 引用行，其中 4123 本片候选；1254 解析异常或未支持。

`sounds` 1045；`model` 823；`data` 739；`texture` 470；`recipe` 399；`advancement` 386；`tag` 322；`items` 236；`state` 232；`animation` 50；`particles` 34；`other` 21；`lang` 8；`build` 6；`atlases` 2；`shaders` 2；`texture_meta` 2

- parent 候选：`src/main/generated/assets/enderscape/models/block/alluring_magnia_sprout_powered.json` 的 `/parent` → `enderscape:block/template_magnia_sprout_powered` → `src/main/resources/assets/enderscape/models/block/template_magnia_sprout_powered.json`
- model 候选：`src/main/generated/assets/enderscape/blockstates/alluring_magnia.json` 的 `/variants//model` → `enderscape:block/alluring_magnia` → `src/main/generated/assets/enderscape/models/block/alluring_magnia.json`
- texture 候选：`src/main/generated/assets/enderscape/models/block/alluring_magnia.json` 的 `/textures/all` → `enderscape:block/alluring_magnia` → `src/main/resources/assets/enderscape/textures/block/alluring_magnia.png`
- state 入口：`src/main/generated/assets/enderscape/blockstates/murublight_shelf.json`，`{"bytes":7069,"fields":1,"multipart":24}`
- model 入口：`src/main/resources/assets/enderscape/models/block/template_emissive_overgrown_stairs_inner.json`，`{"bytes":3748,"fields":2,"elements":6,"index_uv":30,"uv":30}`
- animation 入口：`src/main/resources/assets/enderscape/textures/block/void_fire_0.png.mcmeta`，`{"bytes":356,"fields":1,"frames":32}`
- particles 入口：`src/main/resources/assets/enderscape/particles/dash_jump_shockwave.json`，`{"bytes":766,"fields":1}`
- recipe 入口：`src/main/generated/data/enderscape/recipe/suspicious_stew_from_bulb_flower.json`，`{"bytes":425,"fields":4}`
- tag 入口：`src/main/generated/data/minecraft/tags/block/blocks_motion_no_leaves.json`，`{"bytes":6924,"fields":1}`
- data 入口：`src/main/generated/data/enderscape/worldgen/processor_list/end_haven/degradation.json`，`{"bytes":75126,"fields":1}`

## Enderscape · `enderscape` · 1.21.1·声明线索

`722d658dfb8867c603c8f2253f7d3fdc2e5e8e54`，范围 `/`。3365 路径，12246 引用行，其中 2970 本片候选；1004 解析异常或未支持。

`sounds` 876；`model` 653；`data` 517；`texture` 320；`advancement` 282；`recipe` 269；`state` 195；`tag` 188；`particles` 22；`animation` 21；`other` 15；`build` 4；`lang` 3

- parent 候选：`src/main/resources/assets/enderscape/models/block/blinklamp_0.json` 的 `/parent` → `enderscape:block/blinklamp_template` → `src/main/resources/assets/enderscape/models/block/blinklamp_template.json`
- model 候选：`src/main/resources/assets/enderscape/blockstates/alluring_magnia.json` 的 `/variants//model` → `enderscape:block/alluring_magnia` → `src/main/resources/assets/enderscape/models/block/alluring_magnia.json`
- texture 候选：`src/main/resources/assets/enderscape/models/block/alluring_magnia.json` 的 `/textures/all` → `enderscape:block/alluring_magnia` → `src/main/resources/assets/enderscape/textures/block/alluring_magnia.png`
- state 入口：`src/main/resources/assets/enderscape/blockstates/polished_kurodite_stairs.json`，`{"bytes":7656,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/enderscape/models/block/potted_celestial_growth.json`，`{"bytes":3475,"fields":4,"elements":9,"index_uv":30,"uv":30}`
- animation 入口：`src/main/resources/assets/enderscape/textures/block/alluring_magnia_sprout_powered.png.mcmeta`，`{"bytes":335,"fields":1,"frames":3}`
- particles 入口：`src/main/resources/assets/enderscape/particles/dash_jump_shockwave.json`，`{"bytes":792,"fields":1}`
- recipe 入口：`src/main/generated/data/enderscape/recipe/drift_jelly_bottle.json`，`{"bytes":456,"fields":4}`
- tag 入口：`src/main/generated/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":860,"fields":1}`
- data 入口：`src/main/generated/data/enderscape/loot_table/end_city/chest.json`，`{"bytes":14253,"fields":3}`

## Enderscape · `enderscape` · 1.21.1·声明线索

`759383d4c3a4c35feb1073ef9343eb19b2862191`，范围 `/`。3996 路径，15506 引用行，其中 3424 本片候选；1174 解析异常或未支持。

`sounds` 973；`model` 845；`data` 622；`texture` 375；`advancement` 325；`recipe` 310；`tag` 239；`state` 210；`animation` 39；`particles` 24；`items` 13；`other` 10；`lang` 6；`build` 5

- parent 候选：`src/main/resources/assets/enderscape/models/block/blinklamp_0.json` 的 `/parent` → `enderscape:block/blinklamp_template` → `src/main/resources/assets/enderscape/models/block/blinklamp_template.json`
- model 候选：`src/main/resources/assets/enderscape/blockstates/alluring_magnia.json` 的 `/variants//model` → `enderscape:block/alluring_magnia` → `src/main/resources/assets/enderscape/models/block/alluring_magnia.json`
- texture 候选：`src/main/resources/assets/enderscape/models/block/alluring_magnia.json` 的 `/textures/all` → `enderscape:block/alluring_magnia` → `src/main/resources/assets/enderscape/textures/block/alluring_magnia.png`
- state 入口：`src/main/resources/assets/enderscape/blockstates/polished_kurodite_stairs.json`，`{"bytes":7448,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/enderscape/models/block/potted_celestial_growth.json`，`{"bytes":3369,"fields":4,"elements":9,"index_uv":30,"uv":30}`
- animation 入口：`src/main/resources/assets/enderscape/textures/block/alluring_magnia_sprout_powered.png.mcmeta`，`{"bytes":317,"fields":1,"frames":3}`
- particles 入口：`src/main/resources/assets/enderscape/particles/dash_jump_shockwave.json`，`{"bytes":766,"fields":1}`
- recipe 入口：`src/main/generated/data/enderscape/recipe/polarized_magnia.json`，`{"bytes":449,"fields":5}`
- tag 入口：`src/main/generated/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":958,"fields":1}`
- data 入口：`src/main/generated/data/enderscape/worldgen/processor_list/stronghold/degradation.json`，`{"bytes":36959,"fields":1}`

## Enderscape · `enderscape` · HEAD·26.1

`d5bb71f37dc0169d79f56e906d6f65ac84b823eb`，范围 `/`。4620 路径，18748 引用行，其中 3889 本片候选；1254 解析异常或未支持。

`sounds` 1045；`model` 787；`data` 670；`texture` 458；`advancement` 386；`recipe` 369；`tag` 314；`items` 236；`state` 232；`animation` 50；`particles` 34；`other` 21；`lang` 8；`build` 6；`atlases` 2；`shaders` 2

- parent 候选：`src/main/generated/assets/enderscape/models/block/alluring_magnia_sprout_powered.json` 的 `/parent` → `enderscape:block/template_magnia_sprout_powered` → `src/main/resources/assets/enderscape/models/block/template_magnia_sprout_powered.json`
- model 候选：`src/main/generated/assets/enderscape/blockstates/alluring_magnia.json` 的 `/variants//model` → `enderscape:block/alluring_magnia` → `src/main/generated/assets/enderscape/models/block/alluring_magnia.json`
- texture 候选：`src/main/generated/assets/enderscape/models/block/alluring_magnia.json` 的 `/textures/all` → `enderscape:block/alluring_magnia` → `src/main/resources/assets/enderscape/textures/block/alluring_magnia.png`
- state 入口：`src/main/generated/assets/enderscape/blockstates/murublight_shelf.json`，`{"bytes":7069,"fields":1,"multipart":24}`
- model 入口：`src/main/resources/assets/enderscape/models/block/template_emissive_overgrown_stairs_inner.json`，`{"bytes":3694,"fields":2,"elements":6,"index_uv":30,"uv":30}`
- animation 入口：`src/main/resources/assets/enderscape/textures/block/void_fire_0.png.mcmeta`，`{"bytes":356,"fields":1,"frames":32}`
- particles 入口：`src/main/resources/assets/enderscape/particles/dash_jump_shockwave.json`，`{"bytes":766,"fields":1}`
- recipe 入口：`src/main/generated/data/enderscape/recipe/suspicious_stew_from_bulb_flower.json`，`{"bytes":453,"fields":5}`
- tag 入口：`src/main/generated/data/enderscape/tags/item/void_immune.json`，`{"bytes":1611,"fields":1}`
- data 入口：`src/main/generated/data/enderscape/worldgen/processor_list/end_haven/degradation.json`，`{"bytes":92764,"fields":1}`

## Energized Power · `energized-power` · 26.4·声明线索

`411ebd685d3aa0c731a4cfdb07b7bc529aadd415`，范围 `/`。3584 路径，12079 引用行，其中 2357 本片候选；46 解析异常或未支持。

`texture` 760；`recipe` 724；`advancement` 622；`model` 438；`items` 352；`data` 211；`other` 178；`state` 152；`tag` 123；`lang` 17；`animation` 6；`build` 1

- parent 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_minecart_charger_vertical.json` 的 `/parent` → `energizedpower:block/orientable_vertical` → `src/main/resources/assets/energizedpower/models/block/orientable_vertical.json`
- model 候选：`src/generated/resources/assets/energizedpower/blockstates/advanced_alloy_block.json` 的 `/variants//model` → `energizedpower:block/advanced_alloy_block` → `src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json`
- texture 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json` 的 `/textures/all` → `energizedpower:block/advanced_alloy_block` → `src/main/resources/assets/energizedpower/textures/block/advanced_alloy_block.png`
- state 入口：`src/generated/resources/assets/energizedpower/blockstates/configurable_ehv_transformer.json`，`{"bytes":3329,"fields":1,"multipart":18}`
- model 入口：`src/main/resources/assets/energizedpower/models/block/fluid_pipe_core_template.json`，`{"bytes":11085,"fields":5,"elements":18,"index_uv":78,"uv":78}`
- animation 入口：`src/main/resources/assets/energizedpower/textures/block/liquid_xp_still.png.mcmeta`，`{"bytes":472,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/energizedpower.json`，`{"bytes":18043,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":5795,"fields":1}`
- data 入口：`src/main/resources/data/energizedpower/structure/factory/factory_1.nbt`，`{"bytes":55982,"fields":0}`

## Energized Power · `energized-power` · 1.21.1·声明线索

`513ab170cff201c22f619cc93a5592bb55d50be0`，范围 `/`。3270 路径，11239 引用行，其中 2154 本片候选；45 解析异常或未支持。

`texture` 737；`recipe` 677；`advancement` 619；`model` 587；`data` 180；`other` 177；`state` 152；`tag` 117；`lang` 17；`animation` 6；`build` 1

- parent 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_minecart_charger_vertical.json` 的 `/parent` → `energizedpower:block/orientable_vertical` → `src/main/resources/assets/energizedpower/models/block/orientable_vertical.json`
- model 候选：`src/generated/resources/assets/energizedpower/blockstates/advanced_alloy_block.json` 的 `/variants//model` → `energizedpower:block/advanced_alloy_block` → `src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json`
- texture 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json` 的 `/textures/all` → `energizedpower:block/advanced_alloy_block` → `src/main/resources/assets/energizedpower/textures/block/advanced_alloy_block.png`
- state 入口：`src/generated/resources/assets/energizedpower/blockstates/configurable_ehv_transformer.json`，`{"bytes":3329,"fields":1,"multipart":18}`
- model 入口：`src/main/resources/assets/energizedpower/models/block/fluid_pipe_side_extract_template.json`，`{"bytes":10859,"fields":5,"elements":20,"index_uv":85,"uv":85}`
- animation 入口：`src/main/resources/assets/energizedpower/textures/block/liquid_xp_still.png.mcmeta`，`{"bytes":472,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/energizedpower.json`，`{"bytes":18043,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":5795,"fields":1}`
- data 入口：`src/main/resources/data/energizedpower/structure/factory/factory_1.nbt`，`{"bytes":55982,"fields":0}`

## Energized Power · `energized-power` · HEAD·master

`78bf29d429021699903cca8121c4531bdd3c9fb8`，范围 `/`。3570 路径，12211 引用行，其中 2357 本片候选；42 解析异常或未支持。

`texture` 760；`recipe` 724；`advancement` 622；`model` 438；`items` 352；`data` 212；`other` 174；`state` 152；`tag` 113；`lang` 17；`animation` 6

- parent 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_minecart_charger_vertical.json` 的 `/parent` → `energizedpower:block/orientable_vertical` → `src/main/resources/assets/energizedpower/models/block/orientable_vertical.json`
- model 候选：`src/generated/resources/assets/energizedpower/blockstates/advanced_alloy_block.json` 的 `/variants//model` → `energizedpower:block/advanced_alloy_block` → `src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json`
- texture 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json` 的 `/textures/all` → `energizedpower:block/advanced_alloy_block` → `src/main/resources/assets/energizedpower/textures/block/advanced_alloy_block.png`
- state 入口：`src/generated/resources/assets/energizedpower/blockstates/configurable_ehv_transformer.json`，`{"bytes":3329,"fields":1,"multipart":18}`
- model 入口：`src/main/resources/assets/energizedpower/models/block/fluid_pipe_core_template.json`，`{"bytes":11085,"fields":5,"elements":18,"index_uv":78,"uv":78}`
- animation 入口：`src/main/resources/assets/energizedpower/textures/block/liquid_xp_still.png.mcmeta`，`{"bytes":472,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/energizedpower.json`，`{"bytes":18043,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":5795,"fields":1}`
- data 入口：`src/main/resources/data/energizedpower/structure/factory/factory_1.nbt`，`{"bytes":55982,"fields":0}`

## Energized Power · `energized-power` · 26.4·声明线索

`9a22f2c4ba9bee21cfd514ef3c6c1400d8c4aa12`，范围 `/`。3570 路径，12211 引用行，其中 2357 本片候选；42 解析异常或未支持。

`texture` 760；`recipe` 724；`advancement` 622；`model` 438；`items` 352；`data` 212；`other` 174；`state` 152；`tag` 113；`lang` 17；`animation` 6

- parent 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_minecart_charger_vertical.json` 的 `/parent` → `energizedpower:block/orientable_vertical` → `src/main/resources/assets/energizedpower/models/block/orientable_vertical.json`
- model 候选：`src/generated/resources/assets/energizedpower/blockstates/advanced_alloy_block.json` 的 `/variants//model` → `energizedpower:block/advanced_alloy_block` → `src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json`
- texture 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json` 的 `/textures/all` → `energizedpower:block/advanced_alloy_block` → `src/main/resources/assets/energizedpower/textures/block/advanced_alloy_block.png`
- state 入口：`src/generated/resources/assets/energizedpower/blockstates/configurable_ehv_transformer.json`，`{"bytes":3329,"fields":1,"multipart":18}`
- model 入口：`src/main/resources/assets/energizedpower/models/block/fluid_pipe_core_template.json`，`{"bytes":11085,"fields":5,"elements":18,"index_uv":78,"uv":78}`
- animation 入口：`src/main/resources/assets/energizedpower/textures/block/liquid_xp_still.png.mcmeta`，`{"bytes":472,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/energizedpower.json`，`{"bytes":18043,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":5795,"fields":1}`
- data 入口：`src/main/resources/data/energizedpower/structure/factory/factory_1.nbt`，`{"bytes":55982,"fields":0}`

## Energized Power · `energized-power` · 1.21.1·声明线索

`ed3e7650bb5aeca135113b56c979df7fe8039734`，范围 `/`。3251 路径，11474 引用行，其中 2014 本片候选；44 解析异常或未支持。

`texture` 737；`recipe` 677；`advancement` 619；`model` 581；`data` 181；`other` 176；`state` 150；`tag` 107；`lang` 17；`animation` 6

- parent 候选：`src/generated/resources/assets/energizedpower/models/block/configurable_ehv_transformer_input.json` 的 `/parent` → `energizedpower:block/single_side` → `src/main/resources/assets/energizedpower/models/block/single_side.json`
- model 候选：`src/generated/resources/assets/energizedpower/blockstates/advanced_alloy_block.json` 的 `/variants//model` → `energizedpower:block/advanced_alloy_block` → `src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json`
- texture 候选：`src/generated/resources/assets/energizedpower/models/block/advanced_alloy_block.json` 的 `/textures/all` → `energizedpower:block/advanced_alloy_block` → `src/main/resources/assets/energizedpower/textures/block/advanced_alloy_block.png`
- state 入口：`src/generated/resources/assets/energizedpower/blockstates/configurable_ehv_transformer.json`，`{"bytes":3329,"fields":1,"multipart":18}`
- model 入口：`src/main/resources/assets/energizedpower/models/block/fluid_pipe_side_extract_template.json`，`{"bytes":10859,"fields":5,"elements":20,"index_uv":85,"uv":85}`
- animation 入口：`src/main/resources/assets/energizedpower/textures/block/liquid_xp_still.png.mcmeta`，`{"bytes":472,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/energizedpower.json`，`{"bytes":18043,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":5795,"fields":1}`
- data 入口：`src/main/resources/data/energizedpower/structure/factory/factory_1.nbt`，`{"bytes":55982,"fields":0}`

## EnhancedVisuals / 增强视觉 · `enhancedvisuals` · 1.21.1·待核, HEAD·1.21

`82b2cd72ea2a87b58ec83e9288e485130b59eee8`，范围 `/`。143 路径，15 引用行，其中 0 本片候选；18 解析异常或未支持。

`texture` 111；`other` 16；`shaders` 10；`sounds` 5；`build` 1


## EnhancedVisuals / 增强视觉 · `enhancedvisuals` · 26.4·声明线索

`93b5787ff1aaaa1525bbae77385d1a30e74e72af`，范围 `/`。139 路径，34 引用行，其中 0 本片候选；18 解析异常或未支持。

`texture` 111；`other` 19；`sounds` 5；`shaders` 3；`build` 1


## Epic Fight / 史诗战斗 · `epic-fight` · 1.21.1·声明线索, HEAD·1.21.1

`48910370c04c2844249b6da845d2ee8d36c8848f`，范围 `/`。1325 路径，992 引用行，其中 50 本片候选；69 解析异常或未支持。

`epic_track` 386；`texture` 229；`data` 162；`other` 153；`epic_meta` 148；`model` 64；`sounds` 50；`advancement` 32；`recipe` 31；`particles` 27；`lang` 17；`obj` 9；`shaders` 5；`tag` 4；`gecko_import` 3；`texture_meta` 3；`build` 1；`state` 1

- parent 候选：`src/main/resources/assets/epicfight/models/item/diamond_dagger.json` 的 `/parent` → `epicfight:item/dagger` → `src/main/resources/assets/epicfight/models/item/dagger.json`
- model 候选：`src/main/resources/assets/epicfight/blockstates/fracture_block.json` 的 `/variants//model` → `epicfight:block/fracture_block` → `src/main/resources/assets/epicfight/models/block/fracture_block.json`
- texture 候选：`src/main/resources/assets/epicfight/models/item/diamond_dagger.json` 的 `/textures/layer0` → `epicfight:item/diamond_dagger` → `src/main/resources/assets/epicfight/textures/item/diamond_dagger.png`
- state 入口：`src/main/resources/assets/epicfight/blockstates/fracture_block.json`，`{"bytes":93,"fields":1,"variants":1}`
- model 入口：`src/main/resources/assets/epicfight/models/item/bokken.json`，`{"bytes":1548,"fields":4}`
- epic_track 入口：`src/main/resources/assets/epicfight/animmodels/animations/biped/skill/relentless_combo.json`，`{"bytes":60705,"fields":1,"index_track":20,"index_keyframe":380}`
- gecko_import 入口：`src/main/java/yesman/epicfight/compat/geckolib/client/GeoModelTransformer.java`，`{"bytes":34148}`
- particles 入口：`src/main/resources/assets/epicfight/particles/breath_flame.json`，`{"bytes":233,"fields":1}`
- recipe 入口：`src/generated/resources/data/epicfight/recipe/stone_longsword.json`，`{"bytes":328,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/item/swords.json`，`{"bytes":1036,"fields":1}`
- data 入口：`src/main/resources/data/epicfight/skill_parameters/revelation.json`，`{"bytes":703,"fields":6}`

## Eternal Starlight / 永恒星光 · `eternal-starlight` · 1.21.1·声明线索, HEAD·1.21.1-arch

`e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45`，范围 `/`。9732 路径，55487 引用行，其中 11062 本片候选；117 解析异常或未支持。

`model` 2728；`texture` 1468；`data` 1357；`advancement` 1339；`recipe` 1296；`state` 790；`tag` 442；`other` 109；`sounds` 87；`particles` 48；`animation` 36；`shaders` 23；`lang` 5；`atlases` 2；`build` 2

- parent 候选：`common/src/generated/resources/assets/eternal_starlight/models/block/acacia_starfire_bird_aviary.json` 的 `/parent` → `eternal_starlight:block/template_starfire_bird_aviary` → `common/src/main/resources/assets/eternal_starlight/models/block/template_starfire_bird_aviary.json`
- model 候选：`common/src/generated/resources/assets/eternal_starlight/blockstates/abyssal_geyser.json` 的 `/variants//model` → `eternal_starlight:block/abyssal_geyser` → `common/src/generated/resources/assets/eternal_starlight/models/block/abyssal_geyser.json`
- texture 候选：`common/src/generated/resources/assets/eternal_starlight/models/block/abyssal_geyser.json` 的 `/textures/bottom` → `eternal_starlight:block/abysslate` → `common/src/main/resources/assets/eternal_starlight/textures/block/abysslate.png`
- state 入口：`common/src/generated/resources/assets/eternal_starlight/blockstates/red_velvetumoss_villi.json`，`{"bytes":45353,"fields":1,"variants":312}`
- model 入口：`common/src/main/resources/assets/eternal_starlight/models/block/starfire_bird_nest_eggs3.json`，`{"bytes":22293,"fields":5,"elements":16,"index_uv":91,"uv":91}`
- animation 入口：`common/src/main/resources/assets/eternal_starlight/textures/block/oxidized_golem_steel_pillar_end.png.mcmeta`，`{"bytes":1029,"fields":1,"frames":93}`
- particles 入口：`common/src/generated/resources/assets/eternal_starlight/particles/explosion.json`，`{"bytes":511,"fields":1}`
- recipe 入口：`common/src/generated/resources/data/eternal_starlight/recipe/dye_light_blue_yeti_fur_carpet.json`，`{"bytes":1469,"fields":5}`
- tag 入口：`common/src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":16913,"fields":1}`
- data 入口：`common/src/generated/resources/data/eternal_starlight/eternal_starlight/biome_climate/starlight.json`，`{"bytes":5150165,"fields":11366}`

## Exposure / 拾光定影 · `exposure` · 1.21.1·声明线索, HEAD·1.21.1

`6b757575c097165fd7526185c86c8b4ba71b6391`，范围 `/`。564 路径，1128 引用行，其中 118 本片候选；77 解析异常或未支持。

`texture` 250；`other` 61；`model` 54；`data` 40；`sounds` 32；`advancement` 30；`tag` 25；`recipe` 24；`shaders` 21；`lang` 15；`state` 8；`build` 3；`animation` 1

- parent 候选：`common/src/main/resources/assets/exposure/models/item/camera_active.json` 的 `/parent` → `exposure:item/camera` → `common/src/main/resources/assets/exposure/models/item/camera.json`
- model 候选：`common/src/main/resources/assets/exposure/blockstates/flash.json` 的 `/variants//model` → `exposure:block/flash` → `common/src/main/resources/assets/exposure/models/block/flash.json`
- texture 候选：`common/src/main/resources/assets/exposure/models/block/camera_stand.json` 的 `/textures/particle` → `exposure:block/camera_stand` → `common/src/main/resources/assets/exposure/textures/block/camera_stand.png`
- state 入口：`common/src/main/resources/assets/exposure/blockstates/lightroom.json`，`{"bytes":865,"fields":1,"variants":8}`
- model 入口：`common/src/main/resources/assets/exposure/models/block/camera_stand.json`，`{"bytes":3122,"fields":4,"elements":6,"index_uv":31,"uv":31}`
- animation 入口：`common/src/main/resources/assets/exposure/textures/item/interplanar_projector_active.png.mcmeta`，`{"bytes":648,"fields":1,"frames":55}`
- recipe 入口：`neoforge/src/main/resources/data/create/recipe/sequenced_assembly/high_sensitivity_color_film_developing.json`，`{"bytes":2254,"fields":6}`
- tag 入口：`common/src/main/resources/data/exposure/tags/item/filters.json`，`{"bytes":787,"fields":1}`
- data 入口：`common/src/main/resources/data/exposure/loot_table/chests/shipwreck_map.json`，`{"bytes":11507,"fields":2}`

## Farmer’s Delight / 农夫乐事 · `farmers-delight` · 1.21.1·声明线索, HEAD·1.21

`dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259`，范围 `/`。1950 路径，9044 引用行，其中 1328 本片候选；44 解析异常或未支持。

`texture` 429；`model` 369；`recipe` 334；`advancement` 218；`data` 198；`tag` 178；`state` 132；`lang` 45；`other` 27；`sounds` 15；`particles` 3；`animation` 2

- parent 候选：`src/generated/resources/assets/farmersdelight/models/block/apple_pie.json` 的 `/parent` → `farmersdelight:block/template_pie` → `src/main/resources/assets/farmersdelight/models/block/template_pie.json`
- model 候选：`src/generated/resources/assets/farmersdelight/blockstates/acacia_cabinet.json` 的 `/variants/facing=east,open=false/model` → `farmersdelight:block/acacia_cabinet` → `src/generated/resources/assets/farmersdelight/models/block/acacia_cabinet.json`
- texture 候选：`src/generated/resources/assets/farmersdelight/models/block/acacia_cabinet.json` 的 `/textures/front` → `farmersdelight:block/acacia_cabinet_front` → `src/main/resources/assets/farmersdelight/textures/block/acacia_cabinet_front.png`
- state 入口：`src/generated/resources/assets/farmersdelight/blockstates/rice_roll_medley_block.json`，`{"bytes":4327,"fields":1,"variants":36}`
- model 入口：`src/main/resources/assets/farmersdelight/models/block/template_basket.json`，`{"bytes":7761,"fields":5,"elements":17,"index_uv":70,"uv":70}`
- animation 入口：`src/main/resources/assets/farmersdelight/textures/block/stove_front_on.png.mcmeta`，`{"bytes":76,"fields":1}`
- particles 入口：`src/main/resources/assets/farmersdelight/particles/steam.json`，`{"bytes":399,"fields":1}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/farmersdelight.json`，`{"bytes":6452,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/axe.json`，`{"bytes":1114,"fields":1}`
- data 入口：`src/generated/resources/data/farmersdelight/loot_table/blocks/brown_mushroom_colony.json`，`{"bytes":3682,"fields":4}`

## Flowing Fluids · `flowing-fluids` · 1.21.1·待核, 26.4·声明线索, HEAD·master

`303ca9978de56ad077028fb8f32c8cafca26dd86`，范围 `/`。93 路径，17 引用行，其中 0 本片候选；46 解析异常或未支持。

`other` 50；`texture` 28；`data` 14；`build` 1

- data 入口：`src/gametest/resources/data/flowing_fluids_gametest/test_environment/easy_piston_pump_off.json`，`{"bytes":60,"fields":2}`

## Frostiful · `frostiful` · HEAD·26.1.x

`6ec9f264c6fc36662c830b56e9c9399a2db1a974`，范围 `/`。1151 路径，4402 引用行，其中 960 本片候选；103 解析异常或未支持。

`model` 257；`data` 205；`texture` 172；`tag` 140；`advancement` 83；`other` 74；`recipe` 67；`items` 60；`sounds` 43；`state` 25；`lang` 17；`particles` 4；`bbmodel` 3；`atlases` 1

- parent 候选：`common/src/main/resources/assets/frostiful/models/block/icicle/down_base.json` 的 `/parent` → `frostiful:block/icicle` → `common/src/main/resources/assets/frostiful/models/block/icicle.json`
- model 候选：`common/src/main/generated/assets/frostiful/blockstates/packed_snow.json` 的 `/variants/layers=1/model` → `frostiful:block/packed_snow/height1` → `common/src/main/resources/assets/frostiful/models/block/packed_snow/height1.json`
- texture 候选：`common/src/main/generated/assets/frostiful/models/block/packed_snow_block.json` 的 `/textures/end` → `frostiful:block/packed_snow_top` → `common/src/main/resources/assets/frostiful/textures/block/packed_snow_top.png`
- state 入口：`common/src/main/resources/assets/frostiful/blockstates/packed_snow_brick_stairs.json`，`{"bytes":7664,"fields":1,"variants":40}`
- model 入口：`common/src/main/resources/assets/frostiful/models/block/packed_snow/height1.json`，`{"bytes":1426,"fields":3,"elements":1,"index_uv":6,"uv":6}`
- bbmodel 入口：`bbmodels/FrostMunchkin.bbmodel`，`{"bytes":16846,"fields":16,"elements":15,"index_uv":103,"uv":90,"animations":1,"index_clip":1,"animators":3,"keyframes":9,"index_keyframe":9}`
- particles 入口：`common/src/main/resources/assets/frostiful/particles/wind.json`，`{"bytes":631,"fields":1}`
- recipe 入口：`common/src/main/resources/data/frostiful/recipe/frostology_cloak.json`，`{"bytes":566,"fields":5}`
- tag 入口：`common/src/main/generated/data/frostiful/tags/item/food_temperature/warm.json`，`{"bytes":3040,"fields":1}`
- data 入口：`common/src/gametest/resources/data/frostiful_test/gametest/structure/sun_lichen_tests.pathfinding.cold_sun_lichen.snbt`，`{"bytes":28610,"fields":28610}`

## Frostiful · `frostiful` · 1.21.1·声明线索

`bba89c9ef66c2fcdcd1de9948937d24342586547`，范围 `/`。939 路径，3540 引用行，其中 763 本片候选；81 解析异常或未支持。

`model` 247；`data` 183；`texture` 138；`tag` 120；`recipe` 65；`advancement` 63；`sounds` 43；`other` 34；`state` 25；`lang` 17；`particles` 3；`atlases` 1

- parent 候选：`src/main/resources/assets/frostiful/models/block/icicle/down_base.json` 的 `/parent` → `frostiful:block/icicle` → `src/main/resources/assets/frostiful/models/block/icicle.json`
- model 候选：`src/main/resources/assets/frostiful/blockstates/brittle_ice.json` 的 `/variants/cracking=0/model` → `frostiful:block/brittle_ice/cracked_0` → `src/main/resources/assets/frostiful/models/block/brittle_ice/cracked_0.json`
- texture 候选：`src/main/resources/assets/frostiful/models/block/brittle_ice/cracked_0.json` 的 `/textures/all` → `frostiful:block/brittle_ice/cracked_0` → `src/main/resources/assets/frostiful/textures/block/brittle_ice/cracked_0.png`
- state 入口：`src/main/resources/assets/frostiful/blockstates/packed_snow_brick_stairs.json`，`{"bytes":7664,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/frostiful/models/item/fur_padded_chainmail_chestplate.json`，`{"bytes":2022,"fields":3}`
- particles 入口：`src/main/resources/assets/frostiful/particles/heat_drain.json`，`{"bytes":127,"fields":1}`
- recipe 入口：`src/main/resources/data/frostiful/recipe/shapeless/fur_padding_from_ocelot_fur.json`，`{"bytes":828,"fields":4}`
- tag 入口：`src/main/resources/data/frostiful/tags/item/warm_foods.json`，`{"bytes":3638,"fields":2}`
- data 入口：`src/main/resources/data/frostiful/loot_table/blocks/packed_snow.json`，`{"bytes":35154,"fields":2}`

## Frostiful · `frostiful` · 1.21.1·声明线索

`c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa`，范围 `/`。937 路径，3539 引用行，其中 763 本片候选；82 解析异常或未支持。

`model` 247；`data` 182；`texture` 138；`tag` 120；`recipe` 65；`advancement` 63；`sounds` 43；`other` 33；`state` 25；`lang` 17；`particles` 3；`atlases` 1

- parent 候选：`src/main/resources/assets/frostiful/models/block/icicle/down_base.json` 的 `/parent` → `frostiful:block/icicle` → `src/main/resources/assets/frostiful/models/block/icicle.json`
- model 候选：`src/main/resources/assets/frostiful/blockstates/brittle_ice.json` 的 `/variants/cracking=0/model` → `frostiful:block/brittle_ice/cracked_0` → `src/main/resources/assets/frostiful/models/block/brittle_ice/cracked_0.json`
- texture 候选：`src/main/resources/assets/frostiful/models/block/brittle_ice/cracked_0.json` 的 `/textures/all` → `frostiful:block/brittle_ice/cracked_0` → `src/main/resources/assets/frostiful/textures/block/brittle_ice/cracked_0.png`
- state 入口：`src/main/resources/assets/frostiful/blockstates/packed_snow_brick_stairs.json`，`{"bytes":7664,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/frostiful/models/item/fur_padded_chainmail_chestplate.json`，`{"bytes":2022,"fields":3}`
- particles 入口：`src/main/resources/assets/frostiful/particles/heat_drain.json`，`{"bytes":127,"fields":1}`
- recipe 入口：`src/main/resources/data/frostiful/recipe/shapeless/fur_padding_from_ocelot_fur.json`，`{"bytes":828,"fields":4}`
- tag 入口：`src/main/resources/data/frostiful/tags/item/warm_foods.json`，`{"bytes":3638,"fields":2}`
- data 入口：`src/main/resources/data/frostiful/loot_table/blocks/packed_snow.json`，`{"bytes":35154,"fields":2}`

## GeckoLib · `geckolib` · HEAD·main

`e1510b7cf7057b80a726864110b66c9e36d7272b`，范围 `/`。28 路径，0 引用行，其中 0 本片候选；20 解析异常或未支持。

`other` 25；`texture` 2；`build` 1


## Immersive Aircraft / 沉浸式飞机 · `immersive-aircraft` · 1.21.1·声明线索, HEAD·1.21.1

`7690eb782e8ca3d652a628c8ef74018722f64b0e`，范围 `/`。296 路径，515 引用行，其中 30 本片候选；24 解析异常或未支持。

`lang` 121；`texture` 51；`model` 27；`recipe` 27；`data` 18；`sounds` 18；`other` 16；`bbmodel` 11；`tag` 5；`advancement` 1；`build` 1

- texture 候选：`common/src/main/resources/assets/immersive_aircraft/models/item/airship.json` 的 `/textures/layer0` → `immersive_aircraft:item/airship_color` → `common/src/main/resources/assets/immersive_aircraft/textures/item/airship_color.png`
- model 入口：`common/src/main/resources/assets/immersive_aircraft/models/item/cargo_airship.json`，`{"bytes":176,"fields":2}`
- bbmodel 入口：`common/src/main/resources/assets/immersive_aircraft/objects/warship.bbmodel`，`{"bytes":473871,"fields":14,"elements":241,"index_uv":1752,"uv":1519,"animations":1,"index_clip":1,"animators":16,"keyframes":16,"index_keyframe":16}`
- recipe 入口：`common/src/main/resources/data/immersive_aircraft/recipe/gyroscope_hud.json`，`{"bytes":739,"fields":4}`
- tag 入口：`common/src/main/resources/data/immersive_aircraft/tags/item/upgrades.json`，`{"bytes":511,"fields":2}`
- data 入口：`common/src/main/resources/data/immersive_aircraft/aircraft/bamboo_hopper.json`，`{"bytes":4238,"fields":6}`

## Immersive Portals / 沉浸式传送门 · `immersiveportals` · HEAD·1.21

`2b1d3546aa60c7d866adfcb7236fba136a8433cb`，范围 `/`。54 路径，14 引用行，其中 6 本片候选；8 解析异常或未支持。

`other` 14；`shaders` 13；`texture` 12；`lang` 7；`model` 4；`data` 2；`state` 2

- parent 候选：`src/main/resources/assets/immersive_portals/models/item/portal_helper.json` 的 `/parent` → `immersive_portals:block/portal_helper` → `src/main/resources/assets/immersive_portals/models/block/portal_helper.json`
- model 候选：`src/main/resources/assets/immersive_portals/blockstates/portal_helper.json` 的 `/variants//model` → `immersive_portals:block/portal_helper` → `src/main/resources/assets/immersive_portals/models/block/portal_helper.json`
- texture 候选：`src/main/resources/assets/immersive_portals/models/block/portal_helper.json` 的 `/textures/end` → `immersive_portals:block/portal_helper` → `src/main/resources/assets/immersive_portals/textures/block/portal_helper.png`
- state 入口：`src/main/resources/assets/immersive_portals/blockstates/nether_portal_block.json`，`{"bytes":226,"fields":1,"variants":3}`
- model 入口：`src/main/resources/assets/immersive_portals/models/block/portal_helper.json`，`{"bytes":166,"fields":2}`
- data 入口：`src/main/resources/data/immersive_portals/dimension_type/surface_type_bright.json`，`{"bytes":442,"fields":16}`

## Immersive Portals / 沉浸式传送门 · `immersiveportals` · 1.21.1·声明线索

`c655bc80405574c679f9e91cb6290c9a5edcfee9`，范围 `/`。54 路径，14 引用行，其中 6 本片候选；8 解析异常或未支持。

`other` 14；`shaders` 13；`texture` 12；`lang` 7；`model` 4；`data` 2；`state` 2

- parent 候选：`src/main/resources/assets/immersive_portals/models/item/portal_helper.json` 的 `/parent` → `immersive_portals:block/portal_helper` → `src/main/resources/assets/immersive_portals/models/block/portal_helper.json`
- model 候选：`src/main/resources/assets/immersive_portals/blockstates/portal_helper.json` 的 `/variants//model` → `immersive_portals:block/portal_helper` → `src/main/resources/assets/immersive_portals/models/block/portal_helper.json`
- texture 候选：`src/main/resources/assets/immersive_portals/models/block/portal_helper.json` 的 `/textures/end` → `immersive_portals:block/portal_helper` → `src/main/resources/assets/immersive_portals/textures/block/portal_helper.png`
- state 入口：`src/main/resources/assets/immersive_portals/blockstates/nether_portal_block.json`，`{"bytes":226,"fields":1,"variants":3}`
- model 入口：`src/main/resources/assets/immersive_portals/models/block/portal_helper.json`，`{"bytes":166,"fields":2}`
- data 入口：`src/main/resources/data/immersive_portals/dimension_type/surface_type_bright.json`，`{"bytes":442,"fields":16}`

## Integrated Dynamics / 集成动力 · `integrated-dynamics` · 1.21.1·声明线索

`5d40bfa5a14f2e69caa9554503609a733c506bab`，范围 `/`。1966 路径，5072 引用行，其中 1247 本片候选；30 解析异常或未支持。

`other` 603；`model` 477；`texture` 315；`recipe` 300；`state` 66；`tag` 60；`data` 55；`advancement` 46；`lang` 30；`animation` 7；`sounds` 5；`atlases` 1；`build` 1

- parent 候选：`src/main/resources/assets/integrateddynamics/models/block/mechanical_drying_basin_on.json` 的 `/parent` → `integrateddynamics:block/mechanical_drying_basin` → `src/main/resources/assets/integrateddynamics/models/block/mechanical_drying_basin.json`
- model 候选：`src/main/resources/assets/integrateddynamics/blockstates/block_liquid_chorus.json` 的 `/variants//model` → `integrateddynamics:block/liquid_chorus` → `src/main/resources/assets/integrateddynamics/models/block/liquid_chorus.json`
- texture 候选：`src/main/resources/assets/integrateddynamics/models/aspect/read/any/network/value.json` 的 `/textures/layer0` → `integrateddynamics:aspect/read/any/network/value` → `src/main/resources/assets/integrateddynamics/textures/aspect/read/any/network/value.png`
- state 入口：`src/main/resources/assets/integrateddynamics/blockstates/crystalized_chorus_block_stairs.json`，`{"bytes":6129,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/integrateddynamics/models/block/mechanical_drying_basin.json`，`{"bytes":14381,"fields":4,"elements":19,"index_uv":92,"uv":92}`
- animation 入口：`src/main/resources/assets/integrateddynamics/textures/block/liquid_chorus_still.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/data/integrateddynamics/recipe/mechanical_squeezer/ore/raw_aluminum.json`，`{"bytes":846,"fields":5}`
- tag 入口：`src/main/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":1306,"fields":2}`
- data 入口：`src/main/resources/data/integrateddynamics/info/on_the_dynamics_of_integration.xml`，`{"bytes":58005,"fields":58005}`

## Integrated Dynamics / 集成动力 · `integrated-dynamics` · HEAD·master-26-lts

`a3cf36304dc1cd2d9196c201101b2949434910ac`，范围 `/`。2124 路径，5337 引用行，其中 1358 本片候选；29 解析异常或未支持。

`other` 637；`model` 488；`texture` 315；`recipe` 304；`data` 81；`items` 80；`state` 66；`tag` 62；`advancement` 46；`lang` 30；`animation` 7；`sounds` 5；`atlases` 2；`build` 1

- parent 候选：`src/main/resources/assets/integrateddynamics/models/block/mechanical_drying_basin_on.json` 的 `/parent` → `integrateddynamics:block/mechanical_drying_basin` → `src/main/resources/assets/integrateddynamics/models/block/mechanical_drying_basin.json`
- model 候选：`src/main/resources/assets/integrateddynamics/blockstates/block_liquid_chorus.json` 的 `/variants//model` → `integrateddynamics:block/liquid_chorus` → `src/main/resources/assets/integrateddynamics/models/block/liquid_chorus.json`
- texture 候选：`src/main/resources/assets/integrateddynamics/models/aspect/read/any/network/value.json` 的 `/textures/layer0` → `integrateddynamics:aspect/read/any/network/value` → `src/main/resources/assets/integrateddynamics/textures/aspect/read/any/network/value.png`
- state 入口：`src/main/resources/assets/integrateddynamics/blockstates/crystalized_chorus_block_stairs.json`，`{"bytes":6129,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/integrateddynamics/models/block/mechanical_drying_basin.json`，`{"bytes":14381,"fields":4,"elements":19,"index_uv":92,"uv":92}`
- animation 入口：`src/main/resources/assets/integrateddynamics/textures/block/liquid_chorus_still.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/data/integrateddynamics/recipe/mechanical_squeezer/ore/raw_aluminum.json`，`{"bytes":828,"fields":5}`
- tag 入口：`src/main/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":1306,"fields":2}`
- data 入口：`src/main/resources/data/integrateddynamics/info/on_the_dynamics_of_integration.xml`，`{"bytes":58005,"fields":58005}`

## Malum / 灵灾 · `malum` · 1.21.1·声明线索, HEAD·1.21.1

`1b42436afa375ef073bcf828d3f740854f53d7bb`，范围 `/`。9023 路径，37140 引用行，其中 9065 本片候选；1093 解析异常或未支持。

`model` 1860；`texture` 1774；`data` 1479；`sounds` 1053；`recipe` 989；`advancement` 897；`state` 474；`tag` 334；`other` 46；`bbmodel` 38；`particles` 27；`shaders` 20；`texture_meta` 17；`lang` 8；`animation` 6；`build` 1

- parent 候选：`src/generated/resources/assets/malum/models/block/black_runewood_poppet_pillow.json` 的 `/parent` → `malum:block/poppet_pillow` → `src/main/resources/assets/malum/models/block/poppet_pillow.json`
- model 候选：`src/generated/resources/assets/malum/blockstates/aerial_spirited_glass.json` 的 `/variants//model` → `malum:block/aerial_spirited_glass` → `src/generated/resources/assets/malum/models/block/aerial_spirited_glass.json`
- texture 候选：`src/generated/resources/assets/malum/models/block/aerial_spirited_glass.json` 的 `/textures/all` → `malum:block/building/spirited_glass/aerial_spirited_glass` → `src/main/resources/assets/malum/textures/block/building/spirited_glass/aerial_spirited_glass.png`
- state 入口：`src/generated/resources/assets/malum/blockstates/wind_tunnel.json`，`{"bytes":62649,"fields":1,"variants":384}`
- model 入口：`src/main/resources/assets/malum/models/block/soulbinding_brazier.json`，`{"bytes":11832,"fields":6,"elements":34,"index_uv":113,"uv":113}`
- animation 入口：`src/main/resources/assets/malum/textures/block/enscription/weeping_well.png.mcmeta`，`{"bytes":75,"fields":1}`
- bbmodel 入口：`external/blockbench/cultists/evangelist.bbmodel`，`{"bytes":293403,"fields":18,"elements":54,"index_uv":377,"uv":324,"animations":14,"index_clip":14,"animators":188,"keyframes":1152,"index_keyframe":1152}`
- particles 入口：`src/main/resources/assets/malum/particles/strange_smoke.json`，`{"bytes":765,"fields":1}`
- recipe 入口：`src/generated/resources/data/malum/recipe/soul_binding/authority_of_the_inverted_heart.json`，`{"bytes":971,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":10915,"fields":1}`
- data 入口：`src/main/resources/data/malum/structure/weeping_well/entry/weeping_well_entry_0.nbt`，`{"bytes":48076,"fields":0}`

## Mekanism / 通用机械 · `mekanism` · HEAD·26.3

`9801efb44db2adbdda8864ab90e449fa226656be`，范围 `/`。13350 路径，70618 引用行，其中 6064 本片候选；218 解析异常或未支持。

`recipe` 3959；`advancement` 3635；`texture` 1394；`items` 763；`model` 754；`tag` 718；`data` 701；`state` 500；`other` 432；`lang` 328；`sounds` 57；`texture_meta` 38；`animation` 34；`obj` 10；`bbmodel` 9；`atlases` 5；`particles` 5；`build` 4；`shaders` 4

- parent 候选：`src/additions/resources/assets/mekanismadditions/models/block/plastic/block.json` 的 `/parent` → `mekanism:block/colored_cube` → `src/main/resources/assets/mekanism/models/block/colored_cube.json`
- model 候选：`src/additions/resources/assets/mekanismadditions/blockstates/obsidian_tnt.json` 的 `/variants//model` → `mekanismadditions:block/obsidian_tnt` → `src/additions/resources/assets/mekanismadditions/models/block/obsidian_tnt.json`
- texture 候选：`src/additions/resources/assets/mekanismadditions/models/block/glow_panel.json` 的 `/textures/all` → `mekanismadditions:block/glow_panel` → `src/additions/resources/assets/mekanismadditions/textures/block/glow_panel.png`
- state 入口：`src/datagen/generated/mekanismadditions/assets/mekanismadditions/blockstates/aqua_plastic_transparent_stairs.json`，`{"bytes":6734,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/mekanism/models/transmitter_contents.blend`，`{"bytes":694088,"fields":0}`
- animation 入口：`src/main/resources/assets/mekanism/textures/item/pellet_antimatter.png.mcmeta`，`{"bytes":379,"fields":1,"frames":28}`
- bbmodel 入口：`src/main/resources/assets/mekanism/models/entity/mekasuit.bbmodel`，`{"bytes":88887,"fields":14,"elements":126,"index_uv":756,"uv":756}`
- particles 入口：`src/main/resources/assets/mekanism/particles/jetpack_smoke.json`，`{"bytes":238,"fields":1}`
- recipe 入口：`src/datagen/generated/mekanismadditions/assets/emi/recipe/defaults/mekanismadditions.json`，`{"bytes":13736,"fields":1}`
- tag 入口：`src/datagen/generated/mekanismadditions/data/c/tags/item/dyeable/simple/redyeable.json`，`{"bytes":13734,"fields":1}`
- data 入口：`src/datagen/generated/mekanism/data/mekanism/computer_help/methods.json`，`{"bytes":177601,"fields":96}`

## Mekanism / 通用机械 · `mekanism` · 1.21.1·声明线索

`a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80`，范围 `/`。8539 路径，38448 引用行，其中 6140 本片候选；176 解析异常或未支持。

`recipe` 3455；`model` 1476；`texture` 1283；`data` 605；`state` 501；`tag` 487；`lang` 320；`advancement` 112；`other` 107；`texture_meta` 67；`sounds` 57；`animation` 34；`shaders` 9；`obj` 8；`atlases` 5；`particles` 5；`bbmodel` 4；`build` 4

- parent 候选：`src/additions/resources/assets/mekanismadditions/models/block/plastic/block.json` 的 `/parent` → `mekanism:block/colored_cube` → `src/main/resources/assets/mekanism/models/block/colored_cube.json`
- model 候选：`src/additions/resources/assets/mekanismadditions/blockstates/obsidian_tnt.json` 的 `/variants//model` → `mekanismadditions:block/obsidian_tnt` → `src/additions/resources/assets/mekanismadditions/models/block/obsidian_tnt.json`
- texture 候选：`src/additions/resources/assets/mekanismadditions/models/block/glow_panel.json` 的 `/textures/all` → `mekanismadditions:block/glow_panel` → `src/additions/resources/assets/mekanismadditions/textures/block/glow_panel.png`
- state 入口：`src/datagen/generated/mekanismadditions/assets/mekanismadditions/blockstates/aqua_plastic_transparent_stairs.json`，`{"bytes":6734,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/mekanism/models/transmitter_contents.blend`，`{"bytes":694088,"fields":0}`
- animation 入口：`src/main/resources/assets/mekanism/textures/item/pellet_antimatter.png.mcmeta`，`{"bytes":379,"fields":1,"frames":28}`
- bbmodel 入口：`src/main/resources/assets/mekanism/models/entity/mekasuit.bbmodel`，`{"bytes":76393,"fields":11,"elements":124,"index_uv":744,"uv":744}`
- particles 入口：`src/main/resources/assets/mekanism/particles/jetpack_smoke.json`，`{"bytes":238,"fields":1}`
- recipe 入口：`src/datagen/generated/mekanismadditions/assets/emi/recipe/defaults/mekanismadditions.json`，`{"bytes":13736,"fields":1}`
- tag 入口：`src/datagen/generated/mekanismadditions/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":12256,"fields":1}`
- data 入口：`src/datagen/generated/mekanism/data/mekanism/computer_help/methods.json`，`{"bytes":175626,"fields":96}`

## Minecraft Comes Alive Reborn / 虚拟人生重生 · `minecraft-comes-alive-reborn` · HEAD·1.21.1

`1349336790f6286388b956ca7f067744e5f3ea0d`，范围 `/`。2691 路径，4836 引用行，其中 540 本片候选；116 解析异常或未支持。

`texture` 1317；`data` 312；`model` 280；`recipe` 226；`advancement` 221；`lang` 141；`sounds` 102；`other` 44；`tag` 21；`state` 15；`shaders` 4；`build` 3；`animation` 2；`particles` 2；`texture_meta` 1

- parent 候选：`common/src/main/resources/assets/mca/models/item/cobblestone_slanted_headstone.json` 的 `/parent` → `mca:block/cobblestone_slanted_headstone` → `common/src/main/resources/assets/mca/models/block/cobblestone_slanted_headstone.json`
- model 候选：`common/src/main/resources/assets/mca/blockstates/cobblestone_slanted_headstone.json` 的 `/variants/facing=east/model` → `mca:block/cobblestone_slanted_headstone` → `common/src/main/resources/assets/mca/models/block/cobblestone_slanted_headstone.json`
- texture 候选：`common/src/generated/resources/assets/mca/models/item/black_acacia_crib.json` 的 `/textures/layer0` → `mca:item/crib/beds/black` → `common/src/main/resources/assets/mca/textures/item/crib/beds/black.png`
- state 入口：`common/src/main/resources/assets/mca/blockstates/infernal_flame.json`，`{"bytes":1899,"fields":1,"multipart":5}`
- model 入口：`common/src/main/resources/assets/mca/models/item/villager_tracker.json`，`{"bytes":2828,"fields":3}`
- animation 入口：`common/src/main/resources/assets/mca/textures/item/baby_boy.png.mcmeta`，`{"bytes":48,"fields":1}`
- particles 入口：`common/src/main/resources/assets/mca/particles/neg_interaction.json`，`{"bytes":53,"fields":1}`
- recipe 入口：`common/src/generated/resources/data/mca/recipe/light_blue_dark_oak_crib.json`，`{"bytes":416,"fields":6}`
- tag 入口：`common/src/main/resources/data/mca/tags/block/iron_doors.json`，`{"bytes":757,"fields":2}`
- data 入口：`common/src/main/resources/data/mca/mca_names/china/female.json`，`{"bytes":143448,"fields":7334}`

## Minecraft Comes Alive Reborn / 虚拟人生重生 · `minecraft-comes-alive-reborn` · 1.21.1·声明线索

`9df834dcf8320213cd060ef014531d7b1492bcf6`，范围 `/`。2715 路径，4933 引用行，其中 540 本片候选；126 解析异常或未支持。

`texture` 1323；`data` 331；`model` 280；`recipe` 226；`advancement` 221；`lang` 141；`sounds` 102；`other` 42；`tag` 22；`state` 15；`shaders` 4；`build` 3；`animation` 2；`particles` 2；`texture_meta` 1

- parent 候选：`common/src/main/resources/assets/mca/models/item/cobblestone_slanted_headstone.json` 的 `/parent` → `mca:block/cobblestone_slanted_headstone` → `common/src/main/resources/assets/mca/models/block/cobblestone_slanted_headstone.json`
- model 候选：`common/src/main/resources/assets/mca/blockstates/cobblestone_slanted_headstone.json` 的 `/variants/facing=east/model` → `mca:block/cobblestone_slanted_headstone` → `common/src/main/resources/assets/mca/models/block/cobblestone_slanted_headstone.json`
- texture 候选：`common/src/generated/resources/assets/mca/models/item/black_acacia_crib.json` 的 `/textures/layer0` → `mca:item/crib/beds/black` → `common/src/main/resources/assets/mca/textures/item/crib/beds/black.png`
- state 入口：`common/src/main/resources/assets/mca/blockstates/infernal_flame.json`，`{"bytes":1899,"fields":1,"multipart":5}`
- model 入口：`common/src/main/resources/assets/mca/models/item/villager_tracker.json`，`{"bytes":2828,"fields":3}`
- animation 入口：`common/src/main/resources/assets/mca/textures/item/baby_boy.png.mcmeta`，`{"bytes":48,"fields":1}`
- particles 入口：`common/src/main/resources/assets/mca/particles/neg_interaction.json`，`{"bytes":53,"fields":1}`
- recipe 入口：`common/src/generated/resources/data/mca/recipe/light_blue_dark_oak_crib.json`，`{"bytes":416,"fields":6}`
- tag 入口：`common/src/main/resources/data/mca/tags/block/iron_doors.json`，`{"bytes":757,"fields":2}`
- data 入口：`neoforge/src/main/resources/data/mca/gametest/reported_slab_tower_probe.snbt`，`{"bytes":501099,"fields":501099}`

## Modern Industrialization / 现代工业化 · `modern-industrialization` · HEAD·1.21.x

`2743abdc5b7b6b9f255936186acacf8ca5815e5c`，范围 `/`。7016 路径，19101 引用行，其中 1160 本片候选；21 解析异常或未支持。

`recipe` 3193；`model` 1108；`texture` 1108；`tag` 490；`other` 341；`state` 306；`data` 286；`animation` 95；`advancement` 72；`lang` 14；`shaders` 2；`atlases` 1

- parent 候选：`src/generated/resources/assets/modern_industrialization/models/block/aluminum_tank.json` 的 `/parent` → `modern_industrialization:base/tank` → `src/main/resources/assets/modern_industrialization/models/base/tank.json`
- model 候选：`src/generated/resources/assets/modern_industrialization/blockstates/advanced_fluid_input_hatch.json` 的 `/variants//model` → `modern_industrialization:block/advanced_fluid_input_hatch` → `src/generated/resources/assets/modern_industrialization/models/block/advanced_fluid_input_hatch.json`
- texture 候选：`src/generated/resources/assets/modern_industrialization/models/block/advanced_machine_casing.json` 的 `/textures/all` → `modern_industrialization:block/advanced_machine_casing` → `src/generated/resources/assets/modern_industrialization/textures/block/advanced_machine_casing.png`
- state 入口：`src/generated/resources/assets/modern_industrialization/blockstates/high_pressure_advanced_large_steam_boiler.json`，`{"bytes":135,"fields":1,"variants":1}`
- model 入口：`src/main/resources/assets/modern_industrialization/models/base/tank.json`，`{"bytes":25579,"fields":5,"elements":49,"index_uv":294,"uv":294}`
- animation 入口：`src/generated/resources/assets/modern_industrialization/textures/fluid/soldering_alloy_still.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/data/modern_industrialization/recipe/quarry/steel.json`，`{"bytes":1429,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":12024,"fields":1}`
- data 入口：`src/main/resources/data/modern_industrialization/structure/empty.snbt`，`{"bytes":26227,"fields":26227}`

## Modern Industrialization / 现代工业化 · `modern-industrialization` · 1.21.1·声明线索

`8f085cc9cef82169047c06f5d67c17af0fb42d76`，范围 `/`。7016 路径，19101 引用行，其中 1160 本片候选；21 解析异常或未支持。

`recipe` 3193；`model` 1108；`texture` 1108；`tag` 490；`other` 341；`state` 306；`data` 286；`animation` 95；`advancement` 72；`lang` 14；`shaders` 2；`atlases` 1

- parent 候选：`src/generated/resources/assets/modern_industrialization/models/block/aluminum_tank.json` 的 `/parent` → `modern_industrialization:base/tank` → `src/main/resources/assets/modern_industrialization/models/base/tank.json`
- model 候选：`src/generated/resources/assets/modern_industrialization/blockstates/advanced_fluid_input_hatch.json` 的 `/variants//model` → `modern_industrialization:block/advanced_fluid_input_hatch` → `src/generated/resources/assets/modern_industrialization/models/block/advanced_fluid_input_hatch.json`
- texture 候选：`src/generated/resources/assets/modern_industrialization/models/block/advanced_machine_casing.json` 的 `/textures/all` → `modern_industrialization:block/advanced_machine_casing` → `src/generated/resources/assets/modern_industrialization/textures/block/advanced_machine_casing.png`
- state 入口：`src/generated/resources/assets/modern_industrialization/blockstates/high_pressure_advanced_large_steam_boiler.json`，`{"bytes":135,"fields":1,"variants":1}`
- model 入口：`src/main/resources/assets/modern_industrialization/models/base/tank.json`，`{"bytes":25579,"fields":5,"elements":49,"index_uv":294,"uv":294}`
- animation 入口：`src/generated/resources/assets/modern_industrialization/textures/fluid/soldering_alloy_still.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- recipe 入口：`src/main/resources/data/modern_industrialization/recipe/quarry/steel.json`，`{"bytes":1429,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":12024,"fields":1}`
- data 入口：`src/main/resources/data/modern_industrialization/structure/empty.snbt`，`{"bytes":26227,"fields":26227}`

## Moog’s Voyager Structures · `moogs-voyager-structures` · 1.21.1·共用数据包, 26.4·共用数据包, HEAD·1.21-datapack

`ddbbcd88e0c0f855c782c67da5db173e00984822`，范围 `/`。929 路径，6138 引用行，其中 0 本片候选；384 解析异常或未支持。

`data` 842；`other` 34；`tag` 28；`advancement` 22；`build` 1；`lang` 1；`texture` 1

- tag 入口：`src/main/resources/data/mvs/tags/worldgen/biome/is_snowy.json`，`{"bytes":311,"fields":1}`
- data 入口：`src/main/resources/data/mvs/structure/1_21_0/jungle_tower/base.nbt`，`{"bytes":259781,"fields":0}`

## Mutant Monsters / 突变怪物 · `mutant-monsters` · 1.21.1·待核

`15e00d5b8cacfffeafc484a28743897ba03cec13`，范围 `/`。224 路径，443 引用行，其中 37 本片候选；66 解析异常或未支持。

`texture` 46；`sounds` 41；`model` 31；`other` 28；`tag` 26；`data` 20；`advancement` 14；`lang` 7；`recipe` 6；`particles` 2；`state` 2；`build` 1

- parent 候选：`Common/src/generated/resources/assets/mutantmonsters/models/item/mutant_creeper_spawn_egg.json` 的 `/parent` → `mutantmonsters:item/template_spawn_egg` → `Common/src/generated/resources/assets/mutantmonsters/models/item/template_spawn_egg.json`
- model 候选：`Common/src/generated/resources/assets/minecraft/models/item/lingering_potion.json` 的 `/overrides/0/model` → `mutantmonsters:item/lingering_chemical_x` → `Common/src/generated/resources/assets/mutantmonsters/models/item/lingering_chemical_x.json`
- texture 候选：`Common/src/generated/resources/assets/mutantmonsters/models/item/chemical_x.json` 的 `/textures/layer0` → `mutantmonsters:item/potion_overlay` → `Common/src/main/resources/assets/mutantmonsters/textures/item/potion_overlay.png`
- state 入口：`Common/src/generated/resources/assets/mutantmonsters/blockstates/mutant_skeleton_skull.json`，`{"bytes":89,"fields":1,"variants":1}`
- model 入口：`Common/src/main/resources/assets/mutantmonsters/models/item/hulk_hammer_in_hand.json`，`{"bytes":7717,"fields":5,"elements":12,"index_uv":72,"uv":72}`
- particles 入口：`Common/src/generated/resources/assets/mutantmonsters/particles/endersoul.json`，`{"bytes":249,"fields":1}`
- recipe 入口：`Common/src/generated/resources/data/mutantmonsters/recipe/mutant_skeleton_arms.json`，`{"bytes":386,"fields":5}`
- tag 入口：`Common/src/generated/resources/data/mutantmonsters/tags/block/endersoul_hand_holdable_immune.json`，`{"bytes":505,"fields":1}`
- data 入口：`Common/src/generated/resources/data/mutantmonsters/loot_table/entities/creeper_minion.json`，`{"bytes":897,"fields":3}`

## Mutant Monsters / 突变怪物 · `mutant-monsters` · HEAD·main

`b1f3fb60b839f900ea554d46ae97deef4aa35131`，范围 `/`。15 路径，0 引用行，其中 0 本片候选；3 解析异常或未支持。

`other` 13；`texture` 2


## Neo Origins · `neo-origins` · 1.21.1·声明线索

`4363c0b8a9d2269a76eab10fced1e7e056bba59d`，范围 `/`。1663 路径，30869 引用行，其中 26 本片候选；93 解析异常或未支持。

`data` 1308；`other` 214；`texture` 49；`tag` 39；`lang` 14；`build` 11；`model` 8；`animation` 6；`items` 6；`geometry` 3；`recipe` 3；`state` 2

- model 候选：`src/main/resources/assets/neoorigins/blockstates/temporary_cobweb.json` 的 `/variants//model` → `neoorigins:block/temporary_cobweb` → `src/main/resources/assets/neoorigins/models/block/temporary_cobweb.json`
- texture 候选：`src/main/resources/assets/neoorigins/models/item/gold_orb.json` 的 `/textures/0` → `neoorigins:item/gold_orb_anim` → `src/main/resources/assets/neoorigins/textures/item/gold_orb_anim.png`
- state 入口：`src/main/resources/assets/neoorigins/blockstates/temporary_cobweb.json`，`{"bytes":98,"fields":1,"variants":1}`
- model 入口：`src/main/resources/assets/neoorigins/geo/spectral_sword.bakedmesh`，`{"bytes":279564,"fields":0}`
- geometry 入口：`src/main/resources/assets/neoorigins/geo/tornado.geo.json`，`{"bytes":550489,"fields":2,"bones":30,"index_bone":30,"cubes":7936,"index_uv":7936,"uv":7936}`
- animation 入口：`src/main/resources/assets/neoorigins/textures/item/gold_orb_anim.png.mcmeta`，`{"bytes":43,"fields":1}`
- recipe 入口：`src/main/resources/data/neoorigins/recipe/classic_arachnid_web_crafting.json`，`{"bytes":490,"fields":3}`
- tag 入口：`datapacks/thfox-origin/data/thfox/tags/entity_type/danger.json`，`{"bytes":1010,"fields":1}`
- data 入口：`website/src/lib/data/vanilla/26.4.json`，`{"bytes":76603,"fields":9}`

## Neo Origins · `neo-origins` · HEAD·master

`59358a52a0f0a72bae106bf64e3af51a5b7d2b40`，范围 `/`。1545 路径，10022 引用行，其中 26 本片候选；14 解析异常或未支持。

`data` 1286；`other` 128；`texture` 40；`tag` 39；`lang` 14；`build` 10；`model` 8；`animation` 6；`items` 6；`geometry` 3；`recipe` 3；`state` 2

- model 候选：`src/main/resources/assets/neoorigins/blockstates/temporary_cobweb.json` 的 `/variants//model` → `neoorigins:block/temporary_cobweb` → `src/main/resources/assets/neoorigins/models/block/temporary_cobweb.json`
- texture 候选：`src/main/resources/assets/neoorigins/models/item/gold_orb.json` 的 `/textures/0` → `neoorigins:item/gold_orb_anim` → `src/main/resources/assets/neoorigins/textures/item/gold_orb_anim.png`
- state 入口：`src/main/resources/assets/neoorigins/blockstates/temporary_cobweb.json`，`{"bytes":98,"fields":1,"variants":1}`
- model 入口：`src/main/resources/assets/neoorigins/geo/spectral_sword.bakedmesh`，`{"bytes":279564,"fields":0}`
- geometry 入口：`src/main/resources/assets/neoorigins/geo/tornado.geo.json`，`{"bytes":550489,"fields":2,"bones":30,"index_bone":30,"cubes":7936,"index_uv":7936,"uv":7936}`
- animation 入口：`src/main/resources/assets/neoorigins/textures/item/gold_orb_anim.png.mcmeta`，`{"bytes":43,"fields":1}`
- recipe 入口：`src/main/resources/data/neoorigins/recipe/classic_arachnid_web_crafting.json`，`{"bytes":434,"fields":3}`
- tag 入口：`datapacks/thfox-origin/data/thfox/tags/entity_type/danger.json`，`{"bytes":1010,"fields":1}`
- data 入口：`datapacks/thfox-origin/data/thfox/origins/origins/fox.json`，`{"bytes":3735,"fields":8}`

## Neo Origins · `neo-origins` · 26.4·声明线索

`b70009b4e4e8348df4c127918f5de6cce4b441a6`，范围 `/`。1544 路径，10003 引用行，其中 26 本片候选；14 解析异常或未支持。

`data` 1286；`other` 127；`texture` 40；`tag` 39；`lang` 14；`build` 10；`model` 8；`animation` 6；`items` 6；`geometry` 3；`recipe` 3；`state` 2

- model 候选：`src/main/resources/assets/neoorigins/blockstates/temporary_cobweb.json` 的 `/variants//model` → `neoorigins:block/temporary_cobweb` → `src/main/resources/assets/neoorigins/models/block/temporary_cobweb.json`
- texture 候选：`src/main/resources/assets/neoorigins/models/item/gold_orb.json` 的 `/textures/0` → `neoorigins:item/gold_orb_anim` → `src/main/resources/assets/neoorigins/textures/item/gold_orb_anim.png`
- state 入口：`src/main/resources/assets/neoorigins/blockstates/temporary_cobweb.json`，`{"bytes":98,"fields":1,"variants":1}`
- model 入口：`src/main/resources/assets/neoorigins/geo/spectral_sword.bakedmesh`，`{"bytes":279564,"fields":0}`
- geometry 入口：`src/main/resources/assets/neoorigins/geo/tornado.geo.json`，`{"bytes":550489,"fields":2,"bones":30,"index_bone":30,"cubes":7936,"index_uv":7936,"uv":7936}`
- animation 入口：`src/main/resources/assets/neoorigins/textures/item/gold_orb_anim.png.mcmeta`，`{"bytes":43,"fields":1}`
- recipe 入口：`src/main/resources/data/neoorigins/recipe/classic_arachnid_web_crafting.json`，`{"bytes":434,"fields":3}`
- tag 入口：`datapacks/thfox-origin/data/thfox/tags/entity_type/danger.json`，`{"bytes":1010,"fields":1}`
- data 入口：`datapacks/thfox-origin/data/thfox/origins/origins/fox.json`，`{"bytes":3735,"fields":8}`

## Occultism / 神秘学 · `occultism` · HEAD·version/26.1.2

`42904fa1c474627000a944907f327b6074f7b784`，范围 `/`。6384 路径，34321 引用行，其中 4036 本片候选；15 解析异常或未支持。

`data` 1490；`advancement` 1168；`recipe` 960；`model` 872；`items` 593；`texture` 587；`tag` 420；`state` 179；`animation` 49；`geometry` 21；`other` 19；`lang` 11；`sounds` 9；`particles` 5；`texture_meta` 1

- parent 候选：`src/generated/resources/assets/occultism/models/block/chalk_glyph/0.json` 的 `/parent` → `occultism:block/chalk_glyph/chalk_glyph` → `src/main/resources/assets/occultism/models/block/chalk_glyph/chalk_glyph.json`
- model 候选：`src/generated/resources/assets/occultism/blockstates/chalk_glyph_black.json` 的 `/variants/facing=east,sign=0/model` → `occultism:block/chalk_glyph/preview` → `src/main/resources/assets/occultism/models/block/chalk_glyph/preview.json`
- texture 候选：`src/generated/resources/assets/occultism/models/block/chalk_glyph/1.json` 的 `/textures/texture` → `occultism:block/chalk_glyph/1` → `src/main/resources/assets/occultism/textures/block/chalk_glyph/1.png`
- state 入口：`src/generated/resources/assets/occultism/blockstates/otherplanks_shelf.json`，`{"bytes":7069,"fields":1,"multipart":24}`
- model 入口：`src/main/resources/assets/occultism/models/item/dimensional_matrix.json`，`{"bytes":45274,"fields":7,"elements":27,"index_uv":162,"uv":162}`
- geometry 入口：`src/main/resources/assets/occultism/geckolib/models/dimensional_matrix.geo.json`，`{"bytes":52917,"fields":2,"bones":28,"index_bone":28,"cubes":27,"index_uv":189,"uv":189}`
- animation 入口：`src/main/resources/assets/occultism/geckolib/animations/dimensional_matrix.animation.json`，`{"bytes":51845,"fields":2,"animations":1,"index_clip":1,"bones":26,"index_bone":26,"index_track":52,"index_keyframe":304}`
- particles 入口：`src/main/resources/assets/occultism/particles/ritual_waiting.json`，`{"bytes":249,"fields":1}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/occultism.json`，`{"bytes":4082,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":3711,"fields":1}`
- data 入口：`src/generated/resources/data/occultism/modonomicon/research/dictionary_of_spirits/hooks.json`，`{"bytes":14983,"fields":51}`

## Occultism / 神秘学 · `occultism` · 1.21.1·声明线索

`ed24ee03c4d812411411e48a6b20fa2ba21b6a5e`，范围 `/`。4494 路径，30713 引用行，其中 3798 本片候选；13 解析异常或未支持。

`advancement` 1131；`recipe` 934；`model` 834；`data` 478；`texture` 447；`tag` 356；`state` 164；`animation` 46；`gecko_import` 35；`geometry` 21；`other` 19；`lang` 10；`shaders` 7；`sounds` 7；`particles` 5

- parent 候选：`src/generated/resources/assets/occultism/models/block/chalk_glyph/0.json` 的 `/parent` → `occultism:block/chalk_glyph/chalk_glyph` → `src/main/resources/assets/occultism/models/block/chalk_glyph/chalk_glyph.json`
- model 候选：`src/generated/resources/assets/occultism/blockstates/chalk_glyph_black.json` 的 `/variants/facing=east,sign=0/model` → `occultism:block/chalk_glyph/0` → `src/generated/resources/assets/occultism/models/block/chalk_glyph/0.json`
- texture 候选：`src/generated/resources/assets/occultism/models/block/chalk_glyph/0.json` 的 `/textures/texture` → `occultism:block/chalk_glyph/0` → `src/main/resources/assets/occultism/textures/block/chalk_glyph/0.png`
- locator_candidate 候选：`src/main/java/com/klikli_dev/occultism/client/model/entity/AfritWildModel.java` 的 `34` → `afrit` → `src/main/resources/assets/occultism/animations/entity/afrit.animation.json`
- state 入口：`src/generated/resources/assets/occultism/blockstates/entity_wormhole_dark.json`，`{"bytes":44896,"fields":1,"variants":324}`
- model 入口：`src/main/resources/assets/occultism/models/item/dimensional_matrix.json`，`{"bytes":45274,"fields":7,"elements":27,"index_uv":162,"uv":162}`
- geometry 入口：`src/main/resources/assets/occultism/geo/dimensional_matrix.geo.json`，`{"bytes":27333,"fields":2,"bones":28,"index_bone":28,"cubes":27,"index_uv":189,"uv":189}`
- animation 入口：`src/main/resources/assets/occultism/animations/dimensional_matrix.animation.json`，`{"bytes":29405,"fields":2,"animations":1,"index_clip":1,"bones":26,"index_bone":26,"index_track":52,"index_keyframe":304}`
- gecko_import 入口：`src/main/java/com/klikli_dev/occultism/common/blockentity/StorageControllerBlockEntity.java`，`{"bytes":31021,"controller_lines":4}`
- particles 入口：`src/main/resources/assets/occultism/particles/ritual_waiting.json`，`{"bytes":249,"fields":1}`
- recipe 入口：`src/main/resources/assets/emi/recipe/defaults/occultism.json`，`{"bytes":4082,"fields":1}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":3303,"fields":1}`
- data 入口：`src/generated/resources/data/occultism/loot_table/entities/possessed_blaze.json`，`{"bytes":6995,"fields":3}`

## PlayerRevive · `playerrevive` · 26.4·待核

`190538e0b32e01955544d8a93616c57142d9f16e`，范围 `/`。25 路径，4 引用行，其中 0 本片候选；6 解析异常或未支持。

`lang` 13；`sounds` 5；`other` 4；`build` 1；`data` 1；`texture` 1

- data 入口：`src/main/resources/data/playerrevive/damage_type/bled_to_death.json`，`{"bytes":90,"fields":3}`

## PlayerRevive · `playerrevive` · 1.21.1·待核, HEAD·1.21

`94c790133e9193389a9f14bc901995dc7de789f2`，范围 `/`。29 路径，9 引用行，其中 0 本片候选；6 解析异常或未支持。

`lang` 13；`sounds` 5；`other` 4；`shaders` 4；`build` 1；`data` 1；`texture` 1

- data 入口：`src/main/resources/data/playerrevive/damage_type/bled_to_death.json`，`{"bytes":90,"fields":3}`

## PneumaticCraft: Repressurized / 气动工艺 · `pneumaticcraft-repressurized` · HEAD·1.21

`0206d0095c7a18e130f549629481e1cd084a51ba`，范围 `/`。3110 路径，22570 引用行，其中 1851 本片候选；46 解析异常或未支持。

`other` 719；`texture` 533；`model` 522；`recipe` 435；`advancement` 362；`data` 180；`state` 170；`tag` 123；`sounds` 34；`animation` 12；`obj` 7；`lang` 6；`particles` 3；`texture_meta` 2；`atlases` 1；`build` 1

- parent 候选：`src/main/resources/assets/pneumaticcraft/models/block/creative_compressed_iron_block.json` 的 `/parent` → `pneumaticcraft:block/compressed_iron_block` → `src/main/resources/assets/pneumaticcraft/models/block/compressed_iron_block.json`
- model 候选：`src/main/resources/assets/pneumaticcraft/blockstates/advanced_air_compressor.json` 的 `/variants/on=false,facing=east/model` → `pneumaticcraft:block/advanced_air_compressor_off` → `src/main/resources/assets/pneumaticcraft/models/block/advanced_air_compressor_off.json`
- texture 候选：`src/main/resources/assets/pneumaticcraft/models/block/advanced_air_compressor_off.json` 的 `/textures/1` → `pneumaticcraft:pnc_model/advanced_air_compressor` → `src/main/resources/assets/pneumaticcraft/textures/pnc_model/advanced_air_compressor.png`
- state 入口：`src/main/resources/assets/pneumaticcraft/blockstates/compressed_brick_stairs.json`，`{"bytes":5649,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/pneumaticcraft/models/item/harvesting_drone.json`，`{"bytes":31499,"fields":6,"elements":48,"index_uv":288,"uv":288}`
- animation 入口：`src/main/resources/assets/pneumaticcraft/textures/block/fluid/plastic_still.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- particles 入口：`src/main/resources/assets/pneumaticcraft/particles/bullet_particle.json`，`{"bytes":64,"fields":1}`
- recipe 入口：`src/generated/resources/data/pneumaticcraft/recipe/etching_tank.json`，`{"bytes":926,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":6535,"fields":1}`
- data 入口：`src/main/resources/data/pneumaticcraft/structure/village/mechanic_house_snowy.nbt`，`{"bytes":7656,"fields":0}`

## PneumaticCraft: Repressurized / 气动工艺 · `pneumaticcraft-repressurized` · 1.21.1·声明线索

`74ae220c0a8bc37de8562567bbf2d5653b89110c`，范围 `/`。3110 路径，22570 引用行，其中 1851 本片候选；46 解析异常或未支持。

`other` 719；`texture` 533；`model` 522；`recipe` 435；`advancement` 362；`data` 180；`state` 170；`tag` 123；`sounds` 34；`animation` 12；`obj` 7；`lang` 6；`particles` 3；`texture_meta` 2；`atlases` 1；`build` 1

- parent 候选：`src/main/resources/assets/pneumaticcraft/models/block/creative_compressed_iron_block.json` 的 `/parent` → `pneumaticcraft:block/compressed_iron_block` → `src/main/resources/assets/pneumaticcraft/models/block/compressed_iron_block.json`
- model 候选：`src/main/resources/assets/pneumaticcraft/blockstates/advanced_air_compressor.json` 的 `/variants/on=false,facing=east/model` → `pneumaticcraft:block/advanced_air_compressor_off` → `src/main/resources/assets/pneumaticcraft/models/block/advanced_air_compressor_off.json`
- texture 候选：`src/main/resources/assets/pneumaticcraft/models/block/advanced_air_compressor_off.json` 的 `/textures/1` → `pneumaticcraft:pnc_model/advanced_air_compressor` → `src/main/resources/assets/pneumaticcraft/textures/pnc_model/advanced_air_compressor.png`
- state 入口：`src/main/resources/assets/pneumaticcraft/blockstates/compressed_brick_stairs.json`，`{"bytes":5649,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/pneumaticcraft/models/item/harvesting_drone.json`，`{"bytes":31499,"fields":6,"elements":48,"index_uv":288,"uv":288}`
- animation 入口：`src/main/resources/assets/pneumaticcraft/textures/block/fluid/plastic_still.png.mcmeta`，`{"bytes":470,"fields":1,"frames":38}`
- particles 入口：`src/main/resources/assets/pneumaticcraft/particles/bullet_particle.json`，`{"bytes":64,"fields":1}`
- recipe 入口：`src/generated/resources/data/pneumaticcraft/recipe/etching_tank.json`，`{"bytes":926,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":6535,"fields":1}`
- data 入口：`src/main/resources/data/pneumaticcraft/structure/village/mechanic_house_snowy.nbt`，`{"bytes":7656,"fields":0}`

## PolyFactory · `polyfactory` · 1.21.1·声明线索

`75db0d9d7636cf4e3aac977877e417ef91026bd6`，范围 `/`。585 路径，3731 引用行，其中 544 本片候选；10 解析异常或未支持。

`texture` 280；`model` 260；`other` 22；`lang` 17；`animation` 3；`sounds` 2；`atlases` 1

- parent 候选：`src/main/resources/assets/polyfactory/models/block/block_observer.json` 的 `/parent` → `polyfactory:block/nixie_tube_controller` → `src/main/resources/assets/polyfactory/models/block/nixie_tube_controller.json`
- texture 候选：`src/main/resources/assets/polyfactory/models/block/arithmetic_operator.json` 的 `/textures/0` → `polyfactory:block/cable/data_io/outside` → `src/main/resources/assets/polyfactory/textures/block/cable/data_io/outside.png`
- model 入口：`src/main/resources/assets/polyfactory/models/block/mixer.json`，`{"bytes":9528,"fields":5,"elements":20,"index_uv":100,"uv":100}`
- animation 入口：`src/main/resources/assets/polyfactory/textures/block/fluid/experience.png.mcmeta`，`{"bytes":472,"fields":1,"frames":38}`

## PolyFactory · `polyfactory` · 26.4·声明线索, HEAD·master

`c67c52b1bc634505aa025210df813bbf5f6511db`，范围 `/`。997 路径，4789 引用行，其中 847 本片候选；9 解析异常或未支持。

`texture` 526；`model` 318；`data` 96；`lang` 19；`other` 19；`animation` 16；`atlases` 2；`sounds` 1

- parent 候选：`src/main/resources/assets/polyfactory/models/block/axle_no_custom.json` 的 `/parent` → `polyfactory:block/axle` → `src/main/resources/assets/polyfactory/models/block/axle.json`
- texture 候选：`src/main/resources/assets/polyfactory/models/block/arithmetic_operator.json` 的 `/textures/0` → `polyfactory:block/cable/data_io/outside` → `src/main/resources/assets/polyfactory/textures/block/cable/data_io/outside.png`
- model 入口：`src/main/resources/assets/polyfactory/models/block/mixer.json`，`{"bytes":9581,"fields":5,"elements":20,"index_uv":100,"uv":100}`
- animation 入口：`src/main/resources/assets/polyfactory/textures/block/fluid/copper.png.mcmeta`，`{"bytes":472,"fields":1,"frames":38}`
- data 入口：`src/main/resources/data/polyfactory/booklet/pages/en_us/basics/changelog.txt`，`{"bytes":21045,"fields":21045}`

## Roguelike Dungeons · `roguelikedungeons` · 1.21.1·声明线索

`0b4c53ce3a4dbd37004c6261f297cde14d093c65`，范围 `/`。25 路径，17 引用行，其中 0 本片候选；4 解析异常或未支持。

`data` 17；`other` 5；`texture` 2；`lang` 1

- data 入口：`src/main/resources/data/roguelike/loot_table/chests/armor1.json`，`{"bytes":47,"fields":2}`

## Roguelike Dungeons · `roguelikedungeons` · 26.4·声明线索, HEAD·master

`5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4`，范围 `/`。25 路径，17 引用行，其中 0 本片候选；4 解析异常或未支持。

`data` 17；`other` 5；`texture` 2；`lang` 1

- data 入口：`src/main/resources/data/roguelike/loot_table/chests/armor1.json`，`{"bytes":47,"fields":2}`

## Spectrum / 频谱世界 · `spectrum` · 1.21.1·声明线索, HEAD·1.21.1-neoforge

`2122827f27ced60788365e9c43ed9acef39e0f88`，范围 `/`。18531 路径，84114 引用行，其中 18810 本片候选；605 解析异常或未支持。

`model` 4799；`texture` 3553；`data` 2982；`recipe` 2929；`state` 1570；`tag` 971；`advancement` 868；`sounds` 332；`other` 214；`animation` 190；`particles` 72；`texture_meta` 20；`bbmodel` 13；`shaders` 8；`lang` 7；`build` 2；`geometry` 1

- parent 候选：`src/main/generated/assets/spectrum/models/block/item_bowl_basalt.json` 的 `/parent` → `spectrum:templates/item_bowl` → `src/main/resources/assets/spectrum/models/templates/item_bowl.json`
- model 候选：`src/main/resources/assets/alloy_forgery/blockstates/polished_basalt_forge_controller.json` 的 `/variants/facing=east,lit=false/model` → `alloy_forgery:block/polished_basalt_forge_controller` → `src/main/resources/assets/alloy_forgery/models/block/polished_basalt_forge_controller.json`
- texture 候选：`src/main/generated/assets/spectrum/models/block/item_bowl_basalt.json` 的 `/textures/base` → `spectrum:block/polished_basalt` → `src/main/resources/assets/spectrum/textures/block/polished_basalt.png`
- state 入口：`src/main/resources/assets/spectrum/blockstates/redstone_timer.json`，`{"bytes":10483,"fields":1,"multipart":48}`
- model 入口：`raw/models/Sable.gif`，`{"bytes":6341638,"fields":0}`
- geometry 入口：`raw/models/kindling.geo.json`，`{"bytes":13815,"fields":2,"bones":15,"index_bone":15,"cubes":30,"index_uv":30,"uv":30,"index_track":2}`
- animation 入口：`raw/models/kindling.animation.json`，`{"bytes":60481,"fields":4,"animations":5,"index_clip":5,"bones":55,"index_bone":55,"index_track":59,"index_keyframe":223}`
- bbmodel 入口：`raw/models/kindling.bbmodel`，`{"bytes":107961,"fields":16,"elements":30,"index_uv":208,"uv":180,"animations":5,"index_clip":5,"animators":55,"keyframes":223,"index_keyframe":223}`
- particles 入口：`src/main/resources/assets/spectrum/particles/colored_explosion.json`，`{"bytes":492,"fields":1}`
- recipe 入口：`src/main/resources/data/spectrum/recipe/titration_barrel/infused_beverages/velvet_brandy.json`，`{"bytes":4933,"fields":9}`
- tag 入口：`src/main/resources/data/c/tags/block/buds.json`，`{"bytes":9279,"fields":1}`
- data 入口：`src/main/resources/data/spectrum/structure/city_below/seed_vault.nbt`，`{"bytes":121867,"fields":0}`

## Spectrum / 频谱世界 · `spectrum` · 1.21.1·声明线索

`290af943e1b9de520fd58b44e39c9c4af4859062`，范围 `/`。15808 路径，68698 引用行，其中 13907 本片候选；629 解析异常或未支持。

`model` 3608；`texture` 2978；`recipe` 2857；`data` 2461；`state` 1303；`tag` 911；`advancement` 817；`sounds` 331；`other` 238；`animation` 181；`particles` 78；`texture_meta` 19；`bbmodel` 8；`shaders` 8；`lang` 6；`build` 3；`geometry` 1

- parent 候选：`src/main/generated/assets/spectrum/models/block/amethyst_basalt_light.json` 的 `/parent` → `spectrum:templates/multilayer_light` → `src/main/resources/assets/spectrum/models/templates/multilayer_light.json`
- model 候选：`src/main/generated/assets/spectrum/blockstates/abyssal_vines.json` 的 `/variants/berries=false,life_stage=growing/model` → `spectrum:block/abyssal_vines_tip` → `src/main/generated/assets/spectrum/models/block/abyssal_vines_tip.json`
- texture 候选：`src/main/generated/assets/spectrum/models/block/abyssal_vines.json` 的 `/textures/cross` → `spectrum:block/abyssal_vines` → `src/main/resources/assets/spectrum/textures/block/abyssal_vines.png`
- state 入口：`src/main/generated/assets/spectrum/blockstates/redstone_timer.json`，`{"bytes":10483,"fields":1,"multipart":48}`
- model 入口：`src/main/resources/resourcepacks/spectrum_programmer_art/assets/spectrum/models/block/potion_workshop.json`，`{"bytes":111720,"fields":5,"elements":96,"index_uv":576,"uv":576}`
- geometry 入口：`raw/models/kindling.geo.json`，`{"bytes":13815,"fields":2,"bones":15,"index_bone":15,"cubes":30,"index_uv":30,"uv":30,"index_track":2}`
- animation 入口：`raw/models/kindling.animation.json`，`{"bytes":60481,"fields":4,"animations":5,"index_clip":5,"bones":55,"index_bone":55,"index_track":59,"index_keyframe":223}`
- bbmodel 入口：`raw/models/kindling.bbmodel`，`{"bytes":107961,"fields":16,"elements":30,"index_uv":208,"uv":180,"animations":5,"index_clip":5,"animators":55,"keyframes":223,"index_keyframe":223}`
- particles 入口：`src/main/resources/assets/spectrum/particles/colored_explosion.json`，`{"bytes":492,"fields":1}`
- recipe 入口：`src/main/resources/data/spectrum/recipe/titration_barrel/infused_beverages/velvet_brandy.json`，`{"bytes":4933,"fields":9}`
- tag 入口：`src/main/resources/data/c/tags/block/buds.json`，`{"bytes":9028,"fields":1}`
- data 入口：`src/main/resources/data/spectrum/structure/city_below/seed_vault.nbt`，`{"bytes":121867,"fields":0}`

## Tech Reborn / 科技复兴 · `techreborn` · 1.21.1·声明线索

`2a5cd9573e0e9f81c93b49e3683e90a68804eb6f`，范围 `/`。2536 路径，6045 引用行，其中 1656 本片候选；92 解析异常或未支持。

`texture` 951；`model` 517；`recipe` 376；`advancement` 221；`state` 154；`animation` 126；`tag` 87；`other` 41；`lang` 29；`sounds` 13；`data` 10；`texture_meta` 7；`atlases` 3；`build` 1

- parent 候选：`src/main/resources/assets/techreborn/models/block/cable/copper_cable_core.json` 的 `/parent` → `techreborn:block/template/template_thin_cable_core` → `src/main/resources/assets/techreborn/models/block/template/template_thin_cable_core.json`
- model 候选：`src/main/resources/assets/techreborn/blockstates/adjustable_su.json` 的 `/variants/facing=north/model` → `techreborn:block/machines/energy/adjustable_su` → `src/main/resources/assets/techreborn/models/block/machines/energy/adjustable_su.json`
- texture 候选：`src/main/resources/assets/techreborn/models/block/cable/copper_cable_core.json` 的 `/textures/cable` → `techreborn:block/cables/copper_cable` → `src/main/resources/assets/techreborn/textures/block/cables/copper_cable.png`
- state 入口：`src/main/resources/assets/techreborn/blockstates/rubber_stair.json`，`{"bytes":5284,"fields":1,"variants":40}`
- model 入口：`src/main/resources/assets/techreborn/models/block/machines/tier0_machines/resin_basin_empty_flowing.json`，`{"bytes":6242,"fields":4,"elements":12,"index_uv":72,"uv":72}`
- animation 入口：`src/main/resources/assets/techreborn/textures/block/machines/tier1_machines/compressor_front_on.png.mcmeta`，`{"bytes":726,"fields":1,"frames":29}`
- recipe 入口：`src/datagen/groovy/techreborn/datagen/recipes/machine/industrial_grinder/IndustrialGrinderRecipesProvider.groovy`，`{"bytes":34154,"fields":0}`
- tag 入口：`src/datagen/groovy/techreborn/datagen/tags/TRItemTagProvider.groovy`，`{"bytes":9915,"fields":0}`
- data 入口：`src/main/resources/data/techreborn/structure/village/taiga/houses/taiga_electrician.nbt`，`{"bytes":2367,"fields":0}`

## Tech Reborn / 科技复兴 · `techreborn` · 26.4·声明线索, HEAD·26.4

`6c8932be879323b08aebef45b39c689c968f825d`，范围 `/`。1280 路径，27 引用行，其中 0 本片候选；99 解析异常或未支持。

`texture` 988；`animation` 132；`recipe` 41；`other` 39；`lang` 34；`sounds` 13；`data` 11；`model` 7；`texture_meta` 7；`tag` 5；`atlases` 2；`build` 1

- model 入口：`src/datagen/groovy/techreborn/datagen/models/TemplateModel.groovy`，`{"bytes":44014,"fields":0}`
- animation 入口：`src/main/resources/assets/techreborn/textures/block/machines/tier1_machines/compressor_front_on.png.mcmeta`，`{"bytes":726,"fields":1,"frames":29}`
- recipe 入口：`src/datagen/groovy/techreborn/datagen/recipes/crafting/CraftingRecipeData.groovy`，`{"bytes":68304,"fields":0}`
- tag 入口：`src/datagen/groovy/techreborn/datagen/tags/TRItemTagProvider.groovy`，`{"bytes":18154,"fields":0}`
- data 入口：`src/main/resources/data/techreborn/structure/village/taiga/houses/taiga_electrician.nbt`，`{"bytes":2367,"fields":0}`

## Theurgy · `theurgy` · HEAD·version/26.1.2

`6bf4116779ddcb4cf32c2e2429cbefec44626e99`，范围 `/`。3344 路径，22684 引用行，其中 505 本片候选；25 解析异常或未支持。

`recipe` 1787；`data` 556；`items` 393；`model` 207；`texture` 207；`tag` 103；`state` 32；`other` 20；`animation` 14；`advancement` 9；`geometry` 6；`lang` 5；`shaders` 2；`sounds` 2；`particles` 1

- parent 候选：`src/generated/resources/assets/theurgy/models/block/caloric_flux_emitter.json` 的 `/parent` → `theurgy:block/caloric_flux_emitter_template` → `src/main/resources/assets/theurgy/models/block/caloric_flux_emitter_template.json`
- model 候选：`src/generated/resources/assets/theurgy/blockstates/calcination_oven.json` 的 `/multipart/0/apply/model` → `theurgy:block/calcination_oven` → `src/generated/resources/assets/theurgy/models/block/calcination_oven.json`
- texture 候选：`src/generated/resources/assets/theurgy/models/block/caloric_flux_emitter.json` 的 `/textures/emitter` → `theurgy:block/caloric_flux_emitter` → `src/main/resources/assets/theurgy/textures/block/caloric_flux_emitter.png`
- state 入口：`src/generated/resources/assets/theurgy/blockstates/fermentation_vat.json`，`{"bytes":3427,"fields":1,"multipart":16}`
- model 入口：`src/main/resources/assets/theurgy/models/block/mercury_catalyst_template.json`，`{"bytes":45780,"fields":6,"elements":37,"index_uv":222,"uv":222}`
- geometry 入口：`src/main/resources/assets/theurgy/geckolib/models/block/logistics_nexus.geo.json`，`{"bytes":46474,"fields":2,"bones":10,"index_bone":10,"index_track":6,"cubes":25,"index_uv":175,"uv":175}`
- animation 入口：`src/main/resources/assets/theurgy/geckolib/animations/block/calcination_oven.animation.json`，`{"bytes":36817,"fields":3,"animations":6,"index_clip":6,"bones":85,"index_bone":85,"index_track":133,"index_keyframe":128}`
- particles 入口：`src/main/resources/assets/theurgy/particles/colored_bubble.json`，`{"bytes":227,"fields":1}`
- recipe 入口：`src/generated/resources/data/theurgy/recipe/reformation/alchemical_niter_gems_abundant_from_alchemical_niter_earthen_matters_abundant.json`，`{"bytes":1884,"fields":7}`
- tag 入口：`src/generated/resources/data/theurgy/tags/item/alchemical_sulfurs.json`，`{"bytes":12197,"fields":1}`
- data 入口：`src/generated/resources/data/theurgy/modonomicon/research/generated/the_hermetica/nodes.json`，`{"bytes":20389,"fields":84}`

## Theurgy · `theurgy` · 1.21.1·声明线索

`f41c065934bd2b0340cb7d9d678bfccbcf978535`，范围 `/`。2845 路径，21166 引用行，其中 475 本片候选；13 解析异常或未支持。

`recipe` 1777；`model` 511；`texture` 205；`data` 127；`tag` 99；`gecko_import` 38；`state` 25；`other` 24；`animation` 13；`advancement` 9；`geometry` 5；`lang` 5；`shaders` 3；`particles` 2；`sounds` 2

- parent 候选：`src/generated/resources/assets/theurgy/models/block/caloric_flux_emitter.json` 的 `/parent` → `theurgy:block/caloric_flux_emitter_template` → `src/main/resources/assets/theurgy/models/block/caloric_flux_emitter_template.json`
- model 候选：`src/generated/resources/assets/theurgy/blockstates/calcination_oven.json` 的 `/variants/half=lower,lit=false/model` → `theurgy:block/calcination_oven` → `src/generated/resources/assets/theurgy/models/block/calcination_oven.json`
- texture 候选：`src/generated/resources/assets/theurgy/models/block/caloric_flux_emitter.json` 的 `/textures/emitter` → `theurgy:block/caloric_flux_emitter` → `src/main/resources/assets/theurgy/textures/block/caloric_flux_emitter.png`
- locator_candidate 候选：`src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenModel.java` 的 `15` → `geo/calcination_oven.geo.json` → `src/main/resources/assets/theurgy/geo/calcination_oven.geo.json`
- state 入口：`src/generated/resources/assets/theurgy/blockstates/logistics_fluid_extractor.json`，`{"bytes":4479,"fields":1,"multipart":24}`
- model 入口：`src/main/resources/assets/theurgy/models/block/mercury_catalyst_template.json`，`{"bytes":18877,"fields":6,"elements":37,"index_uv":222,"uv":222}`
- geometry 入口：`src/main/resources/assets/theurgy/geo/sal_ammoniac_tank.geo.json`，`{"bytes":7532,"fields":2,"bones":1,"index_bone":1,"cubes":44,"index_uv":92,"uv":92}`
- animation 入口：`src/main/resources/assets/theurgy/animations/calcination_oven.animation.json`，`{"bytes":17898,"fields":3,"animations":6,"index_clip":6,"bones":85,"index_bone":85,"index_track":133,"index_keyframe":128}`
- gecko_import 入口：`src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockEntity.java`，`{"bytes":10027,"controller_lines":1}`
- particles 入口：`src/main/resources/assets/theurgy/particles/colored_bubble.json`，`{"bytes":227,"fields":1}`
- recipe 入口：`src/generated/resources/data/theurgy/recipe/reformation/alchemical_niter_gems_abundant_from_alchemical_niter_earthen_matters_abundant.json`，`{"bytes":2362,"fields":7}`
- tag 入口：`src/generated/resources/data/theurgy/tags/item/alchemical_sulfurs.json`，`{"bytes":12112,"fields":1}`
- data 入口：`src/generated/resources/data/theurgy/modonomicon/books/the_hermetica/entries/getting_started/needed_apparatus_spagyrics.json`，`{"bytes":4180,"fields":13}`

## Toil and Trouble · `toil-and-trouble` · 1.21.1·声明线索

`03b3e7ed731b6808f9917af83f249fe835a5a267`，范围 `/`。133 路径，528 引用行，其中 39 本片候选；9 解析异常或未支持。

`recipe` 61；`model` 25；`other` 16；`texture` 12；`tag` 9；`items` 4；`animation` 2；`data` 1；`lang` 1；`sounds` 1；`state` 1

- model 候选：`src/main/resources/assets/toil_and_trouble/blockstates/cauldron.json` 的 `/variants/contents=honey,potion_quantity=1/model` → `toil_and_trouble:block/honey_cauldron_level1` → `src/main/resources/assets/toil_and_trouble/models/block/honey_cauldron_level1.json`
- texture 候选：`src/main/resources/assets/toil_and_trouble/models/block/active_cauldron_full.json` 的 `/textures/content` → `toil_and_trouble:block/water_swirling` → `src/main/resources/assets/toil_and_trouble/textures/block/water_swirling.png`
- state 入口：`src/main/resources/assets/toil_and_trouble/blockstates/cauldron.json`，`{"bytes":6070,"fields":1,"variants":52}`
- model 入口：`src/main/resources/assets/toil_and_trouble/models/block/chorus_honey_cauldron_level1.json`，`{"bytes":414,"fields":3}`
- animation 入口：`src/main/resources/assets/toil_and_trouble/textures/block/milk_still.png.mcmeta`，`{"bytes":49,"fields":1}`
- recipe 入口：`src/main/resources/data/toil_and_trouble/recipe/chorus_honey.json`，`{"bytes":686,"fields":8}`
- tag 入口：`src/main/resources/data/toil_and_trouble/tags/item/creates_mundane_potions.json`，`{"bytes":397,"fields":1}`
- data 入口：`src/main/resources/data/toil_and_trouble/loot_table/blocks/cauldron.json`，`{"bytes":404,"fields":3}`

## Toil and Trouble · `toil-and-trouble` · 1.21.1·声明线索

`208c9b7fb6fff92ccf79592a3b07fc80c7fbfea0`，范围 `/`。110 路径，422 引用行，其中 27 本片候选；10 解析异常或未支持。

`recipe` 53；`model` 17；`other` 16；`texture` 10；`tag` 7；`items` 2；`animation` 1；`data` 1；`lang` 1；`sounds` 1；`state` 1

- model 候选：`src/main/resources/assets/toil_and_trouble/blockstates/cauldron.json` 的 `/variants/contents=honey,potion_quantity=1/model` → `toil_and_trouble:block/honey_cauldron_level1` → `src/main/resources/assets/toil_and_trouble/models/block/honey_cauldron_level1.json`
- texture 候选：`src/main/resources/assets/toil_and_trouble/models/block/active_cauldron_full.json` 的 `/textures/content` → `toil_and_trouble:block/water_swirling` → `src/main/resources/assets/toil_and_trouble/textures/block/water_swirling.png`
- state 入口：`src/main/resources/assets/toil_and_trouble/blockstates/cauldron.json`，`{"bytes":5209,"fields":1,"variants":44}`
- model 入口：`src/main/resources/assets/toil_and_trouble/models/block/chorus_honey_cauldron_level1.json`，`{"bytes":414,"fields":3}`
- animation 入口：`src/main/resources/assets/toil_and_trouble/textures/block/water_swirling.png.mcmeta`，`{"bytes":23,"fields":1}`
- recipe 入口：`src/main/resources/data/toil_and_trouble/recipe/chorus_honey.json`，`{"bytes":666,"fields":8}`
- tag 入口：`src/main/resources/data/toil_and_trouble/tags/item/creates_mundane_potions.json`，`{"bytes":397,"fields":1}`
- data 入口：`src/main/resources/data/toil_and_trouble/loot_table/blocks/cauldron.json`，`{"bytes":404,"fields":3}`

## Toil and Trouble · `toil-and-trouble` · HEAD·26.1

`bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe`，范围 `/`。133 路径，528 引用行，其中 39 本片候选；9 解析异常或未支持。

`recipe` 61；`model` 25；`other` 16；`texture` 12；`tag` 9；`items` 4；`animation` 2；`data` 1；`lang` 1；`sounds` 1；`state` 1

- model 候选：`src/main/resources/assets/toil_and_trouble/blockstates/cauldron.json` 的 `/variants/contents=honey,potion_quantity=1/model` → `toil_and_trouble:block/honey_cauldron_level1` → `src/main/resources/assets/toil_and_trouble/models/block/honey_cauldron_level1.json`
- texture 候选：`src/main/resources/assets/toil_and_trouble/models/block/active_cauldron_full.json` 的 `/textures/content` → `toil_and_trouble:block/water_swirling` → `src/main/resources/assets/toil_and_trouble/textures/block/water_swirling.png`
- state 入口：`src/main/resources/assets/toil_and_trouble/blockstates/cauldron.json`，`{"bytes":6070,"fields":1,"variants":52}`
- model 入口：`src/main/resources/assets/toil_and_trouble/models/block/chorus_honey_cauldron_level1.json`，`{"bytes":414,"fields":3}`
- animation 入口：`src/main/resources/assets/toil_and_trouble/textures/block/milk_still.png.mcmeta`，`{"bytes":49,"fields":1}`
- recipe 入口：`src/main/resources/data/toil_and_trouble/recipe/chorus_honey.json`，`{"bytes":666,"fields":8}`
- tag 入口：`src/main/resources/data/toil_and_trouble/tags/item/creates_mundane_potions.json`，`{"bytes":397,"fields":1}`
- data 入口：`src/main/resources/data/toil_and_trouble/loot_table/blocks/cauldron.json`，`{"bytes":404,"fields":3}`

## The Twilight Forest / 暮色森林 · `twilight-forest` · 1.21.1·声明线索

`98924520632df2033ba7682b8f0d833bd47283d1`，范围 `/`。8510 路径，44418 引用行，其中 12400 本片候选；549 解析异常或未支持。

`model` 3107；`data` 1671；`texture` 1153；`recipe` 553；`advancement` 545；`state` 523；`tag` 393；`sounds` 230；`other` 153；`lang` 101；`animation` 44；`particles` 28；`shaders` 4；`atlases` 3；`build` 1；`texture_meta` 1

- parent 候选：`src/generated/resources/assets/twilightforest/models/block/blackberry_bush_0.json` 的 `/parent` → `twilightforest:block/abstract_bush_0` → `src/generated/resources/assets/twilightforest/models/block/abstract_bush_0.json`
- model 候选：`src/generated/resources/assets/twilightforest/blockstates/acacia_banister.json` 的 `/variants/extended=false,facing=east,shape=connected/model` → `twilightforest:block/wood/banister/acacia/acacia_banister_connected` → `src/generated/resources/assets/twilightforest/models/block/wood/banister/acacia/acacia_banister_connected.json`
- texture 候选：`src/generated/resources/assets/twilightforest/models/block/antibuilder.json` 的 `/textures/all` → `twilightforest:block/towerdev_antibuilder` → `src/main/resources/assets/twilightforest/textures/block/towerdev_antibuilder.png`
- state 入口：`src/generated/resources/assets/twilightforest/blockstates/twilight_oak_stairs.json`，`{"bytes":28230,"fields":1,"variants":40}`
- model 入口：`src/generated/resources/assets/twilightforest/models/block/orange_force_field.json`，`{"bytes":34241,"fields":6,"elements":48,"index_uv":53,"uv":53}`
- animation 入口：`src/main/resources/assets/twilightforest/textures/block/aurora_block_0.png.mcmeta`，`{"bytes":408,"fields":1,"frames":30}`
- particles 入口：`src/generated/resources/assets/twilightforest/particles/leaf_rune.json`，`{"bytes":620,"fields":1}`
- recipe 入口：`src/generated/resources/data/twilightforest/recipe/add_modifier_to_travellers_gear/travellers_wings/agile_ranger_modifier.json`，`{"bytes":1190,"fields":4}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":2147,"fields":1}`
- data 入口：`src/main/resources/data/twilightforest/structure/lich_tower/tower_foyer.nbt`，`{"bytes":43697,"fields":0}`

## The Twilight Forest / 暮色森林 · `twilight-forest` · HEAD·latest

`f14866440cb69d6bff11a028223ff5779621dd28`，范围 `/`。8015 路径，39771 引用行，其中 8099 本片候选；541 解析异常或未支持。

`model` 1873；`data` 1649；`texture` 1169；`items` 663；`recipe` 558；`advancement` 557；`state` 528；`tag` 430；`sounds` 230；`other` 141；`lang` 102；`animation` 44；`texture_meta` 38；`particles` 28；`atlases` 3；`shaders` 2

- parent 候选：`src/generated/resources/assets/twilightforest/models/block/acacia_banister_connected.json` 的 `/parent` → `twilightforest:block/banister_connected` → `src/main/resources/assets/twilightforest/models/block/banister_connected.json`
- model 候选：`src/generated/resources/assets/twilightforest/blockstates/acacia_banister.json` 的 `/variants/extended=false,facing=east,shape=connected/model` → `twilightforest:block/acacia_banister_connected` → `src/generated/resources/assets/twilightforest/models/block/acacia_banister_connected.json`
- texture 候选：`src/generated/resources/assets/twilightforest/blockstates/blue_force_field.json` 的 `/variants//texture` → `twilightforest:block/forcefield_white` → `src/main/resources/assets/twilightforest/textures/block/forcefield_white.png`
- state 入口：`src/generated/resources/assets/twilightforest/blockstates/blue_force_field.json`，`{"bytes":37606,"fields":1,"variants":1,"elements":48,"uv":84}`
- model 入口：`src/main/resources/assets/twilightforest/models/block/miniature/dark_tower.json`，`{"bytes":28340,"fields":5,"elements":54,"index_uv":324,"uv":324}`
- animation 入口：`src/main/resources/assets/twilightforest/textures/block/aurora_block_0.png.mcmeta`，`{"bytes":408,"fields":1,"frames":30}`
- particles 入口：`src/generated/resources/assets/twilightforest/particles/leaf_rune.json`，`{"bytes":649,"fields":1}`
- recipe 入口：`src/generated/resources/data/twilightforest/recipe/drying/stale_bread.json`，`{"bytes":1754,"fields":5}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/mineable/pickaxe.json`，`{"bytes":2202,"fields":1}`
- data 入口：`src/main/resources/data/twilightforest/structure/lich_tower/tower_foyer.nbt`，`{"bytes":43697,"fields":0}`

## Vampirism / 吸血鬼生存 · `vampirism` · HEAD·dev

`0630c5f447ed8605f2d99ce4327ef18bd3939e96`，范围 `/`。5194 路径，26803 引用行，其中 3271 本片候选；324 解析异常或未支持。

`data` 1069；`texture` 922；`model` 833；`advancement` 535；`recipe` 495；`tag` 356；`items` 350；`state` 247；`other` 160；`lang` 93；`sounds` 41；`bbmodel` 30；`texture_meta` 23；`animation` 20；`particles` 12；`shaders` 7；`build` 1

- parent 候选：`projects/faction/src/generated/resources/assets/factionapi/models/block/totem_top_crafted.json` 的 `/parent` → `factionapi:block/totem_top` → `projects/faction/src/main/resources/assets/factionapi/models/block/totem_top.json`
- model 候选：`projects/faction/src/generated/resources/assets/factionapi/blockstates/totem_base.json` 的 `/variants//model` → `factionapi:block/totem_base` → `projects/faction/src/main/resources/assets/factionapi/models/block/totem_base.json`
- texture 候选：`projects/faction/src/generated/resources/assets/factionapi/models/block/totem_top_crafted.json` 的 `/textures/bottom` → `factionapi:block/totem_top_crafted_bottom` → `projects/faction/src/main/resources/assets/factionapi/textures/block/totem_top_crafted_bottom.png`
- state 入口：`projects/vampirism/src/generated/resources/assets/vampirism/blockstates/polished_dark_stone_stairs.json`，`{"bytes":6414,"fields":1,"variants":40}`
- model 入口：`resources/models/bat_cage.blend`，`{"bytes":1137267,"fields":0}`
- animation 入口：`projects/vampirism/src/main/resources/assets/vampirism/textures/block/alchemical_fire_0.png.mcmeta`，`{"bytes":356,"fields":1,"frames":32}`
- bbmodel 入口：`resources/models/wings.bbmodel`，`{"bytes":131734,"fields":16,"elements":185,"index_uv":1293,"uv":1110,"animations":4,"index_clip":4,"animators":19,"keyframes":65,"index_keyframe":65}`
- particles 入口：`projects/vampirism/src/generated/resources/assets/vampirism/particles/heritage_glyph.json`，`{"bytes":620,"fields":1}`
- recipe 入口：`projects/vampirism/src/generated/resources/data/vampirism/recipe/regeneration_strong_oil.json`，`{"bytes":1355,"fields":6}`
- tag 入口：`projects/vampirism/src/generated/resources/data/vampirism/tags/factionapi/refinement_set/has_faction/vampire.json`，`{"bytes":3054,"fields":1}`
- data 入口：`projects/vampirism/src/main/resources/data/vampirism/structure/dracula_castle/4_0_0.nbt`，`{"bytes":221616,"fields":0}`

## Vampirism / 吸血鬼生存 · `vampirism` · 1.21.1·声明线索

`8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947`，范围 `/`。3287 路径，18759 引用行，其中 3749 本片候选；238 解析异常或未支持。

`model` 805；`texture` 693；`data` 636；`advancement` 318；`recipe` 289；`tag` 195；`state` 188；`lang` 47；`other` 46；`sounds` 27；`bbmodel` 16；`animation` 15；`texture_meta` 6；`shaders` 3；`build` 2；`obj` 1

- parent 候选：`src/generated/resources/assets/vampirism/models/block/active_blood_sieve.json` 的 `/parent` → `vampirism:block/blood_sieve` → `src/main/resources/assets/vampirism/models/block/blood_sieve.json`
- model 候选：`src/generated/resources/assets/vampirism/blockstates/active_vulnerable_remains.json` 的 `/variants//model` → `vampirism:block/active_vulnerable_remains` → `src/generated/resources/assets/vampirism/models/block/active_vulnerable_remains.json`
- texture 候选：`src/generated/resources/assets/vampirism/models/arrow_clip/arrow_clip0.json` 的 `/textures/layer0` → `vampirism:item/arrow_clip0` → `src/main/resources/assets/vampirism/textures/item/arrow_clip0.png`
- state 入口：`src/generated/resources/assets/vampirism/blockstates/coffin_black.json`，`{"bytes":7638,"fields":1,"variants":64}`
- model 入口：`dev_resources/models/bat_cage.blend`，`{"bytes":1137267,"fields":0}`
- animation 入口：`src/main/resources/assets/vampirism/textures/gui/sprites/statistics/skills_forgotten.png.mcmeta`，`{"bytes":82,"fields":1,"frames":4}`
- bbmodel 入口：`dev_resources/models/vampire_rack.bbmodel`，`{"bytes":105460,"fields":12,"elements":102,"index_uv":612,"uv":612}`
- recipe 入口：`src/generated/resources/data/vampirism/recipe/regeneration_oil.json`，`{"bytes":1079,"fields":4}`
- tag 入口：`src/generated/resources/data/minecraft/tags/block/candles.json`，`{"bytes":1347,"fields":1}`
- data 入口：`src/main/resources/data/vampirism/structure/hunter_outpost/common/tower.nbt`，`{"bytes":24080,"fields":0}`

## YUNG’s Better Dungeons · `yungs-better-dungeons` · 1.21.1·声明线索

`6333a5fc695ba001a905a376229ae10a01562dba`，范围 `YUNGs-Better-Dungeons/`。328 路径，2072 引用行，其中 0 本片候选；235 解析异常或未支持。

`data` 292；`lang` 8；`other` 8；`tag` 8；`advancement` 7；`texture` 4；`build` 1

- tag 入口：`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/tags/worldgen/biome/has_structure/skeleton_dungeon.json`，`{"bytes":2015,"fields":2}`
- data 入口：`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/structure/skeleton_dungeon/skeleton_shell.nbt`，`{"bytes":35833,"fields":0}`

## YUNG’s Better Dungeons · `yungs-better-dungeons` · HEAD·26.1.2

`fa2cd2c9ca7db4d5ef1642bbaf0199a037519563`，范围 `YUNGs-Better-Dungeons/`。326 路径，2072 引用行，其中 0 本片候选；233 解析异常或未支持。

`data` 292；`lang` 8；`tag` 8；`advancement` 7；`other` 6；`texture` 4；`build` 1

- tag 入口：`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/tags/worldgen/biome/has_structure/skeleton_dungeon.json`，`{"bytes":2015,"fields":2}`
- data 入口：`YUNGs-Better-Dungeons/Common/src/main/resources/data/betterdungeons/structure/skeleton_dungeon/skeleton_shell.nbt`，`{"bytes":35833,"fields":0}`
