# 社区项目默认分支审计

截至 2026-12-13T20:17:13.2145845+08:00，references/community/manifest.json 共 70 条；id == project 保留 68 条，排除 2 条。按项目去重共 44 个：同 SHA 16，不同 28，无法证实 0。按快照：同 SHA 19，不同 49，无法证实 0。

以清单 repo 为上游，逐仓执行 `git ls-remote --symref <repo> HEAD`，对照清单 sha，不比较归档 sha256。仅进程内设 GIT_CONFIG_COUNT=0。不推断提交先后、差异量或发行状态，未独立认证全部仓库归属。

## 功能与数据覆盖

P1：以下固定快照与默认分支不同，不能直接据此描述主线功能。优先保留发行快照，另建按默认分支提交固定的索引，复查功能入口、调用链及版本差异。
- AE2：1.21.1 的 neoforge/v19.2.20 与 main 不同，核实主线存储与网络接口前不能直接引用该发行版。
- Aether：1.21.1 的 NeoForge 标签与 Fabric 分支均不同于 1.21.1-develop。即使游戏版本相同，也要区分加载器与开发分支。
- Additional Enchanted Miner：26.4 的 v26.40.177 和 1.21.1 的 v21.1.171 均未命中 26.4 分支尖端，不能据此判断缺失哪项功能。

同 SHA 只表示提交相同，不能证明索引覆盖全部功能。无法证实的条目应重试并保留错误，不计为不同。

## GeckoLib

