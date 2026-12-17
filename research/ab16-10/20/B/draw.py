"""Draw the sixteen B-group sprites from hand-placed pixels, then decode them."""

import hashlib
import json
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


OUT = Path(__file__).resolve().parent
SIZE = 16
TRANSPARENT = (0, 0, 0, 0)
SPRITES = []


def palette(colors):
    return {
        symbol: ImageColor.getcolor(f"#{rgb}", "RGBA")
        for symbol, rgb in (entry.split(":") for entry in colors.split())
    }


def sprite(name, colors, top, rows):
    SPRITES.append((name, palette(colors), top, rows))


# Each row starts with the x-coordinate of its first supplied pixel.
# Dots leave transparent holes in the silhouette. All coordinates are 0-based.
sprite("发光地衣", "d:43524b g:617568 m:859a80 l:a3b997 y:c3d69c w:e3eeaf",
       2, """
  8 md..dg
  4 dg.glygglm
  3 dmllmly.gd
  3 gmywgm.lmd
  2 dgmlylldmlm
  2 dg.gmlwlg.
  3 mlmdgmyldg
  2 gmlwyg.dmld
  1 dg.lmlyggg
  2 mddmwyl.gmd
  4 glmlgd..d
  3 gmd.d
""")

sprite("萤火虫灌木", "d:243a30 g:35523e m:47734a l:629452 h:83ae5d y:dfbf50 w:fff091",
       2, """
  3 y.......y
  5 g...d
  4 gmg.glg...w
  2 d.gmhygmlg
  2 lgmllgmlhlgd
  1 dgmhmgwyglmlg
  1 gmllmgmmlhymmd
  2 dgyglmhgmllgd
  1 w.gmmlhgdgmgd
  3 dggmggmggd
  4 dgggmgdgd
  6 dgddd
""")

sprite("海泡菜", "d:384528 g:4f6130 m:687c36 l:899744 y:aeba53 h:cbd06b w:e1dd85",
       3, """
  8 lhyg
  7 lwwhym
  7 mhwylg
  7 gllymg.g
  3 lhy.gylg.hy
  2 lwhymgmglwwlg
  2 mhyldmlglhyld
  2 glymgdglglymd
  2 gylmd..dgyldd
  3 gmd.....ddd
  4 d
""")

sprite("下界苗", "d:103d3e g:165c59 m:227d72 l:31a393 h:51c3ac",
       2, """
  9 l
  5 m..lhd.g
  3 l.lg..mgdg
  3 m.hg..lgm
  3 g.lmg.mgld
  2 md.gmgdgmm.g
  2 gmg.ldmgmg.lg
  3 dmlgmmggm.hm
  4 dgmgglmgmmd
  5 dmmmmgmgd
  6 dgmgggg
  7 dggd
""")

sprite("绊线钩", "d:342c28 b:68432e p:8d5f3c a:b98250 t:d5a56c s:383d42 m:566269 l:87959b h:b5c4c8 w:d2dedb",
       1, """
  9 smmms
  8 shwwhls
  8 lws.sls
  8 lhl.lds
  7 slms.sd
  6 shls
  4 bals
  3 bathmb
  2 bathlbd
  1 bptapbad
  1 dpaabpad
  2 dbpaabd
  3 ddpbdd
  5 dd
""")

sprite("拉杆", "d:2c2a2b s:434449 m:68696b l:8e9191 h:b0b1a5 b:654029 a:9a6235 t:c48f52 w:deb578",
       1, """
  10 baw
  9 batab
  8 batab
  7 bwtad
  6 batad
  5 batad
  4 batadlls
  3 lhtadmhmms
  2 lhhslhmllmms
  1 shllhmllmmmsd
  1 smmlmsmlmsmdd
  2 dsmsmmdssd
  3 ddsmsddd
  5 ddd
""")

sprite("红石火把", "d:361f24 s:6c262b r:a32f30 o:db3631 f:f95b3c h:ff8850 y:ffbc6d b:654029 a:925b34 t:c49355",
       1, """
  11 fr
  9 srfho
  8 srfhyfr
  8 ofhyfos
  7 rohffrs
  7 shorrs
  6 ssrrds
  5 dtabd
  5 dtad
  4 dtab
  3 dtab
  3 dab
  2 dtab
  2 db
""")

# The two cargos sit on the same chassis. Numbered source rows preserve their
# independent silhouettes above the rim while sharing the five lower rows.
CART_COLORS = "d:303038 s:474851 m:60636b l:808690 h:a3a7ae w:c9cbd0"
CART_ROWS = """\
  1 shwmllllllhwss
  1 dlhmlhhmmlhmsd
  2 dlmlmllmllms
  3 dsmsmmmsssd
  4 dd..d..dd
"""

