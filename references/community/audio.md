# 社区声音风格参考

此表用于查原有模组录音和事件，不是目标风格、素材授权或验收标准。创作与修改从[目标表现](../sound-design.md)出发，另查[游戏、影视及录音素材](../sound-sources.md)，交付前做[分项听评](../sound-review.md)。

14,161 条归档路径，按原始字节去重为 6,566 段，13,967 条路径匹配到事件，2 段解码失败。

本机研究仓库的 `research/community-cache/audio/index.html` 可离线试听。原件只留本机；生成时使用时长、包络、频带分布等统计量和独立声源，不直接复制录音。代码许可不能代替音频许可。

同目录 `analysis.json` 记录测量定义，`library.json` 可按 hash、项目、提交和事件精查。`event-variants.json` 以提交号和事件 ID 保存命中事件的完整候选配置，含间接事件引用；同一提交可能有多套资源包，未模拟加载优先级。测量值针对原始录音，不能当成引擎混音结果。

以下是同一项目、同一推断用途下去重录音的中位数，可能混合多个版本。同一录音若出现于多个项目，会分别进入各自分组。用途按资源路径和事件名推测，不是人工听辨。低中高频为信号能量比例，频谱重心不是基频，RMS 不是响度单位 LUFS。起音分档采用 25 和 150 ms，单频带超过或等于 55% 记为占优。实际游戏还会应用事件权重、音量、音高、距离衰减和播放代码。

按场景选多个参考，先对齐触发、持续及结束时点，再比较相对音量和频谱。循环声检查首尾断点；重复触发检查音量叠加；同步动画时区分本地关键帧与服务端事件，避免两端重复发声。

