# 第 07 轮 A 组自检

已从实际安装目录读取 `minecraft-modding-guide` 4.14.1 和 `references/pixel-art.md`。像素规则文件与 `../guide.md` 的 SHA-256 均为 `49262eea68eb7bb9a4ffc3c9a0b88912b4ae938589777c38556db6df928b4bd7`。

读取客户端包内 `version.json` 确认版本为 26.4。用 `../ids.txt` 作为排除表，查阅以下 18 张 `assets/minecraft/textures/item/` 中的 PNG。顺序对应 `neighbors.png` 的六列三行。

| 近邻 | 所核对的关系与改笔 |
|---|---|
| `bucket`、`water_bucket`、`cod_bucket`、`salmon_bucket`、`tropical_fish_bucket`、`pufferfish_bucket` | 对照口沿宽度、外壁三段收窄和正面窄反光。两桶共用同一金属外壁。细雪在口沿内堆高，蝌蚪用一块棕色宽头和细尾横跨水面，由近沿遮住底部。鱼桶内容同时校准鱼眼的面积和橙白色块的尺度。 |
| `glass_bottle`、`potion_overlay`、`lingering_potion` | 对照窄颈、斜肩和下腹占比。先锁定封口、玻璃及底边，再让紫红、琥珀、黄绿内容分别聚焦于腹内。附魔之瓶液面下移至肩部，三瓶共保留三格瓶颈透空。 |
| `fire_charge`、`clay_ball`、`ender_pearl` | 对照紧凑团块和背光侧收边。雪球用宽浅亮簇和冷阴影，黏液球采用偏上的透亮簇和右下返光，岩浆膏以互相咬合的深壳和热色簇表现不规则团块。 |
| `spider_eye`、`fermented_spider_eye`、`dried_kelp` | 对照小件偏心支梗、折边和局部高光。墨囊两个梗端连向单一坠形囊体，荧光墨囊的高光收在囊体外缘以内。 |
| `cooked_rabbit`、`cooked_chicken`、`glowstone_dust` | 前两张校准熟食的暖焦边与浅肉面，熟鳕取浅金、熟鲑保留暖鲑红并加宽腹面。后一张校准暖色簇的粒度，岩浆膏在轮廓内合并亮点并保留连续外壳。 |

返工 **2 次**，按两次回读后修订计。第一轮为五条长身鱼压掉突兀的边缘延伸并重排尾叉，接回河豚与荧光墨囊的孤点，调整三瓶的玻璃肩缘并下移附魔之瓶液面。第二轮合上龙息与蜂蜜瓶液面外侧各一格漏空，复查保留的瓶颈透明区。鱼以头眼、背腹宽度、尾柄和尾叉承载生物身份，热带鱼另靠宽体及橙白条带，河豚以圆身、刺和面部区别。毋需将长身鱼的尾柄规律套进河豚。

使用 Python Pillow 逐格绘制。`draw.py` 生成按题序排列的 `01.png` 至 `16.png` 和 `self-check.png`。最终回读确认 16 张均为 16×16 RGBA PNG，含透明及不透明格，非透明面积 64–132 格。`self-check.txt` 记录最终哈希及原创、近邻的逐格颜色、明度与剪影。当前模型无法直接接收 PNG，因此以上自查通过实际 PNG 解码的矩阵完成。自检联系表保留了无题签的 1×、5× 原色、浅底、深底、灰阶及剪影供图像复审。独立盲评和游戏内效果待后续证据。
