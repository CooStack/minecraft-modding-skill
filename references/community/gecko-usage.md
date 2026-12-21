# GeckoLib 在主模组中的使用证据

默认分支 44 个项目；历史清单 1.21.1 共 51 条、26.4 共 15 条。按项目与提交合并为 92 行。排除社区移植、冲突快照和 GeckoLib 本库；多项目仓库仅扫描清单子目录。

读法：先看直接导入，再按文件后的行号区分实现接口、类型引用、方法定义与调用。去除注释和字符串后查 Java、Kotlin、Scala、Groovy 的 `com.geckolib`、`software.bernie.geckolib` 或 `software.bernie.geckolib3` 导入；示例按路径分列。其他源码只计标识符提及。构建脚本可能只配置仓库或可选依赖；元数据记录声明，编译情况查构建结果。资源按 `.geo.json`、`.animation.json` 或 `.animation.json5` 文件名统计，实际使用的库查资源加载入口。

每个归档核验 SHA-256。注释外、双引号中完整的库限定名按字符串出现次数单独计数，可能与其他列重叠。命中后沿类名查反射调用；零命中时可补查扫描未覆盖的字符串拼接、动态表达式、传递依赖、未收录子模块和运行时加载。`head` 指默认分支快照，查历史版本时选对应提交，具体依赖以目标工程的解析结果为准。

## 从用途选项目

