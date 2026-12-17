"""Draw the 16 sprites from their hand-authored indexed pixels with Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw


SIZE = (16, 16)
OUT = Path(__file__).resolve().parent

# Each nonempty row starts with its x coordinate, followed by individual pixels.
# A dot is transparent. Hex values use RGB, or RGBA for translucent pixels.
ICONS = (
    ("蜘蛛眼", "d=38232a s=60252e r=86283e m=b03950 h=d85868 l=f48083 p=421321 b=23141e t=845052", """
        .
        .
        5 dddd
        3 dsmmrrsd
        2 dsmllhmrrsd
        2 dmhllhrrrmsd
        1 dtrhhmpppmmrd
        1 dsrhmppbpmmrd
        1 dsrmmppbbmrrd
        2 drmmpbprrsd
        2 dsrmrrrmrsd
        3 dsrmmrrsdd
        4 ddsssdd
        .
        .
        .
    """),
    ("鱿鱼刷怪蛋", "d=1d2433 s=303b53 b=415672 m=52728b h=6e93a4 l=8cabb3 e=e0ded2 w=b2bbc1 p=242433 u=5a687b", """
        .
        8 ddd
        6 ddhmmdd
        5 dhllhmbsd
        4 dhllhmbbsd
        4 dmmhmmmbsd
        3 dbmmhmbbssd
        3 dbeebbbewsd
        3 dbepbbswpsd
        3 dswwsbswsd
        3 dsmssbssdd
        2 dsdsdsdmd
        2 dudbdmd.d
        3 dd.d.dd
        .
        .
    """),
    ("失活的脑纹珊瑚", "d=484246 s=635c5c m=79736f h=99918a l=b5aaa0 t=898281 r=746467", """
        .
        .
        .
        3 dm..dhd
        2 dlh..dls..d
        2 dhsd.hsm.dhd
        1 dlhm.ddm.dlhd
        1 dhsmdtlmdhmrd
        1 dmlmthmshhsmd
        2 dhrhshslmshd
        2 dmmrlhtshmdd
        3 dshthmhrrd
        4 ddmstmssd
        6 ddddd
        .
        .
    """),
    ("火珊瑚扇", "d=56162c s=8c1832 r=b4233b m=d63848 h=f15053 l=ff7766", """
        .
        9 dm
        5 d..dld.d
        4 dld.dh.dld
        2 dm.dhd.hl.dh
        1 dhl..lm.hm.rh
        2 drh.mhdhm.rh
        3 dhdhm.hmhhhd
        1 dhhdhmhshmhhs
        2 drrhhmrhhmrd
        3 dsmrrhmrsd
        5 dmhmsd
        6 drrd
        6 dsrd
        7 dd
        .
    """),
    ("斑驳铜栏杆", "d=303c34 s=435f50 m=558271 h=71a189 l=8aba9c a=96694e b=b7805c c=d49a6d e=694d40", """
        11 dld
        7 dld.hms
        3 dld.lhs.hbd
        1 dld.hms.lmd.cmb
        1 hms.hbd.hmhldad
        1 lmd.lmhmhs.sbd
        1 cmdhmhdsms.hsd
        1 hbhldd.mhd.lhd
        1 hsd.had.hmd.hms
        1 lhd.bed.lmhmhmd
        1 hmd.lmhmds.hld
        1 cadhmhdsms.hmd
        1 hmhldd.hmd.bed
        1 lhd.hbd.had.ddd
        1 mhs.hmd.ddd
        1 ddd.ddd
    """),
    ("红色灌木", "d=50242a s=70302f r=943f35 m=b4533d h=d36b4c l=eb895b t=765343 b=594231 g=655f37", """
        .
        .
        .
        7 dm
        3 dh.dlhd.d
        2 dhl.dhmr.dmd
        1 dmhlsrmhd.hlhd
        1 drmhsdhrhmhdmd
        2 drsrmrdrhlmr
        1 dlhdhmsrdrhs
        1 drmhrdsmsrmhd
        2 dsrbtmtdshrd
        4 drbtrgtsd
        5 bgtbgb
        6 dbbd
        .
    """),
    ("矮枯草", "d=695031 s=89663c m=aa834d h=cba261 l=e2be7a f=f4d394 b=9c743d", """
        .
        .
        .
        .
        .
        4 h...l
        2 m.lh..fs..l
        2 lh..l.hd.lh..m
        1 m.hm..hmld.s.lh
        1 lh.lh.hhlh.md.h
        2 mh.slhmlhs.hmd
        3 sm.hlmdhhlsd
        3 dhlhmmhmbbmd
        4 dmhmshbmdd
        5 dsdmsdd
        .
    """),
    ("高枯草", "d=634a2c s=83613a m=a17a47 h=c29a57 l=deb571 f=f2cf8b b=997042", """
        6 l..l
        4 l.hh.fh
        2 h.lh..hs.h
        2 lh.ms.lmd.lh.l
        1 l.ls.h.hd..hmhf
        1 hh.hm.lmd.lshmd
        2 hl.ls.lm.hmh.s
        1 m.lh.hd.hs.ls.h
        1 lh.hs.ls.lhm.lh
        2 hm.lh.hm.hl.sh
        2 smh.hm.lmbm.hm
        3 dlh.slhmlhmsd
        4 smhshlmbmsd
        4 dmbmshmmbd
        5 dssmbdsd
        6 dd.dd
    """),
    ("金剑", "d=614622 s=9a6825 m=d0982e h=f5c743 l=ffe477 f=fff3aa b=512f24 r=805037 a=b37e47", """
        .
        12 ddd
        11 dfld
        10 dflls
        9 dfhls
        8 dfhlm
        7 dfhlm
        6 dflmm
        5 dflms
        3 dhdflms
        3 dhlhms
        4 dramhd
        3 drbbhmd
        2 dsrbdmd
        1 dhmdb
        1 dsd
    """),
    ("铜火把", "d=4a342c s=774733 r=a25d3a c=c37e4e h=e6a665 v=274d3b g=348157 m=53b876 l=83df8c f=d3f5ac t=77c591a0", """
        6 t
        5 tm...t
        5 gl..tm
        4 vml.lg
        4 vlfllgv
        4 gmfflgv
        5 ghfmsd
        5 dcrcdd
        6 dhcd
        6 dcrd
        6 dhrd
        6 dcrd
        6 dcrd
        6 dcsd
        6 drsd
        6 ddd
    """),
    ("丛林神庙地图", "d=614d39 s=8c6c47 p=b99a64 h=e6d29c f=f6e6b8 g=6c8b59 m=91a16b n=4f6d4e k=536256 a=8f9b85 l=b5bca0 w=648f8c", """
        .
        9 sddd
        6 dsphfsd
        4 dsphfmmhd
        2 dsphgmgnmhd
        1 dphmmnmlkghd
        1 dfhpmwlalkmhsd
        1 dspgwalaalkhhd
        2 dhglakklakphd
        2 dfhgmngmghfpsd
        3 dphggmfhhpsdd
        3 dsfhhfppsdd
        3 dphfppsdd
        4 dspsdd
        5 ddd
        .
    """),
    ("白色坐垫", "d=575566 s=797689 m=9c98ad a=b9b7c9 h=d8d6df l=eae8ec f=fbf8f3", """
        .
        .
        .
        6 sahhs
        4 salffflms
        3 shfflffflmd
        2 shflhlfflhad
        1 shflhhlhlhlhad
        1 slhhahlfhllhhd
        1 salllhfllhhams
        1 dahhhhhlhaamsd
        2 dmmhhaaammssd
        3 ddmmsmmssdd
        5 ddddddd
        .
        .
    """),
    ("粉红色挽具", "d=59313f s=86445b m=b85f77 h=d47d94 l=f0a4b3 f=ffbdc7 a=9d6a48 b=cf9b62 c=f1ce8e r=693a30", """
        .
        5 dsmmssd
        3 dshllflhmsd
        2 dmlhmmshlhmsd
        2 dlhds..dsmlsd
        1 dslhd....dhlmsd
        1 dsmsd....dsmsdd
        1 dslhd....dslhd
        1 dslhmdddsmlhsd
        1 dshlhlhlhlhmsd
        2 dacbshmshlhmsd
        2 dasrd..dslhmd
        2 dbbsd..dshmd
        3 dsd....dmd
        10 dd
        .
    """),
    ("鲑鱼桶", "d=323139 s=4c4b57 m=6a6772 a=898996 h=b0b1b9 l=ccced1 f=eceadb w=2a587a c=4083a2 e=5eb5c6 r=963f45 k=bc5752 n=e27663 p=f39379 b=512b31", """
        .
        8 rr
        7 rnpkr
        7 bnpnkr
        3 daardpknrbsd
        2 dsleebpnkrkhd
        1 dsfccccbnkbeald
        1 dalslheeewcchad
        1 dasmlffllllhmsd
        1 damahlhhhasmsd
        2 dsmahlaaamsd
        2 dsaahlaaamsd
        2 dsmaahlaamsd
        3 dssmaaammd
        4 dddddddd
        .
    """),
    ("牡丹", "d=512a43 s=813e61 r=ab5078 m=ca6890 h=e386aa l=f4a8c2 f=ffd0db g=344d31 v=496641 k=618047 t=819646", """
        .
        7 ddd
        5 dsmhlhd
        4 dhllmfhldd
        2 dddmflhlddmsd
        1 dhldhsrhdmhlld
        1 dlmlddsmhlfmhd
        1 drmhrsvdlhhsd
        2 dssrgkvdrsd.k
        3 gv.dvtgvg.ktv
        2 gktg.vkg.gkvg
        1 gtvkvggtkvtvg
        2 gvgvktkvgvg
        4 gggkvgg
        6 gvg
        6 gg
    """),
    ("激活铁轨", "d=4a3026 s=6b4530 b=925c3c t=b98051 x=6d221d r=a83229 n=d44836 m=807776 a=a29b95 h=beb6a8 l=d7cdb6", """
        .
        7 dlsd
        6 dhldtsd
        6 dhl.rnbtsd
        5 dhl..xrbsad
        5 dhltd..dahd
        4 dhldtrbdahd
        4 dhl..xntahd
        3 dhltd..dahd
        3 dhldtrbdahd
        2 dhl..xntahd
        2 dhltd..dahd
        2 ddstrbdahd
        5 dsnxahd
        6 dsamd
        .
    """),
)


def rgba(hex_value):
    value = bytes.fromhex(hex_value)
    if len(value) == 3:
        return tuple(value) + (255,)
    assert len(value) == 4
    return tuple(value)


def sprite(palette_text, rows_text):
    palette = {".": (0, 0, 0, 0)}
    for entry in palette_text.split():
        symbol, value = entry.split("=")
        assert symbol not in palette and len(symbol) == 1
        palette[symbol] = rgba(value)
    assert len(set(palette.values())) == len(palette)

    rows = rows_text.strip().splitlines()
    assert len(rows) == SIZE[1], f"Expected 16 rows, got {len(rows)}"
    image = Image.new("RGBA", SIZE)
    for y, row in enumerate(rows):
        row = row.strip()
        if row == ".":
            continue
        x_text, pixels = row.split()
        x = int(x_text)
        assert 0 <= x and x + len(pixels) <= SIZE[0], (y, x, pixels)
        for offset, symbol in enumerate(pixels):
            image.putpixel((x + offset, y), palette[symbol])
    return image, palette


def readback(path, expected, palette):
    with Image.open(path) as opened:
        assert opened.format == "PNG"
        assert opened.mode == "RGBA" and opened.size == SIZE and opened.n_frames == 1
        opened.load()
        assert opened.tobytes() == expected.tobytes()
        alpha = opened.getchannel("A")
        histogram = alpha.histogram()
        assert histogram[0] < 256
        symbols = {color: symbol for symbol, color in palette.items()}
        used = set()
        rows = []
        for y in range(16):
            row = "".join(symbols[opened.getpixel((x, y))] for x in range(16))
            rows.append(f"{y:X} {row}")
            used.update(row)
        legend = " ".join(f"{symbol}=#{bytes(color).hex().upper()}"
                          for symbol, color in palette.items() if symbol in used)
        stats = f"visible={256 - histogram[0]} partial={sum(histogram[1:255])} bounds={alpha.getbbox()}"
        return opened.copy(), [stats, legend, "  0123456789ABCDEF", *rows]


def preview(icons):
    scale = 6
    cell = (144, 132)
    background = (44, 43, 42)
    sheet = Image.new("RGB", (4 * cell[0], 4 * cell[1]), background)
    draw = ImageDraw.Draw(sheet)
    for i, icon in enumerate(icons):
        x = (i % 4) * cell[0] + 24
        y = (i // 4) * cell[1] + 12
        for cy in range(4):
            for cx in range(4):
                px, py = x + cx * 24, y + cy * 24
                color = (76, 74, 71) if (cx + cy) % 2 else (68, 66, 64)
                draw.rectangle((px, py, px + 23, py + 23), fill=color)
        enlarged = icon.resize((16 * scale, 16 * scale), Image.Resampling.NEAREST)
        sheet.paste(enlarged, (x, y), enlarged)
        draw.text((x + 48, y + 99), f"{i + 1:02}", fill=(224, 219, 207), anchor="mt")
    sheet.save(OUT / "preview.png")


def main():
    assert len(ICONS) == 16
    prepared = []
    for number, (name, colors, rows) in enumerate(ICONS, 1):
        try:
            prepared.append(sprite(colors, rows))
        except (AssertionError, KeyError, ValueError) as error:
            raise ValueError(f"{number:02} {name} {error}") from error

    matrices = ["PNG 回读矩阵 / 16×16 RGBA / 1 frame",
                "坐标从 0 开始，bounds 按左、上、右、下排列，右和下为开区间。",
                "颜色表为 #RRGGBBAA。visible 统计 alpha > 0，partial 统计 0 < alpha < 255。", ""]
    reopened = []
    for number, ((name, _, _), (image, palette)) in enumerate(zip(ICONS, prepared), 1):
        path = OUT / f"{number:02}.png"
        image.save(path)
        result, text = readback(path, image, palette)
        reopened.append(result)
        matrices.extend([f"[{path.name}] {name}", *text, ""])

    (OUT / "matrices.txt").write_text("\n".join(matrices), encoding="utf-8")
    preview(reopened)
    print("Verified all 16 PNG files.")


if __name__ == "__main__":
    main()
