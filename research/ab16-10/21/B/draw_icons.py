"""Render the 16 hand-authored sprites and audit their exported pixels."""

from collections import Counter
from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


SIZE = 16
ROOT = Path(__file__).resolve().parent
TRANSPARENT = (0, 0, 0, 0)

# One symbol per pixel, in canvas order. Omitted right-hand pixels are transparent.
SPRITES = (
    ("冰球", "o=426477 s=618b9e m=83b9cb b=b1dbe4 l=d7f0ef w=f6fff9", """
    .
    .
    ......oooo
    ....oolwwboo
    ...olwwwllbmo
    ..olwwllbllmso
    ..olwllbblbmso
    ..oblbbmbblmso
    ..oblbmbblbmso
    ..omblblbmmsso
    ...ombbbmmssso
    ...osmmmssooo
    ....oossooo
    ......ooo
    .
    .
    """),
    ("冰晶", "o=354f71 d=427ca2 m=539ebc b=7cd3dc l=b7f0e9 w=e8fff7", """
    .
    ............o
    ...........owo
    ..........owlbo
    .....o....owlmo
    ....olo..owlbmo
    ...owbmo.owbbdo
    ...olbmoowlbdo
    ....ommbwlbdo
    ....odmwlmdooo
    .....owlbdowlbo
    ....owllbwlbmo
    ...owllbbmddo
    ...obmbdooo
    ....ooo
    .
    """),
    ("冰柱（Icicle）", "o=395872 d=487b9b m=619fb9 b=84becf l=b2dfe8 w=e4faf6", """
    .
    ...oo......o
    ..owlodooowlo
    ..owwllbbwlbmo
    ...owllbllbmdo
    ...owllbmbmdo
    ....owllbmmdo
    ....olllbmdodo
    .....ollbmd.oo
    .....owlbdo
    ......olbdo
    ......olmo
    .......obo
    .......odo
    ........o
    .
    """),
    ("硫磺尖刺", "o=504022 d=775825 s=9d7529 m=cfa234 l=ebc34e w=ffe483 r=6f672e", """
    .
    ...........o
    ..........owo
    .........owlo
    ........owlso
    .......owllso
    ......owlmldo
    ......owllsdo
    .....owlmlmsoo
    ...o.owlmsddrdo
    ..olowlmlsrrmdo
    .omlwlmlssrmrdo
    .oslmmsdsrrdro
    ..orrsdmsrrdo
    ...ooooooooo
    .
    """),
    ("滴水石锥", "o=493437 d=6e4a43 s=915f50 m=b27661 l=ca8a72 w=dea68a c=9d7161", """
    .
    .........o
    ........owo
    ........old
    .......olmd
    .......olcdo
    ......owmsdo
    ......olmsdo
    .....owmcsdo
    .....olmssdoo
    ....olsclmddo
    ...owlwmmssdo
    ...ommcssdsdoo
    ..oddmsdsdddoo
    ...oooooooooo
    .
    """),
    ("红色坐垫", "o=53262c d=7a2a30 s=a43639 m=c34240 l=e75a50 w=f78368 b=993f43", """
    .
    .
    .
    ......oooo
    ....oolmwloo
    ...owlmmlwlloo
    ..owlmmmlmlwllo
    .owlmlmmllmllwo
    .oowlmmlmwlsmlo
    .osowlmwwlsmldo
    .odmowllsmlmdo
    ..obsobsmlddoo
    ...oddodddoo
    ....oooooo
    .
    .
    """),
    ("蓝色挽具", "o=292843 d=333b67 m=3c558c b=4a76b7 l=70a6d2 p=9fcde2 g=b68742 y=ebc875", """
    .
    .........oooo
    .......oolplmo
    .....oomlbbmlo
    ...oolpbbbbmdgo
    ..oygylbbmmdgyo
    .oyodgmllmoyygo
    .oyomobbmdogoo
    .oggodbbmdoo
    ..oomobmbmdo
    ..obmooommdo
    ..obdo..omdo
    ..oygo..ogyo
    ...ogyoooygo
    ....ooooooo
    .
    """),
    ("青色染色玻璃板", "o=205055 e=29757e h=74c5c3 d=327c867f m=438e986a l=63aeb285 w=b5f3e3d4", """
    .
    ............oe
    .........oeheh
    ......oheemdho
    ...ohemeedmlho
    ...ohmlwmdmdho
    ...ohlwmdmdmho
    ...ohwmdmdmlho
    ...ohmdmdmlwho
    ...ohdmdmlwmho
    ...ohmdmlwmeeo
    ...ohdmlwheo
    ...ohmhehe
    ...ohee
    ...oe
    .
    """),
    ("梯子", "o=533a25 d=745134 b=90643d m=ae804d l=ca995d w=dfb779", """
    .
    ..olb......olb
    ..olbo.....owbo
    ..olbooooodolbo
    ..olbwlmwlmolbo
    ..omobmddddombo
    ..olbo.....olbo
    ..owbooooooolbo
    ..olbwwlmlmolbo
    ..olmdmbdbdombo
    ..ombo.....olbo
    ..olbooooodolbo
    ..olbwlmwlmolbo
    ..ombdmdbddombo
    ..ooo......ooo
    .
    """),
    ("铜栏杆", "o=553231 d=773d35 s=9a4b39 m=bf633f l=d78050 w=f2ad72 v=548577 c=82a18b", """
    .
    .
    .............o
    .oo..oooooooooo
    .owlwwlwwlwlwlo
    .omlmsddmsdomdo
    .old.ol.ol.svdo
    .old.ol.ol.omdo
    .ovd.om.os.omdo
    .ocd.ol.ov.olmo
    .old.om.os.omdo
    .owlwlmlwwlwlmo
    .omdmdsddcdmsdo
    .ooo.......oooo
    .
    .
    """),
    ("脑纹珊瑚", "o=6c2d58 d=963f77 m=b7548d b=d76aa5 l=eb8ab9 w=f5b1cb r=8b3a62", """
    .
    .....ooo
    ...oolwlo
    ..olwdlbro..oo
    ..owbllboo.olwo
    ..olddlbdoowldo
    ...olwldbooblmo
    ....obbbmllbmo
    .ooo.oblbdmdo
    .olwooblmdo
    .owdlolbmo
    ..obmblmdo
    ...oomwbdo
    ....olmdro
    .....oooo
    .
    """),
    ("气泡珊瑚扇", "o=432956 d=654079 m=87519f b=a865ba l=ca83cf w=e9addd", """
    .
    .
    ......oo.oo
    ...ooowlolwo
    ..olwolmowdloo
    .oowdlbdblbolwo
    .olmbbllbmdowdo
    .odmblwddlbblmo
    ..olowdbmllblo
    ..odmbblwdbbmo
    ...oobllbmbdoo
    .....oddmbdo
    ......olbdo
    ......ombo
    .......oo
    .
    """),
    ("失活的火珊瑚扇", "o=413a37 d=605550 s=7b6d61 m=998777 l=b2a08c w=c9b7a2", """
    .
    ........o....o
    ...o...olo..owo
    ..olo..olo..olo
    ..omo..olo.omo
    .o.omo.oloomo
    .oloos.ololo.o
    ..osoloolomslo
    ...omolololmo
    ....omlomsmo
    .....olmlso
    ......omso
    ......oldo
    .....omsdo
    .....oooo
    .
    """),
    ("废弃营地地图", "o=503b2c d=83603f s=b38b59 p=dbc096 l=f5e2b5 g=8a9b68 b=68784e t=a35d40 w=cf9560 x=89403a", """
    .
    ...ooooooo
    ..olpppllpooo
    .olpsggpplppoo
    .olpgbbpggppsdo
    .oplpgtwgglpsdo
    .oplgwtwwgppldo
    .olpwtddtwgpsoo
    .olswtdttwbpsdo
    .olpgbbbppgpldo
    .oplpgxpxgppsdo
    .oplppgxpggsoo
    ..oolppllsoo
    ....oosooo
    .
    .
    """),
    ("海底神殿地图", "o=503b2c d=83603f s=b38b59 p=dbc096 l=f5e2b5 a=7cb5b5 b=5a939e c=427285 t=4e766f w=b1d3b8", """
    .
    ...ooooooo
    ..olpppllpooo
    .olpsaapplppoo
    .olpaabaawapsdo
    .oplabccbaaapdo
    .oplabcccbaasdo
    .olpawtwtwaasoo
    .olsawtttwaasdo
    .olpbtpctpbasdo
    .oplacccccbpsdo
    .oplppaaawpsoo
    ..oolppllsoo
    ....oosooo
    .
    .
    """),
    ("嗅探兽蛋", "o=463239 d=7b3f40 m=a8554b r=cc6953 w=e28767 q=9d7746 v=57805a g=649674 b=48766c s=3c5955", """
    .
    .....oooo
    ....owrrmoo
    ...owrrrmdmo
    ..owwwrmdmddo
    ..orwrrmmdrddo
    ..owrqqrrmmddo
    .orrrggqmmdmddo
    .orqgvvggrdddso
    .oqggvbbqqddvso
    .ovgvbbrmqsbbso
    .ovbbvvsbbvvbso
    ..osbvbbvgbsso
    ...osssbbbsoo
    ....oooooooo
    .
    """),
)