sprite("TNT矿车", CART_COLORS + " r:7e2727 f:b43831 o:dc493b v:f36453 e:f9856a p:e5cdb3 q:ad9383 k:603e43",
       1, """
  4 rveevf
  3 rvevvooof
  2 rvevooooffr
  2 sfoovffforr
  1 dkkkpkppkqkkks
  1 dpkppkkpkqqkqs
  1 dpkppkpkkqqkqs
  1 dpkppkppkqqkqs
  2 dfofvffrfrs
""" + CART_ROWS)

sprite("命令方块矿车", CART_COLORS + " b:63443b n:92604e a:b67b5d t:d18d65 e:e4a981 p:e9c7a5 c:b89a83 g:7a9279 f:b35f55",
       1, """
  5 attea
  3 aepeetnta
  2 aettpnneatb
  2 nteeatttnnb
  2 npcatnaccab
  2 ncpgcpafcnb
  2 ntcpaepcann
  2 naeatanntnb
  2 bnatanbnbnb
""" + CART_ROWS)

# Related materials share the egg silhouette and lighting, with separate flecks.
sprite("蓝色鸡蛋", "d:344955 s:436579 m:59869d l:7eacc1 h:a4c9d5 w:c5dfe1 f:6a97ad",
       2, """
  7 sllls
  6 slhwhls
  5 slhwhhhms
  4 slhwlhhlmmd
  4 shhwlhllmls
  2 slhwhllflmlmd
  2 slhhlhlllmlfs
  2 slhhflhllflms
  2 dmlhlhllmmlmd
  4 smlflmlmlms
  4 dsmlllmmfsd
  5 dsmmmsssd
  7 dddds
""")

sprite("棕色鸡蛋", "d:533b31 s:77543d m:a47753 l:c39569 h:d8ad7e w:eac897 f:9d6d51",
       2, """
  7 sllls
  6 slhwhls
  5 slhwhhhms
  4 slhwhlhmmld
  4 shhwhllfmls
  2 slhwhllhlmlmd
  2 slhhlhfllmlms
  2 slhhlhhllflms
  2 dmlflhllmmlmd
  4 smlllmlmlfs
  4 dsmlllfmmsd
  5 dsmmmsssd
  7 dddds
""")

sprite("潜影壳", "d:382c43 s:59415e m:7c5b80 p:9b749d l:b58fb4 h:d3b0ca w:e6cadd",
       2, """
  6 lhhp
  4 lhhwhhpm
  3 lhhphhhhlpm
  2 mhhwhhhlppms
  2 mphhplppmmms
  2 dpplpppmmsmd
  2 dsppmmmsmsdd
  2 dsdssdddssmd
  2 splpmmssmmls
  2 mhhlppmpppms
  2 mphlplppmmsd
  3 smppppmmsd
  5 smmmsd
""")

sprite("铜鹦鹉螺铠甲", "d:472e29 s:673c2f b:915137 c:b46844 p:cc815a h:e09f68 w:f2bd85 g:4b7567 t:6f9b82",
       2, """
  6 scccb
  4 bchwwhps
  3 schwpchhppb
  2 schpcchhbpccs
  2 bwhbpwcpbscss
  1 sphcchpcbpdccs
  1 swpcscbsdd.bcs
  1 shpcccdtg..pbs
  2 bphcspgtpspcs
  2 dcbhpcsspbcsd
  3 dcbchpchbsd
  4 dscbcbsdd
  6 dsssd
""")

sprite("不祥之瓶", "d:282239 s:443552 m:5b496e l:806995 h:b49ac1 w:d7c3dc p:64416f f:89578e g:976451 t:c39467",
       1, """
  7 dgtd
  6 dtgtgd
  6 shllms
  7 hsm
  7 wls
  6 shlms
  5 dlhmlpd
  4 dlwlsmppd
  3 dmhlpfpfppd
  3 dlhmpfpmppd
  3 dmwmfpmpfsd
  3 dmlppfpppsd
  4 dmpmpppsd
  5 dssmssd
""")

sprite("蛋糕", "d:55302a b:744738 a:986245 c:b78053 t:d89f68 s:a38b81 l:cbb7a5 h:e6d6bb w:fff0d8 r:b8453f f:e36b52",
       2, """
  5 lhhwwh
  3 lhwfwwwwhl
  2 lhwwrhwwfwhl
  1 lhwfwwwhwwhwhs
  1 lwhwhwwrfwhhls
  1 shwfwwhrwhwlls
  1 shhlhhhwwhllls
  1 blhchlhlwhslas
  1 bctathlahasaas
  1 bctccatcatabbs
  1 bbcatccatcbabd
  2 dbacccbbbabd
  3 ddabbdddbdd
""")

sprite("旗帜图案（猪鼻）", "d:594735 s:876746 m:ac8857 l:c7a676 h:e2c18d w:f3d9a0 p:95684c q:ab7a57",
       1, """
  6 dssms
  5 dmhwld
  5 dmhwhld
  4 dlwwhhlmd
  4 dlwhhhhlmd
  4 dlhhqqqhlmd
  3 dlwhqhhhqlmd
  3 dlhhqphpqlmd
  3 dlhhhqqqhlmd
  2 dlwhhhhlllmd
  2 dlwhhlhllmd
  1 dmwwhhllmmd
  1 slhhhlmmsd
  3 dssdd
""")


