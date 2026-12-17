"""Hand-placed 16×16 pixel art for round 21, set A. Requires Pillow."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, __version__ as pillow_version


SIZE = 16
HERE = Path(__file__).resolve().parent
CLEAR = (0, 0, 0, 0)

# One glyph is one native pixel. Leading dots position a stroke; trailing
# transparency is implicit. A palette token is a glyph followed by its color.
ICONS = (
    ("冰球", "a547ca7 b74abc8 c94c9e0 db7e0ee eddf3f7 ff5fdff", """
    .
    .
    ......dddd
    ....ddffffed
    ...defefffecb
    ..deffedeeedcb
    ..deeeeeddddcb
    .cdeeeddcdddccb
    .cddeddcddddcba
    .bccdddcccdccba
    ..bcccdccccbba
    ..abccccbbbba
    ...abbcbbbba
    .....aaaaa
    .
    .
    """),
    ("冰晶", "a385988 b4977ae c51a9d5 d76cee8 eacf0f7 ff0ffff", """
    .
    ..........d
    .........efd
    .........efcb
    ........efccb
    ........efcdba
    ....d..efdccba
    ...ded.efdcba
    ...decbfddcba
    ...decdddcba.cd
    ...bccedcbb.dba
    ....bcedcbbdca
    ....bcccdcddca
    .....bccdbbba
    ......bbaaa
    .
    """),
    ("冰柱（Icicle）", "a365f83 b5591b4 c72bad3 da8dfea ed2f3f7 ff4ffff", """
    .
    ....deed
    ...effeedc
    ...deeffdcc
    ....defedcb
    ....cdefdcb
    .....deedcba
    .....defdcba
    ......dedcba
    ......cddcba
    .......cdcb
    .......cdcb
    ........dcb
    ........cba
    .........b
    .
    """),
    ("硫磺尖刺", "a63412b b946228 cb1822a dd8aa35 ef5cc48 fffe683", """
    .
    ..........e
    .........ef
    .........efc
    ........efdc
    .......efdcb
    .......edecb
    ......dfdcba
    ......edcbca
    ....e.dfddba
    ...edddcdcba
    ...edceeccba
    ..dedcdccbbca
    ...cddcbbcbba
    ....abbbaaaa
    .
    """),
    ("滴水石锥", "a4c3531 b735047 c976f5b db18e76 ed0aa8b", """
    .
    .......d
    .......ec
    ......dec
    ......edcb
    ......dccb
    .....debcb
    .....eddbba
    .....dcdcca
    ....edcbcbba
    ....dddcccba
    ...deddbdccba
    ...dcddcccbba
    ..edccdcbccba
    ...bbbcbbaaa
    .
    """),
    ("红色坐垫", "a501d2e b762238 ca02b3e dca3e4c ee55958 ffa7970 gbb534c", """
    .
    .
    .
    .....deeec
    ....deffeeecb
    ...defffeedddcb
    ..deffeeeeeddcb
    .cefeeeeeeddccb
    .deeeeddddddcba
    .ceegddeeddccba
    .bdbcccdcccbbaa
    ..bdcbbccgbgba
    ...abcbbbgbaa
    ......aaaaa
    .
    .
    """),
    ("蓝色挽具", "a28283f b353c63 c365e9b d4c81bb e76abd6 f624538 g9a6a44 hc6a775 ie5cb90", """
    .
    .
    .....bccc..bcd
    ....bcdeccbcdda
    ...adeddccddcba
    ..aeddcbcccbbba
    ..bdccba...bcca
    .bgcba......bca
    .fihfa.....fgca
    .h..ga.....i.fa
    .higha.....hgfa
    ..fgb.......fba
    ...bdca....bca
    ....bdcbbccba
    .....baaaaba
    .
    """),
    ("青色染色玻璃板", "a256d7880 b35858acb c5ebec2e6 d9cd8dbe9 e388f9c52 f65b5bf88", """
    .
    .
    ....cddccccd
    ...cdffffcfcc
    ..cdeeeeeedbc
    ..cdeeeeedfbc
    ..cfeeeedfebc
    ..cfeeedffeec
    ..ceeeefeeebc
    ..ceeeeeeeebc
    ..cfefeeeeeba
    ..ceefeeeeeba
    ..bccbccbbfba
    ...aaaaaaaab
    .
    .
    """),
    ("梯子", "a523a25 b795331 ca37a48 dc59859 eebc378", """
    .
    ..ec......ec
    ..dca.....dca
    ..ddedddddcca
    ..dcbccbbbcbab
    ..dca.....cba
    ..cba.....dca
    ..dcedddddcca
    ..dcbccbbbcbab
    ..dca.....cba
    ..cba.....dca
    ..ddedddddcca
    ..dcbccbbbcbab
    ..dca.....dca
    ..cba.....cba
    .
    """),
    ("铜栏杆", "a653c35 b8b4b3d cb5684e dd0835e eeaa477 ff7c28a", """
    .
    .
    .
    ...........fed
    .......feddecc
    ...feddeccbcba
    .fedccbcba.cba
    .edbb.bcb..cba
    .cba..dcb..dca
    .cba..dcb.cdda
    .dca..cdcddcba
    .cbaccddccbbca
    .cdddcccbba
    .cdccba
    ..bba
    .
    """),
    ("脑纹珊瑚", "a60334a b914761 cb75978 dda7995 ef49ab0 fffb9ca", """
    .
    .......ed
    ......edde
    ..edd.efcdc
    .efeddcfdec.cc
    .edcceeecc.deec
    .cddedccddedcba
    ..cddeedddcdcba
    ..bcdcccdedccba
    ...cdeeddcdccb
    ...bdbcdddcba
    ....bcdbcbbba
    .....cdccbbba
    ......ccbaaa
    .......ba
    .
    """),
    ("气泡珊瑚扇", "a472c64 b673b89 c8b4aa4 db15dbe edc83de fefafe9", """
    .
    .
    ......ed...ec
    ..ee.efed.efdc
    .efed.cdb.eddc
    .edcc.cdcd.dcbe
    ..dcc.dceeccede
    ..ccb.cdeddcdcb
    ...bdcbdccdccba
    .edcddcdcacba
    .dcdcddcccb
    ..cccdcaba
    .....dcba
    ....bcba
    ...abba
    .
    """),
    ("失活的火珊瑚扇", "a494344 b65595a c817171 d968585 eb09d96 fc2b0a3", """
    .
    .
    ..........e
    .....e....ed..d
    ....ed.d..ec.ed
    ....dc.cd.dcaed
    .....dcdb.fccdb
    ..ed.cdcdedc.b
    ..dcddbcdccbbcc
    ...cbbcfccbdcba
    .dccdccdcbbb
    .cbbbcdcba
    ..bccdcbba
    ....cdba
    ...bba
    .
    """),
    ("废弃营地地图", "a694833 b9c6a46 ccf9c61 decbf82 ef9d99e faeaa64 g82935b hae6546 i7e4532", """
    .
    ......cdddb
    ...cdddeeedbc
    ..ceedeeffeddbc
    ..bdeeffffeeddc
    ..bdeeeheeeeedb
    .cdeeehehdefddb
    .bdeehhehiffedb
    .bdehiihiefgfdc
    .bdedeeeffggfcb
    .ceddefgfgfgfcb
    .bdddfgfgggfccb
    ..cbdccfffcccb
    ..aabcddcccba
    .....babbaa
    .
    """),
    ("海底神殿地图", "a694833 b9c6a46 ccf9c61 decbf82 ef9d99e f94b3a0 g6d9b9b h97af77 i4d7872", """
    .
    ......cdddb
    ...cdddeeedbc
    ..ceedfeffeddbc
    ..bdeffggffeddc
    ..bdegggfggffdb
    .cdeggghhhgffdb
    .bdefghiiihggdb
    .bdefghieihggdc
    .bdffhiiiiihfcb
    .cefgfggfgggfcb
    .bddfggfgfgfccb
    ..cbdcffgfcccb
    ..aabcddcccba
    .....babbaa
    .
    """),
    ("嗅探兽蛋", "a4c3935 b693338 c914448 db75a50 ed77b65 f344d3a g486b47 h648653 i849963 j493438", """
    .
    ......deed
    ....deeddedc
    ...deedidhhdcb
    ..deedddhghdcb
    ..eccdedcdcccb
    .ieddcdgcccdcb
    .hihcdghgdbfgb
    .hhgddihgcbfgb
    .ghhcddggbfggb
    .fhgdchggbgffa
    ..fggchgfbbfja
    ..afghgfjgfaa
    ...affgjfaa
    .....aaaa
    .
    """),
)


def decode_palette(tokens):
    palette = {".": CLEAR}
    for token in tokens.split():
        key, color = token[0], token[1:]
        if key in palette or len(color) not in (6, 8):
            raise ValueError(f"Invalid palette token: {token}")
        rgba = bytes.fromhex(color if len(color) == 8 else f"{color}ff")
        palette[key] = tuple(rgba)
    if len(set(palette.values())) != len(palette):
        raise ValueError("Duplicate palette colors")
    return palette


def draw_icon(number, palette, layout):
    rows = layout.split()
    if len(rows) != SIZE or any(len(row) > SIZE for row in rows):
        raise ValueError(f"{number:02} must have 16 rows of at most 16 pixels")
    icon = Image.new("RGBA", (SIZE, SIZE), CLEAR)
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            icon.putpixel((x, y), palette[key])
    if icon.getbbox() is None:
        raise ValueError(f"{number:02} is blank")
    return icon


def readback(number, name, palette, expected):
    path = HERE / f"{number:02}.png"
    payload = path.read_bytes()
    with Image.open(path) as image:
        if (image.format, image.size, image.mode) != ("PNG", (SIZE, SIZE), "RGBA"):
            raise ValueError(f"Invalid PNG properties: {path.name}")
        pixels = tuple(image.getdata())
        bbox = image.getbbox()
    if pixels != tuple(expected.getdata()):
        raise ValueError(f"PNG changed its drawn pixels: {path.name}")
    if not 0 < sum(pixel[3] > 0 for pixel in pixels) < SIZE * SIZE:
        raise ValueError(f"Missing visible or transparent pixels: {path.name}")
    alpha_counts = tuple(sum(test(pixel[3]) for pixel in pixels) for test in (
        lambda a: a == 0, lambda a: 0 < a < 255, lambda a: a == 255
    ))
    glyph = {rgba: key for key, rgba in palette.items()}
    used = set(pixels)
    lines = [
        f"{number:02} {name}",
        f"SHA256 {sha256(payload).hexdigest()}",
        f"bbox {bbox} | alpha clear/partial/opaque {alpha_counts}",
        "  " + " ".join(f"{key}=#{bytes(rgba).hex()}" for key, rgba in palette.items() if rgba in used),
        "   0123456789ABCDEF",
    ]
    for y in range(SIZE):
        row = pixels[y * SIZE : (y + 1) * SIZE]
        lines.append(f"{y:02} " + "".join(glyph[pixel] for pixel in row))
    return "\n".join(lines)


def preview():
    cell = 122
    sheet = Image.new("RGBA", (cell * 4, cell * 4), "#20252a")
    draw = ImageDraw.Draw(sheet)
    for number in range(1, len(ICONS) + 1):
        col, row = (number - 1) % 4, (number - 1) // 4
        x, y = col * cell, row * cell
        draw.rectangle((x + 5, y + 5, x + 116, y + 116), fill="#343a40")
        draw.rectangle((x + 10, y + 12, x + 89, y + 91), fill="#92969a")
        draw.rectangle((x + 94, y + 12, x + 109, y + 27), fill="#d5d7d8")
        draw.rectangle((x + 94, y + 34, x + 109, y + 49), fill="#292d31")
        with Image.open(HERE / f"{number:02}.png") as icon:
            sheet.alpha_composite(icon.resize((80, 80), Image.Resampling.NEAREST), (x + 10, y + 12))
            sheet.alpha_composite(icon, (x + 94, y + 12))
            sheet.alpha_composite(icon, (x + 94, y + 34))
        draw.text((x + 11, y + 97), f"{number:02}", fill="#e4e7e8")
    sheet.convert("RGB").save(HERE / "preview.png", compress_level=9)


def main():
    if len(ICONS) != 16:
        raise ValueError("Expected 16 icons in question order")
    icons = []
    for number, (name, tokens, layout) in enumerate(ICONS, 1):
        palette = decode_palette(tokens)
        icons.append((number, name, palette, draw_icon(number, palette, layout)))
    for number, _, _, icon in icons:
        icon.save(HERE / f"{number:02}.png", compress_level=9)
    matrices = [readback(*icon) for icon in icons]
    header = f"Round 21 A | Native PNG readback | Pillow {pillow_version}\n\n"
    (HERE / "matrices.txt").write_text(header + "\n\n".join(matrices) + "\n", encoding="utf-8", newline="\n")
    preview()
    print(f"Exported and verified {len(icons)} RGBA PNGs at {SIZE} × {SIZE}")


if __name__ == "__main__":
    main()
