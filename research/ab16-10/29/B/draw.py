from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw


OUTPUT = Path(__file__).resolve().parent
ICONS = [
    (
        "狼刷怪蛋",
        "o=3D3533 d=675D59 s=918784 m=B8B3AB l=DDD7CA h=F4EEE0 k=54443C t=AB9380 p=CFB6A0",
        """
        .
        ........ooo
        ......oolhlo
        .....olhhllmo
        ....olkhllkmo
        ...olkklllksdo
        ...olttmmlmsdo
        ..omlmlhmtmsdo
        ..omllhhlllso
        .osmlhmkplmso
        .osmmmhktmso
        .odmsmllmsdo
        ..odsmsssdo
        ...oodddoo
        .....ooo
        .
        """,
    ),
    (
        "末影人刷怪蛋",
        "o=141020 d=25192E s=362344 m=483355 l=604776 h=805A98 v=AF57D2 p=ECAFEE k=241D32",
        """
        .
        ........ooo
        ......ooshmo
        .....oshlmsoo
        ....olhmsssdo
        ...omllssddsdo
        ...olmsdddksdo
        ..omsdvpkkpvdo
        ..omsdvskksvo
        .oslsddkkkdso
        .odmmkdkmddo
        .odsskskdddo
        ..oddsddsdo
        ...oodddoo
        .....ooo
        .
        """,
    ),
    (
        "铜镐",
        "o=4D2823 s=874133 c=B65E3D m=D7784D h=EF9B65 l=FFC087 d=503226 b=805033 a=AA7044 t=D6A464",
        """
        .
        ...oooooo
        ..olhhhhmooo
        ...omlmmmhsso
        .....oomcmcssso
        .......odsccmso
        ......datsocmso
        .....datao.omso
        ....datad..ocso
        ...datad....oso
        ..datad.....oo
        .datad
        .dbad
        ..dd
        .
        .
        """,
    ),
    (
        "铁锄",
        "o=374047 s=62808A m=91ABB0 h=C1D2CF l=EDF3E5 d=483124 b=795239 a=AC7B4C t=D8AC70",
        """
        .
        ..........oooo
        ........oomhlo
        ......oohllhmo
        ......ohhmsoo
        .......ossso
        ......dtaso
        .....dtbad
        ....dtbad
        ...dtbad
        ..dtbad
        .dtbad
        .dbad
        ..dd
        .
        .
        """,
    ),
    (
        "钻石马铠",
        "o=163949 d=225C72 s=248B98 m=37B7B5 l=6BE2D6 h=B1FFF0 k=263145 b=4B596B t=75858B",
        """
        .
        .......oo
        ......omlo
        .....ohlmso
        ...oohllhsdo
        ..omlhsoslmso
        .ohmlsodlhhlmoo
        .omdsodllmlhlso
        ..odo.osmslsmdo
        ......odmlssmdo
        .......oddsdo
        .......kb.okb
        .......kt..kt
        ........k..kk
        .
        .
        """,
    ),
    (
        "云杉木告示牌",
        "o=422922 d=604033 s=82543B m=A46F4A l=C28C5A h=DCAB73",
        """
        .
        .
        ..oooooooooooo
        .ohllhlllhllsdo
        .olmmmmmmlmmsdo
        .oldmmllsmmmsdo
        .ohllmllslllsdo
        .olmmmsmllmmsdo
        .odsssssssssddo
        ..oooooooooooo
        ......olso
        ......omdo
        ......oldo
        ......omdo
        .......oo
        .
        """,
    ),
    (
        "橡木门",
        "o=503621 d=805831 s=A87944 m=BF9255 l=D7AB6A h=E9C78A k=654638 p=F9D79B",
        """
        .
        ...oooooooooo
        ..ohhhhhhhhldo
        ..old..ms..sdo
        ..old..ms..sdo
        ..olmmmmmmmsdo
        ..old..ms..sdo
        ..old..ms..sdo
        ..olhhlllllsdo
        ..ollssmlmssdo
        ..olmlsmllpsdo
        ..olmlsmllksdo
        ..olmlsmllssdo
        ..oldssdssdddo
        ..oooooooooooo
        .
        """,
    ),
    (
        "管珊瑚",
        "o=202852 d=273D7C s=3058A8 m=367AD0 l=53A6EF h=8BC7FF k=252957 v=5E57AA",
        """
        .
        .......ooo
        ......ohmlo
        ......olkmdo.oo
        ...ooo.olso.oko
        ..olhlools.ohmo
        ..omksools.olso
        ...ols.omsoolso
        ...omsoolsomso
        ....olsomsmso
        .oo.oommlmsdo
        .omsodmllsdo
        ..oslmssvso
        ...odsdsdoo
        .....oooo
        .
        """,
    ),
    (
        "失活的角珊瑚",
        "o=4B4140 d=645855 s=7D716A m=94857B l=B2A296 h=D1BEA8 a=A4957D",
        """
        .
        ..........oo
        ....o.....oho
        ...oho.o.ohao
        ...olaohoolao
        .o.olmolo.lmooo
        .oodlmolooaoodo
        .omomoolmlmoo
        ..olmlmmamsdo
        ...osmllmsso
        ..oodmsmsdo
        ..ollsmmsdoo
        ...odsasmlsdo
        ....oodsmsdoo
        ......ooooo
        .
        """,
    ),
    (
        "金合欢树苗",
        "o=263E29 d=3D562B s=556F2F m=708B3A l=89A647 h=ABC05A k=543A36 b=825646 t=B4815E",
        """
        .
        ..........ooo
        .........olhloo
        .......oollmmso
        ......omhmlmsdo
        .....omlmsdsoo
        ..ooo.odso.k
        .oshlokb.otk
        .olmmstbktk
        ..osdoktbk
        ...ooktbk
        .....ktk
        .....ktk
        .....kbtk
        ......kk
        .
        """,
    ),
    (
        "红色挽具",
        "o=462438 d=6A293F s=9D314A m=C7414E l=E85955 h=FF7E65 k=392B2B b=76503F t=AA7352 g=F8CC77 r=CA964F",
        """
        .
        .
        ...o.......oo
        ..oloo...ookto
        ..ohmsooobttbo
        .oklmhhllmmsoo
        .obklmmsmmlsdo
        ..okbbddssssdo
        ...otk.gro.otk
        ...obk.rbo.obk
        ....obksoo.obk
        ....otmdo..ok
        .....ook..ok
        ......ok.ok
        .......ooo
        .
        """,
    ),
    (
        "紫色坐垫",
        "o=332047 d=4E2865 s=693488 m=853DA5 l=A352C4 h=C575DB p=DE9BE8",
        """
        .
        .
        .
        ..........ooo
        .......ooohlo
        ....oooohhhllmo
        ..oohpphhlllmso
        .ohhhhhlmllllso
        .ollmllmsmlhso
        .osllllmmllhoo
        .odllssllhsso
        ..odssddssdo
        ....ooddddo
        ......oooo
        .
        .
        """,
    ),
    (
        "绿色染色玻璃板",
        "o=24482BDD d=356936E6 s=4E904DDA m=5C9F5742 l=89C970C0 h=C8EDAAFC r=C7EDA68C g=81BD6791",
        """
        .
        ........oooooo
        .....ooohlhlsdo
        ..ooohhlsmmmsdo
        .ohlhlmmrmmmsdo
        .olmmmmrgmmmsdo
        .olmmmrgmmmgsdo
        .olmmrgmmmgrsdo
        .olmrgmmmgrmsdo
        .olrgmmmgrmgsdo
        .olmmmmgrmssdoo
        .olmmmmssdoo
        .olmmssdoo
        .ossdoo
        ..oo
        .
        """,
    ),
    (
        "雪原村庄地图",
        "o=66513E d=93704A s=C6A570 m=ECD19E l=FFF0BE b=B4D3D4 a=D5E5DF h=F9F5DB r=9C6254 t=BD8E74 k=767E79",
        """
        .
        .
        ..ooo......ooo
        .olmsoooooossdo
        .olahhaabahhmdo
        ..mahrhaaaaamdo
        ..mhrtrhabhhado
        ..maktaahrhhado
        ..mbahksrtrhaso
        .omabaasrkhbado
        .omakkskkaabado
        .olahaaaaabbado
        .olmmllllmmmmdo
        ..oodddddddddo
        ....ooooooooo
        .
        """,
    ),
    (
        "氧化铜栏杆",
        "o=244642 d=2C6258 s=357A6C m=48998A l=68B8A0 h=9BD0B0 c=947B5D",
        """
        .
        .
        ..oo...oo...oo
        .ohso.ohso.olso
        .olmo.ohmo.olmo
        .ommooohmooolmo
        .ohllmlhllmllho
        .oscdsosdsdcsdo
        .olmo.ohso.olmo
        .olso.olso.olso
        .olmoooomosolmo
        .ohllmmlllmlllo
        .ossdsocdsdssdo
        .odso.odso.odso
        ..oo...oo...oo
        .
        """,
    ),
    (
        "灵魂火把",
        "o=1C3F57 d=20617B s=138EA0 m=27BED0 l=62DFE8 h=B9FCED k=443237 b=795140 a=AF794A t=D5A469 c=353644",
        """
        .
        ............o
        .......o...olo
        ......oso..olo
        ......olsooohso
        ......olllhhmso
        .....osmhhlmso
        .....odlmmsdo
        ......ossdoo
        .....kctbk
        ....ktbak
        ...ktbak
        ..ktbak
        .kabak
        ..kkk
        .
        """,
    ),
]


