"""Paint the 16 hand-lettered sprites, read them back, and build the contact sheet."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


# One character is one placed pixel. Leading dots locate each row on the
# canvas, and omitted trailing cells are clear. A dash is a fully clear row.
HANDLE = {"w": "493023", "s": "64452d", "t": "93623b", "l": "bc9058"}
SPRITES = (
    # 01: Camel spawn egg
    ({"d": "62432e", "s": "9b6d46", "b": "c69660", "l": "dfb67a",
      "h": "efd092", "m": "ad7541", "p": "835333", "q": "68442e"}, """
-
........bll
......blhhls
.....blhhllbs
....blhhlmmbs
...blhhlmppmbd
...bhllmppqmss
..blhlmpqqmbsd
..blhlmmmbbpsd
..blhllbbbmpsd
..bllbbmbbsssd
..sbllmpmbssd
...sbbbmbssdd
...dsssssddd
.....dddddd
-
"""),
    # 02: Bogged spawn egg
    ({"d": "384234", "s": "676e53", "b": "919580", "l": "afb19a",
      "h": "c5c4ad", "m": "677a4a", "g": "465a32", "v": "859052",
      "r": "93614a", "p": "b18162"}, """
-
........bll
......blhlvs
.....blhlvmgs
....blhlvmggs
...blhprlmgmsd
...blpppbbsssd
..blhrblbbmmgd
..blhllbbvmgsd
..bvmlbbvmgssd
..bmggbblbsssd
..sbmgbbbsssd
...svmbbssgdd
...dssmsgddd
.....dddddd
-
"""),
    # 03: Goat spawn egg
    ({"d": "655a4c", "s": "a1967f", "b": "c4bba2", "l": "ddd3b9",
      "h": "efe4ca", "m": "8b8372", "g": "665e53", "p": "4d463e"}, """
-
........bll
......blhhls
.....blhhlgbs
....blhmlmgbs
...blhhgllpgbd
...bhhlpgbgmsd
..blhllmpmglsd
..blhlbblllmsd
..bllmhllbbgsd
..bllmgllbmssd
..sbbmmblbssd
...sbbbbgssdd
...dsssssddd
.....dddddd
-
"""),
    # 04: Copper hoe
    ({**HANDLE, "o": "693729", "c": "a95539", "b": "cc744d",
      "h": "e59061", "r": "f2ac7a"}, """
-
-
.........cbbb
........bhrrhb
........bhbbhbo
........cbocbbo
.......tco...co
......ltw....o
.....lts
....lts
...lts
..lts
.lts
.tsw
.sw
-
"""),
    # 05: Wooden axe
    ({**HANDLE, "e": "543922", "c": "79502d", "b": "9e6d3d",
      "h": "be8e54", "r": "d4a86a"}, """
-
...........chb
..........bhrbe
.........bhrrbe
........bhrhbce
.......bhbbhbce
.......cbhbbce
......ltccce
.....ltsce
....lts
...lts
..lts
.lts
.tsw
.sw
-
"""),
    # 06: Stone sword
    ({**HANDLE, "d": "414345", "c": "696b6b", "b": "888b87",
      "h": "a6aaa2", "r": "bcc0b6"}, """
-
............hbd
...........hrbd
..........hrbcd
.........hrbcd
........hhbcd
.......hhbcd
......hhbcd
....b.hhcd
....hbdcd
.....cbc
....ltsbd
...lts.bd
..lts
..sw
-
"""),
    # 07: Iron horse armor
    ({"d": "39424b", "s": "59636b", "b": "839198", "l": "aab8ba",
      "h": "d4dcda", "w": "514039", "t": "78614e", "p": "ae9679"}, """
-
-
......bs
.....bhls
....bhllbd
...bhlslbl...s
..lhldslblhllbs
.bhllbslhlbllbsd
.sbllsdlhbwbbsd
..sddd.blbtsbd
.......blbpsbd
......dlbtdbbd
......sbsw.dsd
.......dd..wd
-
-
"""),
    # 08: Birch hanging sign
    ({"d": "67553b", "s": "a68b5f", "b": "c6ac77", "l": "e2ca95",
      "h": "f0dbab", "k": "4c5051", "m": "797f7a", "p": "aeb2a4"}, """