|项目|用途|段数|时长 s|起音 ms|频谱重心 Hz|低 / 中 / 高能量中位数|代表录音（可在页面搜索文件名）|
|---|---|---:|---:|---:|---:|---|---|
|ae2|界面与提示|1|0.12|1|2973|0% / 82% / 17%|`guide_click.ogg`|
|aether|交互与碰撞|1|0.67|55|209|93% / 7% / 0%|`shoot.ogg`|
|aether|其他声音|2|0.78|21|1344|10% / 85% / 5%|`trigger1.ogg`|
|aether|实体与动作|37|1.08|52|719|35% / 64% / 3%|`hurt.ogg`|
|aether|环境与天气|6|2.04|463|242|45% / 55% / 0%|`say.ogg`|
|aether|界面与提示|4|17.44|4161|290|51% / 49% / 0%|`achievement_gold.ogg`|
|aether|移动与脚步|1|0.20|23|1105|0% / 96% / 4%|`land.ogg`|
|aether|音乐与唱片|15|176.84|52480|508|55% / 44% / 0%|`high.ogg`|
|aether|魔法与传送|2|7.35|2259|707|21% / 77% / 1%|`travel.ogg`|
|anvilcraft|其他声音|2|36.18|22848|3366|27% / 32% / 41%|`quenched_out.ogg`|
|anvilcraft|音乐与唱片|4|222.29|67060|529|28% / 72% / 0%|`above_the_mun_dust.ogg`|
|better-archeology|音乐与唱片|1|95.00|32488|295|68% / 32% / 0%|`music_disc_swings_axolotl.ogg`|
|cobblemon|交互与碰撞|347|0.64|28|1509|49% / 30% / 12%|`powder_break_4.ogg`|
|cobblemon|其他声音|730|0.56|31|633|59% / 31% / 4%|`stepsound_grass_claw_large_6.ogg`|
|cobblemon|实体与动作|723|1.06|83|1538|2% / 81% / 5%|`swirlix_cry.ogg`|
|cobblemon|机械与动力|25|0.77|45|2690|22% / 43% / 22%|`fossil_machine_insert_dna_small_1.ogg`|
|cobblemon|液体与容器|49|0.70|7|1356|21% / 55% / 8%|`medicine_liquid_use.ogg`|
|cobblemon|环境与天气|13|4.50|187|9989|0% / 2% / 98%|`wild_shiny_ambient_chime_2.ogg`|
|cobblemon|界面与提示|14|1.00|46|1800|1% / 64% / 11%|`fishing_notification_4.ogg`|
|cobblemon|移动与脚步|146|0.50|44|495|67% / 30% / 2%|`powder_step_3.ogg`|
|cobblemon|魔法与传送|3|1.60|43|1572|5% / 83% / 12%|`fishing_rod_cast_2.ogg`|
|combat-roll|移动与脚步|2|0.55|194|1491|33% / 56% / 11%|`roll_cooldown_ready.ogg`|
|create|交互与碰撞|1|0.08|13|1592|60% / 22% / 18%|`frogport_close.ogg`|
|create|其他声音|36|0.98|70|1029|7% / 57% / 2%|`fwoomp.ogg`|
|create|机械与动力|1|0.70|50|6526|10% / 41% / 50%|`steam.ogg`|
|deeperdarker|交互与碰撞|38|1.07|47|363|62% / 38% / 1%|`break5.ogg`|
|deeperdarker|其他声音|5|0.65|3|2759|0% / 100% / 0%|`unlink.ogg`|
|deeperdarker|实体与动作|23|1.15|77|538|38% / 54% / 2%|`hurt4.ogg`|
|deeperdarker|环境与天气|22|1.92|406|211|81% / 19% / 0%|`groan3.ogg`|
|deeperdarker|界面与提示|2|0.65|3|2122|0% / 100% / 0%|`error.ogg`|
|deeperdarker|移动与脚步|10|0.90|51|329|52% / 48% / 0%|`step3.ogg`|
|deeperdarker|音乐与唱片|3|208.70|88356|300|62% / 38% / 0%|`echoing_forest.ogg`|
|embers-and-icicles|交互与碰撞|124|0.51|2|2011|29% / 37% / 12%|`place3.ogg`|
|embers-and-icicles|其他声音|5|0.85|109|7924|0% / 10% / 90%|`crack4.ogg`|
|embers-and-icicles|实体与动作|13|2.52|121|322|84% / 16% / 1%|`death.ogg`|
|embers-and-icicles|环境与天气|27|9.91|605|239|74% / 26% / 0%|`ambient2.ogg`|
|embers-and-icicles|移动与脚步|52|0.57|14|859|68% / 18% / 6%|`step3.ogg`|
|embers-and-icicles|音乐与唱片|1|154.29|40696|1242|54% / 36% / 10%|`flurry.ogg`|
|enderio|其他声音|4|10.19|951|998|47% / 35% / 1%|`grind.ogg`|
|enderio|机械与动力|1|9.93|7269|94|99% / 1% / 0%|`burn.ogg`|
|enderscape|交互与碰撞|707|0.58|5|554|41% / 50% / 1%|`place2.ogg`|
|enderscape|其他声音|192|1.20|56|1043|33% / 54% / 4%|`start_gliding2.ogg`|
|enderscape|实体与动作|211|1.47|117|1155|19% / 52% / 4%|`bump1.ogg`|
|enderscape|液体与容器|20|1.23|70|1073|2% / 71% / 2%|`empty_bucket1.ogg`|
|enderscape|环境与天气|283|8.14|811|676|9% / 85% / 0%|`glitch2.ogg`|
|enderscape|界面与提示|15|1.00|1|602|30% / 68% / 1%|`press.ogg`|
|enderscape|移动与脚步|423|0.55|4|524|46% / 44% / 1%|`step6.ogg`|
|enderscape|音乐与唱片|30|295.00|70903|425|49% / 50% / 0%|`bliss.ogg`|
|enderscape|魔法与传送|29|0.51|7|365|63% / 32% / 1%|`place4.ogg`|
|enhancedvisuals|其他声音|4|2.71|201|1583|50% / 50% / 0%|`heartbeatin.ogg`|
|epic-fight|交互与碰撞|11|0.55|33|2121|58% / 18% / 18%|`blunt_hit1.ogg`|
|epic-fight|其他声音|7|2.08|68|276|82% / 11% / 1%|`slam_light.ogg`|
|epic-fight|实体与动作|27|0.79|131|734|50% / 33% / 1%|`emergency_escape2.ogg`|
|epic-fight|界面与提示|1|0.17|10|4980|1% / 39% / 61%|`hover.ogg`|
|epic-fight|移动与脚步|2|1.92|87|329|74% / 25% / 1%|`rocket_jump.ogg`|
|epic-fight|魔法与传送|1|5.94|124|410|72% / 27% / 1%|`wither_spell_armor.ogg`|
|eternal-starlight|交互与碰撞|4|2.67|19|1656|44% / 27% / 13%|`smash.ogg`|
|eternal-starlight|其他声音|7|0.78|26|1964|13% / 57% / 8%|`swish.ogg`|
|eternal-starlight|实体与动作|39|0.91|35|1349|13% / 50% / 6%|`whoosh.ogg`|
|eternal-starlight|机械与动力|1|1.28|28|687|1% / 99% / 0%|`drill.ogg`|
|eternal-starlight|环境与天气|10|1.63|522|817|7% / 90% / 2%|`idle1.ogg`|
|eternal-starlight|移动与脚步|1|2.88|815|1614|31% / 56% / 13%|`roll.ogg`|
|eternal-starlight|音乐与唱片|24|166.93|51235|422|50% / 50% / 0%|`whisper_of_the_stars.ogg`|
|exposure|交互与碰撞|9|0.30|46|3420|1% / 67% / 29%|`shutter_open1.ogg`|
|exposure|其他声音|16|1.91|180|5059|16% / 24% / 58%|`print4.ogg`|
|exposure|界面与提示|6|0.09|14|5052|8% / 23% / 65%|`release_button_click.ogg`|
|farmers-delight|其他声音|10|4.39|971|4135|7% / 51% / 42%|`boil_soup2.ogg`|
|farmers-delight|实体与动作|2|0.71|2|2310|1% / 82% / 17%|`attack_weak.ogg`|
|farmers-delight|液体与容器|2|4.86|1234|1201|21% / 73% / 6%|`boil_water1.ogg`|
|frostiful|交互与碰撞|5|0.50|2|428|32% / 65% / 0%|`break1.ogg`|
|frostiful|其他声音|3|0.51|33|2527|3% / 25% / 17%|`crack2.ogg`|
|frostiful|实体与动作|14|0.40|60|1222|19% / 52% / 11%|`hurt4.ogg`|
|frostiful|环境与天气|14|2.35|278|372|45% / 55% / 0%|`howl4.ogg`|
|frostiful|移动与脚步|4|0.52|2|442|41% / 58% / 0%|`step4.ogg`|
|frostiful|魔法与传送|2|2.57|624|5049|6% / 49% / 45%|`freeze.ogg`|
|immersive-aircraft|其他声音|13|0.63|138|1733|30% / 18% / 16%|`propeller_tiny.ogg`|
|immersive-aircraft|机械与动力|3|2.14|347|143|91% / 9% / 0%|`engine_start_bamboo_hopper.ogg`|
|integrated-dynamics|其他声音|4|1.25|334|1479|38% / 53% / 10%|`page_flip3.ogg`|
|malum|交互与碰撞|347|1.85|8|524|51% / 46% / 1%|`break3.ogg`|
|malum|其他声音|366|1.85|108|539|45% / 38% / 1%|`created1.ogg`|
|malum|实体与动作|134|1.60|49|763|57% / 38% / 3%|`cannon_fire1.ogg`|
|malum|机械与动力|8|5.49|260|418|55% / 45% / 0%|`nom2.ogg`|
|malum|液体与容器|2|7.73|167|193|64% / 36% / 0%|`drink2.ogg`|
|malum|环境与天气|3|14.00|6972|94|95% / 5% / 0%|`ritual_loop3.ogg`|
|malum|界面与提示|17|0.75|17|360|38% / 18% / 1%|`hover3.ogg`|
|malum|移动与脚步|119|1.85|4|534|47% / 51% / 1%|`hit1.ogg`|
|malum|魔法与传送|54|1.50|133|580|29% / 68% / 0%|`charge_full4.ogg`|
|mekanism|其他声音|14|7.71|104|745|27% / 73% / 0%|`nutcracker4.ogg`|
|mekanism|实体与动作|2|3.49|322|1780|5% / 84% / 11%|`pop.ogg`|
|mekanism|机械与动力|35|2.37|637|200|85% / 14% / 0%|`chemical_oxidizer.ogg`|
|mekanism|环境与天气|1|12.90|3542|264|22% / 78% / 0%|`wind.ogg`|
|mekanism|界面与提示|2|0.24|87|420|0% / 100% / 0%|`beep_on.ogg`|
|minecraft-comes-alive-reborn|其他声音|75|1.08|126|716|5% / 89% / 1%|`angry3.ogg`|
|minecraft-comes-alive-reborn|实体与动作|23|2.50|138|770|3% / 95% / 1%|`hurt3.ogg`|
|minecraft-comes-alive-reborn|魔法与传送|1|4.79|766|235|79% / 21% / 0%|`summon.ogg`|
|mutant-monsters|实体与动作|24|0.68|148|1256|11% / 63% / 6%|`hurt2.ogg`|
|mutant-monsters|环境与天气|12|0.84|187|837|2% / 45% / 1%|`ambient1.ogg`|
|mutant-monsters|移动与脚步|4|0.49|93|2746|3% / 78% / 20%|`step1.ogg`|
|occultism|其他声音|7|1.04|144|4264|7% / 32% / 58%|`spirit_fire.ogg`|
|occultism|魔法与传送|1|1.22|95|1852|0% / 92% / 8%|`start_ritual.ogg`|
|playerrevive|其他声音|3|21.78|457|91|96% / 4% / 0%|`revived.ogg`|
|playerrevive|实体与动作|1|8.02|5|84|97% / 3% / 0%|`death.ogg`|
|pneumaticcraft-repressurized|交互与碰撞|2|1.70|563|809|18% / 80% / 2%|`interface_door.ogg`|
|pneumaticcraft-repressurized|其他声音|26|1.05|57|1858|12% / 46% / 16%|`pneumatic_wrench.ogg`|
|pneumaticcraft-repressurized|实体与动作|3|2.22|111|378|91% / 6% / 3%|`drone_death.ogg`|
|pneumaticcraft-repressurized|魔法与传送|1|2.56|903|739|9% / 89% / 2%|`hud_init.ogg`|
|polyfactory|其他声音|1|0.33|40|9107|0% / 3% / 97%|`use.ogg`|
|spectrum|交互与碰撞|96|1.26|7|2976|12% / 46% / 19%|`block_onyx_break1.ogg`|
|spectrum|其他声音|80|1.38|57|1669|18% / 37% / 9%|`midnight_aberration_crumbling.ogg`|
|spectrum|实体与动作|21|0.84|85|413|42% / 44% / 1%|`entity.monstrosity.hurt2.ogg`|
|spectrum|机械与动力|1|14.19|655|94|96% / 4% / 0%|`air_launch_belt_charging.ogg`|
|spectrum|环境与天气|37|1.59|446|659|29% / 67% / 1%|`entity.preservation_turret.ambient2.ogg`|
|spectrum|界面与提示|9|0.30|11|4539|0% / 58% / 40%|`gui_switch.ogg`|
|spectrum|移动与脚步|71|2.87|14|3701|2% / 72% / 20%|`block_moonstone_step4.ogg`|
|spectrum|音乐与唱片|19|236.41|44858|536|38% / 59% / 0%|`radiarc_it_ll_be_alright.ogg`|
|spectrum|魔法与传送|1|5.02|785|55|95% / 5% / 0%|`deeper_down_portal_open.ogg`|
|techreborn|其他声音|7|1.00|24|1616|8% / 83% / 3%|`alarm_3.ogg`|
|techreborn|机械与动力|1|4.92|1629|356|37% / 63% / 0%|`machine_start.ogg`|
|techreborn|移动与脚步|1|1.00|201|339|62% / 37% / 1%|`machine_run.ogg`|
|theurgy|其他声音|1|3.38|285|228|50% / 50% / 0%|`tuning_fork.ogg`|
|twilight-forest|交互与碰撞|7|1.37|63|1401|59% / 24% / 12%|`shield_break.ogg`|
|twilight-forest|其他声音|12|0.46|20|838|11% / 58% / 3%|`jar_wiggle1.ogg`|
|twilight-forest|实体与动作|124|1.01|153|1741|5% / 68% / 2%|`shield_use.ogg`|
|twilight-forest|环境与天气|64|1.27|190|1824|3% / 53% / 2%|`ambient2.ogg`|
|twilight-forest|移动与脚步|12|0.42|47|2677|1% / 56% / 24%|`step1.ogg`|
|twilight-forest|音乐与唱片|9|195.45|78295|403|32% / 68% / 0%|`steps.ogg`|
|twilight-forest|魔法与传送|1|1.97|503|342|77% / 21% / 2%|`zombie.ogg`|
|vampirism|交互与碰撞|3|0.34|1|34|100% / 0% / 0%|`remains_hit.ogg`|
|vampirism|其他声音|18|2.13|389|724|16% / 57% / 1%|`bubbles_2.ogg`|
|vampirism|实体与动作|8|5.13|301|1670|4% / 44% / 13%|`mother_death.ogg`|
|vampirism|环境与天气|13|8.82|7340|761|1% / 14% / 0%|`ghosty_ambient.ogg`|
|vampirism|界面与提示|3|2.00|118|3076|50% / 15% / 28%|`unlock_skills_1.ogg`|
|vampirism|音乐与唱片|2|18.02|8371|246|63% / 37% / 0%|`church_organ.ogg`|
|vampirism|魔法与传送|2|0.76|62|4800|41% / 18% / 41%|`teleport2.ogg`|
