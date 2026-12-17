"""Rebuild the sixteen hand-placed sprites and the text readback with Pillow."""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw


# One character corresponds to one hand-placed pixel. Trailing space is
# transparent and is implicit in the drawings. Color keys are local to a sprite.
SPRITES = [
    (
        "狼刷怪蛋",
        "A:443939 B:655957 C:8B817D D:B5ACAA E:D5CFCC F:EDE7DF "
        "G:A1897E H:30272B I:544A4A J:C4B9AF K:795D57",
        """
        .......A...A
        ......ABDBABEB
        .....ABDKCCDCB
        ....ABEDDDDEDCB
        ....AEEDDDDEDCB
        ...AEJFHDDFHDCB
        ...AEJJIDDDIDCB
        ..AEFFJJDDCCCB.
        .AFFFFEJJDDCBA.
        .AHHHEEJJDDCBA.
        ..AIIJJJJDCBA..
        ..ABGIKGCCCBA..
        ...ABGGCCCBA...
        ....ABBCCBA....
        ......AAAA.....
        """,
    ),
    (
        "末影人刷怪蛋",
        "A:17121C B:231A2B C:30233A D:3D2B49 "
        "F:8852A5 G:B675E9 H:EBB8FD J:291B37",
        """
        .......AAAAA
        ......ADDCCBA
        .....ADDCCCBBA
        ....ADDDCCCCBAA
        ....ADCCCCCCBBA
        ...ADCBJJJJJBBA
        ...ADFFCJFFCBBA
        ..ACGHGCJGHGBA.
        ..ACBBJJJBBBBA.
        ..ACDBBBBBBBA..
        ..ACCBBCBBBBA..
        ..ABCCBCBBBA...
        ...ABCCBBBA....
        ....ABBBAA.....
        ......AAA......
        """,
    ),
    (
        "铜镐",
        "a:432C23 b:62402C c:95623F d:B37D4F e:C4915E "
        "A:532821 B:823B2B C:AB5338 D:D07550 E:E38D61 F:F9B88B G:FAD0A3",
        """
        ......AAAAA
        ....AACFFEEAA
        ...ACGFEEDDECA
        ..ACFECCCDDDCCA
        ..ABCA...CDDDDBA
        ...AA...aCCDDCBA
        .......aeda.CCBA
        ......aedaa..DBA
        .....aedaa...CBA
        ....adcaa.....AA
        ...adcaa
        ..adbaa
        .adbaa
        acbaa
        abaa
        .aa
        """,
    ),
    (
        "铁锄",
        "a:3D2A21 b:63402B c:905D38 d:B07748 e:CB965D "
        "A:343439 B:53555F C:777C87 D:A4A9AF E:C7CCD0 F:F1F0EA G:D6DBDC",
        """
        .........AAAAA
        ........AFGGDEAA
        .......AFGEDDCBA
        .......AEDCDDCBA
        .......AAB.CECBA
        .......aed.ADEBA
        ......aedaa.BECC
        .....aedaa..ACBA
        ....adcaa...AAAA
        ...adcaa
        ..adcaa
        .adcaa
        .acbaa
        acbaa
        abaa
        .aa
        """,
    ),
    (
        "钻石马铠",
        "A:133D48 B:185761 C:23838E D:30ACB8 E:57D2D2 F:A2F3E4 G:C9FFF0 "
        "a:464053 b:705268 c:A17579 d:352C3D",
        """
        ....A..A
        ...BE..FA
        ...BFFGEB
        ..BFGDECA
        .BEFDCECA
        AEFBCDBCA...AAA
        ADDCCDBCEAABFECA
        ABBBCDEEFEEFECCA
        .AA.CDFGCDEECCCA
        ....BDEEDDEDCDBA
        .....BCCCCCCDCA
        .....cdABBCDCA
        .....bd..ACBA
        .....ad...AA
        ......d
        .
        """,
    ),
    (
        "云杉木告示牌",
        "A:422C20 B:5B3C28 C:744C32 D:906241 E:A87449 F:BC8A55 G:C79965",
        """
        .
        .AAAAAAAAAAAAAA
        AFGGGFFFGGGFFEDA
        AFEEFEEEEFEEEDCA
        AFEEDDDFEEDDDECA
        AFEDEEEEDFEEECCA
        AECDDCDDDEDDDCCA
        AEDEEDEEDDDEECCA
        ABCCCCCCCBCCCCBA
        .AAAAAAAAAAAAAA
        ......AFDCA
        ......AECCA
        ......AECCA
        ......ADCCA
        ......ADCCA
        ......ABBA
        """,
    ),
    (
        "橡木门",
        "A:58391F B:79512B C:9A6A37 D:BB8848 E:D3A35E F:E5BB78 G:F0CA8C H:E8D3A2",
        """
        ...AAAAAAAAAA
        ..AGGFFGFFEDCA
        ..AFEDDDDEDDCA
        ..AFE..D..EDBA
        ..AEF..D..EDBA
        ..AEF..C..EDBA
        ..AFEDDDEDDDCA
        ..AFDDDDEEDDCA
        ..AFCHHDECDDCA
        ..AFCBCDECDDCA
        ..AFCEDDEEEDCA
        ..AFCEDDEDEDCA
        ..AECEDDEDEDCA
        ..AECDDDDDCDCA
        ..ADDDDDCDDCCA
        ...AAAAAAAAAA
        """,
    ),
    (
        "管珊瑚",
        "A:172F67 B:21478D C:265CAB D:3179C6 E:3897DA F:50B4EC G:79D6F6 H:1C3869",
        """
        ..........FE
        ....DE..EGAHD
        ...FHAE.EFFEB
        ...FFDC..EECB
        ...EDCB..DFCB
        ...EDCB..DECB
        .EF.ACB..DEC.DF
        FHAE.DCB.DEC.HAB
        EFDDBDCBDEE.EFDC
        .EFCBDECDEE.EECB
        .DECDDEEDD.DEDC
        ..DEDCEEDCDEDC
        ..DDEECDDEEDC
        ...DCEEEEEDCB
        ....CCDDCBCB
        ......BBB
        """,
    ),
    (
        "失活的角珊瑚",
        "A:4D4641 B:625951 C:766C62 D:908379 E:AC9E91 F:C1B6A5 G:D0C6B6",
        """
        .........F
        ...E....GEB
        ...FE...FEB..E
        ....ED..FDC.FD
        .F...ED.FDCEEC
        .ED..EDCFDDEDC
        ..EC..EDEDEDC
        ..EEC..EDED..F
        ...EDC.EDED.FE
        .FE.ECCEDDEEDC
        ..ED.EEDDEECC
        ..DEEDDEDDDC
        ...CCEDDCDD...ED
        .....BDCEDDEEDC
        ...EDDDCDECCCB
        ....CCBACCBBA
        """,
    ),
    (
        "金合欢树苗",
        "A:344921 B:405C2B C:537432 D:6C893A E:8B9D4A F:A1AB58 "
        "a:47312A b:624536 c:82543A d:A77A4D e:C39356",
        """
        .........DDF
        .......EEDDEC
        ..DDE.CDEECDDC
        .EFEDDDEDCBBCBB
        .DBCCACDEDC..BC
        ..C..acBCCD
        .....adc..EEC
        ...D..adccDDB
        ..DEEC.cdeDC
        .DEDCBcae
        ..DBBaccd
        ...C..ace
        ......adc
        ......adc
        .....adca
        .....aba
        """,
    ),
    (
        "红色挽具",
        "A:53202B B:852934 C:B73942 D:D44A45 E:E96B54 F:F28866 "
        "a:3E2B24 b:5E3A2C c:8B5840 d:AA714D e:D29E5C f:F1C781",
        """
        .
        ...aabb....aa
        ..abccba..abca
        ..aAAEEAAAEDCA
        .aAFFFFEEEDCCBA
        .aEEEDDDfeDBBCA
        aABCCCDDdcDBBCAA
        .aABBCCCccCBBBBA
        .aabBBBBccBBBBa
        ..abaaa.dcaaab
        ..abc...dc..ab
        ...ac..dffc.ab
        ...ac..cbacaba
        ....abbc..baa
        .....aaa
        .
        """,
    ),
    (
        "紫色坐垫",
        "A:392346 B:533063 C:704080 D:8E50A0 E:A662B7 F:BC7AC8 G:D295D6 H:603275",
        """
        .
        .
        ......AABBB
        .....BEFEEEEB
        ....BFGGFEFEDB
        ...BFGFFEEEFEDB
        ..BEFFEEEDDEFEA
        .BEFFFEEDEEDEDA
        BEFFEEEEEEDDECBA
        BDFEEEEEDDEEDCBA
        ACDDDEDDDEECECBA
        .ABCDDDCCCCDDBA
        ..ABBCDCDCCBA
        ....ABBBHHA
        ......AAA
        .
        """,
    ),
    (
        "绿色染色玻璃板",
        "A:28622BA4 B:397C34BE C:6DAE4DB8 D:9BD179AA E:508E435E "
        "F:6CA85B72 G:7CBC6C8A H:306C37AB",
        """
        .
        ...CCDCCCCCA
        ...CDEEEEEEBA
        ...CGGEEEEEBA
        ...CFEGEEEEBA
        ...CEGEEEEEBA
        ...CFEEEEEEBA
        ...CEEEEEEEBA
        ...CEEEEEEEBA
        ...CEEEEEEEBA
        ...CEEEEFEFBA
        ...CEEEFEFEBA
        ...BEEEEEEEBA
        ...BBBBBBBBHA
        ....AAAAAAAAA
        .
        """,
    ),
    (
        "雪原村庄地图",
        "A:61442E B:89603D C:BA905C D:DFC18A E:F0D8A4 F:FAE7B8 "
        "a:92ACB8 b:B7CFD2 c:D5E3D9 d:F0F1DF p:AB9477 q:C7B191 "
        "r:75524D s:A77561 t:76553C u:566D75",
        """
        ....AAAAAAAA
        ...AFFEEEEDDAA
        ..AFdbcddddcCEA
        ..AEbcddcddcDEA
        ..AEcdddcccdDEA
        ..AEtrtddpddDEA
        ..AEbsuccpqcdEA
        ..AEcqddpqccDEA
        ..ADcqqqpptcDEA
        ..ADcccqpddtDAA
        ..ADcdpqctrtDA
        ..ADdpdbbdstDA
        .ADDEDEEEEDDDCA
        .AFEEFFEEEDCECA
        .ABCCCCCCCCBBA
        ..AAAAAAAAAAA
        """,
    ),
    (
        "氧化铜栏杆",
        "A:214537 B:2A624F C:388069 D:4A9E83 E:62B596 F:83CEAA G:4C8D73",
        """
        .
        .
        .
        .FD..FD..ED..EC
        .EC..EC..EC..DB
        .FEFEDEFDGEEDDEC
        ACDCDCCDCBCDCCBA
        .DC..DC..DC..DB
        .DC..DB..DC..CB
        .EC..DC..DC..DB
        .DEFDDEFDDDDDDDC
        ABDCDCCDCCCDCBBA
        .DC..DC..DC..DB
        .CA..CA..CA..CA
        .
        .
        """,
    ),
    (
        "灵魂火把",
        "A:185262 B:1A8293 C:19A6BB D:3CCED8 E:78E7E7 F:B7F5E9 "
        "a:462F27 b:623C2C c:90583B d:BC8050 e:CE9B60 x:283F3E y:3A5750 z:56776A",
        """
        ...........B
        ...........CB
        ..........CDB
        .........BDECB
        .........CFECD
        ........BDEFECA
        ........BDEEDCA
        ........ACDDBA
        ........xzDDy
        .......xzyxx
        ......aeyxx
        .....adeaa
        ....adcaa
        ...adcaa
        ..abcaa
        ...aa
        """,
    ),
]