def get_pixels(index, art, colors):
    rows = art.strip().splitlines()
    if len(rows) != SIZE:
        raise ValueError(f"{index:02}: expected {SIZE} rows, got {len(rows)}")
    for y, row in enumerate(rows):
        row = row.strip()
        if len(row) > SIZE:
            raise ValueError(f"{index:02}: row {y} is too wide: {row}")
        unknown = set(row) - colors.keys()
        if unknown:
            raise ValueError(f"{index:02}: row {y} has undefined symbols: {unknown}")
        yield from (colors[symbol] for symbol in row.ljust(SIZE, "."))


def write_sprite(index, name, palette, art):
    colors = {".": TRANSPARENT}
    for entry in palette.split():
        symbol, value = entry.split("=")
        colors[symbol] = ImageColor.getcolor(f"#{value}", "RGBA")
    symbols = {color: symbol for symbol, color in colors.items()}
    if len(symbols) != len(colors):
        raise ValueError(f"{index:02}: duplicate palette colors")

    pixels = list(get_pixels(index, art, colors))
    output = ROOT / f"{index:02}.png"
    with Image.new("RGBA", (SIZE, SIZE)) as sprite:
        sprite.putdata(pixels)
        sprite.save(output, compress_level=9)

    with Image.open(output) as exported:
        if (exported.format, exported.mode, exported.size) != ("PNG", "RGBA", (SIZE, SIZE)):
            raise ValueError(f"{output.name}: invalid export format")
        actual = list(exported.getdata())
        if actual != pixels:
            raise ValueError(f"{output.name}: round-trip pixels changed")
        alphas = Counter(rgba[3] for rgba in actual)
        if not alphas[0] or not alphas[255] or getattr(exported, "n_frames", 1) != 1:
            raise ValueError(f"{output.name}: expected one frame with clear and opaque pixels")
        bounds = exported.getbbox()
        if not all(0 < edge < SIZE for edge in bounds):
            raise ValueError(f"{output.name}: missing the one-pixel transparent border")
        matrix = "\n".join(
            "".join(symbols[color] for color in actual[y:y + SIZE])
            for y in range(0, len(actual), SIZE)
        )
        legend = " ".join(
            f"{symbol}=#{bytes(color).hex().upper()}" for symbol, color in colors.items()
        )
        alpha_summary = ", ".join(f"{alpha}:{count}" for alpha, count in sorted(alphas.items()))
        sha = sha256(output.read_bytes()).hexdigest()
        tally = f"PNG / RGBA / {SIZE}×{SIZE} / 1 frame / bounds {bounds} / alpha {alpha_summary}"
        audit = f"[{output.name}] {name}\n{tally}\nSHA-256 {sha}\n{legend}\n{matrix}"
        return audit, exported.copy()


