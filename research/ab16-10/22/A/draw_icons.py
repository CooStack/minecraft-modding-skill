"""Rebuild the round-22 A sprites with Pillow. Use --verify to check existing outputs."""

import argparse
from collections import Counter
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from PIL import Image


SIZE = 16
OUT = Path(__file__).resolve().parent

# Every glyph is one hand-placed pixel. Missing trailing dots are transparent.
# Color entries run in glyph order; the optional last byte is alpha.
ICONS = (
    ("屏障", "781125 B9182E EE2637 FC4E4B FF7771", """
     abbbba
   abdeeeedba
  abccddccdcba
 abcbbba...ccca
 bccbcba....ccba
 accabcba....cca
 acca.bcba...cca
 acca..bcba..cca
 acca...bcba.cca
 acca....bcbaaca
 acca.....bcbcca
 abca......bbcca
  abcc.....accba
  .abcccccccba
   .aabbbbbaa
................
"""),
    ("结构空位", "90213EA8 C83353 E54D65 FF7C81 F3527280 BB345756", """
................
.......dd
.....dc..cc
...dc......cc
..d..........b
..acd..ff..cbb
..a..cd..cb..b
..a....dd....b
..a.e..cb..e.b
..a..e.cb.e..b
..ab...cb...bb
....ab.cb.bb
......acbb
.......aa
................
................
"""),
    ("知识之书", "182B22 274A31 3B6943 538454 72A368 9E8563 D4BE95 E9DBB2 3F6042 B6873D E5B95B", """
........ddd
......ddedda
....ddeedcba
..ddeedcccbaa
.deedccdccbaia
.ddccckkcbaiia
.dcccjkccbaiba
.bcckjckbaigfa
.bcckjkbahhfa
.bcccjbahhga
.bcccbahhga
.bcbbaehga
.bbaahhga
..fhhgfa
...affa
................
"""),
    ("炼药锅", "171A1E 252A30 343B42 475058 626E73 859194 101215", """
................
....eeeeeed
..effeeeeeeda
.efcgggggggcda
 efegggggggggca
 effeeddcbbbcca
 adeddedddddcba
 accddddccccbba
 .acdddccccbba
 .accdcbbcbbba
 .acccbbbbbbba
 .aacccbbbbbaa
 ..acbaaaaabba
 ..acaa....aba
 ..aba.....aba
................
"""),
    ("火药", "242427 353436 494849 5B5A5B 717072 888487", """
................
..............c
.........bd
....b....de
.......dc.bcd
..c...bedc.bc
..d.bccddcbb
...bdedcbbdeba
.bcdfeccbddccb.c
.bcdcedbdecdbb
.bdeccbccdbedba
..bccccbbcddcba
..abcccbcbbaba
....abbaab
............b
................
"""),
    ("金蒲公英", "71521F 9E5C1F D68C24 F3B62E F9D34E FFF195 263C22 3C5A29 586F32 819140", """
................
.........dd
.......d.eef.d
.......cfffeed
......effeeedc
......cdedeeb
.......bcdca
........ih
........ih..g
........ih.ig
....h...ihijg
....ij..jijh
.....hj.ihh
......ihig
.......jhg
.......hg
"""),
    ("向日葵", "5A341E 814621 A36428 CE8827 ECB23B F8CF55 FFE68A 263E23 39602C 5B8736 80A948", """
........fg
.....ef.fge..f
.....fgffeefgef
...ffffcbaefeef
...gefcbbabaaeff
....efcbcbbaadf
...fgecbbbaadee
...fgefaaaadcfd
....efedddeee
.....effedeef
..j..iedjef
..ik.jih..i
...jkjijikjh
....ijjkjiih
.....ikh
....jih
"""),
    ("落叶堆", "52321D 774323 95552C B86B31 CB853B DD9D50 83582E A19457", """
................
................
................
................
................
................
......cdd....g
.....bdbda..gdg
..hg.bdcea.dfdb
..gecgba..edccb
.ghec.ccececa
.bgccbccfade.b
..ab.bdeacdefcb
......bda.cdbb
......a....a
................
"""),
    ("海草", "163C28 245037 30664A 407D56 58965B 75A96C", """
................
...de......e
..ed......ed
..dc..d..edc
..dd..ed.eca.e
...dc.decda.edd
...dc.cedca.dca
.e..dc.cdb.cdba
.ed.cd.bec.dba
..dc.cdbdcdb
..cd.bdcecba
...db.ccccba
...cd.cdcb
....dccdbba
.....cdcba
......bbaa
"""),
    ("光灵箭", "784F22 B47929 D49C33 EAB645 F4CF63 FFE58E FAF2CB A9926B D3BD9B 7A766A BDBA9B EAE3C6", """
..............ea
...........effea
..........efgeda
...........fgdaa
..........cedba
.........chd.ba
........chi..a
.......chib
......chib
.....chib
..klcihb
..lcihbl
.lcibhll
.lbbll
.jkkl
................
"""),
    ("瓶子草荚果", "3B2B28 5C3B2D 7C4A38 9E6045 BB7652 D39063 333E37 4F6252 708166", """
................
............g
.........g.hh
.......behig
......deffcb
.....ceefecba
....cefddccba
...cdeeddcba
...cdebdcbaa
..cdebdccbaa
..cdebcbbbba
..bcdcdcbba
..abcdcbba
...abbbba
....aaaa
................
"""),
    ("火把花种子", "533721 795028 9C6634 B48243 DAA550 E9BC64 8B7846", """
................
................
.........dcc
........cefdb
.......cefda
.......cdaaa
.......aa
....ccb.....dc
...cegdb...efdb
...efdcba..cfca
...cdba....cba
...aa...gb
.......deda
......cedba
......aba
................
"""),
    ("硫磺立方体桶", "33383A 495558 6B7975 929D96 B9C4AF E3E7CA 397D73 56A190 79C0AA 716D29 999635 BAB545 D7CC56 F2E478 F9EEA1 50521E", """
................
......nnno
.....nomomn
....omnmmllk
....nmlmmllk
.fffnmpmpllked
 eedfmlkllkkhdaa
 efdidhgghhiheda
 .efdfffeeddcba
 .eeddcccccccba
 .defedcccbbba
 ..efedcdbbba
 ..defdcdbbba
 ...decdbbba
 ....bccbaa
................
"""),
    ("铁栏杆", "363C40 4B5156 61696D 78848A 929C9F ACB7B9 C6CCCC", """
.gdb..gdb..gdb
.feb..fdb..edb
.fdb..edb..edb
.geccdgeccdfecc
.fedddfedcdfedc
.feb..fdb..edb
.feb..edb..edb
.fec..fdb..edb
.feb..feb..edc
.feb..feb..edb
.geb..feb..edb
.gedcegedcdfecc
.edbbdedcbbdcbc
.edb..edb..edb
.edb..edb..edb
.dca..dca..dca
"""),
    ("灵魂营火", "246C82 278EAD 3BAAC8 61CBE0 92E3EC C3F3F5 30211E 48302A 684637 8C5E43 AE7C53 C99B64", """
................
.........a
.........ba
........cba
....ba..ccba
.....badcdba
.....ccdedba.b
....bcdeedcb.cb
....ccdefedccba
...bcdeffedcdba
..iiachdeedcajh
..jkijccedcijjjh
.jlkihhiijjihjk
..khhigihighjljh
...ggijjijjjjh
......khhhhg
"""),
    ("下界合金鹦鹉螺铠甲", "1D1921 2D2733 403844 504653 635761 786B74 847474 4A3939 705551 9B795F", """
................
.......ccb
.....cdeefdcba
....defgdcddcba
...deeddbbcdcba
..dfedc..bbcdcba
.deedc....bddcba
.decbb....bddba
.dcccb...bcbbaaa
.befdcb..bddcba
.bedcddbbbddccba
.bcdfehcccbbba
..bccjhdeecba
...bjijcccba
...bhibaaba
...aaa
"""),
)


