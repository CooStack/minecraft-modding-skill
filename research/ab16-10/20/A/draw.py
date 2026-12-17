from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent
SIZE = 16
TRANSPARENT = (0, 0, 0, 0)

# Each non-dot cell is one hand-placed pixel. Omitted right cells are clear.
ICONS = [
    ("发光地衣", "k=273831 d=405650 m=577567 l=789780 h=a1b198 y=d0c886 e=f1e4a2", """
.
......dml..
.....dlheml.
..kmldlmlhy.
.dmhymddlhm..
.dlyhlmlmdkd.
..mlmldk..dmld.
..dmdd...dlyhmd.
...dkl.kdmhlmlk.
..dlmldmhdmldk.
.dmhylhylmdm.
.kmlehmldk.
..klmmkd.dml.
....dk..dlymk.
..........dk.
.
"""),
    ("萤火虫灌木", "k=263422 d=364827 m=4d6333 l=648044 h=87994c w=65523a x=bda259 e=fff1a2", """
.
............e
....m..lm
...mlm.lhmd
..mlhlmlmlm..m
..dlmmmhllmdlm
.lmmdlmhdlmmhd
.lhdmdmmddmhmd
.dmlmlxmdmlmd
..dmmleldlkmdk
..kdmldmdwddk
....kddmwkd
......wkd..x
......wk...e
.....kk.
.
"""),
    ("海泡菜", "k=283b26 d=3f5629 m=60803a l=7da749 h=a9bd57 y=cbc166 e=e9d781", """
.
........hyl
.......yeymd
.......lhhmd
...hd..lhlmd
..lyhmdlhlmd
..lhhmdlmlmd
..lhlmdlmdk.hl
..lhlmdk....yeh
..lmlmd.kyh.lhd
..lmdk.lyeh.lmd
...dk..lhhm.ldk
......lhlmd..k
......lmlmd
.......kdk
.
"""),
    ("下界苗", "k=361e29 d=562332 m=84303a l=ab4148 h=d45b53 e=f1775c", """
.
......he....h
..h...hm...hel
..em..hm...hld
..hl..lmd.lmd
...lm.lm.lmd
...hmlldhmd..h
....lmlhmd..hl
.hl..mlmd..hmd
.lml..hmd.lmd
..dmllhmdlmd
....dmhlmmd
......hlmd
.....lmddk
....kdkkdk
.
"""),
    ("绊线钩", "k=252b2d d=454b50 m=697578 l=8c9a9b h=b7c8c7 e=dbe1d6 w=674228 b=8b5833 c=b17848 s=3d2c25", """
.
..........hlm
.........hemmld
........hlmd.hd
.......hld...ld
......hlmd..hmd
.....elmd..hlmd
....hmmd...mdk
...cmhmd
..cbmmdwb
.cbbdmwcbs
.bbwcbcwws
.bwcbbws
.bwcbws
..wsw
.
"""),
    ("拉杆", "k=343139 d=4c4b51 m=737377 l=939395 h=b4b1a8 w=4b3429 b=745038 c=9c6a45 e=c29158", """
.
.........ec
........ecbw
........cbww
.......ecbw
.......cbww
......ecbw
......cbw
.....ecbw
....hcbwdl
...hllbwhlmd
..hllmmdlldk
.hmmmlmmddkd
.mddmdddkkd
..kddkkdk
.
"""),
    ("红石火把", "k=422023 d=6a242d m=9d2934 l=cd3436 h=e95a44 e=ffa373 y=ffcd97 w=613b2a b=8b5333 c=b17843 s=492b28", """
.
..........lm
........hehlm
.......heyehmk
.......hleyhmk
.......llhhldk
.......dmmmdk
......cbmdk
......cbws
.....ccws
....ccbws
....cbws
...ccbws
...cbws
....ws
.
"""),
    ("TNT矿车", "k=303238 d=494b53 m=6e727b l=90959c h=b5babd r=812934 R=b53d3b s=d65749 v=ec7760 w=f5d6b7 p=c69686 i=582c2a", """
.
......sRss
.....vsrsvR
....vsvsRsrr
...vsvsRsRRrR
...sRRRRsRrrRr
...wiiiwiiiirp
...wwiwwiwiipp
.hlswiRwiRwsrhd
.lmdRsrRrRrrdlk
.lmllhhhllllldk
.mdmllmmmdmdddk
..dmmmllmddkdk
..kldkdmddkkk
...kk......k
.
"""),
    ("命令方块矿车", "k=303238 d=494b53 m=6e727b l=90959c h=b5babd r=8e523c R=ba714d s=d28d5f v=e1a574 w=f3ca94 p=a26054 i=746750 g=858b64 e=aa5954", """
.
......vvsv
.....vwRsvs
....vwRsvRsr
...vwvsvsRRsr
...wRRsRwvRsrr
...sswvwwRswpr
...swgwiwvsrpr
.hlswwewwRssphd
.lmdvwwvssRrpdk
.lmllhhhllllldk
.mdmllmmmdmdddk
..dmmmllmddkdk
..kldkdmddkkk
...kk......k
.
"""),
    ("蓝色鸡蛋", "k=344961 d=456580 m=6991ab l=8bb2c6 h=abd1d5 e=cbe3e1 s=7a9db4", """
.
.......hhm
......hehlm
.....heehllm
....hehlhlsmd
....helhllsmd
...hehlllsmmd
...hhlllsmmmdk
..hlllssmmmsdk
..lllllmmmmddk
..mllssmmmsddk
...mmmmmmdmdk
....ddmddddk
.....kkkkk
.
.
"""),
    ("棕色鸡蛋", "k=583b36 d=795143 m=a87455 l=c39067 h=dba77a e=eed0a3 s=a36c54", """
.
.......hhm
......hehlm
.....heehllm
....hehlllsmd
....hehlhmsmd
...hehlhllmmd
...hhllslmmmdk
..hlllsmmmmsdk
..llllmsmmmddk
..mlssmmmmsddk
...mmmmmmdmdk
....ddmddddk
.....kkkkk
.
.
"""),
    ("潜影壳", "k=352742 d=4c395a m=685079 l=866597 h=a180b0 e=ba9bc6 x=563f69 w=9874a6", """
.
.......hheh
.....heehhhhd
...hehehhlwlmd
..eemhwlhwllmmd
.ehhwhhwhllmxd
.hhlwlllmllmxd
.hlmllmmmxmmd
..dmxxmxdddk
...kddkkkk..k
..lmd.kkkddmd
..hllxxmmmlmd
...hlllwlmxd
....lmmmxd
......ddk
.
"""),
    ("铜鹦鹉螺铠甲", "k=482c2c d=704036 m=a9583d l=ca774d h=e09460 e=f7ba7c t=437a71 v=589785 a=8db49a", """
.
.......heeh
.....hehhhlmd
....ehltlmllmd
...ehavmtlmhmdk
..ehavtddlmhmdk
..hhatdk.ddlmdk
..hllmd.kmlhmdk
..hlmdk.dhlmddk
.hhmmd.hhlmddk
.hllmdkhmddkk
.llmdkmddk
..mdk...ddk
..dk....dk
.
.
"""),
    ("不祥之瓶", "k=2f2136 d=46304c m=624064 l=815580 h=9d7fa8 e=c6b8cc c=ad8c60 b=806346 w=ceaf7d v=acabbc", """
.
........wc
.......wccbk
.......ccbbk
......ehhhmd
......hlmmmd
.....ehmmdk
....ehmmmdk
...ehmmmmdmk
..ehlmdddddmdk
..hlmdvddvddmk
..hlmddvvdddmk
..lmlmddvddmdk
...kmmlmmmdk
....kkdkkk
.
"""),
    ("蛋糕", "k=55352e d=7e4b36 m=a76342 l=cf8757 p=b9a196 s=d0b9a6 h=e8d6c1 e=fff1d9 r=b1413b R=d95a49 v=ed7860", """
.
.
......ehehee
....eehveehes
..eheevReeeehs
.eevehheehRvhhp
.ehRReheeeRvhsd
.heehheRReehpsd
.heehehRvhhpskd
.shhshhshppmdk
.shhmsphspmddk
.mssmlmsmlmdk
.dlmlmllmddk
..kdddddkk
....kkk
.
"""),
    ("旗帜图案（猪鼻）", "k=533c36 d=7b5b4a m=a9835f l=ccab7a h=e4c694 e=f7dbac r=975f57 R=b87c6c s=d39a86 i=5b4140", """
.
..........ehd
.......eeehld
....eeeehhhhld
...ehleehhhld
...dhlehhhlld
....eleRRRlld
....ehRsssrlm
...ehhRisisrm
...ehhRsssrd
...ehllrrrd
..ehellllmd
.ehellllmd
.helelmmd
..ddlddk
.
"""),
]