def paint(rows, palette):
    colors = {".": (0, 0, 0, 0)}
    for entry in palette.split():
        symbol, hex_color = entry.split("=")
        rgba = bytes.fromhex(hex_color)
        colors[symbol] = tuple(rgba if len(rgba) == 4 else rgba + b"\xff")
    grid = rows.split()
    if len(grid) != 16 or any(len(row) > 16 for row in grid):
        raise ValueError(f"网格尺寸错误：{[len(row) for row in grid]}")
    pixels = [colors[symbol] for row in grid for symbol in row.ljust(16, ".")]
    image = Image.new("RGBA", (16, 16))
    image.putdata(pixels)
    return image


def readback(number, name, path, source):
    with Image.open(path) as stored:
        if (stored.format, stored.mode, stored.size, stored.n_frames) != (
            "PNG", "RGBA", (16, 16), 1
        ):
            raise ValueError(f"成品格式错误：{path.name}")
        stored.load()
        if stored.tobytes() != source.tobytes():
            raise ValueError(f"写入与回读像素不一致：{path.name}")
        alpha = stored.getchannel("A")
        if not alpha.getbbox():
            raise ValueError(f"成品全透明：{path.name}")
        pixels = [stored.getpixel((x, y)) for y in range(16) for x in range(16)]
        unique = sorted(set(pixels) - {(0, 0, 0, 0)})
        codes = dict(zip(unique, "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ", strict=False))
        codes[(0, 0, 0, 0)] = "."
        legend = "  ".join(
            f"{code}=#{bytes(rgba).hex().upper()}" for rgba, code in codes.items()
        )
        visible = sum(pixel[3] > 0 for pixel in pixels)
        translucent = sum(0 < pixel[3] < 255 for pixel in pixels)
        lines = [
            f"## {number:02}.png {name}",
            f"PNG RGBA 16×16 单帧 | 可见 {visible}/256 | 部分透明 {translucent} | bbox {alpha.getbbox()}",
            f"SHA-256 {sha256(path.read_bytes()).hexdigest()}",
            legend,
            "```text",
        ]
        lines.extend(
            "".join(codes[pixel] for pixel in pixels[start:start + 16])
            for start in range(0, 256, 16)
        )
        return "\n".join([*lines, "```", ""])