def draw_pixels(colors, top, rows):
    pixels = [[TRANSPARENT] * SIZE for _ in range(SIZE)]
    for y, line in enumerate(rows.strip().splitlines(), top):
        offset, run = line.split()
        x = int(offset)
        assert 0 <= y < SIZE and x >= 0 and x + len(run) <= SIZE, (y, x, run)
        for column, symbol in enumerate(run, x):
            if symbol != ".":
                pixels[y][column] = colors[symbol]
    return pixels


def decode(path):
    with Image.open(path) as png:
        assert (png.format, png.mode, png.size) == ("PNG", "RGBA", (SIZE, SIZE))
        return [[png.getpixel((x, y)) for x in range(SIZE)] for y in range(SIZE)]


def flat(matrix):
    return [pixel for row in matrix for pixel in row]


def rgba_hex(pixel):
    return bytes(pixel).hex().upper()


def save_preview(decoded):
    zoom, inset, tile = 8, 13, 160
    preview = Image.new("RGB", (tile * 4, tile * 4), "#1e2126")
    pen = ImageDraw.Draw(preview)
    for index, matrix in enumerate(decoded):
        x, y = index % 4 * tile + inset, index // 4 * tile + 9
        pen.text((x, y), f"{index + 1:02}", fill="#ced4dc")
        y += 15
        board = Image.new("RGBA", (SIZE, SIZE))
        board.putdata([
            (97, 103, 113, 255) if (row // 2 + col // 2) % 2 else (78, 83, 92, 255)
            for row in range(SIZE) for col in range(SIZE)
        ])
        image = Image.new("RGBA", (SIZE, SIZE))
        image.putdata(flat(matrix))
        board.alpha_composite(image)
        preview.paste(board.resize((SIZE * zoom, SIZE * zoom), Image.Resampling.NEAREST), (x, y))
    preview.save(OUT / "preview.png")


def build():
    assert len(SPRITES) == 16
    decoded, entries, seen = [], [], set()
    for index, (name, colors, top, rows) in enumerate(SPRITES, 1):
        matrix = draw_pixels(colors, top, rows)
        path = OUT / f"{index:02}.png"
        png = Image.new("RGBA", (SIZE, SIZE), TRANSPARENT)
        png.putdata(flat(matrix))
        png.save(path)

        actual = decode(path)
        assert actual == matrix, path.name
        digest = hashlib.sha256(bytes(c for pixel in flat(actual) for c in pixel)).hexdigest()
        assert digest not in seen, path.name
        seen.add(digest)
        visible = [(x, y) for y, row in enumerate(actual) for x, p in enumerate(row) if p[3]]
        assert 0 < len(visible) < SIZE**2, path.name
        assert all(p[3] == 255 or p == TRANSPARENT for p in flat(actual)), path.name
        xs, ys = zip(*visible)
        bounds = [min(xs), min(ys), max(xs), max(ys)]
        assert all(0 < coordinate < SIZE - 1 for coordinate in bounds), path.name
        used = {pixel for pixel in flat(actual) if pixel[3]}
        print(path.name, name, f"opaque={len(visible)} colors={len(used)} bounds={bounds}")

        decoded.append(actual)
        entries.append({
            "file": path.name,
            "name": name,
            "opaque_pixels": len(visible),
            "bounds_xyxy_inclusive": bounds,
            "pixel_sha256": digest,
            "pixels": [[rgba_hex(pixel) for pixel in row] for row in actual],
        })

    assert [[pixel[3] for pixel in row] for row in decoded[9]] == [
        [pixel[3] for pixel in row] for row in decoded[10]
    ]
    matrix_path = OUT / "matrices.json"
    matrices = {
        "size": [SIZE, SIZE],
        "encoding": "RRGGBBAA, y then x, top-left origin",
        "sprites": entries,
    }
    # Keep each decoded scanline on one line for inspection.
    header = json.dumps(matrices["size"])
    lines = ['{', f'  "size": {header},', f'  "encoding": "{matrices["encoding"]}",', '  "sprites": [']
    for index, entry in enumerate(entries):
        pixels = entry["pixels"]
        metadata = {key: value for key, value in entry.items() if key != "pixels"}
        lines.append("    " + json.dumps(metadata, ensure_ascii=False)[:-1] + ', "pixels": [')
        lines.extend("      " + json.dumps(row) + ("," if y < SIZE - 1 else "") for y, row in enumerate(pixels))
        lines.append("    ]}" + ("," if index < len(entries) - 1 else ""))
    lines += ["  ]", "}", ""]
    matrix_path.write_text("\n".join(lines), encoding="utf-8")
    assert json.loads(matrix_path.read_text(encoding="utf-8")) == matrices
    save_preview(decoded)


if __name__ == "__main__":
    build()