DIGITS = (
    ("111", "101", "101", "101", "111"),
    ("010", "110", "010", "010", "111"),
    ("111", "001", "111", "100", "111"),
    ("111", "001", "111", "001", "111"),
    ("101", "101", "111", "001", "001"),
    ("111", "100", "111", "001", "111"),
    ("111", "100", "111", "101", "111"),
    ("111", "001", "010", "010", "010"),
    ("111", "101", "111", "101", "111"),
    ("111", "101", "111", "001", "111"),
)


def palette_from_text(text):
    palette = {".": TRANSPARENT}
    for term in text.split():
        token, rgb = term.split("=")
        palette[token] = tuple(bytes.fromhex(rgb)) + (255,)
    assert len(set(palette.values())) == len(palette)
    return palette


def draw_icon(number, palette, grid):
    rows = grid.strip().splitlines()
    assert len(rows) == SIZE and all(0 < len(row) <= SIZE for row in rows), number
    icon = Image.new("RGBA", (SIZE, SIZE), TRANSPARENT)
    for y, row in enumerate(rows):
        for x, token in enumerate(row):
            icon.putpixel((x, y), palette[token])
    icon.save(ROOT / f"{number:02}.png")


def decode_icon(number, title, palette):
    path = ROOT / f"{number:02}.png"
    with Image.open(path) as file:
        assert file.format == "PNG" and file.mode == "RGBA" and file.size == (SIZE, SIZE)
        assert getattr(file, "n_frames", 1) == 1
        icon = file.copy()
    bbox = icon.getbbox()
    colors = icon.getcolors(maxcolors=SIZE * SIZE)
    assert bbox and all(color == TRANSPARENT or color[3] == 255 for _, color in colors)
    assert any(color == TRANSPARENT for _, color in colors)
    tokens = {rgba: token for token, rgba in palette.items()}
    assert all(color in tokens for _, color in colors)
    legend = " ".join(f"{token}=#{bytes(rgba).hex().upper()}" for token, rgba in palette.items()
                      if any(rgba == color for _, color in colors))
    occupied = sum(count for count, color in colors if color[3])
    text = [f"{number:02}.png {title}", f"sha256={sha256(path.read_bytes()).hexdigest()}",
            f"bbox={bbox} opaque={occupied} clear={SIZE * SIZE - occupied} colors={len(colors) - 1}",
            legend]
    for y in range(SIZE):
        text.append("".join(tokens[icon.getpixel((x, y))] for x in range(SIZE)))
    return icon, "\n".join(text)


