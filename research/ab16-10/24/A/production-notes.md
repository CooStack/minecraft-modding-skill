# 第 24 轮 A 组制作记录

为 Minecraft Java 26.4 风格制作了 16 件静态背包图标。实际绘制与导出环境为 Python 3.13.9 和 Pillow 12.0.0。唯一技能材料是冻结的 4.14.19 无参考文字页 [artist-guide.md](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/artist-guide.md>)，读前核验 SHA256 为 `5fc6d0007e541e81214e7370d6ee5b28c3b2beba9d2fec49a5e3e92bcb5c2cc1`。制作全程离线，参考图、原版纹理、游戏客户端和 JAR、派生资料、历史作品、评审以及其他组均未读取。构图、颜色和题面未指定的细节来自题名、获准文字页和已有知识。

## 逐件设计与矩阵复核

| 成品 | 从矩阵核对的可辨特征 | 可见像素 |
|---|---|---:|
| [01 蜘蛛眼](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/01.png>) | 酒红外缘、偏左的小簇反光、眼球下方的褐色组织 | 104 |
| [02 鱿鱼刷怪蛋](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/02.png>) | 上窄下宽的圆蛋、墨蓝壳、低明度蓝绿色斑块 | 126 |
| [03 失活的脑纹珊瑚](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/03.png>) | 灰褐双瓣冠、深色回折沟纹、下部短柄 | 124 |
| [04 火珊瑚扇](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/04.png>) | 珊瑚红的分叉从低柄向两侧摊开，枝尖间保留透明凹口 | 111 |
| [05 斑驳铜栏杆](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/05.png>) | 四道窄立条、两道横档及其通孔，青铜绿主色和零散裸铜色 | 156 |
| [06 红色灌木](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/06.png>) | 多侧芽的锯齿状红叶冠、聚到下方的褐色枝基 | 129 |
| [07 矮枯草](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/07.png>) | 下半幅展开的浅枯黄叶片和矮簇基部 | 64 |
| [08 高枯草](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/08.png>) | 自基部穿过全高的长叶、侧叶和彼此错开的高尖 | 105 |
| [09 金剑](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/09.png>) | 由左下指向右上、尖端逐格收窄的金刃、横护手和棕色握柄 | 89 |
| [10 铜火把](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/10.png>) | 青绿焰头、橙铜色套箍、斜向长木柄 | 67 |
| [11 丛林神庙地图](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/11.png>) | 羊皮卷缘、偏右的灰石阶梯轮廓与暗门、周围的丛林绿和小标记 | 176 |
| [12 白色坐垫](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/12.png>) | 宽而薄的暖白布面、卷起的软角和低暗侧边 | 142 |
| [13 粉红色挽具](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/13.png>) | 对称搭肩的粉色带、中央铜扣、带间通孔和分开的下垂系带 | 130 |
| [14 鲑鱼桶](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/14.png>) | 亮钢桶缘、蓝绿水面、横过水面的珊瑚红鱼身和叉尾 | 143 |
| [15 牡丹](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/15.png>) | 两簇高低错开的粉色重瓣花和带尖角的绿叶 | 127 |
| [16 激活铁轨](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/16.png>) | 满高平行银灰轨、横枕和集中的暗红激活部件 | 164 |

## 首稿复核与返工

以 16×16 字符格从透明空白逐像素放色。导出并回读首稿后，把同材质的相邻色阶合读，沿长轴和接缝检查结构，沿透明间隙检查连接。修改了以下五件，随后重读终稿矩阵。

- 火珊瑚扇补强枝尖的亮暗层次，接上右上枝的边缘并保留岔口。
- 斑驳铜栏杆把大部分竖条由三格收为两格、横档由三格收为两格。扩大通孔，使可见像素从 206 降为 156。
- 金剑收成单像素尖端，保留护手、握把和金刃的连接。可见像素从 92 降为 89。
- 粉红色挽具横向居中，给铜扣留一格暗心，明确下垂带之间的透明间隔。
- 鲑鱼桶补加眼点，在鱼背和腹部调出连续亮簇，将桶口下沿改为连续的冷灰过渡。

脚本首轮执行遇到 Pillow 12.0.0 缺少所用的像素读取方法，改用 `Image.tobytes()` 读取 RGBA 原始字节后通过。全部成品已从 PNG 解码，确认格式为单帧 16×16 RGBA，像素与手置画布逐像素一致，均含可见内容。覆盖范围根据题目形状变化，最终可见像素 64–176，各件使用 0 与 255 两级 Alpha。终稿连续导出两次，16 张编号成品的 SHA256 逐一相同。视觉自检仅阅读 [回读矩阵](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/readback.txt>)。本轮没有实际看图、在游戏中查看或对照版本资产，图标在实际显示尺寸下的可辨读性留给评审。

## 复现

在 `A` 目录用已有的 Python 和 Pillow 运行 `python -B draw_icons.py`，会写入编号 PNG 和 UTF-8 文本矩阵。加 `--preview` 会额外生成总览图，图标放大 4 倍，使用最近邻采样并列展示浅底和深底效果。[绘制脚本](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/draw_icons.py>) · [评审预览](<D:/CodeSources/minecraft-modding-skill/research/ab16-10/24/A/preview.png>)