def main():
    preview = Image.new("RGBA", (552, 552), "#20262e")
    pen = ImageDraw.Draw(preview)
    matrix = ["# 第29轮 B 组成品回读矩阵\n", "符号按每张成品中的实际 RGBA 值分配。坐标原点在左上，点代表 `#00000000`。\n"]
    icons = []
    for number, (name, palette, rows) in enumerate(ICONS, 1):
        try:
            icons.append(paint(rows, palette))
        except (ValueError, KeyError) as error:
            raise ValueError(f"{number:02} {name}：{error}") from error
    for number, ((name, _, _), image) in enumerate(zip(ICONS, icons, strict=True), 1):
        path = OUTPUT / f"{number:02}.png"
        image.save(path, format="PNG", optimize=True)
        matrix.append(readback(number, name, path, image))
        column, row = (number - 1) % 4, (number - 1) // 4
        left, top = 12 + 135 * column, 12 + 135 * row
        pen.rectangle((left, top, left + 122, top + 122), fill="#373f49")
        preview.alpha_composite(image.resize((96, 96), Image.Resampling.NEAREST), (left + 13, top + 4))
        pen.text((left + 61, top + 109), f"{number:02}", anchor="mm", fill="#e7e7e7")
    (OUTPUT / "matrices.md").write_text("\n".join(matrix), encoding="utf-8")
    preview.convert("RGB").save(OUTPUT / "preview.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