def decode_colors(spec):
    colors = {".": (0, 0, 0, 0)}
    for pair in spec.split():
        key, hex_code = pair.split(":")
        colors[key] = tuple(bytes.fromhex(hex_code if len(hex_code) == 8 else hex_code + "FF"))
    return colors


def draw(index, name, color_spec, pixel_rows, destination):
    palette = decode_colors(color_spec)
    rows = pixel_rows.split()
    if len(rows) > 16 or any(len(row) > 16 for row in rows):
        raise ValueError(f"{index:02d} {name}: invalid drawing dimensions {list(map(len, rows))}")
    rows = [row.ljust(16, ".") for row in rows] + ["." * 16] * (16 - len(rows))
    pixels = [palette[key] for row in rows for key in row]
    sprite = Image.new("RGBA", (16, 16))
    sprite.putdata(pixels)
    path = destination / f"{index:02d}.png"
    sprite.save(path)

    # Decode the saved file so the text reflects delivered PNG bytes.
    with Image.open(path) as saved:
        assert (saved.format, saved.mode, saved.size, saved.n_frames) == ("PNG", "RGBA", (16, 16), 1)
        readback = list(saved.getdata())
        assert readback == pixels and saved.getbbox()
        bbox = saved.getbbox()
    keys = {value: key for key, value in palette.items()}
    count = sum(pixel[3] > 0 for pixel in readback)
    alpha = ", ".join(map(str, sorted({pixel[3] for pixel in readback})))
    sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
    matrix = ["".join(keys[pixel] for pixel in readback[i : i + 16]) for i in range(0, 256, 16)]
    legend = " ".join(f"{key}=#{bytes(value).hex().upper()}" for key, value in palette.items() if value in readback)
    report = [
        f"## {index:02d} {name}",
        f"PNG RGBA 16x16 1 frame | Visible: {count}/256 | BBox: {bbox} | Alpha: {alpha}",
        f"SHA256: {sha256}",
        legend,
        "    0123456789ABCDEF",
        *(f"{line_no:02X}  {line}" for line_no, line in enumerate(matrix)),
    ]
    return sprite, "\n".join(report)