def draw_preview(icons):
    cell_w, cell_h, pad, scale = 132, 119, 12, 6
    preview = Image.new("RGB", (4 * cell_w + pad, 4 * cell_h + pad), "#202329")
    draw = ImageDraw.Draw(preview)
    for i, icon in enumerate(icons):
        left, top = pad + i % 4 * cell_w, pad + i // 4 * cell_h
        draw.rectangle((left, top, left + 121, top + 108), fill="#32373e")
        draw.rectangle((left + 6, top + 6, left + 101, top + 101), fill="#bfbdb7")
        zoom = icon.resize((SIZE * scale, SIZE * scale), Image.Resampling.NEAREST)
        preview.paste(zoom, (left + 6, top + 6), zoom)
        draw.rectangle((left + 104, top + 6, left + 119, top + 21), fill="#bfbdb7")
        preview.paste(icon, (left + 104, top + 6), icon)
        for j, digit in enumerate(f"{i + 1:02}"):
            for y, row in enumerate(DIGITS[int(digit)]):
                for x, bit in enumerate(row):
                    if bit == "1":
                        draw.point((left + 108 + j * 4 + x, top + 27 + y), fill="#eee8db")
    preview.save(ROOT / "preview.png")


def main():
    assert len(ICONS) == SIZE
    decoded = []
    matrices = []
    for number, (title, text, grid) in enumerate(ICONS, 1):
        palette = palette_from_text(text)
        draw_icon(number, palette, grid)
        icon, matrix = decode_icon(number, title, palette)
        decoded.append(icon)
        matrices.append(matrix)
    (ROOT / "matrices.txt").write_text("\n\n".join(matrices) + "\n", encoding="utf-8")
    draw_preview(decoded)
    print(f"Exported and decoded {len(decoded)} static {SIZE}x{SIZE} RGBA PNGs.")


if __name__ == "__main__":
    main()
