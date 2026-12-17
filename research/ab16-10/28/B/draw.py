"""以逐行手绘的像素坐标生成第 28 轮 B 组作品。"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw


# 每行是起始 x 和像素字符。短横线表示空行，点表示行内留空。
SPRITES = [
    (
        "骆驼刷怪蛋",
        "o=63412F s=AD7147 m=D99C63 l=F5C983 h=FFE2A7 d=965536 a=B96C3D b=F0B36C c=8B502F k=523325",
        """
        -
        6 ooo
        5 ollmo
        4 ohhlmmo
        4 ohbbclmmo
        3 olbkbclmmso
        3 olccbclmmsso
        2 ollmcbcmabmso
        2 olmmcbbabbcso
        2 olmmcbbbbacso
        2 ommmscabccsso
        2 ommmscsmcsddo
        2 osmmmcsmsssdo
        3 osssssssddo
        5 ooooooo
        -
        """,
    ),
    (
        "沼骸刷怪蛋",
        "o=303729 s=4D6242 m=6E8054 l=92A268 a=C9C497 b=A8AD83 h=E3DEAB k=354333 c=855151 r=B96F59 t=DD9874 d=556248",
        """
        -
        6 ooo
        5 ollmo
        4 olrttso
        4 oltccammo
        3 ollmhaabmso
        3 olmhkkbkkso
        2 olmlhkkbkkbso
        2 olmlhaakaabso
        2 olmmbakabbsso
        2 olmmbasasbdso
        2 omslmbbbssrco
        2 osmsslmmssctco
        3 osmdssdsddo
        5 ooooooo
        -
        """,
    ),
    (
        "山羊刷怪蛋",
        "o=55443D s=8D7668 m=C0A58E l=DCC6A8 h=F8EED8 a=EAE0CC b=AFA896 c=7D6E62 d=655451 k=4A423F t=BEA27C",
        """
        -
        6 ooo
        5 ollmo
        4 olcllco
        4 oldllcmo
        3 ollchalcmso
        3 olabhhaabmso
        2 ollmkhhkamsso
        2 ollmahhabsso
        2 olmmhaabmssdo
        2 ommmbttbmssdo
        2 ommmmtamsssdo
        2 osmmtmbmsssdo
        3 ossssssdddo
        5 ooooooo
        -
        """,
    ),
    (
        "铜锄",
        "o=60332A s=9F5237 m=CD764F l=EFA372 h=FFCB93 p=C66A47 t=507A65 w=50322B b=895739 a=BA8150 f=D8A265",
        """
        -
        7 ooooo
        6 ohhllmo
        6 ollmmmpo
        7 ossossmo
        8 wawopto
        7 wfbwoto
        6 wafw..o
        5 wafw
        4 wabw
        3 wafw
        2 wabw
        1 wafw
        0 wabw
        0 wbw
        0 ww
        """,
    ),
    (
        "木斧",
        "o=59392C s=855739 m=AA774C l=D19E66 h=E8BE87 g=C08A56 w=50332B b=855334 a=B57949 f=D9A36A",
        """
        -
        9 oooo
        6 ooohlmo
        4 oohllmmso
        3 ohllmgmsso
        3 ollgmolso
        3 ommmosowo
        4 oosoafw
        6 wafw
        5 wabw
        4 wafw
        3 wabw
        2 wafw
        1 wabw
        1 wbw
        1 ww
        """,
    ),
    (
        "石剑",
        "o=3A3940 s=626168 m=8E8B8C l=BAB9B6 h=DDDBD1 g=767278 w=50362E b=865839 a=B27D4E f=D5A06A",
        """
        -
        12 ooo
        11 ohlo
        10 ohmso
        9 ohmmso
        8 ohlmso
        7 ohmgso
        6 ohlmso
        5 ohmgso
        3 woogso
        3 wfoso
        4 wabww
        3 wafbw
        2 wabw
        1 wafw
        0 wwbw
        """,
    ),
    (
        "铁马铠",
        "o=454550 s=666775 m=9093A0 l=B8BCC5 h=E3E5E2 a=F7F2DF b=83828C d=535360 g=AEA092 r=D2BE91",
        """
        -
        10 oo.oo
        9 ohlolho
        8 ohhhllmo
        7 oahmdhmo
        7 ohhlosmo
        6 oahhllso
        5 oahllmso
        3 ooahlmsoo
        1 oohhllbmso
        1 oalllbmmso
        1 ohllmbdros
        2 ohlmbmsoo
        3 oosdgooo
        5 ordo
        5 ooo
        """,
    ),
    (
        "悬挂式白桦木告示牌",
        "o=6C573F s=9D8053 m=D3B780 l=E8D5A1 h=FFF0C4 c=B9A472 w=555356 k=817E77 a=AAA497 b=6E6B64",
        """
        -
        3 ww......ww
        2 wakw....wakw
        2 wbkw....wbkw
        3 wakw...wakw
        3 wbkw...wbkw
        2 ohoooooooohoo
        1 ohhhhhhlhhhlso
        1 ohllllmlclmmso
        1 ollmlhllmlllso
        1 ohllmllmlclmso
        1 ollcmlllllcmso
        1 ommmmmmsmmmsso
        2 oooooooooooo
        -
        -
        """,
    ),
    (
        "绯红木门",
        "o=392338 s=572642 m=783150 l=9F3F63 h=BB5B78 c=873A59 d=653050 a=C19165 g=E2B57D",
        """
        4 oooooooo
        4 ohlllcco
        4 ohcsmsso
        4 olcoocmo
        4 oloccomo
        4 olsoocmo
        4 ollcssmo
        4 ohhlllco
        4 olmdmsmo
        4 ohgdmsmo
        4 oamdmomo
        4 olmcosmo
        4 olmdmsmo
        4 olmcmcso
        4 omssssso
        4 oooooooo
        """,
    ),
    (
        "玫瑰丛",
        "o=591C34 s=862536 m=B43247 l=E24B55 h=FA786B d=30452E g=49603B a=66844A b=89A45C c=526342",
        """
        3 oo
        2 ohlmo....oo
        1 olhllso..ohlo
        1 osmmlso.olmlso
        2 ossso..osmso
        2 .gag.d..oso.d
        2 dbgadagd.gdag
        3 dacaag.agagd
        4 .ohoagcagd
        3 ohlmsodga
        2 dolmlsogacgd
        3 .ossodagbadd
        3 gd.dagagd
        4 .caag..d
        7 ggd
        7 dgd
        """,
    ),
    (
        "枯萎的灌木",
        "o=534033 s=715139 m=96714B l=B89966 h=CAB17D a=A18154",
        """
        -
        7 h
        7 mo...l
        2 l....lo...mo
        2 am...mo...lo
        3 lm..mo..as
        4 llsmo..as..h
        1 h....aamo.ls.mo
        1 as...lmo.as..mo
        2 mls..lamso.ls
        3 .mllsmo..aso
        4 .sasmo.aso
        7 lasmo
        7 mo
        7 lo
        6 osoo
        """,
    ),
    (
        "管珊瑚扇",
        "o=233F76 s=2B5798 m=387EC0 l=57A6D8 h=8DD7E7 a=67B9E0 v=345799 p=48A0B9",
        """
        -
        -
        6 hvo
        3 hlo.pso..hvo
        3 lso.lmo..lso
        1 hvoamo..amo.lao
        1 lmo.lso.lso.mso
        1 amp.lmo.amo.lmo
        1 hlma.lo.lsoaso
        2 slmamsolalmo
        1 haolmllmslmso
        2 vlamsmlsmsvo
        3 .omsllmvo
        6 osmaoso
        7 ovo
        -
        """,
    ),
    (
        "粉红色蜡烛",
        "o=773752 s=A7476D m=CF668A l=ED8EAA h=FFB8C6 a=FFD8D9 w=51434A c=997982 t=724C5F",
        """
        -
        8 c
        7 tw
        7 cw
        5 oohwoo
        5 ohaalso
        5 oahhlso
        5 ohlhlso
        5 ohlhlso
        5 ohlmhso
        5 ohlmlso
        5 ohlllso
        5 ohlmsso
        5 olmlmso
        5 ommmmso
        6 ooooo
        """,
    ),
    (
        "青色挽具",
        "o=442E31 s=683A38 m=975740 l=C08052 h=E5AC70 d=1D505B c=237481 a=409BA2 b=72C1BF k=5F5752 g=B7A480 f=E0CBA1",
        """
        -
        -
        3 oo.......doo
        2 ohlo.....dbado
        2 olmo...odbaado
        2 ohllooohllaco
        1 olhllhllmmaco
        1 omammmmsmscco
        1 odbbaaccbaaco
        2 odadoodadooooo
        3 dcg...dakoo
        3 dcd...dado
        3 gfg...dado
        2 g...k..dado
        3 ggo....odo
        -
        """,
    ),
    (
        "埋藏古城地图",
        "o=65503D s=9E794D m=D4B583 l=E7CD9A h=F7E4B0 c=AE986E d=444650 a=525D65 b=43696B k=68918A g=85827C r=BBA179",
        """
        -
        3 oooooo..ooo
        2 ohhhllloolhmo
        1 ohmllmhhhlmmso
        1 olmhlgghhlmmso
        2 omhlgdddgllso
        2 oshlgdbdghmso
        2 oslladcdaalso
        2 ohlggacagglso
        2 ohlrlrlrrllso
        2 olmlbclkbhmso
        2 ohmagclklmso
        1 ohhlmlmlmmso
        1 ohmlmmsmso
        2 ooooossoo
        7 oo
        """,
    ),
    (
        "棕色染料",
        "o=4A2B24 s=643B2C m=865136 l=A66A43 h=C28A57 a=D9A96D b=563328 c=754332",
        """
        -
        -
        -
        -
        7 ooo
        6 oahlbo
        5 ohahlmso
        4 olhbhlmsbo
        3 ohahmlcmlmso
        2 ohhmlhahmcmso
        1 ohmlmmlcmlmsbo
        1 olhmcmlmscsbbo
        1 oscmscsbsmso..m
        2 ooososoboob
        9 oo
        -
        """,
    ),
]


def render_sprite(palette_text, art):
    palette = {".": (0, 0, 0, 0)}
    for pair in palette_text.split():
        letter, color = pair.split("=")
        palette[letter] = (*bytes.fromhex(color), 255)
    if len(set(palette.values())) != len(palette):
        raise ValueError("色表中的 RGBA 必须能唯一对应字符")
    source_rows = art.strip().splitlines()
    if len(source_rows) != 16:
        raise ValueError("图标必须有 16 行")
    image = Image.new("RGBA", (16, 16))
    for y, row in enumerate(source_rows):
        row = row.strip()
        if row == "-":
            continue
        start, pixels = row.split()
        x = int(start)
        if not 0 <= x <= 16 - len(pixels):
            raise ValueError(f"第 {y + 1} 行超出网格：{row}")
        for offset, letter in enumerate(pixels):
            image.putpixel((x + offset, y), palette[letter])
    return image, palette


def main():
    output_dir = Path(__file__).resolve().parent
    matrices = ["# 第 28 轮 B 组 PNG 成品回读", "# `.` = RGBA 00000000。色表使用 RRGGBBAA。"]
    scale, size, gap, label_height = 8, 128, 12, 21
    preview = Image.new("RGBA", (4 * size + 5 * gap, 4 * (size + label_height) + 5 * gap), "#22262d")
    board = ImageDraw.Draw(preview)
    for number, (name, palette_text, art) in enumerate(SPRITES, 1):
        image, palette = render_sprite(palette_text, art)
        png = output_dir / f"{number:02}.png"
        image.save(png, format="PNG", compress_level=9)
        with Image.open(png) as exported:
            if (exported.format, exported.mode, exported.size, exported.n_frames) != ("PNG", "RGBA", (16, 16), 1):
                raise ValueError(f"{png.name} 的格式、尺寸或帧数错误")
            if image.tobytes() != exported.tobytes():
                raise ValueError(f"{png.name} 的导出像素不一致")
            box = exported.getchannel("A").getbbox()
            if box is None:
                raise ValueError(f"{png.name} 没有可见内容")
            reverse_palette = {rgba: letter for letter, rgba in palette.items()}
            rows = ["".join(reverse_palette[exported.getpixel((x, y))] for x in range(16)) for y in range(16)]
            count = sum(16 - row.count(".") for row in rows)
            matrices.extend((
                "",
                f"[{png.name}] {name}  PNG RGBA 16×16  1帧  实色 {count}/256  边界 {box}（右下不含）",
                f"SHA256 {sha256(png.read_bytes()).hexdigest()}",
                " ".join(f"{letter}={bytes(rgba).hex().upper()}" for letter, rgba in palette.items() if letter != "."),
                "  0123456789ABCDEF",
                *(f"{y:X} {row}" for y, row in enumerate(rows)),
            ))
            tile_x = gap + ((number - 1) % 4) * (size + gap)
            tile_y = gap + ((number - 1) // 4) * (size + label_height + gap)
            for y in range(4):
                for x in range(4):
                    left = tile_x + x * 32
                    top = tile_y + y * 32
                    color = "#595e66" if (x + y) % 2 else "#696f78"
                    board.rectangle((left, top, left + 31, top + 31), fill=color)
            preview.alpha_composite(exported.resize((16 * scale, 16 * scale), Image.Resampling.NEAREST), (tile_x, tile_y))
            board.text((tile_x + 4, tile_y + size + 4), f"{number:02}", fill="#e1e6ee")
    (output_dir / "readback.txt").write_text("\n".join(matrices) + "\n", encoding="utf-8", newline="\n")
    preview.convert("RGB").save(output_dir / "preview.png", format="PNG", compress_level=9)


if __name__ == "__main__":
    main()