- 核对实战动作时，从服务端切招、同步刻追到控制器、附着层和实际姿势。确认片段覆盖目标时刻后，按[逐招时序表](../encounter-review.md#逐招时序表)检查迟加入、反制中断和死亡切换。
- [Occultism](geckolib/occultism.md)：查 Afrit、StorageController 和发光层；比较默认分支的渲染状态与历史提交的骨骼处理。
- [Theurgy](geckolib/theurgy.md)：查 CalcinationOven 和 Distiller，从运转条件、动画控制器追到两套渲染入口。
- [Epic Fight](geckolib/epic-fight.md)：查 `compileOnly`、兼容模块与几何转换；角色动作切换另查 Epic Fight 的客户端动画器。
- [Neo Origins](geckolib/neo-origins.md)：没有直接导入，但有双包名反射调用；按消息、替身实例和触发名排查。
- 按用途核对配置：Immersive Portals 的 `enable_geckolib` 为 `false`；Mekanism 的相关配置用于数据生成；Malum 配置仓库。Cobblemon 与 Spectrum 命中资源文件名，需另查加载这些文件的代码。

## 提交覆盖

|项目 / 提交|清单|源码 / 配置文件|导入 / 示例文件|构建 / 元数据行|格式文件|其他源码|类名字符串|
|---|---|---:|---:|---:|---:|---:|---:|
|[additional-enchanted-miner · 3e335893c25f](https://github.com/Kotori316/QuarryPlus/tree/3e335893c25fbbe7341a93672a9e208cee1460d4/)|26.4|329 / 27|0 / 0|0 / 0|0|0|0|
|[additional-enchanted-miner · 5bd754d770e0](https://github.com/Kotori316/QuarryPlus/tree/5bd754d770e026e6863a45cbf9acbfa1cd26735f/)|1.21.1|309 / 24|0 / 0|0 / 0|0|0|0|
|[additional-enchanted-miner · 76869f49fe88](https://github.com/Kotori316/QuarryPlus/tree/76869f49fe88dd1cb49012d6819f6a35521e7336/)|head|341 / 29|0 / 0|0 / 0|0|0|0|
|[ae2 · 79b485a26e27](https://github.com/AppliedEnergistics/Applied-Energistics-2/tree/79b485a26e273c5c30a031ba847dc4ffe626b811/)|head|1470 / 7|0 / 0|0 / 0|0|0|0|
|[ae2 · ef54477d756d](https://github.com/AppliedEnergistics/Applied-Energistics-2/tree/ef54477d756dca07800904777b3b4b1f400f4bcb/)|1.21.1|1493 / 7|0 / 0|0 / 0|0|0|0|
|[aether · 04875348b648](https://github.com/The-Aether-Team/The-Aether/tree/04875348b64822eb5c5dcd344cbc9dddfb39e06f/)|1.21.1|797 / 5|0 / 0|0 / 0|0|0|0|
|[aether · 0febf5a1e95c](https://github.com/The-Aether-Team/The-Aether/tree/0febf5a1e95c880372e1101f9fad28f0c185e898/)|1.21.1|826 / 5|0 / 0|0 / 0|0|0|0|
|[aether · e07d30e16fbd](https://github.com/The-Aether-Team/The-Aether/tree/e07d30e16fbd0f09cc067b39594035e395dcf996/)|head|797 / 5|0 / 0|0 / 0|0|0|0|
|[anvilcraft · 32111936ddeb](https://github.com/Anvil-Dev/AnvilCraft/tree/32111936ddebf5cf24136c21834f408444af019f/)|26.4|2956 / 13|0 / 0|0 / 0|0|0|0|
|[anvilcraft · 664c3477fb12](https://github.com/Anvil-Dev/AnvilCraft/tree/664c3477fb12450da41bd2948b5a484cd5131b66/)|head|2717 / 13|0 / 0|0 / 0|0|0|0|
|[anvilcraft · fec2f2000b82](https://github.com/Anvil-Dev/AnvilCraft/tree/fec2f2000b826b5d53a68440addee3460994ba79/)|1.21.1|2709 / 13|0 / 0|0 / 0|0|0|0|
|[bending · 37b365928886](https://github.com/PrimordialMoros/Bending/tree/37b3659288861b06871efbdfb023eab0e3f6546a/)|1.21.1|673 / 20|0 / 0|0 / 0|0|0|0|
|[bending · 3bff037cfadf](https://github.com/PrimordialMoros/Bending/tree/3bff037cfadfa79abec410cdb94beb13f9ae0d15/)|head|699 / 21|0 / 0|0 / 0|0|0|0|
|[better-archeology · 11c6e42d8f72](https://github.com/Pandarix/BetterArcheology-MultiLoaded/tree/11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1/)|1.21.1|107 / 17|0 / 0|0 / 0|0|0|0|
|[better-archeology · f73d8d36a1f7](https://github.com/Pandarix/BetterArcheology-MultiLoaded/tree/f73d8d36a1f7cb21e05b3bb75addcafde5c78956/)|head|114 / 17|0 / 0|0 / 0|0|0|0|
|[carpet · 17e1bcafdffa](https://github.com/gnembon/fabric-carpet/tree/17e1bcafdffaa9e2ed2fdc080a896f85e98a88c5/)|head|423 / 5|0 / 0|0 / 0|0|0|0|
|[carpet · 8ced7f345635](https://github.com/gnembon/fabric-carpet/tree/8ced7f34563541a1d18463237693dcd8f2a476b2/)|26.4|423 / 5|0 / 0|0 / 0|0|0|0|
|[carpet · e8ea8494b1a1](https://github.com/gnembon/fabric-carpet/tree/e8ea8494b1a16715eaef623261e7b5c9158230a6/)|1.21.1|414 / 5|0 / 0|0 / 0|0|0|0|
|[cobblemon · 5aba9a9c58f6](https://gitlab.com/cable-mc/cobblemon/-/tree/5aba9a9c58f657037e336151589ef5fed2e11421/)|head|3028 / 18|0 / 0|0 / 0|2364|0|0|
|[cobblemon · b79dbcca802e](https://gitlab.com/cable-mc/cobblemon/-/tree/b79dbcca802e10fb7eda89c568a874f7891a2d28/)|1.21.1|3030 / 18|0 / 0|0 / 0|2364|0|0|
|[combat-roll · 21ea9cbdb45b](https://github.com/ZsoltMolnarrr/CombatRoll/tree/21ea9cbdb45b4abca4408c3a90bb2587b3711b29/)|head|52 / 10|0 / 0|0 / 0|0|0|0|
|[combat-roll · 42f01cd64cd4](https://github.com/ZsoltMolnarrr/CombatRoll/tree/42f01cd64cd4fad2324996b6b7909d478b448411/)|1.21.1|68 / 13|0 / 0|0 / 0|0|0|0|
|[create · 1526635fb69a](https://github.com/Creators-of-Create/Create/tree/1526635fb69afb525577c13479fd3a4ca90032fb/)|head|2017 / 5|0 / 0|0 / 0|0|0|0|
|[create · ac0c444d9828](https://github.com/Creators-of-Create/Create/tree/ac0c444d9828da3453ae8cc65338e8de063286fb/)|1.21.1|2016 / 7|0 / 0|0 / 0|0|0|0|
|[deeperdarker · 0b46b30a162d](https://github.com/KyaniteMods/DeeperAndDarker/tree/0b46b30a162d827455c8f707d30afad4dcfbc35c/)|1.21.1|171 / 10|0 / 0|0 / 0|0|0|0|
|[deeperdarker · 2d5a93082a5d](https://github.com/KyaniteMods/DeeperAndDarker/tree/2d5a93082a5dd7931838826907ce902a8d55c09f/)|head|378 / 5|0 / 0|0 / 0|0|0|0|
|[deeperdarker · a9b965615c16](https://github.com/KyaniteMods/DeeperAndDarker/tree/a9b965615c16b9aa935b1a62fc5b2c6dbecb223c/)|1.21.1|188 / 5|0 / 0|0 / 0|0|0|0|
|[embers-and-icicles · f95ec7c66f06](https://github.com/cassiancc/Embers-And-Icicles/tree/f95ec7c66f06c98609b3b6643a912a3b33842923/)|head、1.21.1、26.4|97 / 17|0 / 0|0 / 0|0|0|0|
|[enderio · 4c482da69e76](https://github.com/Team-EnderIO/EnderIO/tree/4c482da69e76f2b46bfeeac64ef0ac277c318eaa/)|1.21.1|1235 / 15|0 / 0|0 / 0|0|0|0|
|[enderio · ff72695a7ab2](https://github.com/Team-EnderIO/EnderIO/tree/ff72695a7ab226d301fe76db7bf47195f9c591ef/)|head|1244 / 15|0 / 0|0 / 0|0|0|0|
|[enderscape · 6d1f0cb7b9dd](https://github.com/Penumbra-MC/Enderscape/tree/6d1f0cb7b9dd08145c237858d0bfb51d50554bef/)|26.4|582 / 5|0 / 0|0 / 0|0|0|0|
|[enderscape · 722d658dfb88](https://github.com/Penumbra-MC/Enderscape/tree/722d658dfb8867c603c8f2253f7d3fdc2e5e8e54/)|1.21.1|350 / 5|0 / 0|0 / 0|0|0|0|
|[enderscape · 759383d4c3a4](https://github.com/Penumbra-MC/Enderscape/tree/759383d4c3a4c35feb1073ef9343eb19b2862191/)|1.21.1|422 / 5|0 / 0|0 / 0|0|0|0|
|[enderscape · d5bb71f37dc0](https://github.com/Penumbra-MC/Enderscape/tree/d5bb71f37dc0169d79f56e906d6f65ac84b823eb/)|head|574 / 5|0 / 0|0 / 0|0|0|0|
|[energized-power · 411ebd685d3a](https://github.com/JDDev0/EnergizedPower/tree/411ebd685d3aa0c731a4cfdb07b7bc529aadd415/)|26.4|808 / 5|0 / 0|0 / 0|0|0|0|
|[energized-power · 513ab170cff2](https://github.com/JDDev0/EnergizedPower/tree/513ab170cff201c22f619cc93a5592bb55d50be0/)|1.21.1|766 / 5|0 / 0|0 / 0|0|0|0|
|[energized-power · 78bf29d42902](https://github.com/JDDev0/EnergizedPower/tree/78bf29d429021699903cca8121c4531bdd3c9fb8/)|head|803 / 5|0 / 0|0 / 0|0|0|0|
|[energized-power · 9a22f2c4ba9b](https://github.com/JDDev0/EnergizedPower/tree/9a22f2c4ba9bee21cfd514ef3c6c1400d8c4aa12/)|26.4|808 / 5|0 / 0|0 / 0|0|0|0|
|[energized-power · ed3e7650bb5a](https://github.com/JDDev0/EnergizedPower/tree/ed3e7650bb5aeca135113b56c979df7fe8039734/)|1.21.1|748 / 5|0 / 0|0 / 0|0|0|0|
|[enhancedvisuals · 82b2cd72ea2a](https://github.com/CreativeMD/EnhancedVisuals/tree/82b2cd72ea2a87b58ec83e9288e485130b59eee8/)|head、1.21.1|85 / 5|0 / 0|0 / 0|0|0|0|
|[enhancedvisuals · 93b5787ff1aa](https://github.com/CreativeMD/EnhancedVisuals/tree/93b5787ff1aaaa1525bbae77385d1a30e74e72af/)|26.4|86 / 5|0 / 0|0 / 0|0|0|0|
|[epic-fight · 48910370c04c](https://github.com/Yesssssman/epicfightmod/tree/48910370c04c2844249b6da845d2ee8d36c8848f/)|head、1.21.1|939 / 10|3 / 0|2 / 3|0|2|0|
|[eternal-starlight · e5e69ccb113b](https://github.com/LeoMinecraftModding/eternal-starlight/tree/e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45/)|head、1.21.1|1193 / 10|0 / 0|0 / 0|0|0|0|
|[exposure · 6b757575c097](https://github.com/mortuusars/Exposure/tree/6b757575c097165fd7526185c86c8b4ba71b6391/)|head、1.21.1|470 / 11|0 / 0|0 / 0|0|0|0|
|[farmers-delight · dd8b9b0bfec9](https://github.com/vectorwing/FarmersDelight/tree/dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259/)|head、1.21.1|246 / 5|0 / 0|0 / 0|0|0|0|
|[flowing-fluids · 303ca9978de5](https://github.com/Traben-0/flowing_fluids/tree/303ca9978de56ad077028fb8f32c8cafca26dd86/)|head、1.21.1、26.4|112 / 35|0 / 0|0 / 0|0|0|0|
|[frostiful · 6ec9f264c6fc](https://github.com/TheDeathlyCow/frostiful/tree/6ec9f264c6fc36662c830b56e9c9399a2db1a974/)|head|304 / 15|0 / 0|0 / 0|0|0|0|
|[frostiful · bba89c9ef66c](https://github.com/TheDeathlyCow/frostiful/tree/bba89c9ef66c2fcdcd1de9948937d24342586547/)|1.21.1|233 / 6|0 / 0|0 / 0|0|0|0|
|[frostiful · c1f857d9d95a](https://github.com/TheDeathlyCow/frostiful/tree/c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa/)|1.21.1|233 / 6|0 / 0|0 / 0|0|0|0|
|[immersive-aircraft · 7690eb782e8c](https://github.com/Luke100000/ImmersiveAircraft/tree/7690eb782e8ca3d652a628c8ef74018722f64b0e/)|head、1.21.1|199 / 11|0 / 0|0 / 0|0|0|0|
|[immersiveportals · 2b1d3546aa60](https://github.com/iPortalTeam/ImmersivePortalsMod/tree/2b1d3546aa60c7d866adfcb7236fba136a8433cb/)|head|492 / 5|0 / 0|3 / 1|0|0|0|
|[immersiveportals · c655bc804055](https://github.com/iPortalTeam/ImmersivePortalsMod/tree/c655bc80405574c679f9e91cb6290c9a5edcfee9/)|1.21.1|492 / 5|0 / 0|3 / 1|0|0|0|
|[integrated-dynamics · 5d40bfa5a14f](https://github.com/CyclopsMC/IntegratedDynamics/tree/5d40bfa5a14f2e69caa9554503609a733c506bab/)|1.21.1|961 / 5|0 / 0|0 / 0|0|0|0|
|[integrated-dynamics · a3cf36304dc1](https://github.com/CyclopsMC/IntegratedDynamics/tree/a3cf36304dc1cd2d9196c201101b2949434910ac/)|head|1041 / 5|0 / 0|0 / 0|0|0|0|
|[malum · 1b42436afa37](https://github.com/SammySemicolon/Malum-Mod/tree/1b42436afa375ef073bcf828d3f740854f53d7bb/)|head、1.21.1|1210 / 5|0 / 0|2 / 0|0|0|0|
|[mekanism · 9801efb44db2](https://github.com/mekanism/Mekanism/tree/9801efb44db2adbdda8864ab90e449fa226656be/)|head|2984 / 13|0 / 0|1 / 1|0|0|0|
|[mekanism · a00109e4856f](https://github.com/mekanism/Mekanism/tree/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/)|1.21.1|2459 / 12|0 / 0|1 / 1|0|0|0|
|[minecraft-comes-alive-reborn · 1349336790f6](https://github.com/Luke100000/minecraft-comes-alive/tree/1349336790f6286388b956ca7f067744e5f3ea0d/)|head|510 / 14|0 / 0|0 / 0|0|0|0|
|[minecraft-comes-alive-reborn · 9df834dcf832](https://github.com/Luke100000/minecraft-comes-alive/tree/9df834dcf8320213cd060ef014531d7b1492bcf6/)|1.21.1|847 / 15|0 / 0|0 / 0|0|0|0|
|[modern-industrialization · 2743abdc5b7b](https://github.com/AztechMC/Modern-Industrialization/tree/2743abdc5b7b6b9f255936186acacf8ca5815e5c/)|head|817 / 6|0 / 0|0 / 0|0|0|0|
|[modern-industrialization · 8f085cc9cef8](https://github.com/AztechMC/Modern-Industrialization/tree/8f085cc9cef82169047c06f5d67c17af0fb42d76/)|1.21.1|817 / 6|0 / 0|0 / 0|0|0|0|
|[moogs-voyager-structures · ddbbcd88e0c0](https://github.com/Moog-s-Mods/MoogsVoyagerStructures/tree/ddbbcd88e0c0f855c782c67da5db173e00984822/)|head、1.21.1、26.4|0 / 8|0 / 0|0 / 0|0|0|0|
|[mutant-monsters · 15e00d5b8cac](https://github.com/Fuzss/mutant-monsters/tree/15e00d5b8cacfffeafc484a28743897ba03cec13/)|1.21.1|131 / 10|0 / 0|0 / 0|0|0|0|
|[mutant-monsters · b1f3fb60b839](https://github.com/Fuzss/mutant-monsters/tree/b1f3fb60b839f900ea554d46ae97deef4aa35131/)|head|0 / 0|0 / 0|0 / 0|0|0|0|
|[neo-origins · 4363c0b8a9d2](https://github.com/CyberDay1/NeoOrigins/tree/4363c0b8a9d2269a76eab10fced1e7e056bba59d/)|1.21.1|1004 / 7|0 / 0|0 / 0|3|2|2|
|[neo-origins · 59358a52a0f0](https://github.com/CyberDay1/NeoOrigins/tree/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/)|head|1012 / 7|0 / 0|0 / 0|3|2|2|
|[neo-origins · b70009b4e4e8](https://github.com/CyberDay1/NeoOrigins/tree/b70009b4e4e8348df4c127918f5de6cce4b441a6/)|26.4|990 / 7|0 / 0|0 / 0|3|2|2|
|[occultism · 42904fa1c474](https://github.com/klikli-dev/occultism/tree/42904fa1c474627000a944907f327b6074f7b784/)|head|1007 / 5|32 / 0|5 / 3|42|0|0|
|[occultism · ed24ee03c4d8](https://github.com/klikli-dev/occultism/tree/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/)|1.21.1|761 / 5|35 / 0|4 / 4|42|0|0|
|[playerrevive · 190538e0b32e](https://github.com/CreativeMD/PlayerRevive/tree/190538e0b32e01955544d8a93616c57142d9f16e/)|26.4|26 / 3|0 / 0|0 / 0|0|0|0|
|[playerrevive · 94c790133e91](https://github.com/CreativeMD/PlayerRevive/tree/94c790133e9193389a9f14bc901995dc7de789f2/)|head、1.21.1|25 / 3|0 / 0|0 / 0|0|0|0|
|[pneumaticcraft-repressurized · 0206d0095c7a](https://github.com/TeamPneumatic/pnc-repressurized/tree/0206d0095c7a18e130f549629481e1cd084a51ba/)|head|1534 / 5|0 / 0|0 / 0|0|0|0|
|[pneumaticcraft-repressurized · 74ae220c0a8b](https://github.com/TeamPneumatic/pnc-repressurized/tree/74ae220c0a8bc37de8562567bbf2d5653b89110c/)|1.21.1|1534 / 5|0 / 0|0 / 0|0|0|0|
|[polyfactory · 75db0d9d7636](https://github.com/Patbox/PolyFactory/tree/75db0d9d7636cf4e3aac977877e417ef91026bd6/)|1.21.1|420 / 5|0 / 0|0 / 0|0|0|0|
|[polyfactory · c67c52b1bc63](https://github.com/Patbox/PolyFactory/tree/c67c52b1bc634505aa025210df813bbf5f6511db/)|head、26.4|677 / 5|0 / 0|0 / 0|0|0|0|
|[roguelikedungeons · 0b4c53ce3a4d](https://github.com/Greymerk/minecraft-roguelike/tree/0b4c53ce3a4dbd37004c6261f297cde14d093c65/)|1.21.1|332 / 5|0 / 0|0 / 0|0|0|0|
|[roguelikedungeons · 5a972ad2d2be](https://github.com/Greymerk/minecraft-roguelike/tree/5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4/)|head、26.4|340 / 5|0 / 0|0 / 0|0|0|0|
|[spectrum · 2122827f27ce](https://github.com/DaFuqs/Spectrum/tree/2122827f27ced60788365e9c43ed9acef39e0f88/)|head、1.21.1|1757 / 7|0 / 0|0 / 0|2|0|0|
|[spectrum · 290af943e1b9](https://github.com/DaFuqs/Spectrum/tree/290af943e1b9de520fd58b44e39c9c4af4859062/)|1.21.1|1770 / 8|0 / 0|0 / 0|2|0|0|
|[techreborn · 2a5cd9573e0e](https://github.com/TechReborn/TechReborn/tree/2a5cd9573e0e9f81c93b49e3683e90a68804eb6f/)|1.21.1|581 / 13|0 / 0|0 / 0|0|0|0|
|[techreborn · 6c8932be8793](https://github.com/TechReborn/TechReborn/tree/6c8932be879323b08aebef45b39c689c968f825d/)|head、26.4|784 / 14|0 / 0|0 / 0|0|0|0|
|[theurgy · 6bf4116779dd](https://github.com/klikli-dev/theurgy/tree/6bf4116779ddcb4cf32c2e2429cbefec44626e99/)|head|601 / 6|45 / 0|5 / 3|9|0|0|
|[theurgy · f41c065934bd](https://github.com/klikli-dev/theurgy/tree/f41c065934bd2b0340cb7d9d678bfccbcf978535/)|1.21.1|511 / 6|38 / 0|4 / 5|7|0|0|
|[toil-and-trouble · 03b3e7ed731b](https://github.com/cassiancc/Toil-and-Trouble/tree/03b3e7ed731b6808f9917af83f249fe835a5a267/)|1.21.1|41 / 10|0 / 0|0 / 0|0|0|0|
|[toil-and-trouble · 208c9b7fb6ff](https://github.com/cassiancc/Toil-and-Trouble/tree/208c9b7fb6fff92ccf79592a3b07fc80c7fbfea0/)|1.21.1|43 / 14|0 / 0|0 / 0|0|0|0|
|[toil-and-trouble · bb3f1d7485eb](https://github.com/cassiancc/Toil-and-Trouble/tree/bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe/)|head|48 / 12|0 / 0|0 / 0|0|0|0|
|[twilight-forest · 98924520632d](https://github.com/TeamTwilight/twilightforest/tree/98924520632df2033ba7682b8f0d833bd47283d1/)|1.21.1|1619 / 6|0 / 0|0 / 0|0|0|0|
|[twilight-forest · f14866440cb6](https://github.com/TeamTwilight/twilightforest/tree/f14866440cb69d6bff11a028223ff5779621dd28/)|head|1803 / 6|0 / 0|0 / 0|0|0|0|
|[vampirism · 0630c5f447ed](https://github.com/TeamLapen/Vampirism/tree/0630c5f447ed8605f2d99ce4327ef18bd3939e96/)|head|1964 / 19|0 / 0|0 / 0|0|0|0|
|[vampirism · 8ebbdd62ad8d](https://github.com/TeamLapen/Vampirism/tree/8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947/)|1.21.1|1094 / 10|0 / 0|0 / 0|0|0|0|
|[yungs-better-dungeons · 6333a5fc695b](https://github.com/YUNG-GANG/YUNGs-Mods/tree/6333a5fc695ba001a905a376229ae10a01562dba/YUNGs-Better-Dungeons/)|1.21.1|79 / 10|0 / 0|0 / 0|0|0|0|
|[yungs-better-dungeons · fa2cd2c9ca7d](https://github.com/YUNG-GANG/YUNGs-Mods/tree/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-Better-Dungeons/)|head|69 / 8|0 / 0|0 / 0|0|0|0|

### [cobblemon · 5aba9a9c58f6](https://gitlab.com/cable-mc/cobblemon/-/tree/5aba9a9c58f657037e336151589ef5fed2e11421/) · head

**资源命名样本**

- [common/src/main/resources/assets/cobblemon/bedrock/berries/aguav_berry.geo.json](https://gitlab.com/cable-mc/cobblemon/-/blob/5aba9a9c58f657037e336151589ef5fed2e11421/common/src/main/resources/assets/cobblemon/bedrock/berries/aguav_berry.geo.json)


### [cobblemon · b79dbcca802e](https://gitlab.com/cable-mc/cobblemon/-/tree/b79dbcca802e10fb7eda89c568a874f7891a2d28/) · 1.21.1

**资源命名样本**

- [common/src/main/resources/assets/cobblemon/bedrock/berries/aguav_berry.geo.json](https://gitlab.com/cable-mc/cobblemon/-/blob/b79dbcca802e10fb7eda89c568a874f7891a2d28/common/src/main/resources/assets/cobblemon/bedrock/berries/aguav_berry.geo.json)


### [epic-fight · 48910370c04c](https://github.com/Yesssssman/epicfightmod/tree/48910370c04c2844249b6da845d2ee8d36c8848f/) · head、1.21.1

兼容适配：沿盔甲渲染器、骨骼与几何数据转换追查外部模型接入。角色动作由 Epic Fight 的动画器驱动。

**直接导入及关键符号行**

- [src/main/java/yesman/epicfight/compat/geckolib/GeckolibCompat.java:7](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/compat/geckolib/GeckolibCompat.java#L7) 导入行 7。`GeoModelTransformer` 14,22,27；`GeoRenderEvent` 40,82
- [src/main/java/yesman/epicfight/compat/geckolib/client/GeoModelTransformer.java:29](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/compat/geckolib/client/GeoModelTransformer.java#L29) 导入行 29,30,31,32,33,34,35,36,37。`GeoModelTransformer` 49；`GeoCube` 50,51,52,53,54,55,56,57,60,63,194,224,231,259,276,448,470,591；`GeoModelPartition` 59,63,109,130,131,132,133,134,135,136,137,166,172,179；`GeoBone` 61,63,112,113,114,115,116,117,118,119,142,161,179,216,695,700,704,705,718,733,751；`GeoAnimatable` 73,93；`GeoRenderProvider` 77,97；`GeoArmorRenderer` 79,99；`BoneSnapshot` 147,734,752；`setRotX` 153；`setRotY` 154；`setRotZ` 155；`RenderUtil` 186,197,198,199；`GeoMeshPartDefinition` 200,208,695,697,701；`GeoQuad` 232,292,485,601；`GeoVertex` 240,602,646
- [src/main/java/yesman/epicfight/compat/geckolib/mixin/MixinGeoArmorRenderer.java:6](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/compat/geckolib/mixin/MixinGeoArmorRenderer.java#L6) 导入行 6,7。`GeoArmorRenderer` 9；`GeoBone` 12,15,18,21,24,27,30,33

**待核对的代码提及**

- [src/main/java/yesman/epicfight/compat/MinecraftMod.java:13](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/compat/MinecraftMod.java#L13) 无直接导入；核对包名、全限定名或兼容桥接
- [src/main/java/yesman/epicfight/compat/geckolib/GeckolibMixinPlugin.java:1](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/java/yesman/epicfight/compat/geckolib/GeckolibMixinPlugin.java#L1) 无直接导入；核对包名、全限定名或兼容桥接

**构建脚本线索**

- [build.gradle.kts:95](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/build.gradle.kts#L95) `compileOnly(libs.geckolib)`
- [gradle/build-logic/conventions/src/main/kotlin/epicfight-base.gradle.kts:75](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/gradle/build-logic/conventions/src/main/kotlin/epicfight-base.gradle.kts#L75) `strictMaven("GeckoLib", "https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/", "software.bernie.geckolib")`

**版本属性、目录或加载器声明**

- [gradle/libs.versions.toml:28](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/gradle/libs.versions.toml#L28) `geckolib = "4.8.3"`
- [gradle/libs.versions.toml:63](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/gradle/libs.versions.toml#L63) `geckolib = { module = "software.bernie.geckolib:geckolib-neoforge-1.21.1", version.ref = "geckolib" }`
- [src/main/resources/META-INF/neoforge.mods.toml:26](https://github.com/Yesssssman/epicfightmod/blob/48910370c04c2844249b6da845d2ee8d36c8848f/src/main/resources/META-INF/neoforge.mods.toml#L26) `config = "${modId}-compat.geckolib.mixins.json"`


### [immersiveportals · 2b1d3546aa60](https://github.com/iPortalTeam/ImmersivePortalsMod/tree/2b1d3546aa60c7d866adfcb7236fba136a8433cb/) · head

**构建脚本线索**

- [build.gradle:58](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/2b1d3546aa60c7d866adfcb7236fba136a8433cb/build.gradle#L58) `maven { url 'https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/' }`
- [build.gradle:125](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/2b1d3546aa60c7d866adfcb7236fba136a8433cb/build.gradle#L125) `if (project.enable_geckolib.equals('true')) {`
- [build.gradle:127](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/2b1d3546aa60c7d866adfcb7236fba136a8433cb/build.gradle#L127) `modLocalRuntime('software.bernie.geckolib:geckolib-fabric-1.20:4.2') {`

**版本属性、目录或加载器声明**

- [gradle.properties:23](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/2b1d3546aa60c7d866adfcb7236fba136a8433cb/gradle.properties#L23) `enable_geckolib=false`


### [immersiveportals · c655bc804055](https://github.com/iPortalTeam/ImmersivePortalsMod/tree/c655bc80405574c679f9e91cb6290c9a5edcfee9/) · 1.21.1

**构建脚本线索**

- [build.gradle:58](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/build.gradle#L58) `maven { url 'https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/' }`
- [build.gradle:125](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/build.gradle#L125) `if (project.enable_geckolib.equals('true')) {`
- [build.gradle:127](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/build.gradle#L127) `modLocalRuntime('software.bernie.geckolib:geckolib-fabric-1.20:4.2') {`

**版本属性、目录或加载器声明**

- [gradle.properties:23](https://github.com/iPortalTeam/ImmersivePortalsMod/blob/c655bc80405574c679f9e91cb6290c9a5edcfee9/gradle.properties#L23) `enable_geckolib=false`


### [malum · 1b42436afa37](https://github.com/SammySemicolon/Malum-Mod/tree/1b42436afa375ef073bcf828d3f740854f53d7bb/) · head、1.21.1

**构建脚本线索**

- [build.gradle.kts:113](https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/build.gradle.kts#L113) `maven("https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/") { // GeckoLib`
- [build.gradle.kts:115](https://github.com/SammySemicolon/Malum-Mod/blob/1b42436afa375ef073bcf828d3f740854f53d7bb/build.gradle.kts#L115) `includeGroup("software.bernie.geckolib")`


### [mekanism · 9801efb44db2](https://github.com/mekanism/Mekanism/tree/9801efb44db2adbdda8864ab90e449fa226656be/) · head

**构建脚本线索**

- [build.gradle:835](https://github.com/mekanism/Mekanism/blob/9801efb44db2adbdda8864ab90e449fa226656be/build.gradle#L835) `datagenIntegrationBiomesWeveGoneLocalRuntime("curse.maven:geckolib-388172:${geckolib_id}")`

**版本属性、目录或加载器声明**

- [gradle.properties:68](https://github.com/mekanism/Mekanism/blob/9801efb44db2adbdda8864ab90e449fa226656be/gradle.properties#L68) `geckolib_id=8945638`


### [mekanism · a00109e4856f](https://github.com/mekanism/Mekanism/tree/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/) · 1.21.1

**构建脚本线索**

- [build.gradle:523](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/build.gradle#L523) `datagenMainRuntimeOnly("curse.maven:geckolib-388172:${geckolib_id}")`

**版本属性、目录或加载器声明**

- [gradle.properties:66](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/gradle.properties#L66) `geckolib_id=6659026`


### [neo-origins · 4363c0b8a9d2](https://github.com/CyberDay1/NeoOrigins/tree/4363c0b8a9d2269a76eab10fced1e7e056bba59d/) · 1.21.1

**完整类名字符串候选，按出现次数计**

- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:46](https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L46) `"software.bernie.geckolib.animatable.GeoEntity"`
- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:47](https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L47) `"com.geckolib.animatable.GeoEntity"`

**待核对的代码提及**

- [src/main/java/com/cyberday1/neoorigins/compat/GeckoLibCompat.java:25](https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/compat/GeckoLibCompat.java#L25) 可选依赖探测或变形动画桥接，未直接导入库类型
- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:3](https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L3) 可选依赖探测或变形动画桥接，未直接导入库类型

**资源命名样本**

- [src/main/resources/assets/neoorigins/geo/black_hole.geo.json](https://github.com/CyberDay1/NeoOrigins/blob/4363c0b8a9d2269a76eab10fced1e7e056bba59d/src/main/resources/assets/neoorigins/geo/black_hole.geo.json)


### [neo-origins · 59358a52a0f0](https://github.com/CyberDay1/NeoOrigins/tree/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/) · head

**完整类名字符串候选，按出现次数计**

- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:46](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L46) `"software.bernie.geckolib.animatable.GeoEntity"`
- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:47](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L47) `"com.geckolib.animatable.GeoEntity"`

**待核对的代码提及**

- [src/main/java/com/cyberday1/neoorigins/compat/GeckoLibCompat.java:25](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/compat/GeckoLibCompat.java#L25) 可选依赖探测或变形动画桥接，未直接导入库类型
- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:3](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L3) 可选依赖探测或变形动画桥接，未直接导入库类型

**资源命名样本**

- [src/main/resources/assets/neoorigins/geo/black_hole.geo.json](https://github.com/CyberDay1/NeoOrigins/blob/59358a52a0f0a72bae106bf64e3af51a5b7d2b40/src/main/resources/assets/neoorigins/geo/black_hole.geo.json)


### [neo-origins · b70009b4e4e8](https://github.com/CyberDay1/NeoOrigins/tree/b70009b4e4e8348df4c127918f5de6cce4b441a6/) · 26.4

**完整类名字符串候选，按出现次数计**

- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:46](https://github.com/CyberDay1/NeoOrigins/blob/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L46) `"software.bernie.geckolib.animatable.GeoEntity"`
- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:47](https://github.com/CyberDay1/NeoOrigins/blob/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L47) `"com.geckolib.animatable.GeoEntity"`

**待核对的代码提及**

- [src/main/java/com/cyberday1/neoorigins/compat/GeckoLibCompat.java:25](https://github.com/CyberDay1/NeoOrigins/blob/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/java/com/cyberday1/neoorigins/compat/GeckoLibCompat.java#L25) 可选依赖探测或变形动画桥接，未直接导入库类型
- [src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java:3](https://github.com/CyberDay1/NeoOrigins/blob/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/java/com/cyberday1/neoorigins/compat/animation/MorphAnimationBridges.java#L3) 可选依赖探测或变形动画桥接，未直接导入库类型

**资源命名样本**

- [src/main/resources/assets/neoorigins/geo/black_hole.geo.json](https://github.com/CyberDay1/NeoOrigins/blob/b70009b4e4e8348df4c127918f5de6cce4b441a6/src/main/resources/assets/neoorigins/geo/black_hole.geo.json)


### [occultism · 42904fa1c474](https://github.com/klikli-dev/occultism/tree/42904fa1c474627000a944907f327b6074f7b784/) · head

实体与方块实体动画：从实例缓存、控制器追到模型骨骼、附着物与发光渲染层。

**直接导入及关键符号行**

- [src/main/java/com/klikli_dev/occultism/client/model/entity/AfritUnboundModel.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/model/entity/AfritUnboundModel.java#L25) 导入行 25。`DefaultedGeoModel` 30
- [src/main/java/com/klikli_dev/occultism/client/model/entity/DefaultedJobEntityModel.java:3](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/model/entity/DefaultedJobEntityModel.java#L3) 导入行 3,4,5,6。`DefaultedEntityGeoModel` 19；`GeoAnimatable` 19；`DataTicket` 20,22,24；`GeoRenderState` 93,102,108；`getModelResource` 102；`getTextureResource` 108；`getAnimationResource` 114
- [src/main/java/com/klikli_dev/occultism/client/model/entity/DevilFamiliarModel.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/model/entity/DevilFamiliarModel.java#L25) 导入行 25。`DefaultedGeoModel` 31
- [src/main/java/com/klikli_dev/occultism/client/model/entity/MaridUnboundModel.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/model/entity/MaridUnboundModel.java#L25) 导入行 25。`DefaultedGeoModel` 30
- [src/main/java/com/klikli_dev/occultism/client/model/entity/WonderingTraderModel.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/model/entity/WonderingTraderModel.java#L25) 导入行 25。`DefaultedGeoModel` 30
- [src/main/java/com/klikli_dev/occultism/client/model/tile/DimensionalMatrixModel.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/model/tile/DimensionalMatrixModel.java#L25) 导入行 25,26。`GeoModel` 31；`GeoRenderState` 33,38；`getModelResource` 33；`getTextureResource` 38；`getAnimationResource` 43
- [src/main/java/com/klikli_dev/occultism/client/render/blockentity/OccultismGeoBlockEntityRenderState.java:8](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/blockentity/OccultismGeoBlockEntityRenderState.java#L8) 导入行 8,9,10。`GeoRenderState` 16；`DataTicket` 17,20,25,40；`DataTickets` 31,36
- [src/main/java/com/klikli_dev/occultism/client/render/blockentity/StorageControllerGeoRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/blockentity/StorageControllerGeoRenderer.java#L25) 导入行 25,26,27。`GeoBlockRenderer` 39；`GeoModel` 45；`RenderPassInfo` 55
- [src/main/java/com/klikli_dev/occultism/client/render/entity/AfritRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/AfritRenderer.java#L25) 导入行 25,26,27,28。`GeoRenderLayer` 51,54；`BlockAndItemGeoLayer` 54；`RenderUtil` 59；`GeoBone` 74
- [src/main/java/com/klikli_dev/occultism/client/render/entity/AfritUnboundRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/AfritUnboundRenderer.java#L25) 导入行 25。`GeoRenderLayer` 37
- [src/main/java/com/klikli_dev/occultism/client/render/entity/DevilFamiliarRenderer.java:3](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/DevilFamiliarRenderer.java#L3) 导入行 3。`GeoEntityRenderer` 9
- [src/main/java/com/klikli_dev/occultism/client/render/entity/DjinniRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/DjinniRenderer.java#L25) 导入行 25,26,27,28。`GeoRenderLayer` 53,56；`BlockAndItemGeoLayer` 56；`RenderUtil` 71；`GeoBone` 85
- [src/main/java/com/klikli_dev/occultism/client/render/entity/FoliotRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/FoliotRenderer.java#L25) 导入行 25,26,27,28。`GeoRenderLayer` 53,56；`BlockAndItemGeoLayer` 56；`RenderUtil` 74；`GeoBone` 88
- [src/main/java/com/klikli_dev/occultism/client/render/entity/MaridRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/MaridRenderer.java#L25) 导入行 25,26,27,28。`GeoRenderLayer` 51,54；`BlockAndItemGeoLayer` 54；`RenderUtil` 59；`GeoBone` 74
- [src/main/java/com/klikli_dev/occultism/client/render/entity/MaridUnboundRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/MaridUnboundRenderer.java#L25) 导入行 25。`GeoRenderLayer` 37
- [src/main/java/com/klikli_dev/occultism/client/render/entity/OccultismGeoLivingEntityRenderer.java:8](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/OccultismGeoLivingEntityRenderer.java#L8) 导入行 8,9,10,11,12,13。`GeoAnimatable` 22；`GeoEntityRenderer` 22；`GeoModel` 23；`BoneSnapshots` 33；`RenderPassInfo` 33；`DefaultAnimations` 36,37
- [src/main/java/com/klikli_dev/occultism/client/render/entity/WonderingTraderRenderer.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/WonderingTraderRenderer.java#L25) 导入行 25,26,27,28,29。`GeoRenderLayer` 48；`BoneSnapshots` 62,75,79；`RenderPassInfo` 62,75；`DefaultAnimations` 65,66；`getBone` 76；`GeoBone` 79,80
- [src/main/java/com/klikli_dev/occultism/client/render/entity/glowlayer/ConditionalGlowingGeoLayer.java:6](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/glowlayer/ConditionalGlowingGeoLayer.java#L6) 导入行 6,7,8,9,10。`AutoGlowingGeoLayer` 16；`GeoAnimatable` 16；`GeoRenderState` 16；`GeoRenderer` 18；`RenderUtil` 24
- [src/main/java/com/klikli_dev/occultism/client/render/entity/state/OccultismGeoLivingEntityRenderState.java:8](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/client/render/entity/state/OccultismGeoLivingEntityRenderState.java#L8) 导入行 8,9,10。`GeoRenderState` 16；`DataTicket` 17,21,26,41；`DataTickets` 32,37
- [src/main/java/com/klikli_dev/occultism/common/blockentity/StorageControllerBlockEntity.java:26](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/blockentity/StorageControllerBlockEntity.java#L26) 导入行 26,27,28,29,30,31,32,33。`GeoBlockEntity` 92；`AnimatableInstanceCache` 99,712；`GeckoLibUtil` 99；`createInstanceCache` 99；`AnimationTest` 256；`PlayState` 256,259；`RawAnimation` 257；`setAnimation` 257；`thenLoop` 258；`ControllerRegistrar` 707；`registerControllers` 707；`AnimationController` 708
- [src/main/java/com/klikli_dev/occultism/common/entity/familiar/DevilFamiliarEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/familiar/DevilFamiliarEntity.java#L25) 导入行 25,26,27,28,29,30,31,32。`GeoEntity` 67；`AnimatableInstanceCache` 72,216；`GeckoLibUtil` 72；`createInstanceCache` 72；`ControllerRegistrar` 191；`registerControllers` 191；`AnimationController` 192；`AnimationTest` 201；`PlayState` 201,209；`RawAnimation` 204,208,212；`setAndContinue` 204,212；`thenPlay` 204,208,212；`setAnimation` 208
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritEntity.java#L25) 导入行 25,26,27,28,29,30,31,32,33。`GeoEntity` 43；`AnimatableInstanceCache` 44,90；`GeckoLibUtil` 44；`createInstanceCache` 44；`ControllerRegistrar` 75；`registerControllers` 75；`AnimationController` 76；`AnimationTest` 80；`GeoAnimatable` 80；`PlayState` 80；`RawAnimation` 83,86；`setAndContinue` 83,86；`thenPlay` 83,86
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritUnboundEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritUnboundEntity.java#L25) 导入行 25,26,27,28,29,30,31,32,33。`GeoEntity` 61；`AnimatableInstanceCache` 62,159；`GeckoLibUtil` 62；`createInstanceCache` 62；`ControllerRegistrar` 144；`registerControllers` 144；`AnimationController` 145；`AnimationTest` 149；`GeoAnimatable` 149；`PlayState` 149；`RawAnimation` 152,155；`setAndContinue` 152,155；`thenPlay` 152,155
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/DjinniEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/DjinniEntity.java#L25) 导入行 25,26,27,28,29,30,31,32,33。`GeoEntity` 49；`AnimatableInstanceCache` 53,127；`GeckoLibUtil` 53；`createInstanceCache` 53；`ControllerRegistrar` 111；`registerControllers` 111；`AnimationController` 112；`AnimationTest` 116；`GeoAnimatable` 116；`PlayState` 116；`RawAnimation` 119,122；`setAndContinue` 119,122；`thenLoop` 119；`thenPlay` 122
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/FoliotEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/FoliotEntity.java#L25) 导入行 25,26,27,28,29,30,31,32,33。`GeoEntity` 49；`AnimatableInstanceCache` 53,127；`GeckoLibUtil` 53；`createInstanceCache` 53；`ControllerRegistrar` 111；`registerControllers` 111；`AnimationController` 112；`AnimationTest` 116；`GeoAnimatable` 116；`PlayState` 116；`RawAnimation` 119,122；`setAndContinue` 119,122；`thenLoop` 119；`thenPlay` 122
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridEntity.java#L25) 导入行 25,26,27,28,29,30,31,32,33。`GeoEntity` 45；`AnimatableInstanceCache` 47,88；`GeckoLibUtil` 47；`createInstanceCache` 47；`ControllerRegistrar` 73；`registerControllers` 73；`AnimationController` 74；`AnimationTest` 78；`GeoAnimatable` 78；`PlayState` 78；`RawAnimation` 81,84；`setAndContinue` 81,84；`thenPlay` 81,84
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridUnboundEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridUnboundEntity.java#L25) 导入行 25,26,27,28,29,30,31,32,33。`GeoEntity` 60；`AnimatableInstanceCache` 61,137；`GeckoLibUtil` 61；`createInstanceCache` 61；`ControllerRegistrar` 122；`registerControllers` 122；`AnimationController` 123；`AnimationTest` 127；`GeoAnimatable` 127；`PlayState` 127；`RawAnimation` 130,133；`setAndContinue` 130,133；`thenPlay` 130,133
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusband.java:3](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusband.java#L3) 导入行 3,4,5,6,7,8,9,10,11。`GeoEntity` 24；`AnimatableInstanceCache` 33,66；`GeckoLibUtil` 33；`createInstanceCache` 33；`ControllerRegistrar` 45；`registerControllers` 45；`AnimationController` 46；`AnimationTest` 50；`GeoAnimatable` 50；`PlayState` 50；`RawAnimation` 53,57,60,62；`setAndContinue` 53,57,60,62；`thenPlay` 53,57,60,62
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusbandModel.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusbandModel.java#L25) 导入行 25。`DefaultedEntityGeoModel` 28
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWife.java:3](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWife.java#L3) 导入行 3,4,5,6,7,8,9,10,11。`GeoEntity` 24；`AnimatableInstanceCache` 33,66；`GeckoLibUtil` 33；`createInstanceCache` 33；`ControllerRegistrar` 45；`registerControllers` 45；`AnimationController` 46；`AnimationTest` 50；`GeoAnimatable` 50；`PlayState` 50；`RawAnimation` 53,57,60,62；`setAndContinue` 53,57,60,62；`thenPlay` 53,57,60,62
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWifeModel.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWifeModel.java#L25) 导入行 25。`DefaultedEntityGeoModel` 28
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/wonderingtrader/WonderingTraderEntity.java:25](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/java/com/klikli_dev/occultism/common/entity/spirit/wonderingtrader/WonderingTraderEntity.java#L25) 导入行 25,26,27,28,29,30,31,32,33。`GeoEntity` 71；`AnimatableInstanceCache` 78,344；`GeckoLibUtil` 78；`createInstanceCache` 78；`ControllerRegistrar` 321；`registerControllers` 321；`AnimationController` 322；`AnimationTest` 326；`GeoAnimatable` 326；`PlayState` 326；`RawAnimation` 329,334,339；`setAndContinue` 329,333,338；`thenPlay` 329；`thenLoop` 334,339

**构建脚本线索**

- [build.gradle:129](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/build.gradle#L129) `name = "Geckolib Maven"`
- [build.gradle:130](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/build.gradle#L130) `url = "https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/"`
- [build.gradle:132](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/build.gradle#L132) `includeGroup "com.geckolib"`
- [build.gradle:202](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/build.gradle#L202) `implementation ("com.geckolib:geckolib-neoforge-${minecraft_version}:${geckolib_version}") {transitive=false}`
- [build.gradle:288](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/build.gradle#L288) `geckolib_version       : geckolib_version,`

**版本属性、目录或加载器声明**

- [gradle.properties:29](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/gradle.properties#L29) `geckolib_version=5.5.1`
- [src/main/templates/META-INF/neoforge.mods.toml:67](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/templates/META-INF/neoforge.mods.toml#L67) `modId = "geckolib"`
- [src/main/templates/META-INF/neoforge.mods.toml:69](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/templates/META-INF/neoforge.mods.toml#L69) `versionRange = "[${geckolib_version},)"`

**资源命名样本**

- [src/main/resources/assets/occultism/geckolib/animations/dimensional_matrix.animation.json](https://github.com/klikli-dev/occultism/blob/42904fa1c474627000a944907f327b6074f7b784/src/main/resources/assets/occultism/geckolib/animations/dimensional_matrix.animation.json)


### [occultism · ed24ee03c4d8](https://github.com/klikli-dev/occultism/tree/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/) · 1.21.1

实体与方块实体动画：从实例缓存、控制器追到模型骨骼、附着物与发光渲染层。

**直接导入及关键符号行**

- [src/main/java/com/klikli_dev/occultism/client/model/entity/AfritWildModel.java:29](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/model/entity/AfritWildModel.java#L29) 导入行 29。`DefaultedGeoModel` 31；`getTextureResource` 44
- [src/main/java/com/klikli_dev/occultism/client/model/entity/DefaultedJobEntityModel.java:10](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/model/entity/DefaultedJobEntityModel.java#L10) 导入行 10,11,12,13,14,15,16。`DefaultedEntityGeoModel` 21；`GeoAnimatable` 21；`GeckoLibCache` 40；`getTextureResource` 67,76；`getModelResource` 71；`getAnimationResource` 81；`AnimationState` 86；`setCustomAnimations` 86,87；`GeoBone` 89,95；`getBone` 89,95；`DataTickets` 91,97；`EntityModelData` 91,97；`setRotY` 92,98；`setRotX` 93,99
- [src/main/java/com/klikli_dev/occultism/client/model/entity/DevilFamiliarModel.java:28](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/model/entity/DevilFamiliarModel.java#L28) 导入行 28。`DefaultedGeoModel` 31
- [src/main/java/com/klikli_dev/occultism/client/model/entity/DragonFamiliarModel.java:16](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/model/entity/DragonFamiliarModel.java#L16) 导入行 16。`Color` 307,321
- [src/main/java/com/klikli_dev/occultism/client/model/entity/MaridUnboundModel.java:29](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/model/entity/MaridUnboundModel.java#L29) 导入行 29。`DefaultedGeoModel` 31；`getTextureResource` 44
- [src/main/java/com/klikli_dev/occultism/client/model/entity/WonderingTraderModel.java:34](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/model/entity/WonderingTraderModel.java#L34) 导入行 34,35,36,37,38。`DefaultedGeoModel` 40；`getTextureResource` 53；`AnimationState` 57；`setCustomAnimations` 57,58；`GeoBone` 64,67,71,77,90,91；`getBone` 64,67,71,77；`DataTickets` 73,79；`EntityModelData` 73,79；`setRotY` 74,80；`setRotX` 75,81
- [src/main/java/com/klikli_dev/occultism/client/model/tile/DimensionalMatrixModel.java:28](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/model/tile/DimensionalMatrixModel.java#L28) 导入行 28。`GeoModel` 30；`getModelResource` 32；`getTextureResource` 37；`getAnimationResource` 42
- [src/main/java/com/klikli_dev/occultism/client/render/blockentity/StorageControllerGeoRenderer.java:35](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/blockentity/StorageControllerGeoRenderer.java#L35) 导入行 35,36,37,38,39,40,41。`GeoBlockRenderer` 43；`GeoModel` 45,51；`BakedGeoModel` 57；`AnimationState` 76；`DataTickets` 79,80；`GeoBone` 90；`getTextureResource` 100；`Color` 104,111
- [src/main/java/com/klikli_dev/occultism/client/render/entity/AfritRenderer.java:34](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/AfritRenderer.java#L34) 导入行 34,35,36。`GeoEntityRenderer` 40；`addRenderLayer` 45,46；`BlockAndItemGeoLayer` 46；`GeoBone` 52,57
- [src/main/java/com/klikli_dev/occultism/client/render/entity/AfritWildRenderer.java:29](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/AfritWildRenderer.java#L29) 导入行 29。`GeoEntityRenderer` 31；`addRenderLayer` 36
- [src/main/java/com/klikli_dev/occultism/client/render/entity/DevilFamiliarRenderer.java:6](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/DevilFamiliarRenderer.java#L6) 导入行 6。`GeoEntityRenderer` 8
- [src/main/java/com/klikli_dev/occultism/client/render/entity/DjinniRenderer.java:36](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/DjinniRenderer.java#L36) 导入行 36,37,38。`GeoEntityRenderer` 42；`addRenderLayer` 47,48；`BlockAndItemGeoLayer` 48；`GeoBone` 61,66
- [src/main/java/com/klikli_dev/occultism/client/render/entity/FoliotRenderer.java:37](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/FoliotRenderer.java#L37) 导入行 37,38,39。`GeoEntityRenderer` 43；`addRenderLayer` 48,49；`BlockAndItemGeoLayer` 49；`GeoBone` 62,67
- [src/main/java/com/klikli_dev/occultism/client/render/entity/GoatFamiliarRenderer.java:39](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/GoatFamiliarRenderer.java#L39) 导入行 39。`Color` 89
- [src/main/java/com/klikli_dev/occultism/client/render/entity/GuardianFamiliarRenderer.java:47](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/GuardianFamiliarRenderer.java#L47) 导入行 47。`Color` 97
- [src/main/java/com/klikli_dev/occultism/client/render/entity/MaridRenderer.java:34](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/MaridRenderer.java#L34) 导入行 34,35,36。`GeoEntityRenderer` 40；`addRenderLayer` 45,46；`BlockAndItemGeoLayer` 46；`GeoBone` 52,57
- [src/main/java/com/klikli_dev/occultism/client/render/entity/MaridUnboundRenderer.java:29](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/MaridUnboundRenderer.java#L29) 导入行 29。`GeoEntityRenderer` 31；`addRenderLayer` 36
- [src/main/java/com/klikli_dev/occultism/client/render/entity/MummyFamiliarRenderer.java:52](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/MummyFamiliarRenderer.java#L52) 导入行 52。`Color` 126
- [src/main/java/com/klikli_dev/occultism/client/render/entity/WonderingTraderRenderer.java:38](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/WonderingTraderRenderer.java#L38) 导入行 38,39。`GeoEntityRenderer` 41；`addRenderLayer` 46；`BakedGeoModel` 50
- [src/main/java/com/klikli_dev/occultism/client/render/entity/glowlayer/ConditionalGlowingGeoLayer.java:14](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/client/render/entity/glowlayer/ConditionalGlowingGeoLayer.java#L14) 导入行 14,15,16,17,18,19。`GeoAnimatable` 21；`GeoRenderLayer` 21；`GeoRenderer` 22；`AutoGlowingTexture` 29,32,44,47；`getTextureResource` 29,32,44,47；`ClientUtil` 37；`BakedGeoModel` 51
- [src/main/java/com/klikli_dev/occultism/common/blockentity/StorageControllerBlockEntity.java:72](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/blockentity/StorageControllerBlockEntity.java#L72) 导入行 72,73,74,75。`GeoBlockEntity` 84,210,664；`AnimatableInstanceCache` 91,668；`GeckoLibUtil` 91；`createInstanceCache` 91；`AnimationState` 210；`PlayState` 210,213；`RawAnimation` 211；`setAnimation` 211；`thenLoop` 212；`AnimatableManager` 663；`registerControllers` 663；`AnimationController` 664
- [src/main/java/com/klikli_dev/occultism/common/entity/familiar/DevilFamiliarEntity.java:57](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/familiar/DevilFamiliarEntity.java#L57) 导入行 57,58,59,60,61。`GeoEntity` 65；`AnimatableInstanceCache` 72,199；`GeckoLibUtil` 72；`createInstanceCache` 72；`AnimatableManager` 174；`registerControllers` 174；`AnimationController` 175；`AnimationState` 184；`GeoAnimatable` 184；`PlayState` 184,192；`RawAnimation` 187,191,195；`setAndContinue` 187,195；`thenPlay` 187,191,195；`setAnimation` 191
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritEntity.java:33](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritEntity.java#L33) 导入行 33,34,35,36,37。`GeoEntity` 39；`AnimatableInstanceCache` 40,86；`GeckoLibUtil` 40；`createInstanceCache` 40；`AnimatableManager` 71；`registerControllers` 71；`AnimationController` 72；`AnimationState` 76；`GeoAnimatable` 76；`PlayState` 76；`RawAnimation` 79,82；`setAndContinue` 79,82；`thenPlay` 79,82
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritWildEntity.java:47](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/AfritWildEntity.java#L47) 导入行 47,48,49,50,51。`GeoEntity` 55；`AnimatableInstanceCache` 56,152；`GeckoLibUtil` 56；`createInstanceCache` 56；`AnimatableManager` 137；`registerControllers` 137；`AnimationController` 138；`AnimationState` 142；`GeoAnimatable` 142；`PlayState` 142；`RawAnimation` 145,148；`setAndContinue` 145,148；`thenPlay` 145,148
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/DjinniEntity.java:36](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/DjinniEntity.java#L36) 导入行 36,37,38,39,40。`GeoEntity` 44；`AnimatableInstanceCache` 48,122；`GeckoLibUtil` 48；`createInstanceCache` 48；`AnimatableManager` 106；`registerControllers` 106；`AnimationController` 107；`AnimationState` 111；`GeoAnimatable` 111；`PlayState` 111；`RawAnimation` 114,117；`setAndContinue` 114,117；`thenLoop` 114；`thenPlay` 117
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/FoliotEntity.java:36](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/FoliotEntity.java#L36) 导入行 36,37,38,39,40。`GeoEntity` 44；`AnimatableInstanceCache` 48,122；`GeckoLibUtil` 48；`createInstanceCache` 48；`AnimatableManager` 106；`registerControllers` 106；`AnimationController` 107；`AnimationState` 111；`GeoAnimatable` 111；`PlayState` 111；`RawAnimation` 114,117；`setAndContinue` 114,117；`thenLoop` 114；`thenPlay` 117
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridEntity.java:34](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridEntity.java#L34) 导入行 34,35,36,37,38。`GeoEntity` 40；`AnimatableInstanceCache` 42,83；`GeckoLibUtil` 42；`createInstanceCache` 42；`AnimatableManager` 68；`registerControllers` 68；`AnimationController` 69；`AnimationState` 73；`GeoAnimatable` 73；`PlayState` 73；`RawAnimation` 76,79；`setAndContinue` 76,79；`thenPlay` 76,79
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridUnboundEntity.java:47](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/MaridUnboundEntity.java#L47) 导入行 47,48,49,50,51。`GeoEntity` 55；`AnimatableInstanceCache` 56,132；`GeckoLibUtil` 56；`createInstanceCache` 56；`AnimatableManager` 117；`registerControllers` 117；`AnimationController` 118；`AnimationState` 122；`GeoAnimatable` 122；`PlayState` 122；`RawAnimation` 125,128；`setAndContinue` 125,128；`thenPlay` 125,128
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusband.java:11](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusband.java#L11) 导入行 11,12,13,14,15。`GeoEntity` 17；`AnimatableInstanceCache` 26,59；`GeckoLibUtil` 26；`createInstanceCache` 26；`AnimatableManager` 38；`registerControllers` 38；`AnimationController` 39；`AnimationState` 43；`GeoAnimatable` 43；`PlayState` 43；`RawAnimation` 46,50,53,55；`setAndContinue` 46,50,53,55；`thenPlay` 46,50,53,55
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusbandModel.java:26](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusbandModel.java#L26) 导入行 26,27,28,29,30。`DefaultedGeoModel` 33；`AnimationState` 45；`setCustomAnimations` 45,46；`GeoBone` 48；`getBone` 48；`DataTickets` 50；`EntityModelData` 50；`setRotY` 51；`setRotX` 52
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusbandRenderer.java:26](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/husband/DemonicHusbandRenderer.java#L26) 导入行 26。`GeoEntityRenderer` 28
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWife.java:11](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWife.java#L11) 导入行 11,12,13,14,15。`GeoEntity` 17；`AnimatableInstanceCache` 26,59；`GeckoLibUtil` 26；`createInstanceCache` 26；`AnimatableManager` 38；`registerControllers` 38；`AnimationController` 39；`AnimationState` 43；`GeoAnimatable` 43；`PlayState` 43；`RawAnimation` 46,50,53,55；`setAndContinue` 46,50,53,55；`thenPlay` 46,50,53,55
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWifeModel.java:26](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWifeModel.java#L26) 导入行 26,27,28,29,30。`DefaultedGeoModel` 33；`AnimationState` 45；`setCustomAnimations` 45,46；`GeoBone` 48；`getBone` 48；`DataTickets` 50；`EntityModelData` 50；`setRotY` 51；`setRotX` 52
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWifeRenderer.java:26](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/demonicpartner/wife/DemonicWifeRenderer.java#L26) 导入行 26。`GeoEntityRenderer` 28
- [src/main/java/com/klikli_dev/occultism/common/entity/spirit/wonderingtrader/WonderingTraderEntity.java:54](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/java/com/klikli_dev/occultism/common/entity/spirit/wonderingtrader/WonderingTraderEntity.java#L54) 导入行 54,55,56,57,58,59。`GeoEntity` 63；`AnimatableInstanceCache` 64,309；`GeckoLibUtil` 64；`createInstanceCache` 64；`AnimatableManager` 286；`registerControllers` 286；`AnimationController` 287；`AnimationState` 291；`GeoAnimatable` 291；`PlayState` 291；`RawAnimation` 294,299,304；`setAndContinue` 294,298,303；`thenPlay` 294；`thenLoop` 299,304

**构建脚本线索**

- [build.gradle:132](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/build.gradle#L132) `name = "Geckolib Maven"`
- [build.gradle:133](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/build.gradle#L133) `url = "https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/"`
- [build.gradle:135](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/build.gradle#L135) `includeGroup "software.bernie.geckolib"`
- [build.gradle:202](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/build.gradle#L202) `implementation ("software.bernie.geckolib:geckolib-neoforge-${minecraft_version}:${geckolib_version}") {transitive=false}`

**版本属性、目录或加载器声明**

- [gradle.properties:53](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/gradle.properties#L53) `geckolib_version=4.6.6`
- [gradle.properties:54](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/gradle.properties#L54) `geckolib_version_range=[4.5.5,)`
- [src/main/resources/META-INF/neoforge.mods.toml:61](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/resources/META-INF/neoforge.mods.toml#L61) `modId = "geckolib"`
- [src/main/resources/META-INF/neoforge.mods.toml:63](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/resources/META-INF/neoforge.mods.toml#L63) `versionRange = "${geckolib_version_range}"`

**资源命名样本**

- [src/main/resources/assets/occultism/animations/dimensional_matrix.animation.json](https://github.com/klikli-dev/occultism/blob/ed24ee03c4d812411411e48a6b20fa2ba21b6a5e/src/main/resources/assets/occultism/animations/dimensional_matrix.animation.json)


### [spectrum · 2122827f27ce](https://github.com/DaFuqs/Spectrum/tree/2122827f27ced60788365e9c43ed9acef39e0f88/) · head、1.21.1

**资源命名样本**

- [raw/models/kindling.animation.json](https://github.com/DaFuqs/Spectrum/blob/2122827f27ced60788365e9c43ed9acef39e0f88/raw/models/kindling.animation.json)


### [spectrum · 290af943e1b9](https://github.com/DaFuqs/Spectrum/tree/290af943e1b9de520fd58b44e39c9c4af4859062/) · 1.21.1

**资源命名样本**

- [raw/models/kindling.animation.json](https://github.com/DaFuqs/Spectrum/blob/290af943e1b9de520fd58b44e39c9c4af4859062/raw/models/kindling.animation.json)


### [theurgy · 6bf4116779dd](https://github.com/klikli-dev/theurgy/tree/6bf4116779ddcb4cf32c2e2429cbefec44626e99/) · head

炼金设备与物品：对照方块实体和手持物的模型、渲染器及运行状态动画。

**直接导入及关键符号行**

- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationAnimationBehaviour.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationAnimationBehaviour.java#L7) 导入行 7,8,9。`RawAnimation` 15,18,21,23；`thenPlay` 16,19；`thenLoop` 17,20,22,24；`AnimationTest` 31；`PlayState` 31,47；`setAnimation` 36,38,40,42
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 41；`AnimatableManager` 141；`registerControllers` 141；`AnimationController` 142；`AnimatableInstanceCache` 146
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 23；`AnimatableInstanceCache` 25,37；`GeckoLibUtil` 25；`createInstanceCache` 25；`AnimatableManager` 32；`registerControllers` 32；`GeoRenderProvider` 42,43；`createGeoRenderer` 42；`GeoItemRenderer` 44,47
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenItemRenderer.java#L7) 导入行 7,8,9。`GeoItemRenderer` 13；`GeoRenderState` 21；`RenderPassInfo` 21
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 17,22；`getModelResource` 17；`getTextureResource` 22；`getAnimationResource` 27
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenRenderer.java#L7) 导入行 7。`GeoBlockRenderer` 12
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerAnimationBehaviour.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerAnimationBehaviour.java#L7) 导入行 7,8,9。`RawAnimation` 14,17,20,22；`thenPlay` 15,18；`thenLoop` 16,19,21,23；`AnimationTest` 30；`PlayState` 30,46；`setAnimation` 35,37,39,41
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 41；`AnimatableManager` 142；`registerControllers` 142；`AnimationController` 143；`AnimatableInstanceCache` 147
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 23；`AnimatableInstanceCache` 25,37；`GeckoLibUtil` 25；`createInstanceCache` 25；`AnimatableManager` 32；`registerControllers` 32；`GeoRenderProvider` 42,43；`createGeoRenderer` 42；`GeoItemRenderer` 44,47
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerItemRenderer.java#L7) 导入行 7,8,9。`GeoItemRenderer` 13；`GeoRenderState` 21；`RenderPassInfo` 21
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 16,21；`getModelResource` 16；`getTextureResource` 21；`getAnimationResource` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerRenderer.java#L7) 导入行 7。`GeoBlockRenderer` 12
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 40；`AnimatableInstanceCache` 42,131；`GeckoLibUtil` 42；`createInstanceCache` 42；`AnimatableManager` 126；`registerControllers` 126
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 23；`AnimatableInstanceCache` 25,37；`GeckoLibUtil` 25；`createInstanceCache` 25；`AnimatableManager` 32；`registerControllers` 32；`GeoRenderProvider` 42,43；`createGeoRenderer` 42；`GeoItemRenderer` 44,47
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 40；`AnimatableInstanceCache` 42,132；`GeckoLibUtil` 42；`createInstanceCache` 42；`AnimatableManager` 127；`registerControllers` 127
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 23；`AnimatableInstanceCache` 25,37；`GeckoLibUtil` 25；`createInstanceCache` 25；`AnimatableManager` 32；`registerControllers` 32；`GeoRenderProvider` 42,43；`createGeoRenderer` 42；`GeoItemRenderer` 44,47
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 40；`AnimatableInstanceCache` 42,132；`GeckoLibUtil` 42；`createInstanceCache` 42；`AnimatableManager` 127；`registerControllers` 127
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 23；`AnimatableInstanceCache` 25,37；`GeckoLibUtil` 25；`createInstanceCache` 25；`AnimatableManager` 32；`registerControllers` 32；`GeoRenderProvider` 42,43；`createGeoRenderer` 42；`GeoItemRenderer` 44,47
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselItemRenderer.java#L7) 导入行 7,8,9。`GeoItemRenderer` 13；`GeoRenderState` 21；`RenderPassInfo` 21
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 16,21；`getModelResource` 16；`getTextureResource` 21；`getAnimationResource` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselRenderer.java#L7) 导入行 7。`GeoBlockRenderer` 12
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselItemRenderer.java#L7) 导入行 7,8,9。`GeoItemRenderer` 13；`GeoRenderState` 21；`RenderPassInfo` 21
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 16,21；`getModelResource` 16；`getTextureResource` 21；`getAnimationResource` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselRenderer.java#L7) 导入行 7。`GeoBlockRenderer` 12
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselItemRenderer.java#L7) 导入行 7,8,9。`GeoItemRenderer` 13；`GeoRenderState` 21；`RenderPassInfo` 21
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 16,21；`getModelResource` 16；`getTextureResource` 21；`getAnimationResource` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselRenderer.java#L7) 导入行 7。`GeoBlockRenderer` 12
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/LogisticsNexusBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/LogisticsNexusBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 29；`AnimatableInstanceCache` 30,134；`GeckoLibUtil` 30；`createInstanceCache` 30；`AnimatableManager` 130；`registerControllers` 130
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/LogisticsNexusBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/LogisticsNexusBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 37；`AnimatableInstanceCache` 38,92；`GeckoLibUtil` 38；`createInstanceCache` 38；`AnimatableManager` 88；`registerControllers` 88；`GeoRenderProvider` 97,98；`createGeoRenderer` 97；`GeoItemRenderer` 99,102
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusItemRenderer.java#L7) 导入行 7,8,9,10,11,12,13。`GeoItemRenderer` 22,46,47；`GeoRenderState` 29,34,41,46,52,56；`RenderPassInfo` 29,34,41,52,56；`BoneSnapshots` 41；`GeoRenderLayer` 46；`GeoBone` 52,56；`PerBoneRender` 52；`getBone` 53
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 16,21；`getModelResource` 16；`getTextureResource` 21；`getAnimationResource` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusPortalLayer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusPortalLayer.java#L7) 导入行 7,8,9,10,11。`GeoRenderLayer` 19；`GeoBlockRenderer` 20；`GeoBone` 25,29；`PerBoneRender` 25；`RenderPassInfo` 25,29；`getBone` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/logisticsnexus/render/LogisticsNexusRenderer.java#L7) 导入行 7,8,9,10,11,12。`GeoBlockRenderer` 24；`DataTicket` 25,26,27,28,29,30,77,86,91,96；`DataTickets` 52,53；`BoneSnapshots` 66；`RenderPassInfo` 66；`GeoRenderState` 76
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 49；`AnimatableInstanceCache` 51,217；`GeckoLibUtil` 51；`createInstanceCache` 51；`AnimatableManager` 212；`registerControllers` 212
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 23；`AnimatableInstanceCache` 25,37；`GeckoLibUtil` 25；`createInstanceCache` 25；`AnimatableManager` 32；`registerControllers` 32；`GeoRenderProvider` 42,43；`createGeoRenderer` 42；`GeoItemRenderer` 44,47
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorItemRenderer.java#L7) 导入行 7,8,9。`GeoItemRenderer` 13；`GeoRenderState` 21；`RenderPassInfo` 21
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 16,21；`getModelResource` 16；`getTextureResource` 21；`getAnimationResource` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorRenderer.java#L7) 导入行 7。`GeoBlockRenderer` 27
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockEntity.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockEntity.java#L7) 导入行 7,8,9,10。`GeoBlockEntity` 33；`AnimatableInstanceCache` 35,101；`GeckoLibUtil` 35；`createInstanceCache` 35；`AnimatableManager` 96；`registerControllers` 96
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockItem.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockItem.java#L7) 导入行 7,8,9,10,11,12。`GeoItem` 23；`AnimatableInstanceCache` 25,37；`GeckoLibUtil` 25；`createInstanceCache` 25；`AnimatableManager` 32；`registerControllers` 32；`GeoRenderProvider` 42,43；`createGeoRenderer` 42；`GeoItemRenderer` 44,47
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankItemRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankItemRenderer.java#L7) 导入行 7,8,9。`GeoItemRenderer` 13；`GeoRenderState` 21；`RenderPassInfo` 21
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankModel.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankModel.java#L7) 导入行 7,8,9。`GeoAnimatable` 14；`GeoModel` 14；`GeoRenderState` 16,21；`getModelResource` 16；`getTextureResource` 21；`getAnimationResource` 26
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankRenderer.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankRenderer.java#L7) 导入行 7。`GeoBlockRenderer` 27
- [src/main/java/com/klikli_dev/theurgy/content/behaviour/animation/AnimationBehaviour.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/content/behaviour/animation/AnimationBehaviour.java#L7) 导入行 7,8,9,10,11。`GeoBlockEntity` 14；`AnimatableInstanceCache` 16,25；`GeckoLibUtil` 22；`createInstanceCache` 22；`AnimationTest` 29；`PlayState` 29
- [src/main/java/com/klikli_dev/theurgy/datagen/model/TheurgyBlockModelSubProvider.java:7](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/java/com/klikli_dev/theurgy/datagen/model/TheurgyBlockModelSubProvider.java#L7) 导入行 7。`GeckolibItemSpecialRenderer` 505

**构建脚本线索**

- [build.gradle:141](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/build.gradle#L141) `implementation ("com.geckolib:geckolib-neoforge-${minecraft_major_version}:${geckolib_version}") {transitive=false}`
- [build.gradle:184](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/build.gradle#L184) `name = 'GeckoLib'`
- [build.gradle:185](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/build.gradle#L185) `url = 'https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/'`
- [build.gradle:187](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/build.gradle#L187) `includeGroup "com.geckolib"`
- [build.gradle:227](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/build.gradle#L227) `geckolib_version       : geckolib_version,`

**版本属性、目录或加载器声明**

- [gradle.properties:35](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/gradle.properties#L35) `geckolib_version=5.5`
- [src/main/templates/META-INF/neoforge.mods.toml:78](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/templates/META-INF/neoforge.mods.toml#L78) `modId = "geckolib"`
- [src/main/templates/META-INF/neoforge.mods.toml:80](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/templates/META-INF/neoforge.mods.toml#L80) `versionRange = "[${geckolib_version},)"`

**资源命名样本**

- [src/main/resources/assets/theurgy/geckolib/animations/block/calcination_oven.animation.json](https://github.com/klikli-dev/theurgy/blob/6bf4116779ddcb4cf32c2e2429cbefec44626e99/src/main/resources/assets/theurgy/geckolib/animations/block/calcination_oven.animation.json)


### [theurgy · f41c065934bd](https://github.com/klikli-dev/theurgy/tree/f41c065934bd2b0340cb7d9d678bfccbcf978535/) · 1.21.1

炼金设备与物品：对照方块实体和手持物的模型、渲染器及运行状态动画。

**直接导入及关键符号行**

- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationAnimationBehaviour.java:8](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationAnimationBehaviour.java#L8) 导入行 8,9,10,11,12。`RawAnimation` 17,20,23,25,28；`thenPlay` 18,21,29；`thenLoop` 19,22,24,26,30；`AnimationState` 37；`GeoBlockEntity` 37；`PlayState` 37,55；`AnimationController` 41,43,45,47,49；`setAnimation` 42,44,46,48,50
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockEntity.java:26](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockEntity.java#L26) 导入行 26,27,28,29。`GeoBlockEntity` 32,126；`AnimatableManager` 125；`registerControllers` 125；`AnimationController` 126；`AnimatableInstanceCache` 130
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockItem.java:12](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/CalcinationOvenBlockItem.java#L12) 导入行 12,13,14,15。`GeoItem` 19；`AnimatableInstanceCache` 21,33；`GeckoLibUtil` 21；`createInstanceCache` 21；`AnimatableManager` 28；`registerControllers` 28
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenBEWLR.java:16](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenBEWLR.java#L16) 导入行 16,17。`GeoItemRenderer` 19；`BakedGeoModel` 36
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenModel.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenModel.java#L9) 导入行 9,10。`GeoModel` 12；`GeoAnimatable` 14,19,24；`getModelResource` 14；`getTextureResource` 19；`getAnimationResource` 24
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenRenderer.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/calcinationoven/render/CalcinationOvenRenderer.java#L9) 导入行 9。`GeoBlockRenderer` 11
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerAnimationBehaviour.java:8](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerAnimationBehaviour.java#L8) 导入行 8,9,10,11,12。`RawAnimation` 16,19,22,24；`thenPlay` 17,20；`thenLoop` 18,21,23,25；`AnimationState` 32；`GeoBlockEntity` 32；`PlayState` 32,54；`AnimationController` 36,40,44,48；`setAnimation` 37,41,45,49
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockEntity.java:27](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockEntity.java#L27) 导入行 27,28,29,30。`GeoBlockEntity` 33,128；`AnimatableManager` 127；`registerControllers` 127；`AnimationController` 128；`AnimatableInstanceCache` 132
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockItem.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/DistillerBlockItem.java#L9) 导入行 9,10,11,12。`GeoItem` 14；`AnimatableInstanceCache` 16,28；`GeckoLibUtil` 16；`createInstanceCache` 16；`AnimatableManager` 23；`registerControllers` 23
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerBEWLR.java:17](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerBEWLR.java#L17) 导入行 17,18。`GeoItemRenderer` 20；`BakedGeoModel` 36
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerModel.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerModel.java#L9) 导入行 9,10。`GeoModel` 12；`GeoAnimatable` 14,19,24；`getModelResource` 14；`getTextureResource` 19；`getAnimationResource` 24
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerRenderer.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/distiller/render/DistillerRenderer.java#L9) 导入行 9。`GeoBlockRenderer` 11
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockEntity.java:25](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockEntity.java#L25) 导入行 25,26,27,28。`GeoBlockEntity` 31；`AnimatableInstanceCache` 33,113；`GeckoLibUtil` 33；`createInstanceCache` 33；`AnimatableManager` 108；`registerControllers` 108
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockItem.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorMercuryVesselBlockItem.java#L9) 导入行 9,10,11,12。`GeoItem` 14；`AnimatableInstanceCache` 16,28；`GeckoLibUtil` 16；`createInstanceCache` 16；`AnimatableManager` 23；`registerControllers` 23
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockEntity.java:25](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockEntity.java#L25) 导入行 25,26,27,28。`GeoBlockEntity` 31；`AnimatableInstanceCache` 33,114；`GeckoLibUtil` 33；`createInstanceCache` 33；`AnimatableManager` 109；`registerControllers` 109
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockItem.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSaltVesselBlockItem.java#L9) 导入行 9,10,11,12。`GeoItem` 14；`AnimatableInstanceCache` 16,28；`GeckoLibUtil` 16；`createInstanceCache` 16；`AnimatableManager` 23；`registerControllers` 23
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockEntity.java:25](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockEntity.java#L25) 导入行 25,26,27,28。`GeoBlockEntity` 31；`AnimatableInstanceCache` 33,114；`GeckoLibUtil` 33；`createInstanceCache` 33；`AnimatableManager` 109；`registerControllers` 109
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockItem.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/IncubatorSulfurVesselBlockItem.java#L9) 导入行 9,10,11,12。`GeoItem` 14；`AnimatableInstanceCache` 16,28；`GeckoLibUtil` 16；`createInstanceCache` 16；`AnimatableManager` 23；`registerControllers` 23
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselBEWLR.java:17](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselBEWLR.java#L17) 导入行 17,18。`GeoItemRenderer` 20；`BakedGeoModel` 36
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselModel.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselModel.java#L9) 导入行 9,10。`GeoModel` 12；`GeoAnimatable` 14,19,24；`getModelResource` 14；`getTextureResource` 19；`getAnimationResource` 24
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselRenderer.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorMercuryVesselRenderer.java#L9) 导入行 9。`GeoBlockRenderer` 11
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselBEWLR.java:17](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselBEWLR.java#L17) 导入行 17,18。`GeoItemRenderer` 20；`BakedGeoModel` 36
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselModel.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselModel.java#L9) 导入行 9,10。`GeoModel` 12；`GeoAnimatable` 14,19,24；`getModelResource` 14；`getTextureResource` 19；`getAnimationResource` 24
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselRenderer.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSaltVesselRenderer.java#L9) 导入行 9。`GeoBlockRenderer` 11
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselBEWLR.java:18](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselBEWLR.java#L18) 导入行 18,19。`GeoItemRenderer` 21；`BakedGeoModel` 37
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselModel.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselModel.java#L9) 导入行 9,10。`GeoModel` 12；`GeoAnimatable` 14,19,24；`getModelResource` 14；`getTextureResource` 19；`getAnimationResource` 24
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselRenderer.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/incubator/render/IncubatorSulfurVesselRenderer.java#L9) 导入行 9。`GeoBlockRenderer` 11
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockEntity.java:34](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockEntity.java#L34) 导入行 34,35,36,37。`GeoBlockEntity` 41；`AnimatableInstanceCache` 43,210；`GeckoLibUtil` 43；`createInstanceCache` 43；`AnimatableManager` 205；`registerControllers` 205
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockItem.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/SalAmmoniacAccumulatorBlockItem.java#L9) 导入行 9,10,11,12。`GeoItem` 14；`AnimatableInstanceCache` 16,28；`GeckoLibUtil` 16；`createInstanceCache` 16；`AnimatableManager` 23；`registerControllers` 23
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorBEWLR.java:17](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorBEWLR.java#L17) 导入行 17,18。`GeoItemRenderer` 20；`BakedGeoModel` 36
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorModel.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorModel.java#L9) 导入行 9,10。`GeoModel` 12；`GeoAnimatable` 14,19,24；`getModelResource` 14；`getTextureResource` 19；`getAnimationResource` 24
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorRenderer.java:15](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniacaccumulator/render/SalAmmoniacAccumulatorRenderer.java#L15) 导入行 15,16。`GeoBlockRenderer` 19；`BakedGeoModel` 30
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockEntity.java:23](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockEntity.java#L23) 导入行 23,24,25,26。`GeoBlockEntity` 30；`AnimatableInstanceCache` 32,104；`GeckoLibUtil` 32；`createInstanceCache` 32；`AnimatableManager` 99；`registerControllers` 99
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockItem.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/SalAmmoniacTankBlockItem.java#L9) 导入行 9,10,11,12。`GeoItem` 14；`AnimatableInstanceCache` 16,28；`GeckoLibUtil` 16；`createInstanceCache` 16；`AnimatableManager` 23；`registerControllers` 23
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankBEWLR.java:17](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankBEWLR.java#L17) 导入行 17,18。`GeoItemRenderer` 20；`BakedGeoModel` 36
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankModel.java:9](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankModel.java#L9) 导入行 9,10。`GeoModel` 12；`GeoAnimatable` 14,19,24；`getModelResource` 14；`getTextureResource` 19；`getAnimationResource` 24
- [src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankRenderer.java:15](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/apparatus/salammoniactank/render/SalAmmoniacTankRenderer.java#L15) 导入行 15,16。`GeoBlockRenderer` 19；`BakedGeoModel` 29
- [src/main/java/com/klikli_dev/theurgy/content/behaviour/animation/AnimationBehaviour.java:8](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/java/com/klikli_dev/theurgy/content/behaviour/animation/AnimationBehaviour.java#L8) 导入行 8,9,10,11,12,13。`GeoBlockEntity` 15,30；`AnimatableInstanceCache` 17,26；`GeckoLibUtil` 23；`createInstanceCache` 23；`AnimationState` 30；`PlayState` 30

**构建脚本线索**

- [build.gradle:86](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/build.gradle#L86) `name = 'GeckoLib'`
- [build.gradle:87](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/build.gradle#L87) `url = 'https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/'`
- [build.gradle:89](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/build.gradle#L89) `includeGroup "software.bernie.geckolib"`
- [build.gradle:158](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/build.gradle#L158) `implementation ("software.bernie.geckolib:geckolib-neoforge-${minecraft_version_major}:${geckolib_version}") {transitive=false}`

**版本属性、目录或加载器声明**

- [gradle.properties:52](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/gradle.properties#L52) `geckolib_minecraft_version=1.21`
- [gradle.properties:53](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/gradle.properties#L53) `geckolib_version=4.5.8`
- [gradle.properties:54](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/gradle.properties#L54) `geckolib_version_range=[4.5.5,)`
- [src/main/resources/META-INF/neoforge.mods.toml:55](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/resources/META-INF/neoforge.mods.toml#L55) `modId = "geckolib"`
- [src/main/resources/META-INF/neoforge.mods.toml:57](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/resources/META-INF/neoforge.mods.toml#L57) `versionRange = "${geckolib_version_range}"`

**资源命名样本**

- [src/main/resources/assets/theurgy/animations/calcination_oven.animation.json](https://github.com/klikli-dev/theurgy/blob/f41c065934bd2b0340cb7d9d678bfccbcf978535/src/main/resources/assets/theurgy/animations/calcination_oven.animation.json)
