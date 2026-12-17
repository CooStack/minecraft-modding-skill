"""Render the sixteen hand-plotted sprites, then transcribe their exported pixels."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw


SIZE = 16
HERE = Path(__file__).resolve().parent
TRANSPARENT = (0, 0, 0, 0)

# Each glyph places a single pixel. Left padding is explicit, right padding is clear.
# The palette is local to each sprite and listed from shadow to light by material.
ICONS = [
    ("白色蜡烛", "w:45363A s:786E77 d:9E95A1 c:BDB5BD m:D7CFCA h:EDE1CE l:F9EEDD", """
................
.......w
.......w
......hlc
.....lhlmd
.....hlmmd
.....hmhcd
.....hmmhd
.....hmmcd
.....hmmmd
.....hmmmd
.....hmcmd
.....hmmcd
.....cmmcs
......css
................
"""),
    ("涂蜡锈蚀铜门", "s:193F3D d:27625A c:397E70 m:4C9783 h:6BA894 l:83B6A0 p:356A69 k:A5B3A1", """
....hhhhhc
...hmmmmmcd
...hchhchcds
...mh.h.hdps
...mh.h.hdps
...mhcccmdps
...mchhhcdds
...lmmhpmdps
...hmmckcdps
...hcmmhcdps
...hdccmcdps
...hmmchcdps
...mmchhcdps
...mccmcdpps
...hmmmmcdss
....sssssss
"""),
    ("悬挂式深色橡木告示牌", "s:251918 d:3F2920 c:563824 m:6D4930 h:855939 l:9B6C46 i:5A514B j:857767 k:A59680", """
................
....jk...jk
....j.i..j.i
.....ji...ji
.....kj...kj
.....i....i
..lhhihhhhihh
.lmmhhmmmmmhcd
.hmhmccmmmmcdd
.hccmmhmmccmdd
.hmmcmmmmhmcdd
.hmmmcmcmmmmdd
.ccccmmcccmmdd
..sssssssssss
................
................
"""),
    ("石锹", "s:3B3B43 d:535760 c:777881 m:92979D h:B7BEC0 l:CED1CB w:452C20 b:6B492F o:926645 t:B68552", """
...........hh
..........hlhm
.........hlmmmd
........hhmcmcd
........hmcmcdd
........hmmcdd
........dcddd
.......tdcdd
......tobss
.....tobw
....tobw
...tobw
..tobw
.tobw
.bbw
..ww
"""),
    ("熟鸡肉", "s:693722 d:874523 c:AD5626 m:D07B31 h:E69840 l:F0B35B b:B3A08B p:D8C4A2 q:F2DFB9", """
................
................
.........hh
.......hhllmh
......hlhmmhms
.....hhmmmhmmcd
.....hmmmhmmmcd
.....hmmcmmmccd
.....mhmmmcccds
......mccccdds
......ddcddds
....pbdsss
..qppb
.qqpbb
..bbb
................
"""),
    ("牛排", "s:47211E d:68312A c:863D2E m:A34936 h:BC6045 l:D67552 f:C9926B p:E3AE7A", """
................
................
.....hffpffh
...hhmmmmmlhdf
..hhlmmmmhhmcf
.hhlhmcmmhmcds
.hmhmmmcmmmccds
.hmmchhmmmccdds
.hmmmhmmcccddss
.cmmmhmmccdsds
..cmmhccddss
...dcddsds
....ssss
................
................
................
"""),
    ("动力铁轨", "w:4B3227 b:744833 t:9D6B48 s:7E4F21 d:AA762B m:D29A40 h:F0BC54 l:FFDB83 r:8C3428 a:BC3F29 e:E45E36", """
...hmr....rhd
...lma....ahm
.ttlmerrbrahmbt
.bwhmrbwwbrmdbw
...hma....ahd
...hdr....rhd
...lma....ahm
.tblmebrerahtbt
.bwhmrbwwbrmdbw
...hma....ahd
...hdr....ahd
...lma....rhm
.ttlmerrbrahmbt
.bwhmrbwwbrmdbw
...hma....ahd
...msr....rms
"""),
    ("粉红色坐垫", "s:793F61 d:A0547D c:BD6593 m:D781A9 h:E69AB9 l:F5B2CB p:E58EAB", """
