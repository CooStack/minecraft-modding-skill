# 社区声音与结构模板

按提交和范围统计 93 个分片，同一文件跨提交重复计数。OGG 14161 个，识别格式 14161，取得时长 14151；声音定义文件 74 个，事件 10719 条，候选音源 22879 条。NBT 6465 个，读出 6465，其中模板 6465 个。格式计数：`{"Vorbis":14161,"gzip":6465}`。

模板含 147925 个调色板状态、10325357 条方块记录（含空气）、53862 条方块附加 NBT、1574 条实体记录。带 pool 的方块 16921 个，带顶层 LootTable 的方块 3559 个。模板按字段识别，包含教学场景。确认模板是否参与世界生成时，需追查结构注册和放置入口。

## 查证实例

录音列为事件、路径、通道、Hz、秒；拼图为路径、XYZ、池、连接名、目标；容器为路径、XYZ、表；实体为路径和 ID。声音按同分片静态资源名匹配，实际选曲和加载顺序另查事件配置、播放逻辑与资源包优先级。时长按末页 granule 估算，不解码播放。遵守各项目资产许可。

- 事件与录音（ae2 `79b485a26e`）：`["ae2:guide.click","src/main/resources/assets/ae2/sounds/guide_click.ogg",2,44100,0.121]`
- 容器（aether `04875348b6`）：`["src/main/resources/data/aether/structure/ruined_portal/giant_portal_1.nbt",11,3,5,"aether:chests/ruined_portal"]`
- 实体（aether `04875348b6`）：`["src/main/resources/data/aether/structure/bronze_dungeon/boss_room.nbt","aether:slider"]`
- 拼图（better-archeology `11c6e42d8f`）：`["common/src/main/resources/data/betterarcheology/structure/catacombs/catacombs_entrance.nbt",0,1,1,"betterarcheology:catacombs/walkways","minecraft:","betterarcheology:walkway_entrance"]`

## 本地回查

仓库根目录执行 `python -B -X utf8 research/community-mods-2026-12-13/media_nbt.py`。只读本地 ZIP 与 relations 分片。初建校验 ZIP SHA-256，按提交、范围、摘要、版本及路径集合增量复用。SQLite 位于 `research/community-cache/media/`，表内分片键后加 `.sqlite`，未随技能分发。`meta` 记录来源；`file.id` 只在本分片有效。`event.definition` 与 `sound.options` 保存定义和音源参数，`type=event` 指向其他事件。`nbt.types` 为标签计数，`extra` 为模板剩余字段或其他根值；数值转 JSON 后不保留逐项原始位宽。`palette.detail` 含状态属性，`tile.detail` 和 `entity.detail` 可查原始字段的 JSON 投影。

```sql
SELECT s.event,s.options,f.path,a.* FROM sound s JOIN audio a ON s.ref=a.resource JOIN file f ON f.id=a.id WHERE s.type='file' LIMIT 20;
SELECT f.path,n.size,b.x,b.y,b.z,p.name,p.detail FROM file f JOIN nbt n USING(id) JOIN block b USING(id) JOIN palette p USING(id,state) WHERE p.variant=0 AND f.path LIKE '%nbt' LIMIT 20;
SELECT path,x,y,z,pool,connector,target,loot,detail FROM tile JOIN file USING(id) WHERE pool IS NOT NULL OR loot IS NOT NULL LIMIT 20;
```

## 分项目快照

