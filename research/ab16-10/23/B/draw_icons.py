"""Round 23 B. Hand-placed pixels, with no image inputs. Run with Python and Pillow."""

import argparse
from collections import Counter
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
ICON_SIZE = 16
ART = []


def icon(name, colors, rows):
    """Record a local color key and a 16-row sprite. Trailing dots are optional."""
    palette = {".": (0, 0, 0, 0)}
    for key, value in (entry.split("=") for entry in colors.split()):
        rgb = bytes.fromhex(value)
        if key in palette or len(key) != 1 or len(rgb) not in (3, 4):
            raise ValueError((name, key, value))
        palette[key] = tuple(rgb) if len(rgb) == 4 else (*rgb, 255)
    matrix = rows.strip().splitlines()
    if len(matrix) != ICON_SIZE or any(len(row) > ICON_SIZE for row in matrix):
        raise ValueError((name, len(matrix), [(y, len(row)) for y, row in enumerate(matrix) if len(row) > ICON_SIZE]))
    matrix = [row.ljust(ICON_SIZE, ".") for row in matrix]
    if len(set(palette.values())) != len(palette):
        raise ValueError(f"Duplicate RGBA values in {name}")
    ART.append((name, palette, matrix))


BUCKET = "o=323344 d=50576c s=7c879a m=9daabd l=c6d3da h=e5eeeb w=37639f v=4b86c2 b=76b8d6"

icon("河豚桶", BUCKET + " k=89582d a=c38d3b y=e4b354 c=f5dc83 p=fff0b4 e=362938", """
.
........a
......kayy.k
..ooo.acyycak
.odhhdycyepckoo
.ohbmwkycppyklo
.odvvbckkayyhdo
..ohhblbbahhmo
..olhmhhhhlsdo
..omhllmlsmsdo
...olhmmsmsdo
...oslmmsdsdo
....osmsdsdo
.....oddddo
......oooo
.
""")

icon("热带鱼桶", BUCKET + " k=813a37 a=ba493c f=e2643d c=f7904c p=fff0c3 e=352a39", """
.
........a
......akf
..oo.kffcpk.koo
.odhhkfcpaeaklo
.ohbwdfppccfkho
.odvvbcfpkfkvdo
..ohhblbkbhhmo
..olhmhhhhlsdo
..omhllmlsmsdo
...olhmmsmsdo
...oslmmsdsdo
....osmsdsdo
.....oddddo
......oooo
.
""")

icon("白色染色玻璃板", "s=8c9babd8 m=b9c9d7e8 h=eaf2f7fa w=fcfdfbf9 p=d5e3ee69 t=afc3d940 a=f3f8faf0", """
.
..........wh
........whps
......whpphsm
....whpptaphm
..whpttapphsm
..hpptappphsm
..hppapptphsm
..hpaptttphsm
..haptttpphsm
..hptttpphsm
..hptpphsm
..hpphsm
..whsm
...m
.
""")

icon("氧化铜灯笼", "o=183b3d d=235353 m=337367 t=4e9380 a=6eaf95 h=9ac9a1 b=5d463e r=b86e45 c=e7a968 y=ffd68c w=fff2b3", """
.
......odd
.....ohaao
.....at.ao
.....oatao
....oahatto
...oahaattmo
..oaatttmmddo
...omdycatdo
...ohowrytdo
...ohoycytdo
...otdcyamdo
...odmdmoddo
..oaatttmdddo
...ooooooooo
.
""")

icon("悬挂式金合欢木告示牌", "o=532f2f d=844033 m=b25b3a a=ce7146 h=e68c55 l=f6aa69 k=413e42 s=6e6764 t=9c8c77", """
.
....ts....ts
...tkt...tkt
...ksk...ksk
....tk....tk
...olsaaaasmo
..ollhhahhahdo
..ohlahhaaamdo
..ohhmhahaamdo
..ohaaahamaado
..olhahaaamhdo
..ohhaamhaamdo
..oddddddddddo
...oooooooooo
.
.
""")

icon("涂蜡斑驳铜链", "o=273e3a d=4d5547 c=7d614a r=a37051 g=437563 t=5d9276 a=83ad8e h=bbca9d", """
...........odoo
..........ohhtgo
.........ohta.to
.........ot..go
........otg.gdo
.......ohhggco
......ohtggdo
......oga.to
.....oht.gdo
....ohta.gdo
...ohatgrdo
..oat.tgco
.oct..gdo
.ogttrdo
.odgddo
..ooo
""")

