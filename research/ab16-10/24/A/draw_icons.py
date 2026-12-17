"""Render the hand-placed pixels and write matrices decoded from the exported PNGs."""

from argparse import ArgumentParser
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


# Each character places one pixel. An omitted row ending is transparent.
ART = [
    ("蜘蛛眼", "d:3a171d s:612328 r:90232b m:ba2e38 c:e04449 h:fb6060 l:ffa08b w:ffdfbf b:9b5845 k:bd7950", """
.
.
......ddd
....ddsssdd
...dsmccmrsd
..dsclwwhcmsd
.dsmcllhccmrsd
.dsccchccmrrsd
.dsmccmmrrrssd
.dsrmmrrrsssd
..dsrrrrssd
..dbssssd
...dkbbd
....dd
.
.
"""),
    ("鱿鱼刷怪蛋", "d:18202b s:283443 b:374c62 m:465e76 h:58728a l:718a9e t:273c49 c:42696b a:598180", """
.
......dddd
.....dhmmmd
....dlhhmmmd
....dhacmmbd
...dmhccmmbbd
...dhhmmhcsbd
...dhmbmcatsd
..dmbccmmctssd
..dmbacmhmbssd
..dmmbbmbbtssd
..dbbmmbbttssd
...dbbbtctssd
....dsstssdd
......dddd
.
"""),
    ("失活的脑纹珊瑚", "d:40404a s:59565b b:777174 m:928a83 h:aca195 l:bcb3a3", """
.
....ds...sd
...dhbd.dmhd
..dlhmd.dbmbd
..dhbmdddhshdd
..dhsmlhbbsmmd
.ddhshsbmbsmmd
.dmlhhsbmhhmmd
..dbsbmmshsbd
...dbbsmbsbd
....dsbmbsd
....dmmbbd
.....smbsd
.....dhbsd
....dmbsbd
.....ddd
"""),
    ("火珊瑚扇", "d:591d2c s:922432 r:ba2637 m:dd3745 h:f45453 l:ff7466", """
.
...........r.l
..l...r...hmhh
.hmh.lmh..hm.hm
.hmr.mh.h.hhmmr
..hmrmrhm.mrmr
.r.hmrmhr.rmsmd
.mhmmrmrhhmmmd
..rmhsrrmrmsd
...rmrhmrmrd
....dmmmdrd
.....srmrd
......dmsd
......dmrd
.....drsd
......dd
"""),
    ("斑驳铜栏杆", "d:27464b s:315b5e b:427b77 m:52958a h:72ae9d l:91c3aa p:986b53 c:b78a6b", """
.hh..hh..hh..hh
.lmd.lbd.lmd.lbd
.ms..hb..hs..ms
.cs..ms..mp..ms
.hbmmhlmmhmhmhb
.mbsbmhsbmmsbmd
.sd..mb..ps..mb
.bs..cs..hs..hb
.hb..ms..ms..hs
.ms..hb..cs..ms
.hbmmhlmmhmhmhb
.mbsbmhsbmhcbmd
.sd..mb..mp..mb
.cs..hb..ms..cs
.mb..ms..hb..ms
.dd..dd..dd..dd
"""),
    ("红色灌木", "d:51222a s:6a262b r:902c32 m:b03439 h:cd4943 l:e0644e o:e9825f b:815144 t:b37954", """
.
......ss
.....rhmrs..rs
.r..rhomms.rhs
rhm.rhlsmrmlms
shhmsmhhrrhlmr
.rhmllmsmrrhhs
..smmshrllsrs
.srhrrrhmhms
.rmmrhmrsrmhms
..ssrmmsmdrrrs
....dsrsbrsss
.....dtbsb
......tbd
......tbd
.....dbd
"""),
    ("矮枯草", "d:594339 s:795638 b:9a7448 m:b78d55 h:ccb078 l:e6ce94", """
.
.
.
.
.
.
......l
..h...hm....l
..lh..lms..hh
...hms.hb.lmb
.h..hb.lm.hm
.lh..mbhbbm..h
..hbb.hmhb.hhb
...sbbmhmbbbd
......hbmb
.....dsbd
"""),
    ("高枯草", "d:5f4638 s:7e5b3e b:a07b4d m:b89360 h:d0ae73 l:e7ca8a", """
.......l
.......mh..l
...l...hm..hs
....h..lbs.hm
....hm..hb.hh
.....hb.lm.hm
..h..lmbhblb
..lms.hmhmbs
...hmb.lhmb.h
....hbm.hm.hmb
.l...hbmmbllbs
..hb..shmlms
...hbs.hmhs..h
....sbbhmbmhbs
......hmhms
......dbsd
"""),
    ("金剑", "d:70472d o:a3612d s:ba7726 b:dd9c2c m:efb93a h:ffd75b l:fff294 w:ffffc5 g:624138 r:946345", """
..............s
............hhb
..........hlwlb
.........hlwlbs
........hlwlbs
.......hlwlbs
......hlwlbs
..s..hlwlbs
..lbhwwlbs
...lbhhbs
...gmbbds
..rrgbsbo
.sbgg.bsbd
hlmgg..odd
obbg
.dd
"""),
    ("铜火把", "d:533c30 s:764930 b:a06542 m:c68a58 h:eab87a c:915840 k:c8784d o:e49b68 t:23665c r:279082 g:39b39a l:6ee3b5 w:ccffd4", """
...........g
..........lg.r
.........glgrg
.........lwlgg
........rlwwgr
........tlwlgt
........tgggtt
.......okckt
.......hock
......hmcs
.....hmcs
.....hms
....hmbs
...hmbs
..hmbs
..dsd
"""),
    ("丛林神庙地图", "d:755035 s:9a7048 b:bc925d m:dfb880 l:eacc96 w:f5dda3 j:748448 g:526b40 v:435139 r:74736a h:a39e85 p:b15d4b", """
.
...ddd......ddd
..dlwlddddddlwld
..dwllsssssslwld
..dwmbllllllmwd
..dwlljgjwjjlwd
..dwgjjvjjhjlwd
..dwlwjvjhrhwwd
..dwlljwhrgrhlwd
..dwllwhrvdrrlwd
..dwmjwhvddvrlwd
..dwlwlwlllwllwd
..dwlpwllllwwlwd
..dlwldssssdwlld
...ddd......ddd
.
"""),
    ("白色坐垫", "d:6d6970 s:8e8791 b:ada4a8 m:c9c1c0 h:e1dcd7 l:f2eee6 w:fffcf1 a:d5cabe", """
.
.
.......ddd
.....ddmhmdd
...ddlwwwwhld
..dlwwlwwwwwld
.dhwllhllwwwlhd
dhllhllhllwwlhbd
dhlllmhlhlllhhad
dmhllhhhllmmaabd
dbmhhhhmmhaabbsd
.dbmmmmaaabssdd
..ddbbsssssdd
....ddddddd
.
.
"""),
    ("粉红色挽具", "d:512d36 s:773c49 b:994d60 m:c65d78 h:e7819b l:f7a5b9 w:ffc9d1 o:94653d g:cb9851 y:f9d685", """
.
....dd....dd
...dlhddddhld
..dlwhmmmhwhld
..dlhbbssbhhhd
..dhhbd..dbmhd
..dmhbddddbmhd
..dhhmyggbhhmd
..dmmbysgmhmmd
..dsbbyoobmbsd
...dhbd..dbhd
...dmd....dsd
...dmd....dsd
...dmbd..dbsd
....ddd..ddd
.
"""),
    ("鲑鱼桶", "d:353540 s:525663 b:747c88 m:9ba4a7 h:b9c4c2 l:d6ded4 w:ebf0e5 q:2f636d t:468c96 a:76b3b6 r:9d3e36 c:c95c4a f:e9826b p:ebb298 e:572e2f", """
.
.........r.r
........cfrc
...dddddfrcdd
..dhlhhqfcmbhd
.dhwtaqfcffqtld
.dlwatfpfrtthhd
.dhlafpcrqtllmd
..dbfepcqhhmbd
..dblprmhhlbsd
..dbhllhhmmbsd
..dbhhmmmmbbsd
...dbmmmbbbd
...dbbbbsbsd
....ddddddd
.
"""),
    ("牡丹", "d:572838 s:84374f r:ad4666 m:d3587b h:e7779a l:fa9eb1 p:ffbec6 k:314a32 b:42663d g:5d8246 a:7e9956", """
.
.....rm.r
....rmhhrm
...rmphlhhr
..rmhlmrhlms
..srlmhhmmrs
...srmhmhrsr..r
....srmmrsrmhhms
.ag..ksk.smlhrms
..gagkb.rmhlmhrs
...ggag.srhhmrs
....bggbkbsrs
.....kbgbgagg
.....bbgagbg
.....gkbgb
.....kbk
"""),
    ("激活铁轨", "d:443637 s:5e4842 b:816254 m:9b775e h:929098 l:b2afb1 w:d4cecb k:623033 r:8c3235 c:ac4647", """
...lhd....lhd
...lhd....lhd
.ddwhdrkkrwhds
.bblhdmcrmlhdsd
.sslhdsrrslhddd
...lhd....lhd
.kkwhdkrrkwhdk
.rclhdkssklhdcr
.kkwhdrkkrwhdk
...lhd....lhd
...lhd....lhd
.ddwhdrkkrwhds
.bblhdmcrmlhdsd
.sslhdsrrslhddd
...lhd....lhd
...lhd....lhd
"""),
]


