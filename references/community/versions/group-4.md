# 26.4 与 1.21.1：流体、角色状态与视觉反馈

依据 `../manifest.json` 对应提交的源码 ZIP 静态对读；路径相对各自仓库根目录，摘要为文件内容的 SHA-256 前 12 位。同一提交只说明源码共用，版本范围只说明声明覆盖，不证明发行包一致或运行兼容。代码许可按清单记录；模型、纹理、动画和图标均须另查权利，摘要相同不等于可转载。

## flowing-fluids

Fabric｜26.4 `303ca9978de56ad077028fb8f32c8cafca26dd86`；1.21.1 `303ca9978de56ad077028fb8f32c8cafca26dd86`。代码：LGPL-3.0-only。

`versions/26.4-fabric/gradle.properties:1` 直接指定 26.4；`build.gradle.kts:351` 将 1.21.1 列入 1.21 构建的适用范围，并非独立构建。共用的 `src/main/java/traben/flowing_fluids/FFRiverFlow.java:238-258` 按逻辑侧分流：服务端查不到区块流场就异步排队，本次返回空；已有网格才采样。`src/main/resources/fabric.mod.json:14` 共指 `assets/flowing_fluids/icon.png`（`9fdef28709ec`），仅为图标，不能据此断言水纹相同。

原创思路：让漂叶在流场未就绪时原地起伏，取得方向后逐渐加速，避免突然横移。

## neo-origins

NeoForge｜26.4 `b70009b4e4e8348df4c127918f5de6cce4b441a6`；1.21.1 `4363c0b8a9d2269a76eab10fced1e7e056bba59d`。代码：MIT。

两版 `gradle.properties:14` 分别锁定目标。`src/main/java/com/cyberday1/neoorigins/content/OrbOfOriginItem.java:39-63` 都由服务端计算重选费用：固定模式首次也收费，递增模式按既往次数乘单价，首次免费。等级不足时，26.4 直接返回失败结果，1.21.1 的返回值还封装手中物品。两版 `src/main/resources/assets/neoorigins/` 下的 `models/item/orb_of_origin.json`（`f3d0ca053042`）与 `textures/item/orb_of_origin.png`（`b33b1bca6a3f`）分别逐字节相同。

原创思路：重选前同时预览本次和下次费用，让首次免费与永久免费的区别一目了然。

## enhancedvisuals

NeoForge｜26.4 `93b5787ff1aaaa1525bbae77385d1a30e74e72af`；1.21.1 `82b2cd72ea2a87b58ec83e9288e485130b59eee8`。代码：平台标 LGPL-2.1-only，仓库标 LGPL-3.0，具体版本待核。

选 NeoForge 而非 Fabric：两份 `src/main/resources/META-INF/neoforge.mods.toml:25` 分别声明 `[26.4,)` 与 `[1.21.1,1.22)`。`src/main/java/team/creative/enhancedvisuals/client/render/TextureCacheAnimation.java:7-23` 的帧标识由旧版 `ResourceLocation` 改为 `Identifier`，取帧仍按纳秒时钟除以 300 万和速度参数，再对帧数取余，不按渲染次数推进。另核 `src/main/resources/assets/enhancedvisuals/visuals/overlay/crack/crack0.png`，两版同为 `8ae557daf0b9`。

原创思路：给每次结霜记录独立起始时间，受热时从当前帧逆播，避免多个区域同步闪动。

## playerrevive

NeoForge｜26.4 `190538e0b32e01955544d8a93616c57142d9f16e`；1.21.1 `94c790133e9193389a9f14bc901995dc7de789f2`。代码：平台标 LGPL-2.1-only，仓库标 LGPL-3.0，具体版本待核。

`src/main/resources/META-INF/neoforge.mods.toml:25` 分别声明 `[26.4,)` 与 `[1.21.1,1.22)`。`src/main/java/team/creative/playerrevive/packet/StartSelfRevivePacket.java`（26.4:18-49；1.21.1:17-47）均先查主手，不足才查副手，不跨手凑数；满足条件才开始自救。新版匹配物品时传入世界，扣除副手物品改用槽位常量，旧版取副手列表首项。两版唯一 PNG `src/main/resources/playerrevive.png` 同为 `41b4e6d04bff`，上述清单第 13、8 行分别将其指定为图标，不是倒地动画。

原创思路：两手合计足够但单手不足时，提示玩家把材料合到同一只手。

## embers-and-icicles

Fabric｜26.4 候选 `f95ec7c66f06c98609b3b6643a912a3b33842923`；1.21.1 `f95ec7c66f06c98609b3b6643a912a3b33842923`。代码：MIT。

**正式版缺证。** `settings.gradle.kts:29-33` 同列两个目标，但 `versions/26.4-fabric/gradle.properties:2` 锁定 `26.4-rc-2`，清单发行号也带 RC2；`versions/1.21.1-fabric/gradle.properties:2` 才与旧版目标精确相符。不能用候选版推断正式版行为或资源变化。应先取得依赖明确为 26.4 正式版的 Fabric 发布提交并核对发行包，再对读 `src/main/java/cc/cassian/effects/registry/ModEffects.java:19-24` 的冻结效果来源，按 `build.gradle.kts:45-53` 检查实际打包的 `textures/block/brittle_ice_0.png` 及其模型引用。

原创验证思路：用同一组结冰场景分别记录状态变化和纹理来源，区分行为变化与资源缺失。