def write_preview(sprites):
    scale = 6
    icon = scale * SIZE
    cell_width, cell_height = 128, 134
    sheet = Image.new("RGBA", (cell_width * 4 + 12, cell_height * 4 + 12), "#1d232b")
    draw = ImageDraw.Draw(sheet)
    for index, sprite in enumerate(sprites):
        x = index % 4 * cell_width + 6
        y = index // 4 * cell_height + 6
        draw.rectangle((x + 4, y + 4, x + 123, y + 129), fill="#303844", outline="#454f5d")
        px, py = x + (cell_width - icon) // 2, y + 12
        for row in range(8):
            for col in range(8):
                left, top = px + col * scale * 2, py + row * scale * 2
                tint = "#616b76" if (row + col) % 2 == 0 else "#6c7680"
                draw.rectangle((left, top, left + scale * 2 - 1, top + scale * 2 - 1), fill=tint)
        sheet.alpha_composite(sprite.resize((icon, icon), Image.Resampling.NEAREST), (px, py))
        draw.text((x + cell_width // 2, y + 112), f"{index + 1:02}", fill="#ecf0f3", anchor="mt")
    sheet.convert("RGB").save(ROOT / "preview.png", compress_level=9)


def main():
    if len(SPRITES) != 16:
        raise ValueError("expected 16 sprites")
    audits, images = zip(*(write_sprite(index, *sprite) for index, sprite in enumerate(SPRITES, 1)))
    title = "第21轮 B组 · PNG 逐像素回读\n每格一个像素。图例为 #RRGGBBAA，坐标从 0 开始，bounds 右沿和下沿排除。"
    (ROOT / "readback.txt").write_text(title + "\n\n" + "\n\n".join(audits) + "\n", encoding="utf-8", newline="\n")
    write_preview(images)
    print(f"导出 {len(images)} 张图标，逐格回读通过，另已生成评审预览。")


if __name__ == "__main__":
    main()