................
................
................
....phhhhhhpp
..hhllhhhhhlhpm
.hhllhhmmmhhlhd
.hlhhhmccmmhhcd
.hhhhmmmccmhmpd
.mhhmhmmmhhhhmd
.clhhhhhhhmmmds
..cdmpppppmcds
....ddddssss
................
................
................
................
"""),
    ("绿色挽具", "s:263A29 d:365033 c:49663B m:60833D h:83A253 l:A0B969 w:4B352A b:795539 k:C39146 g:EBC174", """
................
......dmmh
....dhmhcmh
...dmcd..dcmh
..dmmc....mhcd
..hll......hhmd
..hmh......hcmd
..hmh......hmd
..mllhhmmhmmcd
..hghmmmmhgkcs
..kbkk...gwbk
..kwks...kwks
..mcld...mmd
..dcbs...dcs
...ds.....s
................
"""),
    ("橙色染色玻璃板", "s:8B421DDE d:B75C22EC m:E97D27EB h:FDA74DEB l:FFCC80DB p:F188333F c:E4762258 a:FFBE685F r:FFE0A592", """
...........hlh
........hhhpcm
.....hlhppppcm
..lhhppppppccm
..mapppparrpcm
..mpapparpcccm
..mppparppcccm
..mppaapppcccd
..mpappppccccd
..mppppppccccd
..mppppppcccmd
..mppppppccmds
..mpppppmds
..mppmds
..mds
................
"""),
    ("失活的管珊瑚", "s:50494B d:676063 c:7E7677 m:948B87 h:AEA39B l:C1B6A7", """
................
................
.......hll
......hsshm
......ldsmd
...hh.hmmcd
..hssm.hcdd.hlh
..hdsm.mcd.hsdm
..hmcmhmccchhmd
..hmcmhmcmhmmd
...hcmhmcmhmcd
...hmmmccmdcd
....mcmccdcd
....cddccdds
.....ssssss
................
"""),
    ("樱花树苗", "s:51343A d:69474C b:8D645D c:AD617D m:D0839D h:E7A0B5 l:F9BAC7 p:F6CCD1 g:727750 v:8B9661", """
................
..........hh
.........lplm.h
........hhml.hpc
...hlh..chml.hmc
..lplmh.hcmcmc
.hlmllhc..mbc
..hmmhmcb.bd
...ccmcbdbd
.....cvbdbd
......gvbd
.......gbd
.......bsd
......bdd
......ds
................
"""),
    ("绯红菌索", "s:401C32 d:621D3B c:882747 m:B9344D h:DB4C55 l:E9655D", """
................
................
..........l
.....m....mh
......h..hc..h
..l...m..mc.m
...h..mc.mmcc..h
...mc.mccm..ccm
....m.cdmc.hcm
.hm..cdcmccmm
..hm.mccddcm
...hmmcddcmmh
...mcmcdcmmm
.....ccddcs
......sds
................
"""),
    ("丁香", "s:444E34 d:56683E g:68834B v:86A060 p:77547F c:9C6EA5 m:BD8ABB h:D7A1CB l:EDB7D9", """
...........h
..........hml
..........llmh
....h....lhlmcm
...mlh....mlhm
..lhmcm..hmhpc
..mlhmp...mcpc
...hmp....gv
...mcp...dg..v
....gd..dg.vgd
.....gv.gdvgds
..vg.dggvdgds
...gvdggd
.....vgs
......ds
......s
"""),
    ("悦灵刷怪蛋", "s:244B82 d:2469A8 c:3288C4 m:4CADD9 h:6ACBE6 l:9CE3E9 p:BFEDF0 b:4579AE", """
................
.......hhl
......lhmmh
.....hpmccmh
....lphmcbmhd
....hllmhmccdd
...hmlpmhlhcbds
...hmmhhlhmcccs
...hmchhmmchmcs
...mbclhmchhbds
...dmhhmchmccds
...ddmmccmcbdds
....dccbcccdds
.....dsdddds
.......sss
................
"""),
    ("铜灯笼", "s:582C26 d:763E2F c:A65037 m:C56744 h:E08351 l:F0A363 o:AC5D33 a:D99342 y:FFC660 p:FFE6A1", """
