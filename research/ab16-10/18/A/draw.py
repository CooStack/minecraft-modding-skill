"""第 18 轮 A 组。每行从给定 x 坐标开始，逐字符放置手选像素。"""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
import argparse

from PIL import Image, ImageColor, ImageDraw, ImageOps


ART = [
    # 01 嘎枝刷怪蛋：木壳上保留窄而连续的琥珀纹。
    ("o=2c2525 d=423535 b=5d4c42 m=796657 h=998572 l=bda78f k=191719 a=ba641e f=ec9a31 y=ffd37b", """
    -
    8 ombo
    6 obhlmdo
    5 omhlmbbdo
    4 obhlmbmdodo
    3 omhlbmmdbmdo
    2 obhlmbmkdkbdo
    2 ohhlmbkafkdmd
    1 obhlmbkfyakbmd
    1 ohhmbkafkddmbo
    1 ohmbmhkdbbmdo
    1 obdmbhbbmdbo
    2 odbmbbdddbo
    3 ooddddboo
    5 ooooo
    -
    """),
    # 02 鹦鹉螺刷怪蛋：壳脊、卷曲内旋和底部露出的软体分簇。
    ("o=4a2927 d=733e34 b=9e543d m=c47750 h=e5a56b c=f4c98a l=ffe2ae p=816a60 q=b4987e", """
    -
    -
    7 oood
    5 odhmhmo
    4 ohclmhbdo
    3 ohclmbbmhbdo
    2 omclhbhcchbdo
    2 ohclhbhddchdo
    1 omclhmdhbbhbdo
    1 ohclhmbchhmbdo
    1 ohhlhhmbbbdbdo
    1 omhmmmmmbbqpo
    2 obhmmbbpdqpo
    3 odmbpqpdoo
    5 oooodo
    -
    """),
    # 03 恶魂刷怪蛋：垂眼、窄嘴，两侧用冷灰收圆。
    ("o=77717d d=968e99 m=bab2ba h=dad5d4 l=f2eeee w=fffdf8 k=504550 r=865664", """
    -
    8 oodd
    6 dhllhdo
    5 dhwllhhmo
    4 dhwwlllhmdo
    3 dhwwllllhhmdo
    3 hwwwlllllhmdo
    2 dhwkkdllkdmhmo
    1 dhwldhllrkmhhmo
    1 dwwllhllmhhhmdo
    1 dwwlldkdhhhmdo
    1 ohwllmrrhhmdo
    2 ohhlhhhmmdo
    3 odhmmmddo
    5 ooodoo
    -
    """),
    # 04 红石中继器：两根沿中轴排列的火把和一条暗线路。
    ("o=39333b z=59505a s=837880 m=a5969a g=c7b8b6 l=ded1cd k=53252b r=792e36 p=ad4846 h=cc645b w=735852", """
    -
    -
    10 khk
    10 kpk
    9 lkwk
    7 lggkwkgo
    6 lgggkrkmo
    5 khklkgggmo
    3 lgkpkgrggmo
    2 lggkwkgmgmszo
    1 lgggkwkgmgmszo
    1 mgggkrgggmszo
    1 osmmmggmsszoo
    2 oozsssszzoo
    4 ooooooo
    -
    """),
    # 05 红石比较器：一前两后的三角布局与叉开的信号槽。
    ("o=39333b z=59505a s=837880 m=a5969a g=c7b8b6 l=ded1cd k=53252b r=792e36 p=ad4846 h=cc645b w=735852", """
    -
    -
    10 khk
    10 kpk
    5 khk..kwk
    5 kpkllkwkgo
    4 lkwkggkggmo
    3 lgkwkgmgkgmo
    2 lggkkgrkhkgmo
    1 lggggrgmkpkgmso
    1 lgggggmwkwkgmzo
    1 mggggggmkrkgso
    1 osmmgmmmsszzoo
    2 oozzzzzzzoo
    4 ooooooo
    -
    """),
    # 06 漏斗：凹腔、宽口两侧折面和错位短管。
    ("o=292831 d=3b3944 s=55525d b=6c6973 g=82808b l=9e9ca3 k=22212a", """
    -
    4 sbgggbsdoo
    2 slggggbbssdso
    1 ggbdkkkkdddbso
    1 gbkkddddddsso
    1 lbdkkddddssoo
    1 bglggggbsddo
    2 bggggbbdsdo
    2 obggbbsdsdo
    3 obgbbsddo
    4 obbsddoo
    5 obssddo
    6 obddoo
    7 obsdo
    7 obdoo
    8 ooo
    """),
    # 07 灯笼：环、铁框与靠下的黄橙光窗各有材质边缘。
    ("o=303038 d=4a454e s=66606a g=87838a l=b9b1aa r=9d4829 a=d86d2b h=f4a640 y=ffce64 w=ffe3a0", """
    6 dsso
    5 dlg.gdo
    5 ds...do
    5 dgs.sgo
    6 ddgdo
    4 odlgggsdo
    3 odsgdddsgdo
    3 ogrhagoarso
    3 ogahygohaso
    3 ogaywgdyhso
    3 ogywygdyhso
    3 odhyhgdahso
    3 osahagdrhdo
    3 odsggdsssdo
    4 ossdsddoo
    5 oooooo
    """),
    # 08 营火：明确的火舌和交叉木柴，色块由热至冷过渡。
    ("o=3e2a27 d=5b3a2d b=85593c m=aa744c t=d69b65 r=ad4928 a=d9672d h=f18b32 y=ffb744 l=ffe483", """
    -
    8 r
    8 ar
    5 r.ahr
    5 ar.ahr
    4 ahr.ahyr
    4 ahhahyyr
    3 rahyhlyhar
    2 rahyllyhahr
    2 orhyllyyharo
    1 obtmyllhyambdo
    0 obtbmrhhammbbdo
    0 odbdmbbmmmtbtdo
    1 obmmmbmmbthboo
    2 oddbbddbdbbo
    6 oooo
    """),
    # 09 蜡烛：单支未点燃蜡体，细长轴与不规则融蜡顶。
    ("o=645044 d=886e58 b=b09776 m=d2b791 h=ecd6af l=fff0cf k=413235", """
    -
    8 d
    7 kk
    7 kd
    6 dhlb
    5 dlhlmb
    5 dhlhbd
    5 dlhlbo
    5 dlhhmo
    5 dlhlmo
    5 dlhmbo
    5 dlhmdo
    5 bhhmdo
    5 bmhbdo
    5 odbdoo
    6 oooo
    """),
    # 10 铁门：四孔格栅和带门把的铆合钢板。
    ("o=5b5e66 d=7a8289 b=9aa3a7 m=b5bfc0 h=d0d7d6 l=e4e8e4 k=424850", """
    -
    3 blhhhhhmdo
    3 blldhldmdo
    3 bl..h..mdo
    3 bl..h..mdo
    3 blllhhlmdo
    3 bl..h..mdo
    3 bl..h..mdo
    3 blhhhhhmdo
    3 bmhmmkdmdo
    3 bmhmmddmdo
    3 bmhbmbbmdo
    3 bmhmmmmddo
    3 dmbbbbbddo
    3 oooooooooo
    -
    """),
    # 11 诡异木门：青木实心下半、狭长窗与门裙。
    ("o=173638 d=235359 b=2a686e m=37858a h=4aa39e l=69b9ad a=c29e75 k=403747", """
    -
    3 blhmmhmbdo
    3 blmdhhmbdo
    3 blm..hmbdo
    3 blm..hmbdo
    3 blm..hmbdo
    3 blm..hmbdo
    3 blmdhhmbdo
    3 blhmmbmbdo
    3 blhmbakbdo
    3 bmhmbmmbdo
    3 bmhmbhmbdo
    3 bmhmbhmddo
    3 dbhmmhdddo
    3 oooooooooo
    -
    """),
    # 12 白桦木告示牌：空白板心和有淡棕暗面的细木柱。
    ("o=786048 d=9a7858 b=b79b71 m=d3b993 h=e5cea5 l=f3dfb7", """
    -
    -
    2 mlllhlhlllmb
    1 mlhllhhhhhhmbo
    1 mlhhhhhhhhhmbo
    1 mlmhhhhmhhhmbo
    1 mhhhhhhhhhhmbo
    1 mhhmmhmhhmmbdo
    1 obdmmmmmmmddoo
    2 oooooomdooo
    7 bhdo
    7 bhdo
    7 bmdo
    7 bhdo
    7 bmdo
    7 oddo
    """),
    # 13 悬挂式竹告示牌：两段小链条与并排竹片。
    ("o=665030 d=97723d b=ad8a47 m=c6a55b h=d9bd6e l=efcf7f k=44424b s=6b6971 g=a6a6a4", """
    -
    4 sk....sk
    4 gk....gk
    3 sgk....sgk
    3 sk......sk
    3 gk......gk
    2 bhllhhlhlhmb
    1 bhhlmhhlmhhmdo
    1 bhlhmhlhmhlmdo
    1 bhlhmhlhmhlmdo
    1 bhmhbhmhbhlmdo
    1 bhlhmhlhmhhmdo
    1 bhhmmhhmmhmmdo
    1 obdddbdddbddoo
    2 oooooooooooo
    -
    """),
    # 14 酿造台：中央暖色杆、黑金属三脚以及下缘灰座。
    ("o=332f35 d=4a444a s=686165 g=8f8688 l=b2a5a3 k=604126 b=966137 m=c28b4c h=e4af61 t=f1ca7c", """
    8 ht
    7 khtb
    7 kmhb
    7 kmbk
    7 khbk
    7 kmbk
    4 sg.kmbk.gl
    2 dlso.khbk.sgdo
    2 oggd.khbk.sgdo
    4 dgsdkmbddgso
    3 ogggskhkggsdo
    2 oggssokkdsggdo
    1 dsggso.sg.odsdo
    1 ossso.ggg.odsdo
    2 ooo.dlgsdo.oo
    6 ooooo
    """),
    # 15 盔甲架：肩横梁、中央立柱、双腿及石质底盘。
    ("o=584234 d=79573d b=9d734d m=c19667 h=d9b184 l=e7c492 k=54515a s=77737a g=a19aa0 t=b8b3b5", """
    7 hld
    7 hmd
    7 hmd
    3 bhhlhmmmbdo
    3 dmdbmhbdmbo
    3 dmdo.mbd.mbo
    3 dmdo.mbd.mbo
    4 db..mbd..do
    6 bhmmbd
    6 bmbmbd
    6 bbd.bbd
    5 bmdo.bmdo
    5 bmdo.bmdo
    3 gtttgbdgttgk
    2 kgtgggggggssk
    3 ksssssskkkk
    """),
    # 16 村庄钟：悬架、连贯金属明暗和横向展开的喇叭口。
    ("o=4a3628 d=715032 b=9d7242 k=805423 s=aa7528 m=ca942b h=e4b33c l=f4d36c t=ffe9a3 z=573b23", """
    -
    2 ddbmmmmmbbdd
    1 dbbmmmmmmbbdoo
    1 dbdo..bdo..ddo
    1 ddo..kbhsk..do
    5 shllhso
    4 kshlthmso
    4 shmlthmsko
    4 shmllhmsko
    4 shmllhmsko
    4 smhlhmskko
    3 shhlhhmmsko
    2 shllhhhmmsko
    2 kkmshsskkkoo
    3 ozzzkzzooo
    7 dkoo
    """),
]