def make_sprite(palette, drawing):
    colors = {".": (0, 0, 0, 0)}
    for index, code in enumerate(palette.split()):
        colors[chr(ord("a") + index)] = tuple(bytes.fromhex(code.ljust(8, "F")))
    # Strip only newlines so blank rows still count and leading spaces remain pixels.
    rows = drawing.strip("\n").splitlines()
    if len(rows) != SIZE or any(len(row) > SIZE for row in rows):
        raise ValueError("Drawing requires sixteen rows of at most sixteen pixels each")
    pixels = [colors[glyph] for row in rows for glyph in row.replace(" ", ".").ljust(SIZE, ".")]
    image = Image.new("RGBA", (SIZE, SIZE))
    image.putdata(pixels)
    return image, colors


def readback(path, expected, colors):
    png = path.read_bytes()
    with Image.open(BytesIO(png)) as image:
        assert image.format == "PNG" and image.mode == "RGBA"
        assert image.size == (SIZE, SIZE) and image.n_frames == 1
        image.verify()
    with Image.open(BytesIO(png)) as image:
        pixels = [image.getpixel((x, y)) for y in range(SIZE) for x in range(SIZE)]
        assert image.tobytes() == expected.tobytes(), f"Sprite mismatch in {path.name}"
        bbox = image.getbbox()
        assert bbox is not None, f"Empty sprite: {path.name}"
    counts = Counter(alpha for _, _, _, alpha in pixels)
    inverse = {value: glyph for glyph, value in colors.items()}
    legend = " ".join(f"{glyph}=#{bytes(value).hex().upper()}" for glyph, value in colors.items() if value in pixels)
    glyphs = "".join(inverse[pixel] for pixel in pixels)
    metrics = (
        f"边界 (左, 上, 右开, 下开) {bbox} | "
        f"全透明 {counts[0]} · 半透明 {256 - counts[0] - counts[255]} · 不透明 {counts[255]}"
    )
    rows = "\n".join(f"{y:02d} {glyphs[y * SIZE:(y + 1) * SIZE]}" for y in range(SIZE))
    return f"{metrics}\nSHA256 {sha256(png).hexdigest()}\n{legend}\n   0123456789ABCDEF\n{rows}\n"