icon("白色挽具", "o=433b3d d=6b5a57 b=9a7e6b t=c79b70 n=7b7c86 s=a9a8a7 f=cfcac0 l=e8e3d5 h=f8f3df m=b28f60 g=e3c382", """
.
.
.....ooo.oo
....ohhloodo
...ohhllflbto
..ohlfnsfhhto
..olfs..olobo
..ols...ohnodo
..on.o..olodoo
..odbodbflobtbo
..odbgmlhhtbmgo
...obmgflftbmgo
....oodooooooo
......od...obo
......ooo..oo
.
""")

icon("蓝色坐垫", "o=212749 d=26366d s=314a98 b=395fc1 m=4975da l=5e8de8 h=78a7ef t=93b3e2 n=2b4489", """
.
.
.
........oo
......oolloo
....oollmmmmos
..oolllmmmbbbso
.ohllmmmmlmbbbso
ohllmllmmmmbsbso
olbhlmmmmmbssso
osdtbblbbbssno
.oddnsshssnoo
...oondsnoo
.....oooo
.
.
""")

icon("铜马铠", "o=4b3031 d=783e37 s=ab503a c=cc6749 m=e07950 h=ed965f l=ffb77a p=ffcc96 n=715454 t=ab8271", """
.
............o
...........olo
..........ohlho
...ooo..ohhmhldo
..olhhoolhphmnso
.ohlhmmllhmcdtso
.olhmchlmcsdsoo
.ohmcschlmssdo
.omcssohsdoomdo
.osso.ohsod.tdo
..oo..odsoooodo
......oddo..ooo
.......oo
.
.
""")

icon("金鹦鹉螺铠甲", "o=59402e d=90602c c=ba843a m=d9a744 h=f1c54e l=ffe27b p=fff1ad k=413e48 b=656474 t=a1a1a0", """
.
.....oooo
...oolhmmdo
..olplhhmmcdo
.olplhmdddmcdo
.olplmdcmmomcdo
.ohhhdohhcohmdko
.ohmhdohocohcdko
.ohcmdodddmhcdko
..omcmdmmhmcdkto
..odmcmhhmcdktbo
...oddmmccdkttbo
....ooddddkttbko
......oookkkkkko
..........ooooo
.
""")

icon("铜斧", "o=493135 d=743f37 c=aa503b m=ce684a h=e78558 l=f6a46d p=ffc28a k=543b35 b=82523c t=ad794c", """
.
.........od
.......odlmd
......olplhmd
.....olplhmmmd
.....olhhmmcmd
......oohmmco
......oktdoo
.....oktko
....oktko
...oktko
..oktko
.oktko
.kbko
..oo
.
""")

icon("下界合金锄", "o=26232c d=38323d s=4e404a m=65505a h=7f656e l=9b7e81 k=584143 b=7d5a48 t=a47c56", """
.
............od
.......oododlhd
.....odlhlhlmsdo
...odlhhmmssdoo
..odhhmssdoosdo
..omssdoo.okso
..oddoo..okbo
...oo...okto
.......okto
......okto
.....okto
....okto
...okto
..okbo
..ooo
""")

icon("苍白垂须苔藓", "o=4c4e4d d=626662 s=777d75 m=8a9183 a=a1a996 l=b6bda9 h=cdd1ba", """
.
..am.hsam.hl
.hlmllmashlam
.lasahmldalald
.mad.hlmslal.s
..al.sld.dam.d
..md.sm..sal
...ms.lm..ld
...ms..as..ms
....d..ls..s
....d..ad..d
....a..s
....ms.ms
.....d..sd
........o
.
""")

icon("失活的气泡珊瑚", "o=3c3a3b d=54504e s=696663 m=7e7b73 a=929088 l=a9a597 h=bfb8a5", """
.
.........oo
...oo...olao
..olao.ohaamo
.ohammoolamso
.olamso.omsdo
..omsdo.oasdooo
...odo.oasdolao
...omd.omsdohamo
....omdomd.olamo
.....oaado.omsdo
.....omsdomasdo
......omasddoo
.....olasdoo
.....omsdo
......ooo
""")

icon("生鸡肉", "o=60383d d=975055 r=b96165 s=d67977 m=e88d86 a=f5a797 l=ffc4ab h=ffdcc0 b=e4ae97 p=f4d9bc", """
.
..........oo
.........opbao
........ohlalsdo
.......ohlalmsro
......ohlamaasro
.....ohlalmamro
....ohlasrrmsdo
...ohlamrsamdo
..ohlamrslmdo
..oalmsrsmdo
...oharsrdoo
...olmrdoo
..olbsdo
.obpdoo
..oo
""")

icon("旗帜图案（旋风）", "o=584135 d=846245 s=af875c m=d2ae78 a=e7c88e l=f5dfa4 h=fff0ba k=685343 n=8a6e50", """
.
...ooooooooo
..oslhhhhhlasoo
.oslllaalaasmdo
.odsaaaakkaamdo
..olaakknaado
..olaknaanklao
..olakaakkklao
..oalnkkaanmao
..olaanakakmao
..olalaankamoo
..olmakkkamsdo
.olhhaaalmmsdo
.odssssssssdo
..oooooooooo
.
""")