OUT = Path(__file__).resolve().parent
CLEAR = (0, 0, 0, 0)


def hand_drawn_frames():
    for i, (name, colors, grid) in enumerate(ART, 1):
        palette = {".": CLEAR}
        for entry in colors.split():
            symbol, hex_color = entry.split(":")
            palette[symbol] = ImageColor.getcolor(f"#{hex_color}", "RGBA")
        rows = grid.strip().splitlines()
        if len(rows) != 16 or any(len(row) > 16 for row in rows):
            raise ValueError(f"{i:02d} {name}: grid dimensions {[len(row) for row in rows]}")
        pixels = [palette[pixel] for row in rows for pixel in row.ljust(16, ".")]
        yield i, name, palette, pixels


def readback(path, palette, original):
    with Image.open(path) as png:
        if (png.format, png.mode, png.size, png.n_frames) != ("PNG", "RGBA", (16, 16), 1):
            raise ValueError(f"{path.name}: invalid export format")
        rgba_bytes = png.tobytes()
        pixels = [tuple(rgba_bytes[i:i + 4]) for i in range(0, len(rgba_bytes), 4)]
        bbox = png.getbbox(alpha_only=True)
    if pixels != original or bbox is None:
        raise ValueError(f"{path.name}: empty image or mismatched readback")
    by_rgba = {rgba: symbol for symbol, rgba in palette.items()}
    symbols = "".join(by_rgba[rgba] for rgba in pixels)
    rows = [symbols[start:start + 16] for start in range(0, 256, 16)]
    histogram = sorted(set(symbols), key=lambda symbol: list(palette).index(symbol))
    legend = " ".join(
        f"{symbol}=#{bytes(palette[symbol]).hex()}" for symbol in histogram
    )
    info = (
        f"可见像素 {sum(rgba[3] > 0 for rgba in pixels)}/256，"
        f"Alpha {sorted({rgba[3] for rgba in pixels})}，"
        f"可见包围盒 {bbox}（左上含，右下不含）"
    )
    return [info, legend, *rows]