.......hl
......h..m
......m..d
.....hlhmcd
....lmhhhccd
...lmmmmmccds
....halyhacs
....hlpymaos
....hppycaos
....hpyycaos
....haaydocs
...lhhmmmcds
...hmmmmcdss
....mccdsss
................
................
"""),
]


def sprite(palette, drawing):
    """Start from clear RGBA and place the sixteen authored rows."""
    colors = {".": TRANSPARENT}
    for token in palette.split():
        glyph, code = token.split(":")
        colors[glyph] = tuple(bytes.fromhex(code if len(code) == 8 else code + "FF"))

    rows = drawing.strip().splitlines()
    if len(rows) != SIZE or any(len(row) > SIZE for row in rows):
        raise ValueError(f"Invalid grid dimensions: {[len(row) for row in rows]}")
    rows = [row.ljust(SIZE, ".") for row in rows]
    pixels = [colors[glyph] for row in rows for glyph in row]
    image = Image.new("RGBA", (SIZE, SIZE), TRANSPARENT)
    image.putdata(pixels)
    return image, colors, pixels


def value_glyph(rgba):
    r, g, b, alpha = rgba
    if alpha == 0:
        return "."
    return str((2126 * r + 7152 * g + 722 * b) * 10 // 2560000)


def inspect_png(path, title, colors, expected_pixels):
    """Read the stored bytes and encode their pixels, silhouette and value as text."""
    with Image.open(path) as exported:
        if (exported.format, exported.mode, exported.size, exported.n_frames) != (
            "PNG", "RGBA", (SIZE, SIZE), 1
        ):
            raise ValueError(f"Invalid PNG: {path.name}")
        image = exported.copy()
    pixels = list(image.getdata())
    if pixels != expected_pixels or image.getbbox() is None:
        raise ValueError(f"Pixel mismatch or empty sprite: {path.name}")

    glyphs = {rgba: glyph for glyph, rgba in colors.items()}
    visible = [rgba for rgba in pixels if rgba[3] > 0]
    partial = sum(rgba[3] < 255 for rgba in visible)
    lines = [
        f"## {path.name} {title}",
        f"16×16 RGBA | 单帧 | 可见 {len(visible)} | 半透明 {partial} | 包围盒 {image.getbbox()}",
        f"SHA256 {sha256(path.read_bytes()).hexdigest()}",
        "",
        "RGBA 调色板   " + " ".join(f"{glyph}=#{bytes(rgba).hex().upper()}" for glyph, rgba in colors.items()),
        "",
        "色值矩阵          剪影矩阵          灰阶矩阵",
    ]
    for y in range(SIZE):
        row = pixels[y * SIZE : (y + 1) * SIZE]
        color = "".join(glyphs[rgba] for rgba in row)
        silhouette = "".join("." if a == 0 else "+" if a < 255 else "#" for r, g, b, a in row)
        value = "".join(map(value_glyph, row))
        lines.append(f"{color}  {silhouette}  {value}")

    if partial:
        lines.extend(("", "深底 #252429 灰阶   浅底 #D8D5D1 灰阶"))
        backgrounds = [Image.new("RGBA", image.size, rgb) for rgb in ("#252429", "#D8D5D1")]
        values = [
            "".join(map(value_glyph, Image.alpha_composite(background, image).getdata()))
            for background in backgrounds
        ]
        for offset in range(0, SIZE * SIZE, SIZE):
            lines.append("  ".join(value[offset : offset + SIZE] for value in values))
    return image, "\n".join(lines)


def main():
    tile = 104
    preview = Image.new("RGBA", (4 * tile, 4 * tile), "#29282c")
    draw = ImageDraw.Draw(preview)
    sections = [
        "第 25 轮 A 组 · 从导出 PNG 回读的 16×16 像素矩阵",
        "色值对应每件的 RGBA 表。剪影：# 不透明，+ 半透明，. 全透明。",
        "灰阶 0–9 按 RGB 加权亮度分桶，半透明像素的权重仍使用本色。包围盒右、下坐标不含端点。",
    ]
    for number, (title, palette, drawing) in enumerate(ICONS, 1):
        png = HERE / f"{number:02}.png"
        try:
            image, colors, expected_pixels = sprite(palette, drawing)
        except (ValueError, KeyError) as exc:
            raise ValueError(f"{png.name} {title}: {exc}") from exc
        image.save(png, "PNG")
        exported, matrix = inspect_png(png, title, colors, expected_pixels)
        sections.append(matrix)

        row, col = divmod(number - 1, 4)
        x, y = col * tile, row * tile
        draw.rectangle((x + 3, y + 3, x + tile - 4, y + tile - 4), fill="#6b656b")
        preview.alpha_composite(exported.resize((80, 80), Image.Resampling.NEAREST), (x + 12, y + 8))
        draw.text((x + 46, y + 89), f"{number:02}", fill="#f2ece8")

    (HERE / "pixel_readback.txt").write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    preview.convert("RGB").save(HERE / "preview.png", "PNG")


if __name__ == "__main__":
    main()