def encode_png(image):
    result = BytesIO()
    image.save(result, format="PNG", compress_level=9)
    return result.getvalue()


def make_icon(palette, rows):
    image = Image.new("RGBA", (ICON_SIZE, ICON_SIZE))
    image.putdata([palette[key] for row in rows for key in row])
    return image


def read_matrix(path, name, palette, intended_rows):
    decoded_bytes = path.read_bytes()
    with Image.open(BytesIO(decoded_bytes)) as decoded:
        if (decoded.format, decoded.mode, decoded.size, decoded.n_frames) != ("PNG", "RGBA", (16, 16), 1):
            raise ValueError(f"Invalid PNG structure: {path.name}")
        pixels = list(decoded.getdata())
        bounds = decoded.getbbox(alpha_only=True)
    inverse_palette = {rgba: key for key, rgba in palette.items()}
    keys = [inverse_palette[pixel] for pixel in pixels]
    rows = ["".join(keys[i:i + ICON_SIZE]) for i in range(0, len(keys), ICON_SIZE)]
    if bounds is None or rows != intended_rows:
        raise ValueError(f"Empty image or RGBA readback differs: {path.name}")
    alpha = Counter(pixel[3] for pixel in pixels)
    visible = 256 - alpha[0]
    fractional = visible - alpha[255]
    rgba_key = "  ".join(f"{key}=#{bytes(rgba).hex().upper()}" for key, rgba in palette.items() if key in keys)
    digest = sha256(decoded_bytes).hexdigest()
    info = [
        f"{path.name}  {name}",
        f"可见={visible}/256  不透明={alpha[255]}  半透明={fractional}  全透明={alpha[0]}  边界={bounds}",
        f"SHA-256 {digest}",
        rgba_key,
        "   0123456789012345",
        *[f"{y:02} {row}" for y, row in enumerate(rows)],
    ]
    return "\n".join(info), pixels


def make_preview(icon_pixels):
    scale, tile, margin = 7, 132, 16
    sheet = Image.new("RGBA", (tile * 4 + margin * 2, 154 * 4 + margin * 2), "#20242c")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=13)
    for i, pixels in enumerate(icon_pixels):
        x = margin + (i % 4) * tile
        y = margin + (i // 4) * 154
        draw.rounded_rectangle((x + 2, y + 2, x + 126, y + 144), radius=5, fill="#353c48")
        for gy in range(0, 16, 4):
            for gx in range(0, 16, 4):
                px, py = x + 8 + gx * scale, y + 8 + gy * scale
                shade = "#949eac" if (gx // 4 + gy // 4) % 2 else "#a8b1bd"
                draw.rectangle((px, py, px + 4 * scale - 1, py + 4 * scale - 1), fill=shade)
        icon_image = Image.new("RGBA", (ICON_SIZE, ICON_SIZE))
        icon_image.putdata(pixels)
        sheet.alpha_composite(icon_image.resize((16 * scale, 16 * scale), Image.Resampling.NEAREST), (x + 8, y + 8))
        draw.text((x + 64, y + 133), f"{i + 1:02}", fill="#e0e8f0", font=font, anchor="mm")
    return sheet.convert("RGB")


def export_or_verify(path, expected, verify):
    if verify:
        if path.read_bytes() != expected:
            raise ValueError(f"Rebuilt bytes differ: {path.name}")
    else:
        path.write_bytes(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Rebuild in memory and check existing deliverables.")
    args = parser.parse_args()
    if len(ART) != 16:
        raise ValueError(f"Expected 16 icons, got {len(ART)}")
    readback = ["第 23 轮 B 组导出 PNG 回读矩阵", "坐标从 0 开始，边界右侧和下侧排除，字符对应 #RRGGBBAA。"]
    tiles = []
    for index, (name, palette, rows) in enumerate(ART, 1):
        path = ROOT / f"{index:02}.png"
        export_or_verify(path, encode_png(make_icon(palette, rows)), args.verify)
        matrix, pixels = read_matrix(path, name, palette, rows)
        readback.append(matrix)
        tiles.append(pixels)
    matrix_bytes = ("\n\n".join(readback) + "\n").encode("utf-8")
    export_or_verify(ROOT / "matrices.txt", matrix_bytes, args.verify)
    export_or_verify(ROOT / "preview.png", encode_png(make_preview(tiles)), args.verify)
    print(f"{'Verified' if args.verify else 'Exported and read back'} {len(ART)} RGBA icons, matrices, and preview.")


if __name__ == "__main__":
    main()