def save_preview(images):
    # Show each original on light and dark swatches without interpolating pixels.
    cell_width, cell_height = 146, 93
    preview = Image.new("RGB", (cell_width * 4, cell_height * 4), "#e1dad0")
    pen = ImageDraw.Draw(preview)
    for index, image in enumerate(images):
        x, y = index % 4 * cell_width, index // 4 * cell_height
        pen.text((x + 8, y + 4), f"{index + 1:02d}", fill="#302b27")
        enlarged = image.resize((64, 64), Image.Resampling.NEAREST)
        for offset, color in ((8, "#eeeae3"), (74, "#33353b")):
            box = (x + offset, y + 20, x + offset + 64, y + 84)
            preview.paste(color, box)
            preview.paste(enlarged, box[:2], enlarged)
    preview.save(OUT / "preview.png", format="PNG")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="also make the review contact sheet")
    args = parser.parse_args()
    frames = list(hand_drawn_frames())
    images = []
    report = ["第 24 轮 A 组 · 由各 PNG 重新解码 · 每行 16 格，. 为透明", ""]
    for i, name, palette, pixels in frames:
        path = OUT / f"{i:02d}.png"
        png = Image.new("RGBA", (16, 16), CLEAR)
        png.putdata(pixels)
        png.save(path, format="PNG")
        matrix = readback(path, palette, pixels)
        report.extend([f"{path.name} {name}", *matrix, ""])
        images.append(png)
    (OUT / "readback.txt").write_text("\n".join(report), encoding="utf-8")
    if args.preview:
        save_preview(images)


if __name__ == "__main__":
    main()