| 项目与基线 | 分片键 | OGG | 定义文件 | 事件 | NBT | 模板 | 方块 | 附加 NBT | 实体 | 池 | 表 | 异常 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| additional-enchanted-miner 26.4·声明线索 | `3e335893c25fbbe7341a93672a9e208cee1460d4-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| additional-enchanted-miner 1.21.1·声明线索 | `5bd754d770e026e6863a45cbf9acbfa1cd26735f-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| additional-enchanted-miner HEAD·26.4 | `76869f49fe88dd1cb49012d6819f6a35521e7336-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ae2 HEAD·main | `79b485a26e273c5c30a031ba847dc4ffe626b811-e3b0c44298fc` | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ae2 1.21.1·声明线索 | `ef54477d756dca07800904777b3b4b1f400f4bcb-e3b0c44298fc` | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| aether 1.21.1·声明线索 | `04875348b64822eb5c5dcd344cbc9dddfb39e06f-e3b0c44298fc` | 73 | 1 | 128 | 34 | 34 | 106067 | 21 | 3 | 0 | 13 | 0 |
| aether 1.21.1·声明线索 | `0febf5a1e95c880372e1101f9fad28f0c185e898-e3b0c44298fc` | 73 | 1 | 128 | 34 | 34 | 106067 | 21 | 3 | 0 | 13 | 0 |
| aether HEAD·1.21.1-develop | `e07d30e16fbd0f09cc067b39594035e395dcf996-e3b0c44298fc` | 73 | 1 | 128 | 34 | 34 | 106067 | 21 | 3 | 0 | 13 | 0 |
| anvilcraft 26.4·声明线索 | `32111936ddebf5cf24136c21834f408444af019f-e3b0c44298fc` | 6 | 1 | 17 | 34 | 34 | 5425 | 392 | 20 | 0 | 0 | 0 |
| anvilcraft HEAD·releases/1.21/1.6 | `664c3477fb12450da41bd2948b5a484cd5131b66-e3b0c44298fc` | 6 | 1 | 17 | 38 | 38 | 5755 | 506 | 20 | 0 | 0 | 0 |
| anvilcraft 1.21.1·声明线索 | `fec2f2000b826b5d53a68440addee3460994ba79-e3b0c44298fc` | 6 | 1 | 17 | 37 | 37 | 5734 | 505 | 20 | 0 | 0 | 0 |
| bending 1.21.1·声明线索 | `37b3659288861b06871efbdfb023eab0e3f6546a-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bending HEAD·master | `3bff037cfadfa79abec410cdb94beb13f9ae0d15-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| better-archeology 1.21.1·声明线索 | `11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1-e3b0c44298fc` | 1 | 1 | 1 | 52 | 52 | 88050 | 350 | 15 | 56 | 71 | 1 |
| better-archeology HEAD·26.3.x | `f73d8d36a1f7cb21e05b3bb75addcafde5c78956-e3b0c44298fc` | 1 | 1 | 1 | 52 | 52 | 88050 | 340 | 15 | 56 | 71 | 1 |
| carpet HEAD·master | `17e1bcafdffaa9e2ed2fdc080a896f85e98a88c5-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| carpet 26.4·声明线索 | `8ced7f34563541a1d18463237693dcd8f2a476b2-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| carpet 1.21.1·待核 | `e8ea8494b1a16715eaef623261e7b5c9158230a6-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| cobblemon HEAD·main | `5aba9a9c58f657037e336151589ef5fed2e11421-e3b0c44298fc` | 3439 | 2 | 2602 | 1240 | 1240 | 2105935 | 9249 | 29 | 3846 | 80 | 0 |
| cobblemon 1.21.1·声明线索 | `b79dbcca802e10fb7eda89c568a874f7891a2d28-e3b0c44298fc` | 2970 | 2 | 2524 | 1240 | 1240 | 2105935 | 9249 | 29 | 3846 | 80 | 0 |
| combat-roll HEAD·26.2 | `21ea9cbdb45b4abca4408c3a90bb2587b3711b29-e3b0c44298fc` | 2 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| combat-roll 1.21.1·声明线索 | `42f01cd64cd4fad2324996b6b7909d478b448411-e3b0c44298fc` | 2 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| create HEAD·mc1.21.1/dev | `1526635fb69afb525577c13479fd3a4ca90032fb-e3b0c44298fc` | 38 | 1 | 79 | 248 | 248 | 19762 | 3693 | 29 | 0 | 0 | 0 |
| create 1.21.1·声明线索 | `ac0c444d9828da3453ae8cc65338e8de063286fb-e3b0c44298fc` | 38 | 1 | 79 | 245 | 245 | 19443 | 3621 | 29 | 0 | 0 | 0 |
| deeperdarker 1.21.1·声明线索 | `0b46b30a162d827455c8f707d30afad4dcfbc35c-e3b0c44298fc` | 73 | 1 | 48 | 63 | 63 | 52285 | 266 | 2 | 178 | 36 | 0 |
| deeperdarker HEAD·fabric-1.20.x-2.0.0s | `2d5a93082a5dd7931838826907ce902a8d55c09f-e3b0c44298fc` | 81 | 1 | 62 | 121 | 121 | 275909 | 790 | 2 | 294 | 111 | 0 |
| deeperdarker 1.21.1·声明线索 | `a9b965615c16b9aa935b1a62fc5b2c6dbecb223c-e3b0c44298fc` | 81 | 1 | 52 | 79 | 79 | 62525 | 266 | 2 | 178 | 36 | 0 |
| embers-and-icicles 1.21.1·声明线索、26.4·声明线索、HEAD·main | `f95ec7c66f06c98609b3b6643a912a3b33842923-e3b0c44298fc` | 222 | 1 | 50 | 2 | 2 | 304 | 4 | 0 | 0 | 0 | 0 |
| enderio 1.21.1·声明线索 | `4c482da69e76f2b46bfeeac64ef0ac277c318eaa-e3b0c44298fc` | 5 | 1 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| enderio HEAD·1.21.1 | `ff72695a7ab226d301fe76db7bf47195f9c591ef-e3b0c44298fc` | 5 | 1 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| enderscape 26.4·声明线索 | `6d1f0cb7b9dd08145c237858d0bfb51d50554bef-e3b0c44298fc` | 1044 | 1 | 557 | 197 | 197 | 178389 | 722 | 91 | 433 | 93 | 0 |
| enderscape 1.21.1·声明线索 | `722d658dfb8867c603c8f2253f7d3fdc2e5e8e54-e3b0c44298fc` | 875 | 1 | 487 | 123 | 123 | 68816 | 424 | 82 | 276 | 40 | 0 |
| enderscape 1.21.1·声明线索 | `759383d4c3a4c35feb1073ef9343eb19b2862191-e3b0c44298fc` | 972 | 1 | 521 | 196 | 196 | 174186 | 714 | 91 | 433 | 90 | 0 |
| enderscape HEAD·26.1 | `d5bb71f37dc0169d79f56e906d6f65ac84b823eb-e3b0c44298fc` | 1044 | 1 | 557 | 197 | 197 | 178389 | 722 | 91 | 433 | 93 | 0 |
| energized-power 26.4·声明线索 | `411ebd685d3aa0c731a4cfdb07b7bc529aadd415-e3b0c44298fc` | 0 | 0 | 0 | 7 | 7 | 23079 | 370 | 0 | 14 | 0 | 0 |
| energized-power 1.21.1·声明线索 | `513ab170cff201c22f619cc93a5592bb55d50be0-e3b0c44298fc` | 0 | 0 | 0 | 7 | 7 | 23079 | 370 | 0 | 14 | 0 | 0 |
| energized-power HEAD·master | `78bf29d429021699903cca8121c4531bdd3c9fb8-e3b0c44298fc` | 0 | 0 | 0 | 7 | 7 | 23079 | 370 | 0 | 14 | 0 | 0 |
| energized-power 26.4·声明线索 | `9a22f2c4ba9bee21cfd514ef3c6c1400d8c4aa12-e3b0c44298fc` | 0 | 0 | 0 | 7 | 7 | 23079 | 370 | 0 | 14 | 0 | 0 |
| energized-power 1.21.1·声明线索 | `ed3e7650bb5aeca135113b56c979df7fe8039734-e3b0c44298fc` | 0 | 0 | 0 | 7 | 7 | 23079 | 370 | 0 | 14 | 0 | 0 |
| enhancedvisuals 1.21.1·待核、HEAD·1.21 | `82b2cd72ea2a87b58ec83e9288e485130b59eee8-e3b0c44298fc` | 4 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| enhancedvisuals 26.4·声明线索 | `93b5787ff1aaaa1525bbae77385d1a30e74e72af-e3b0c44298fc` | 4 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| epic-fight 1.21.1·声明线索、HEAD·1.21.1 | `48910370c04c2844249b6da845d2ee8d36c8848f-e3b0c44298fc` | 49 | 1 | 42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| eternal-starlight 1.21.1·声明线索、HEAD·1.21.1-arch | `e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45-e3b0c44298fc` | 86 | 1 | 128 | 24 | 24 | 54193 | 108 | 0 | 40 | 6 | 0 |
| exposure 1.21.1·声明线索、HEAD·1.21.1 | `6b757575c097165fd7526185c86c8b4ba71b6391-e3b0c44298fc` | 31 | 1 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| farmers-delight 1.21.1·声明线索、HEAD·1.21 | `dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259-e3b0c44298fc` | 14 | 1 | 20 | 5 | 5 | 1688 | 7 | 0 | 5 | 0 | 0 |
| flowing-fluids 1.21.1·待核、26.4·声明线索、HEAD·master | `303ca9978de56ad077028fb8f32c8cafca26dd86-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| frostiful HEAD·26.1.x | `6ec9f264c6fc36662c830b56e9c9399a2db1a974-e3b0c44298fc` | 42 | 1 | 37 | 39 | 39 | 33653 | 370 | 11 | 108 | 4 | 0 |
| frostiful 1.21.1·声明线索 | `bba89c9ef66c2fcdcd1de9948937d24342586547-e3b0c44298fc` | 42 | 1 | 37 | 34 | 34 | 31853 | 155 | 11 | 108 | 4 | 0 |
| frostiful 1.21.1·声明线索 | `c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa-e3b0c44298fc` | 42 | 1 | 37 | 34 | 34 | 31853 | 155 | 11 | 108 | 4 | 0 |
| geckolib HEAD·main | `e1510b7cf7057b80a726864110b66c9e36d7272b-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| immersive-aircraft 1.21.1·声明线索、HEAD·1.21.1 | `7690eb782e8ca3d652a628c8ef74018722f64b0e-e3b0c44298fc` | 16 | 1 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| immersiveportals HEAD·1.21 | `2b1d3546aa60c7d866adfcb7236fba136a8433cb-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| immersiveportals 1.21.1·声明线索 | `c655bc80405574c679f9e91cb6290c9a5edcfee9-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| integrated-dynamics 1.21.1·声明线索 | `5d40bfa5a14f2e69caa9554503609a733c506bab-e3b0c44298fc` | 4 | 1 | 2 | 2 | 2 | 1001 | 0 | 0 | 0 | 0 | 0 |
| integrated-dynamics HEAD·master-26-lts | `a3cf36304dc1cd2d9196c201101b2949434910ac-e3b0c44298fc` | 4 | 1 | 2 | 2 | 2 | 1001 | 0 | 0 | 0 | 0 | 0 |
| malum 1.21.1·声明线索、HEAD·1.21.1 | `1b42436afa375ef073bcf828d3f740854f53d7bb-e3b0c44298fc` | 1051 | 1 | 718 | 15 | 15 | 85889 | 8 | 0 | 6 | 0 | 0 |
| mekanism HEAD·26.3 | `9801efb44db2adbdda8864ab90e449fa226656be-e3b0c44298fc` | 54 | 3 | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mekanism 1.21.1·声明线索 | `a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80-e3b0c44298fc` | 54 | 3 | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| minecraft-comes-alive-reborn HEAD·1.21.1 | `1349336790f6286388b956ca7f067744e5f3ea0d-e3b0c44298fc` | 100 | 1 | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| minecraft-comes-alive-reborn 1.21.1·声明线索 | `9df834dcf8320213cd060ef014531d7b1492bcf6-e3b0c44298fc` | 100 | 1 | 34 | 11 | 11 | 238512 | 11 | 0 | 0 | 2 | 0 |
| modern-industrialization HEAD·1.21.x | `2743abdc5b7b6b9f255936186acacf8ca5815e5c-e3b0c44298fc` | 0 | 0 | 0 | 1 | 1 | 512 | 0 | 0 | 0 | 0 | 0 |
| modern-industrialization 1.21.1·声明线索 | `8f085cc9cef82169047c06f5d67c17af0fb42d76-e3b0c44298fc` | 0 | 0 | 0 | 1 | 1 | 512 | 0 | 0 | 0 | 0 | 0 |
| moogs-voyager-structures 1.21.1·共用数据包、26.4·共用数据包、HEAD·1.21-datapack | `ddbbcd88e0c0f855c782c67da5db173e00984822-e3b0c44298fc` | 0 | 0 | 0 | 368 | 368 | 1307137 | 4522 | 60 | 337 | 1712 | 0 |
| mutant-monsters 1.21.1·待核 | `15e00d5b8cacfffeafc484a28743897ba03cec13-e3b0c44298fc` | 40 | 1 | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mutant-monsters HEAD·main | `b1f3fb60b839f900ea554d46ae97deef4aa35131-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| neo-origins 1.21.1·声明线索 | `4363c0b8a9d2269a76eab10fced1e7e056bba59d-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| neo-origins HEAD·master | `59358a52a0f0a72bae106bf64e3af51a5b7d2b40-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| neo-origins 26.4·声明线索 | `b70009b4e4e8348df4c127918f5de6cce4b441a6-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| occultism HEAD·version/26.1.2 | `42904fa1c474627000a944907f327b6074f7b784-e3b0c44298fc` | 8 | 1 | 8 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| occultism 1.21.1·声明线索 | `ed24ee03c4d812411411e48a6b20fa2ba21b6a5e-e3b0c44298fc` | 6 | 1 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| playerrevive 26.4·待核 | `190538e0b32e01955544d8a93616c57142d9f16e-e3b0c44298fc` | 4 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| playerrevive 1.21.1·待核、HEAD·1.21 | `94c790133e9193389a9f14bc901995dc7de789f2-e3b0c44298fc` | 4 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| pneumaticcraft-repressurized HEAD·1.21 | `0206d0095c7a18e130f549629481e1cd084a51ba-e3b0c44298fc` | 33 | 1 | 30 | 7 | 7 | 7686 | 75 | 0 | 20 | 5 | 0 |
| pneumaticcraft-repressurized 1.21.1·声明线索 | `74ae220c0a8bc37de8562567bbf2d5653b89110c-e3b0c44298fc` | 33 | 1 | 30 | 7 | 7 | 7686 | 75 | 0 | 20 | 5 | 0 |
| polyfactory 1.21.1·声明线索 | `75db0d9d7636cf4e3aac977877e417ef91026bd6-e3b0c44298fc` | 1 | 1 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| polyfactory 26.4·声明线索、HEAD·master | `c67c52b1bc634505aa025210df813bbf5f6511db-e3b0c44298fc` | 0 | 1 | 25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| roguelikedungeons 1.21.1·声明线索 | `0b4c53ce3a4dbd37004c6261f297cde14d093c65-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| roguelikedungeons 26.4·声明线索、HEAD·master | `5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4-e3b0c44298fc` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| spectrum 1.21.1·声明线索、HEAD·1.21.1-neoforge | `2122827f27ced60788365e9c43ed9acef39e0f88-e3b0c44298fc` | 331 | 1 | 246 | 107 | 107 | 403953 | 2058 | 366 | 804 | 273 | 0 |
| spectrum 1.21.1·声明线索 | `290af943e1b9de520fd58b44e39c9c4af4859062-e3b0c44298fc` | 330 | 1 | 237 | 106 | 106 | 402883 | 2066 | 363 | 805 | 272 | 0 |
| techreborn 1.21.1·声明线索 | `2a5cd9573e0e9f81c93b49e3683e90a68804eb6f-e3b0c44298fc` | 10 | 2 | 10 | 10 | 10 | 3251 | 56 | 0 | 20 | 4 | 0 |
| techreborn 26.4·声明线索、HEAD·26.4 | `6c8932be879323b08aebef45b39c689c968f825d-e3b0c44298fc` | 10 | 2 | 10 | 10 | 10 | 3251 | 56 | 0 | 20 | 4 | 0 |
| theurgy HEAD·version/26.1.2 | `6bf4116779ddcb4cf32c2e2429cbefec44626e99-e3b0c44298fc` | 1 | 1 | 1 | 16 | 16 | 1 | 0 | 0 | 0 | 0 | 0 |
| theurgy 1.21.1·声明线索 | `f41c065934bd2b0340cb7d9d678bfccbcf978535-e3b0c44298fc` | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| toil-and-trouble 1.21.1·声明线索 | `03b3e7ed731b6808f9917af83f249fe835a5a267-e3b0c44298fc` | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| toil-and-trouble 1.21.1·声明线索 | `208c9b7fb6fff92ccf79592a3b07fc80c7fbfea0-e3b0c44298fc` | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| toil-and-trouble HEAD·26.1 | `bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe-e3b0c44298fc` | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| twilight-forest 1.21.1·声明线索 | `98924520632df2033ba7682b8f0d833bd47283d1-e3b0c44298fc` | 229 | 1 | 328 | 274 | 274 | 121676 | 2677 | 5 | 1003 | 82 | 2 |
| twilight-forest HEAD·latest | `f14866440cb69d6bff11a028223ff5779621dd28-e3b0c44298fc` | 229 | 1 | 328 | 273 | 273 | 120495 | 2675 | 5 | 1003 | 82 | 2 |
| vampirism HEAD·dev | `0630c5f447ed8605f2d99ce4327ef18bd3939e96-e3b0c44298fc` | 37 | 2 | 43 | 217 | 217 | 1431911 | 2443 | 141 | 665 | 38 | 5 |
| vampirism 1.21.1·声明线索 | `8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc` | 25 | 1 | 30 | 146 | 146 | 69092 | 807 | 25 | 634 | 42 | 7 |
| yungs-better-dungeons 1.21.1·声明线索 | `6333a5fc695ba001a905a376229ae10a01562dba-1250e17051a5` | 0 | 0 | 0 | 227 | 227 | 48590 | 906 | 0 | 558 | 90 | 0 |
| yungs-better-dungeons HEAD·26.1.2 | `fa2cd2c9ca7db4d5ef1642bbaf0199a037519563-1250e17051a5` | 0 | 0 | 0 | 227 | 227 | 48590 | 906 | 0 | 558 | 90 | 0 |

## 解析异常（18）

- `["better-archeology","11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1-e3b0c44298fc.sqlite","common/src/main/resources/data/betterarcheology/structure/light_temple/side_room_4.nbt","无完整调色板或坐标，残缺记录见 extra._incomplete_blocks"]`
- `["better-archeology","f73d8d36a1f7cb21e05b3bb75addcafde5c78956-e3b0c44298fc.sqlite","common/src/main/resources/data/betterarcheology/structure/light_temple/side_room_4.nbt","无完整调色板或坐标，残缺记录见 extra._incomplete_blocks"]`
- `["twilight-forest","98924520632df2033ba7682b8f0d833bd47283d1-e3b0c44298fc.sqlite","src/main/resources/data/twilightforest/structure/lich_tower/grave.nbt","完整首流后有 23 字节，未解析尾部"]`
- `["twilight-forest","98924520632df2033ba7682b8f0d833bd47283d1-e3b0c44298fc.sqlite","src/main/resources/data/twilightforest/structure/lich_tower/grave_open.nbt","完整首流后有 35 字节，未解析尾部"]`
- `["twilight-forest","f14866440cb69d6bff11a028223ff5779621dd28-e3b0c44298fc.sqlite","src/main/resources/data/twilightforest/structure/lich_tower/grave.nbt","完整首流后有 23 字节，未解析尾部"]`
- `["twilight-forest","f14866440cb69d6bff11a028223ff5779621dd28-e3b0c44298fc.sqlite","src/main/resources/data/twilightforest/structure/lich_tower/grave_open.nbt","完整首流后有 35 字节，未解析尾部"]`
- `["vampirism","0630c5f447ed8605f2d99ce4327ef18bd3939e96-e3b0c44298fc.sqlite","projects/faction/src/main/resources/assets/factionapi/sounds/reserved/event/raid_failed.ogg","仅识别首包，未计时：截断页"]`
- `["vampirism","0630c5f447ed8605f2d99ce4327ef18bd3939e96-e3b0c44298fc.sqlite","projects/vampirism/src/main/resources/assets/vampirism/sounds/cc/ambient/scary.ogg","仅识别首包，未计时：('Ogg', 67668, b'ggS\\x00')"]`
- `["vampirism","0630c5f447ed8605f2d99ce4327ef18bd3939e96-e3b0c44298fc.sqlite","projects/vampirism/src/main/resources/assets/vampirism/sounds/cc/block/beam_enter_player.ogg","仅识别首包，未计时：('Ogg', 21228, b'ggS\\x00')"]`
- `["vampirism","0630c5f447ed8605f2d99ce4327ef18bd3939e96-e3b0c44298fc.sqlite","projects/vampirism/src/main/resources/assets/vampirism/sounds/reserved/block/vapor_still_crafting.ogg","仅识别首包，未计时：截断页"]`
- `["vampirism","0630c5f447ed8605f2d99ce4327ef18bd3939e96-e3b0c44298fc.sqlite","projects/vampirism/src/main/resources/data/vampirism/structure/village/savanna/houses/savanna_temple_1.nbt","调色板缺少方块名称，保留原始状态"]`
- `["vampirism","8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc.sqlite","src/main/resources/assets/vampirism/sounds/cc/ambient/ghosty_ambient.ogg","仅识别首包，未计时：('Ogg', 29511, b'ggS\\x00')"]`
- `["vampirism","8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc.sqlite","src/main/resources/assets/vampirism/sounds/cc/fx/bat_swarm.ogg","仅识别首包，未计时：('Ogg', 63532, b'gS\\x00\\x00')"]`
- `["vampirism","8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc.sqlite","src/main/resources/assets/vampirism/sounds/reserved/ambient/mother.ogg","仅识别首包，未计时：('Ogg', 199288, b'ggS\\x00')"]`
- `["vampirism","8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc.sqlite","src/main/resources/assets/vampirism/sounds/reserved/ambient/vampire_forest.ogg","仅识别首包，未计时：('Ogg', 19716, b'ggS\\x00')"]`
- `["vampirism","8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc.sqlite","src/main/resources/assets/vampirism/sounds/reserved/block/potion_table_crafting.ogg","仅识别首包，未计时：截断页"]`
- `["vampirism","8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc.sqlite","src/main/resources/assets/vampirism/sounds/reserved/block/remains_hit.ogg","仅识别首包，未计时：('Ogg', 8276, b'ggS\\x00')"]`
- `["vampirism","8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947-e3b0c44298fc.sqlite","src/main/resources/data/vampirism/structure/village/savanna/houses/savanna_temple_1.nbt","调色板缺少方块名称，保留原始状态"]`