def make_preview(images):
    scale = 6
    span = SIZE * scale
    padding = 10
    tile = span + padding * 2
    sheet = Image.new("RGBA", (4 * tile, 4 * tile), (42, 42, 44, 255))
    for index, sprite in enumerate(images):
        x, y = (index % 4) * tile + padding, (index // 4) * tile + padding
        # Same two-tone background for every item. The icons retain hard pixel edges.
        cell = Image.new("RGBA", (SIZE, SIZE))
        cell.putdata([
            (149, 147, 142, 255) if (col // 4 + row // 4) % 2 else (183, 180, 174, 255)
            for row in range(SIZE) for col in range(SIZE)
        ])
        cell.alpha_composite(sprite)
        sheet.alpha_composite(cell.resize((span, span), Image.Resampling.NEAREST), (x, y))
    return sheet.convert("RGB")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Read and check the files without writing them")
    args = parser.parse_args()
    report = ["第 22 轮 A 组 | 16×16 RGBA PNG 回读矩阵\n横轴十六进制，纵轴十进制，色值顺序 RGBA。\n"]
    images = []
    for index, (name, palette, drawing) in enumerate(ICONS, start=1):
        try:
            image, colors = make_sprite(palette, drawing)
        except (ValueError, KeyError) as error:
            raise ValueError(f"{index:02d} {name}: {error}") from error
        path = OUT / f"{index:02d}.png"
        if not args.verify:
            image.save(path)
        report.append(f"[{index:02d}] {name}\n{readback(path, image, colors)}")
        images.append(image)
    matrix = OUT / "readback.txt"
    matrix_text = "\n".join(report)
    if args.verify:
        assert matrix.read_text(encoding="utf-8") == matrix_text, "Readback report mismatch"
    else:
        matrix.write_text(matrix_text, encoding="utf-8", newline="\n")
        make_preview(images).save(OUT / "review-preview.png")
    print(f"{len(images)} PNG files and RGBA matrices verified")


if __name__ == "__main__":
    main()