[项目元数据](https://api.modrinth.com/v2/project/geckolib) source_url：https://github.com/bernie-g/geckolib 。[仓库](https://github.com/bernie-g/geckolib)；全清单按 id、project、repo、name 匹配 GeckoLib：0 条。以下为 HEAD 与分支引用。

```text
ref: refs/heads/main	HEAD
e1510b7cf7057b80a726864110b66c9e36d7272b	HEAD
cc8863cddb77aa0d7e2b1687fe78fc01869fa90f	refs/heads/1.12
073a4dd3df918c3a4429084be2dc8534a378d22e	refs/heads/1.15
a79c94248a2793c75fb7a052f7c29cb2f9d66f89	refs/heads/1.16
8df3998d40fff1e375120e29bd9157c519c213f8	refs/heads/1.17
4533673f89c2f1301ba0676ab7240ed20fb7f784	refs/heads/1.18
6b17247dc9d6ae701e54e2145e309af8ffb4f6b1	refs/heads/1.19
f4dc08fc8a03f290cfe39ca35864f88a56c9edf4	refs/heads/1.19.3
2e5584ace7d5a58e6b1a242bb8e33535d141b1e6	refs/heads/1.19.4
4762273b63fea6754664d3c813934c32d2147c5a	refs/heads/1.20.1
71e61785a89c0f46937e3b6ef9e457002616d240	refs/heads/1.20.2
d0b06fe3386e1be3242298e9373c54e5af0c65d1	refs/heads/1.20.4
a957eda7dcb49240d6399f8df8895b60089128a4	refs/heads/1.20.6
cc08a276569a00597fecb8ed639874a5107aebd1	refs/heads/1.21.1
91fe873495815f8f723dcd1f1bee2ccf9fb929f0	refs/heads/1.21.10
2e8f68bc6e4b2418d7700421d43ff9cee73ff777	refs/heads/1.21.11
01c4209736cd9089a208fe94c742024eb78cee96	refs/heads/1.21.3
a8ede45eeafe3905866705d002a529207af4d20d	refs/heads/1.21.4
084789e568e2ca9bd05a1551741d4ee4a1ebfe0d	refs/heads/1.21.5
65ec68e8a146077e2f0c1d46d03bc366882a30c3	refs/heads/1.21.6
2e7359e515a8a02e7b8a94808aacb819c55fbb93	refs/heads/1.21.8
1f10ad02f5f7cbcdffe549368ec78fc3e30908bf	refs/heads/26.1
96e8d457a4c7f7101524d44ee19381fe3bafdfc4	refs/heads/26.2
7c96bef7e1658e4158453c17eb464f0fb7f92426	refs/heads/26.3
e1510b7cf7057b80a726864110b66c9e36d7272b	refs/heads/main
```

## 技能约束审查

P0：禁止将默认分支等同目标版本或把学习资料当兼容承诺。清单 Create（第 5 至 9、34 至 39 行）限定 1.21.1，verified_compatibility=false。涉及附属开发应单独确认依赖、加载器、映射和目标版本符号；不能用主线替换固定版本证据。P1：补充缺失库时分别固定目标版和主线，并记录许可证范围。P2：定期复查 HEAD。以上是使用边界，不是对技能强制执行效果的验证。

## 全部项目

只要有一个快照命中所对应仓库的 HEAD 就计为同 SHA，不能据此推定其他版本命中。

|项目|命中/快照|结果|
|---|---|---|
|additional-enchanted-miner|0/2|不同|
|ae2|0/1|不同|
|aether|0/2|不同|
|anvilcraft|0/2|不同|
|bending|0/1|不同|
|better-archeology|0/1|不同|
|carpet|0/2|不同|
|cobblemon|0/1|不同|
|combat-roll|0/1|不同|
|create|0/1|不同|
|deeperdarker|0/2|不同|
|embers-and-icicles|2/2|同 SHA|
|enderio|0/1|不同|
|enderscape|0/3|不同|
|energized-power|0/4|不同|
|enhancedvisuals|1/2|同 SHA|
|epic-fight|1/1|同 SHA|
|eternal-starlight|1/1|同 SHA|
|exposure|1/1|同 SHA|
|farmers-delight|1/1|同 SHA|
|flowing-fluids|2/2|同 SHA|
|frostiful|0/2|不同|
|immersive-aircraft|1/1|同 SHA|
|immersiveportals|0/1|不同|
|integrated-dynamics|0/2|不同|
|malum|1/1|同 SHA|
|mekanism|0/1|不同|
|minecraft-comes-alive-reborn|0/1|不同|
|modern-industrialization|0/1|不同|
|moogs-voyager-structures|2/2|同 SHA|
|mutant-monsters|0/1|不同|
|neo-origins|0/2|不同|
|occultism|0/1|不同|
|playerrevive|1/2|同 SHA|
|pneumaticcraft-repressurized|0/1|不同|
|polyfactory|1/2|同 SHA|
|roguelikedungeons|1/2|同 SHA|
|spectrum|1/2|同 SHA|
|techreborn|1/2|同 SHA|
|theurgy|0/1|不同|
|toil-and-trouble|1/3|同 SHA|
|twilight-forest|0/1|不同|
|vampirism|0/1|不同|
|yungs-better-dungeons|0/1|不同|

## 快照明细

|项目（上游）|MC|本地 ref|本地 SHA|默认分支|远端 SHA|结果|
|---|---|---|---|---|---|---|
|[additional-enchanted-miner](https://github.com/Kotori316/QuarryPlus)|1.21.1|tags/v21.1.171|5bd754d770e026e6863a45cbf9acbfa1cd26735f|26.4|76869f49fe88dd1cb49012d6819f6a35521e7336|不同|
|[additional-enchanted-miner](https://github.com/Kotori316/QuarryPlus)|26.4|tags/v26.40.177|3e335893c25fbbe7341a93672a9e208cee1460d4|26.4|76869f49fe88dd1cb49012d6819f6a35521e7336|不同|
|[ae2](https://github.com/AppliedEnergistics/Applied-Energistics-2)|1.21.1|tags/neoforge/v19.2.20|ef54477d756dca07800904777b3b4b1f400f4bcb|main|79b485a26e273c5c30a031ba847dc4ffe626b811|不同|
|[aether](https://github.com/The-Aether-Team/The-Aether)|1.21.1|tags/1.21.1-1.5.10-neoforge|04875348b64822eb5c5dcd344cbc9dddfb39e06f|1.21.1-develop|e07d30e16fbd0f09cc067b39594035e395dcf996|不同|
|[aether](https://github.com/The-Aether-Team/The-Aether)|1.21.1|heads/1.21.1-develop-fabric|0febf5a1e95c880372e1101f9fad28f0c185e898|1.21.1-develop|e07d30e16fbd0f09cc067b39594035e395dcf996|不同|
|[anvilcraft](https://github.com/Anvil-Dev/AnvilCraft)|1.21.1|tags/1.6.0|fec2f2000b826b5d53a68440addee3460994ba79|releases/1.21/1.6|664c3477fb12450da41bd2948b5a484cd5131b66|不同|
|[anvilcraft](https://github.com/Anvil-Dev/AnvilCraft)|26.4|heads/releases/26.4/1.6|32111936ddebf5cf24136c21834f408444af019f|releases/1.21/1.6|664c3477fb12450da41bd2948b5a484cd5131b66|不同|
|[bending](https://github.com/PrimordialMoros/Bending)|1.21.1|tags/v3.10.1|37b3659288861b06871efbdfb023eab0e3f6546a|master|3bff037cfadfa79abec410cdb94beb13f9ae0d15|不同|
|[better-archeology](https://github.com/Pandarix/BetterArcheology-MultiLoaded)|1.21.1|heads/1.21.1|11c6e42d8f72285343bfda2ef86f6f4d5d2a36b1|26.3.x|f73d8d36a1f7cb21e05b3bb75addcafde5c78956|不同|
|[carpet](https://github.com/gnembon/fabric-carpet)|26.4|tags/v26.4|8ced7f34563541a1d18463237693dcd8f2a476b2|master|17e1bcafdffaa9e2ed2fdc080a896f85e98a88c5|不同|
|[carpet](https://github.com/gnembon/fabric-carpet)|1.21.1|tags/1.4.147|e8ea8494b1a16715eaef623261e7b5c9158230a6|master|17e1bcafdffaa9e2ed2fdc080a896f85e98a88c5|不同|
|[cobblemon](https://gitlab.com/cable-mc/cobblemon)|1.21.1|tags/1.8.4|b79dbcca802e10fb7eda89c568a874f7891a2d28|main|5aba9a9c58f657037e336151589ef5fed2e11421|不同|
|[combat-roll](https://github.com/ZsoltMolnarrr/CombatRoll)|1.21.1|tags/2.0.6+1.21.1|42f01cd64cd4fad2324996b6b7909d478b448411|26.2|21ea9cbdb45b4abca4408c3a90bb2587b3711b29|不同|
|[create](https://github.com/Creators-of-Create/Create)|1.21.1|tags/mc1.21.1-6.0.10|ac0c444d9828da3453ae8cc65338e8de063286fb|mc1.21.1/dev|1526635fb69afb525577c13479fd3a4ca90032fb|不同|
|[deeperdarker](https://github.com/KyaniteMods/DeeperAndDarker)|1.21.1|heads/fabric-1.21|0b46b30a162d827455c8f707d30afad4dcfbc35c|fabric-1.20.x-2.0.0s|2d5a93082a5dd7931838826907ce902a8d55c09f|不同|
|[deeperdarker](https://github.com/KyaniteMods/DeeperAndDarker)|1.21.1|heads/neoforge-1.21|a9b965615c16b9aa935b1a62fc5b2c6dbecb223c|fabric-1.20.x-2.0.0s|2d5a93082a5dd7931838826907ce902a8d55c09f|不同|
|[embers-and-icicles](https://github.com/cassiancc/Embers-And-Icicles)|26.4|tags/v1.1.1|f95ec7c66f06c98609b3b6643a912a3b33842923|main|f95ec7c66f06c98609b3b6643a912a3b33842923|同 SHA|
|[embers-and-icicles](https://github.com/cassiancc/Embers-And-Icicles)|1.21.1|tags/v1.1.1|f95ec7c66f06c98609b3b6643a912a3b33842923|main|f95ec7c66f06c98609b3b6643a912a3b33842923|同 SHA|
|[enderio](https://github.com/Team-EnderIO/EnderIO)|1.21.1|tags/v8.2.14-beta|4c482da69e76f2b46bfeeac64ef0ac277c318eaa|1.21.1|ff72695a7ab226d301fe76db7bf47195f9c591ef|不同|
|[enderscape](https://github.com/Penumbra-MC/Enderscape)|26.4|tags/v3.0.7+mc26.4|6d1f0cb7b9dd08145c237858d0bfb51d50554bef|26.1|d5bb71f37dc0169d79f56e906d6f65ac84b823eb|不同|
|[enderscape](https://github.com/Penumbra-MC/Enderscape)|1.21.1|heads/legacy/neoforge-1.21.1|722d658dfb8867c603c8f2253f7d3fdc2e5e8e54|26.1|d5bb71f37dc0169d79f56e906d6f65ac84b823eb|不同|
|[enderscape](https://github.com/Penumbra-MC/Enderscape)|1.21.1|heads/legacy/1.21.1|759383d4c3a4c35feb1073ef9343eb19b2862191|26.1|d5bb71f37dc0169d79f56e906d6f65ac84b823eb|不同|
|[energized-power](https://github.com/JDDev0/EnergizedPower)|26.4|tags/3.0.16+26.4.x-neoforge|9a22f2c4ba9bee21cfd514ef3c6c1400d8c4aa12|master|78bf29d429021699903cca8121c4531bdd3c9fb8|不同|
|[energized-power](https://github.com/JDDev0/EnergizedPower)|1.21.1|tags/3.0.13+1.21.1-neoforge|ed3e7650bb5aeca135113b56c979df7fe8039734|master|78bf29d429021699903cca8121c4531bdd3c9fb8|不同|
|[energized-power](https://github.com/JDDev0/EnergizedPower)|26.4|tags/3.0.13+26.4.x-fabric|411ebd685d3aa0c731a4cfdb07b7bc529aadd415|master|78bf29d429021699903cca8121c4531bdd3c9fb8|不同|
|[energized-power](https://github.com/JDDev0/EnergizedPower)|1.21.1|tags/3.0.13+1.21.1-fabric|513ab170cff201c22f619cc93a5592bb55d50be0|master|78bf29d429021699903cca8121c4531bdd3c9fb8|不同|
|[enhancedvisuals](https://github.com/CreativeMD/EnhancedVisuals)|26.4|heads/26.x|93b5787ff1aaaa1525bbae77385d1a30e74e72af|1.21|82b2cd72ea2a87b58ec83e9288e485130b59eee8|不同|
|[enhancedvisuals](https://github.com/CreativeMD/EnhancedVisuals)|1.21.1|heads/1.21|82b2cd72ea2a87b58ec83e9288e485130b59eee8|1.21|82b2cd72ea2a87b58ec83e9288e485130b59eee8|同 SHA|
|[epic-fight](https://github.com/Yesssssman/epicfightmod)|1.21.1|heads/1.21.1|48910370c04c2844249b6da845d2ee8d36c8848f|1.21.1|48910370c04c2844249b6da845d2ee8d36c8848f|同 SHA|
|[eternal-starlight](https://github.com/LeoMinecraftModding/eternal-starlight)|1.21.1|tags/v0.9.2-hotfix|e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45|1.21.1-arch|e5e69ccb113b574b7a5200fb3ad6bfdc3ac09d45|同 SHA|
|[exposure](https://github.com/mortuusars/Exposure)|1.21.1|heads/1.21.1|6b757575c097165fd7526185c86c8b4ba71b6391|1.21.1|6b757575c097165fd7526185c86c8b4ba71b6391|同 SHA|
|[farmers-delight](https://github.com/vectorwing/FarmersDelight)|1.21.1|heads/1.21|dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259|1.21|dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259|同 SHA|
|[flowing-fluids](https://github.com/Traben-0/flowing_fluids)|26.4|tags/v2.0.3|303ca9978de56ad077028fb8f32c8cafca26dd86|master|303ca9978de56ad077028fb8f32c8cafca26dd86|同 SHA|
|[flowing-fluids](https://github.com/Traben-0/flowing_fluids)|1.21.1|tags/v2.0.3|303ca9978de56ad077028fb8f32c8cafca26dd86|master|303ca9978de56ad077028fb8f32c8cafca26dd86|同 SHA|
|[frostiful](https://github.com/TheDeathlyCow/frostiful)|1.21.1|tags/2.4.0+1.21.1-neoforge|bba89c9ef66c2fcdcd1de9948937d24342586547|26.1.x|6ec9f264c6fc36662c830b56e9c9399a2db1a974|不同|
|[frostiful](https://github.com/TheDeathlyCow/frostiful)|1.21.1|tags/2.4.0+1.21.1|c1f857d9d95a8c1db69f7ffc8aca6a917eddefaa|26.1.x|6ec9f264c6fc36662c830b56e9c9399a2db1a974|不同|
|[immersive-aircraft](https://github.com/Luke100000/ImmersiveAircraft)|1.21.1|tags/1.7.0+1.21.1|7690eb782e8ca3d652a628c8ef74018722f64b0e|1.21.1|7690eb782e8ca3d652a628c8ef74018722f64b0e|同 SHA|
|[immersiveportals](https://github.com/iPortalTeam/ImmersivePortalsMod)|1.21.1|tags/v6.0.6-mc1.21.1|c655bc80405574c679f9e91cb6290c9a5edcfee9|1.21|2b1d3546aa60c7d866adfcb7236fba136a8433cb|不同|
|[integrated-dynamics](https://github.com/CyclopsMC/IntegratedDynamics)|1.21.1|tags/1.21.1-1.39.1|5d40bfa5a14f2e69caa9554503609a733c506bab|master-26-lts|a3cf36304dc1cd2d9196c201101b2949434910ac|不同|
|[integrated-dynamics](https://github.com/CyclopsMC/IntegratedDynamics)|26.4|heads/master-26.4|25ac1806c336008374aa1d99140969f2e322e078|master-26-lts|a3cf36304dc1cd2d9196c201101b2949434910ac|不同|
|[malum](https://github.com/SammySemicolon/Malum-Mod)|1.21.1|heads/1.21.1|1b42436afa375ef073bcf828d3f740854f53d7bb|1.21.1|1b42436afa375ef073bcf828d3f740854f53d7bb|同 SHA|
|[mekanism](https://github.com/mekanism/Mekanism)|1.21.1|tags/v1.21.1-10.7.19.85|a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80|26.3|9801efb44db2adbdda8864ab90e449fa226656be|不同|
|[minecraft-comes-alive-reborn](https://github.com/Luke100000/minecraft-comes-alive)|1.21.1|tags/7.8.2+1.21.1|9df834dcf8320213cd060ef014531d7b1492bcf6|1.21.1|1349336790f6286388b956ca7f067744e5f3ea0d|不同|
|[modern-industrialization](https://github.com/AztechMC/Modern-Industrialization)|1.21.1|tags/2.5.14|8f085cc9cef82169047c06f5d67c17af0fb42d76|1.21.x|2743abdc5b7b6b9f255936186acacf8ca5815e5c|不同|
|[moogs-voyager-structures](https://github.com/Moog-s-Mods/MoogsVoyagerStructures)|1.21.1|tags/5.2.1-1.21|ddbbcd88e0c0f855c782c67da5db173e00984822|1.21-datapack|ddbbcd88e0c0f855c782c67da5db173e00984822|同 SHA|
|[moogs-voyager-structures](https://github.com/Moog-s-Mods/MoogsVoyagerStructures)|26.4|tags/5.2.1-1.21|ddbbcd88e0c0f855c782c67da5db173e00984822|1.21-datapack|ddbbcd88e0c0f855c782c67da5db173e00984822|同 SHA|
|[mutant-monsters](https://github.com/Fuzss/mutant-monsters)|1.21.1|heads/1.21.1|15e00d5b8cacfffeafc484a28743897ba03cec13|main|b1f3fb60b839f900ea554d46ae97deef4aa35131|不同|
|[neo-origins](https://github.com/CyberDay1/NeoOrigins)|26.4|heads/26.4|b70009b4e4e8348df4c127918f5de6cce4b441a6|master|59358a52a0f0a72bae106bf64e3af51a5b7d2b40|不同|
|[neo-origins](https://github.com/CyberDay1/NeoOrigins)|1.21.1|heads/1.21.1|4363c0b8a9d2269a76eab10fced1e7e056bba59d|master|59358a52a0f0a72bae106bf64e3af51a5b7d2b40|不同|
|[occultism](https://github.com/klikli-dev/occultism)|1.21.1|heads/version/1.21.1|ed24ee03c4d812411411e48a6b20fa2ba21b6a5e|version/26.1.2|42904fa1c474627000a944907f327b6074f7b784|不同|
|[playerrevive](https://github.com/CreativeMD/PlayerRevive)|26.4|heads/26.x|190538e0b32e01955544d8a93616c57142d9f16e|1.21|94c790133e9193389a9f14bc901995dc7de789f2|不同|
|[playerrevive](https://github.com/CreativeMD/PlayerRevive)|1.21.1|heads/1.21|94c790133e9193389a9f14bc901995dc7de789f2|1.21|94c790133e9193389a9f14bc901995dc7de789f2|同 SHA|
|[pneumaticcraft-repressurized](https://github.com/TeamPneumatic/pnc-repressurized)|1.21.1|tags/8.2.24|74ae220c0a8bc37de8562567bbf2d5653b89110c|1.21|0206d0095c7a18e130f549629481e1cd084a51ba|不同|
|[polyfactory](https://github.com/Patbox/PolyFactory)|26.4|tags/0.14.1+26.4|c67c52b1bc634505aa025210df813bbf5f6511db|master|c67c52b1bc634505aa025210df813bbf5f6511db|同 SHA|
|[polyfactory](https://github.com/Patbox/PolyFactory)|1.21.1|tags/0.4.2+1.21.1|75db0d9d7636cf4e3aac977877e417ef91026bd6|master|c67c52b1bc634505aa025210df813bbf5f6511db|不同|
|[roguelikedungeons](https://github.com/Greymerk/minecraft-roguelike)|1.21.1|heads/1.21.1|0b4c53ce3a4dbd37004c6261f297cde14d093c65|master|5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4|不同|
|[roguelikedungeons](https://github.com/Greymerk/minecraft-roguelike)|26.4|heads/master|5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4|master|5a972ad2d2be1ac80e9b87b4fb987512b4e11bc4|同 SHA|
|[spectrum](https://github.com/DaFuqs/Spectrum)|1.21.1|heads/1.21.1-fabric|290af943e1b9de520fd58b44e39c9c4af4859062|1.21.1-neoforge|2122827f27ced60788365e9c43ed9acef39e0f88|不同|
|[spectrum](https://github.com/DaFuqs/Spectrum)|1.21.1|heads/1.21.1-neoforge|2122827f27ced60788365e9c43ed9acef39e0f88|1.21.1-neoforge|2122827f27ced60788365e9c43ed9acef39e0f88|同 SHA|
|[techreborn](https://github.com/TechReborn/TechReborn)|26.4|tags/6.3.0|6c8932be879323b08aebef45b39c689c968f825d|26.4|6c8932be879323b08aebef45b39c689c968f825d|同 SHA|
|[techreborn](https://github.com/TechReborn/TechReborn)|1.21.1|tags/5.11.19|2a5cd9573e0e9f81c93b49e3683e90a68804eb6f|26.4|6c8932be879323b08aebef45b39c689c968f825d|不同|
|[theurgy](https://github.com/klikli-dev/theurgy)|1.21.1|heads/version/1.21.1|f41c065934bd2b0340cb7d9d678bfccbcf978535|version/26.1.2|6bf4116779ddcb4cf32c2e2429cbefec44626e99|不同|
|[toil-and-trouble](https://github.com/cassiancc/Toil-and-Trouble)|1.21.1|heads/1.21.1|03b3e7ed731b6808f9917af83f249fe835a5a267|26.1|bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe|不同|
|[toil-and-trouble](https://github.com/cassiancc/Toil-and-Trouble)|1.21.1|tags/v1.4.3|208c9b7fb6fff92ccf79592a3b07fc80c7fbfea0|26.1|bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe|不同|
|[toil-and-trouble](https://github.com/cassiancc/Toil-and-Trouble)|26.4|heads/26.1|bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe|26.1|bb3f1d7485ebb5abd4ede0f8e8bb3384dd501afe|同 SHA|
|[twilight-forest](https://github.com/TeamTwilight/twilightforest)|1.21.1|heads/1.21.1|98924520632df2033ba7682b8f0d833bd47283d1|latest|f14866440cb69d6bff11a028223ff5779621dd28|不同|
|[vampirism](https://github.com/TeamLapen/Vampirism)|1.21.1|heads/version/1.21/latest|8ebbdd62ad8d8e71c917b9c3e8b4a9bdf7445947|dev|50efac8dbca8e002707de0760aa359da3fa3b0ea|不同|
|[yungs-better-dungeons](https://github.com/YUNG-GANG/YUNGs-Mods)|1.21.1|heads/1.21.1|6333a5fc695ba001a905a376229ae10a01562dba|26.1.2|fa2cd2c9ca7db4d5ef1642bbaf0199a037519563|不同|