def draw(palette_text, rows_text):
    palette = {key: ImageColor.getcolor(f"#{value}", "RGBA")
               for key, value in (token.split("=") for token in palette_text.split())}
    rows = rows_text.strip().splitlines()
    if len(rows) != 16:
        raise ValueError(f"应有 16 行，实际为 {len(rows)} 行")
    image = Image.new("RGBA", (16, 16))
    for y, row in enumerate(rows):
        if row.strip() == "-":
            continue
        start, pixels = row.split()
        x = int(start)
        if not 0 <= x < x + len(pixels) <= 16:
            raise ValueError(f"第 {y + 1} 行越界，起点 {x}，宽 {len(pixels)}")
        for offset, mark in enumerate(pixels):
            if mark != ".":
                image.putpixel((x + offset, y), palette[mark])
    return image


def png_bytes(image):
    output = BytesIO()
    image.save(output, format="PNG", compress_level=9)
    return output.getvalue()


def review_sheet(images, path):
    tile_width, tile_height = 264, 110
    board = Image.new("RGBA", (tile_width * 4, tile_height * 4), "#282a2e")
    labels = ImageDraw.Draw(board)
    for index, image in enumerate(images):
        left = index % 4 * tile_width
        top = index // 4 * tile_height
        alpha = image.getchannel("A")
        gray = ImageOps.grayscale(image).convert("RGBA")
        gray.putalpha(alpha)
        silhouette = Image.new("RGBA", image.size, "#e6e6e6")
        silhouette.putalpha(alpha)
        labels.text((left + 8, top + 6), f"{index + 1:02} 1x", fill="white")
        labels.text((left + 65, top + 6), "COLOR 5x", fill="white")
        labels.text((left + 153, top + 6), "GRAY 3x", fill="white")
        labels.text((left + 210, top + 6), "SHAPE 3x", fill="white")
        for view, x, y, scale, background in (
            (image, 7, 27, 1, "#7e7e7e"),
            (image, 29, 27, 1, "#bcbcbc"),
            (image, 64, 22, 5, "#7e7e7e"),
            (gray, 152, 22, 3, "#7e7e7e"),
            (silhouette, 208, 22, 3, "#646464"),
        ):
            size = 16 * scale
            slot = Image.new("RGBA", (size, size), background)
            slot.alpha_composite(view.resize((size, size), Image.Resampling.NEAREST))
            board.alpha_composite(slot, (left + x, top + y))
    board.convert("RGB").save(path, compress_level=9)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="只读检查既有 PNG 的格式与逐字节复现")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    images = []
    digests = set()
    assert len(ART) == 16
    for index, (palette, rows) in enumerate(ART, 1):
        try:
            image = draw(palette, rows)
        except (ValueError, KeyError) as exc:
            raise ValueError(f"图标 {index:02} 的手绘稿错误：{exc}") from exc
        images.append(image)
        path = directory / f"{index:02}.png"
        expected = png_bytes(image)
        if not args.verify:
            path.write_bytes(expected)
        actual = path.read_bytes()
        assert actual == expected, path.name
        with Image.open(BytesIO(actual)) as decoded:
            assert (decoded.format, decoded.mode, decoded.size, decoded.n_frames) == ("PNG", "RGBA", (16, 16), 1)
            pixels = [decoded.getpixel((x, y)) for y in range(16) for x in range(16)]
            assert {pixel[3] for pixel in pixels} == {0, 255}
            assert all(pixel == (0, 0, 0, 0) for pixel in pixels if pixel[3] == 0)
        digest = sha256(actual).hexdigest()
        assert digest not in digests, path.name
        digests.add(digest)
        print(f"{path.name} {sum(pixel[3] == 255 for pixel in pixels):3} opaque px  {digest}")
    if not args.verify:
        review_sheet(images, directory / "review.png")
    print(f"OK: {len(images)} static 16×16 RGBA PNGs; reproducible and unique")


if __name__ == "__main__":
    main()