def make_preview(sprites, destination):
    cell, scale = 120, 6
    for name, background, label_color in [
        ("preview-light.png", "#d8d3c9", "#342f2a"),
        ("preview-dark.png", "#292831", "#c5c4ce"),
    ]:
        sheet = Image.new("RGBA", (cell * 4, cell * 4), background)
        canvas = ImageDraw.Draw(sheet)
        for i, sprite in enumerate(sprites):
            x, y = i % 4 * cell, i // 4 * cell
            sheet.alpha_composite(sprite.resize((16 * scale, 16 * scale), Image.Resampling.NEAREST), (x + 12, y + 4))
            canvas.text((x + 60, y + 102), f"{i + 1:02d}", fill=label_color, anchor="mt")
        sheet.save(destination / name)


def main():
    destination = Path(__file__).resolve().parent
    input_hashes = {
        "brief.md": "1135846cd44c6b00e87ede1e32478f19ec1fcf783410c4296c4239956e666963",
        "artist-guide.md": "decf6be6422c16bdcfea406d31ed9176be9c03ea307a5e7f7068153f685cf1c3",
    }
    for filename, expected in input_hashes.items():
        actual = hashlib.sha256((destination.parent / filename).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"{filename}: SHA256 mismatch ({actual})")

    sprites, reports = [], []
    for index, entry in enumerate(SPRITES, start=1):
        sprite, report = draw(index, *entry, destination)
        sprites.append(sprite)
        reports.append(report)
    make_preview(sprites, destination)
    (destination / "matrices.txt").write_text(
        "# 第 29 轮 A 组 PNG 像素回读\n"
        "坐标从左上角 (0,0) 起，行列索引用十六进制。BBox 的右、下坐标为开界。颜色为 #RRGGBBAA。\n\n"
        + "\n\n".join(reports)
        + "\n",
        encoding="utf-8",
    )
    print(f"Exported and verified {len(sprites)} sprites.")


if __name__ == "__main__":
    main()