-
-
....mk....mk
....pmk...pmk
.....pk....pk
.....mk....mk
.....kd....kd
..bhlhlhhhhlbs
..hllllllbllbd
..lbbllllllbsd
..lhllllllblbd
..blbblllbllbd
..blbbbbbbbbsd
...sdddddddds
-
-
"""),
    # 09: Crimson door
    ({"d": "401e2c", "s": "592538", "b": "713045", "l": "8e3c4e",
      "h": "a04959", "p": "b46364", "k": "c18a76"}, """
-
....lhlhlls
....hllbllsd
....hl.b.lsd
....hl.b.lsd
....hl.b.lsd
....hllbllsd
....hlbsblsd
....hlbsblkd
....hlbslpsd
....hlbsblsd
....hlbsblsd
....hlbsblsd
....blbslbsd
.....sdsdsd
-
"""),
    # 10: Rose bush
    ({"d": "2d3f24", "s": "385533", "b": "527340", "l": "769549",
      "t": "756343", "w": "574831", "r": "922c39", "c": "bb3946",
      "h": "e45c5e", "p": "6a2733"}, """
-
.......chr
......chhcr
.....chcrcp
......crrps.l
....l.tbl..chr
...lbblb..chhcr
..lb.btsl.hcrcp
..chrlbl..crrps
.chhcrtd.llbs
.hcrcpstlbbs
..rrpsbtsd
....lbltt
.....s.tw
......ww
-
"""),
    # 11: Withered bush
    ({"d": "594736", "s": "786047", "b": "967e5c", "h": "b09a74"}, """
-
-
-
..........h
...h......b
....b..h.s...h
....s..bs...b
.....b.sb..hs
..h..sb.s.b
...b..s.s..sb
....bb.s.ssb
.....sbssd
......bs.s
.......sd
.......d
-
"""),
    # 12: Tube coral fan
    ({"d": "203f7c", "s": "2d56a2", "b": "3b71cb", "l": "5296e6",
      "h": "73b9f2", "p": "2a619f"}, """
-
-
-
..h........h
.hpl...h..hpl
.lbs..hpl.lbs.h
..lbs.lbs.ls.hpl
...lbs.ls.ls.lbs
.hl..lslslbs.ls
.lbs..blbsblbs
...blblblbsds
.....blbsbd
......lbssd
......sdd
-
-
"""),
    # 13: Pink candle
    ({"d": "773c54", "s": "a74c6d", "b": "cc6685", "l": "e187a2",
      "h": "f6b4c5", "w": "4a3b40", "t": "807075"}, """
-
-
........t
.......tw
......hhwll
.....hhhllb
.....hhllbd
.....hlhbsd
.....hlhbsd
.....llbbsd
.....llbbsd
.....llbbsd
.....lbbsbd
.....sbbsdd
......sdd
-
"""),
    # 14: Cyan harness
    ({"w": "413331", "s": "604638", "b": "8a6144", "h": "ad8053",
      "d": "19484c", "c": "256469", "t": "348a8d", "l": "59b0aa",
      "m": "b68d56", "p": "d2af72"}, """
-
-
....hb.....hb
...hbbwsbbhbbws
..hbttltlhhbbsw
..httllttbbbsww
..sltthhbhsddsw
...ccthbbsdw.w
...d.tpbw.dm.w
...d.tpww.ds.s
...cs.mw..ms.w
....cbws..bsw
.....dc....w
-
-
-
"""),
    # 15: Buried Ancient City map
    ({"d": "6a4b34", "s": "a27e52", "b": "d3b480", "l": "e5ca95",
      "h": "f2dda9", "g": "374951", "c": "4a6265", "t": "6c8780",
      "p": "b8996c"}, """
-
-
..lhh...lhhhb
..lhhhllhhhlbd
..lhlltttlhlld
..lhltgggllbd
..lhltglgllbd
.blhhtglgllbd
.blhltgcgplbd
.blhlltcclldd
.blhllpclllbs
.blhllpppllbbld
.slllb..bllblsd
..ddd....ddddd
-
-
"""),
    # 16: Brown dye
    ({"d": "483027", "s": "674332", "b": "835439", "l": "a16b46",
      "h": "ba8658", "p": "9a6040"}, """
-
-
-
-
-
.......lhb
......lhhlbs
....blhlblpbs
...blhlbhllbs
...bllhllpbssd
..blblbbpsbsdd
..sbbllbpbdsd
...ssbbbssdd
.....ssddd
-
-
"""),
)


def paint(palette, drawing):
    colors = {mark: ImageColor.getcolor(f"#{rgb}", "RGBA") for mark, rgb in palette.items()}
    colors["."] = (0, 0, 0, 0)
    rows = drawing.strip().splitlines()
    if len(rows) != 16 or any(len(row) > 16 for row in rows):
        raise ValueError(f"Drawing does not fit the 16×16 grid: {rows}")
    rows = [row.replace("-", ".").ljust(16, ".") for row in rows]
    sprite = Image.new("RGBA", (16, 16))
    sprite.putdata([colors[mark] for row in rows for mark in row])
    return sprite, rows, colors


def write_readback(path, palette, rows, colors, report):
    with Image.open(path) as exported:
        if (exported.format, exported.size, exported.mode, exported.n_frames) != (
            "PNG", (16, 16), "RGBA", 1
        ):
            raise ValueError(f"Invalid PNG format: {path.name}")
        if exported.getbbox() is None:
            raise ValueError(f"Empty sprite: {path.name}")
        pixels = exported.load()
        marks = {rgba: mark for mark, rgba in colors.items()}
        readback = ["".join(marks[pixels[x, y]] for x in range(16)) for y in range(16)]
        if readback != rows:
            raise ValueError(f"Pixel round trip differs: {path.name}")
        report.extend([
            f"{path.name} | SHA256 {sha256(path.read_bytes()).hexdigest()}",
            f"PNG RGBA 16x16, 1 frame, bbox (left, top, right exclusive, bottom exclusive) {exported.getbbox()}",
            "Palette (.=00000000): " + " ".join(f"{mark}={rgb.upper()}FF" for mark, rgb in palette.items()),
            "       exact RGBA        silhouette       value band",
            "   0123456789ABCDEF  0123456789ABCDEF  0123456789ABCDEF",
        ])
        bands = ".12345678"
        values = {".": "."}
        for mark, (r, g, b, alpha) in colors.items():
            if alpha:
                values[mark] = bands[1 + ((2126 * r + 7152 * g + 722 * b) // 320000)]
        for y, row in enumerate(readback):
            silhouette = "".join("." if mark == "." else "#" for mark in row)
            value_band = "".join(values[mark] for mark in row)
            report.append(f"{y:X}  {row}  {silhouette}  {value_band}")
        report.append("")


def main():
    out = Path(__file__).resolve().parent
    report = ["Round 28 A | exported PNG readback", "Value bands: 1 = darkest, 8 = lightest.", ""]
    preview = Image.new("RGB", (480, 512), "#92918c")
    labels = ImageDraw.Draw(preview)
    for number, (palette, drawing) in enumerate(SPRITES, 1):
        sprite, rows, colors = paint(palette, drawing)
        path = out / f"{number:02}.png"
        sprite.save(path)
        write_readback(path, palette, rows, colors, report)
        y, x = divmod(number - 1, 4)
        tile = sprite.resize((96, 96), resample=Image.Resampling.NEAREST)
        preview.paste(tile, (120 * x + 12, 128 * y + 8), tile)
        labels.text((120 * x + 60, 128 * y + 113), f"{number:02}", fill="#30302f", anchor="mt")
    (out / "matrix.txt").write_text("\n".join(report) + "\n", encoding="utf-8", newline="\n")
    preview.save(out / "preview.png")


if __name__ == "__main__":
    main()
