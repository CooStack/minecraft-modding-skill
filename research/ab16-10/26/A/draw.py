"""逐格手绘的 16 件背包物品。运行此文件即可重建本目录的输出。"""

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


SIZE = 16
ROOT = Path(__file__).resolve().parent
TRANSPARENT = (0, 0, 0, 0)


@dataclass(frozen=True)
class Sprite:
    name: str
    palette: dict[str, str]
    rows: str


SPRITES = (
    Sprite("下界合金剑", {
        "D": "#28232b", "S": "#39333e", "M": "#4b424e", "L": "#615561",
        "H": "#7d6b76", "G": "#53464a", "B": "#37282c", "W": "#6b4840",
        "T": "#936451",
    }, """
        ................
        ..............LD
        ............HMLS
        ...........HLMS
        ..........HLMS
        .........LMMS
        ........LLMS
        .......LLMS
        ....SL.LMS
        ....DGLMS
        .....SGSD
        ....TWDSGD
        ...TWBD.SD
        .STWBD
        .LGBD
        ..DD
    """),
    Sprite("石斧", {
        "D": "#34343a", "S": "#505058", "M": "#686871", "L": "#82828a",
        "H": "#a1a0a3", "K": "#462c25", "W": "#795033", "T": "#ad7d4a",
        "E": "#cca067",
    }, """
        ................
        ..........LS
        ........LHHMS
        .......HHLMMST
        ......HHLMMSEWK
        .....HLLLMSTTWK
        .....LLMLSSDTK
        .....SLSSDDTWK
        ......D...TWK
        .........TWK
        ........EWK
        .......TWK
        ......WWK
        .....TWK
        ....TWK
        ....WK
    """),
    Sprite("金锄", {
        "D": "#523721", "S": "#986119", "M": "#c89122", "L": "#ebb942",
        "H": "#ffe387", "K": "#4d3225", "W": "#794e30", "T": "#af7d4a",
    }, """
        ................
        .........HHLMS
        ......HHLMLHLMS
        ....HHLMMSSMMS
        ...HLMSSD..MSD
        ..LLSD.....TWK
        ..MSD.....TWK
        ..........TWK
        .........TWK
        ........TWK
        .......TWK
        ......TWK
        .....TWK
        ....TWK
        ...TWK
        ...WK
    """),
    Sprite("深色橡木树苗", {
        "D": "#233621", "S": "#364b28", "M": "#4c642f", "L": "#6b823b",
        "H": "#8d9b4b", "B": "#413128", "T": "#695039", "W": "#987451",
    }, """
        ................
        ......LL..ML
        .....LHMLLMS
        ...MLHLMMMLMS
        ..LHLMLSSMLMS
        .MLMMLSMSMLHLM
        .LMMSMDSMMMLMS
        ..SMDDSDTSDMS
        ...D.BW.W.BD
        ......BWBW
        .....BWTB
        ......WTB
        ......TWBT
        .....TWTWB
        ....TBB.WBT
        ................
    """),
    Sprite("角珊瑚扇", {
        "D": "#704726", "S": "#986b2b", "M": "#c19430", "L": "#ddad39",
        "H": "#eed062",
    }, """
        ................
        ................
        ................
        ...H.....HL
        ..HML..L.LM.L
        .L.MS..HLL..HL
        .HL.M.LMLS.LM.L
        ..LMMS.MS.LMSLM
        .L.LMMS.MMS.LS
        ..LMMS.MSSLSM
        ...L.SMSMMLS
        .....LSMSS
        ......MSD
        .......SD
        ................
        ................
    """),
    Sprite("失活的气泡珊瑚扇", {
        "D": "#504a4d", "S": "#6b6362", "M": "#827977", "L": "#a0948d",
        "H": "#b7ab9f",
    }, """
        ................
        ................
        ................
        .......HL
        ..HL..LHM....L
        .HML.HMLS..HLM
        .LMS.LMS..LHMSS
        ..MSL.MMS.LMSML
        .HLMSM.SMLS.LMS
        .LM.SMMLMS.MSD
        ...LMS.SLMMSS
        ....LMSMMSMD
        ......MSMD
        .......SD
        ................
        ................
    """),
    Sprite("斑驳铜灯笼", {
        "D": "#44302d", "S": "#704739", "M": "#9a6047", "L": "#c1835c",
        "H": "#e4ad7a", "V": "#478474", "T": "#68a08a", "t": "#325c55",
        "O": "#a36535", "A": "#db9347", "F": "#ffc769", "G": "#ffe6a5",
    }, """
        ................
        .......LD
        ......HMSS
        ......M..D
        ......LMSS
        .....HTVMMS
        ....HLVVVLMS
        ...HMSTttMSSD
        ....LGGFAOLSD
        ....VGGGFAOSD
        ....TFGGGAFSD
        ....VAFGFAOSD
        ....LMAFAOSD
        ...HTMLLMMSSSD
        ...VtMSSSDDDD
        ....DDDDD
    """),
    Sprite("涂蜡氧化铜链", {
        "D": "#234d49", "S": "#346961", "M": "#488578", "L": "#66a597",
        "H": "#8cbaaa", "W": "#b1c6ad",
    }, """
        ................
        ............HMS
        ...........WH.SD
        ..........HLS.MD
        ..........M..LS
        .........ML.MM
        .........SLMS
        ........HLDS
        .......HLM
        ......HLDM
        ....HLDMS
        ...HL.ML
        ..HL..SM
        .HL..MS
        .SM.MS
        ..MSD
    """),
    Sprite("蓝色染色玻璃板", {
        "D": "#263975d9", "S": "#304a9ac8", "M": "#3559b595", "B": "#4166c4a3",
        "L": "#5873cdd1", "H": "#819ce2df", "R": "#7795deac", "E": "#a0b6ead9",
    }, """
        ................
        ...........LS
        ........HLLMDS
        .....HLLBBMMDS
        ...HLBBRMMMMDS
        ...LBREMMMMMDS
        ...LREMRMMMMDS
        ...LRMRMMMMMDS
        ...LBMMMMMMMDS
        ...LBMMMMRBMDS
        ...LBMMMRMMMDS
        ...LBMMMMMSSSD
        ...LBMMSSSDD
        ...LSSSDD
        ...SDD
        ................
    """),
    Sprite("品红色坐垫", {
        "D": "#542044", "S": "#772758", "P": "#932663", "M": "#ab3a79",
        "L": "#c34c8d", "H": "#d66aa0", "E": "#e487ac", "T": "#832b65",
    }, """
        ................
        ................
        ................
        .......LHLM
        ....LLHHEHLLP
        ...LEHHLLMLLLP
        ..LHHLMLLMMMLMP
        .LMHHMLTMLLMLMPS
        .MMLLMMTMLLLMPS
        .SPMMLLMLMMPMMSD
        ..SPPMMMMMPMMSD
        ...DSMPPPPMSD
        .....DSSSSD
        ................
        ................
        ................
    """),
    Sprite("灰色挽具", {
        "D": "#302927", "S": "#47464a", "M": "#5f6065", "L": "#76777c",
        "H": "#929296", "E": "#afacaa", "k": "#483128", "b": "#6f4c39",
        "w": "#9a7553", "u": "#c1a479",
    }, """
        ................
        ................
        ...LH......LH
        ..LHEM....LHMS
        ..MLLMMSSMLLMS
        .kMLLMLMMLMLMMD
        .bHMMLLMLLMMMSD
        .DwbMLMMMMMbuSD
        ..DubSLMMMSuwD
        ...wbkSSSD.kwD
        ...bwk.DD..kwD
        ...bwD.....kwD
        ...u.D.....u.D
        ...ukD.....bkD
        ....DD......D
        ................
    """),
    Sprite("诡异菌索", {
        "D": "#204745", "S": "#286057", "M": "#2c8172", "L": "#39a592",
        "H": "#6ac1a5",
    }, """
        ................
        ................
        ........H
        ...H....L...L
        ...L....L..HM
        ...LM..HMM.LM
        .H..M..LM..MS.H
        .L..ML.LM..MS.L
        ..L..M.MS..MM.M
        ..MM.M..M.LM.M
        ...M..M.M.M.LS
        ....M.M.M.S.M
        .....S.SMS.M
        ......SMDMMS
        ....SSDM..DSD
        ................
    """),
    Sprite("暖水海底废墟地图", {
        "D": "#69452e", "S": "#976747", "M": "#bb8b5c", "L": "#d3af7e",
        "E": "#eed1a0", "H": "#f6e3b9", "P": "#dbc28c", "W": "#82aaac",
        "B": "#6695a0", "F": "#c59a59", "A": "#ebc780", "O": "#9e7144",
    }, """
        ................
        ................
        ..LM.....LMES
        .MEHSLEHHHEELD
        .LHEEHHHHEEEPES
        ..LHHEEHPPPPWBS
        ..MHEEEPWBWBWBD
        ..SHEEPBFAAFBBD
        ..SMHEWBAFWABWS
        ...LHEPBFOBFWBD
        ...MHEPWWBBWWPS
        ...SLEEWBBWWPEM
        ....MHEEPPEELMD
        ....MSLEELLMSD
        .....DSMMSSD
        ................
    """),
    Sprite("烈焰人刷怪蛋", {
        "D": "#61321e", "S": "#8f4a24", "M": "#b76532", "L": "#c98241",
        "R": "#dc9653", "A": "#e7ab50", "G": "#f5c557", "H": "#ffe087", "C": "#704124",
    }, """
        ................
        ................
        .........RLS
        .......LRRLLMS
        ......LRALGHAMS
        .....LHHLLGGCMS
        .....RAGLMAACMS
        ....RLLLMMSMGLSD
        ...LLMAAGMMAALSD
        ...RAALGLMLMMSD
        ..LHGALMGLSMMSD
        .RLAALMSGAMMSD
        .MLLMMMMSMMSD
        .SMMMMAMMSSD
        ..DSSSSSDD
        ................
    """),
    Sprite("铁鹦鹉螺铠甲", {
        "D": "#393a40", "S": "#515961", "M": "#6a737a", "L": "#8a9296",
        "P": "#aeb3b3", "H": "#ced0c9", "E": "#e1ded3", "w": "#7f5c4c",
        "b": "#4e3c37", "u": "#ad8765",
    }, """
        ................
        ................
        .......HPPLM
        .....HEHHPPMLS
        ....HEHPPPLMPLS
        ...HPHPLMSSSPLS
        ..HPPPLSHHPSLMS
        ..PPPLMSPMPMLMS
        ..LPPMMSMSSMMSD
        ..MLPPLSSMSSDwD
        ...SLPPPLLLSubD
        ...DMMLLMMSuwD
        ....DSSMMSwubD
        ......DbD.bD
        ................
        ................
    """),
    Sprite("生牛肉", {
        "D": "#692635", "S": "#963544", "M": "#ba4855", "L": "#d66068",
        "H": "#e78583", "P": "#ee9b93", "E": "#f3b9a4", "F": "#d8847a",
    }, """
        ................
        ................
        ..........PEF
        .......LHEEFFL
        ......LHEFLHPFS
        .....LHPFLMMLPS
        .....LFHHMMLLHSD
        ....LHFHMLHFHMSD
        ...LHFLLHMLMSD
        ..LHFMLHLMMSD
        .LHEHLHLLMSD
        .HFHHMLMMSD
        .MFLLMMMSD
        .SLPFMSD
        ..DSSDD
        ................
    """),
)


def paint(sprite: Sprite) -> tuple[Image.Image, dict[str, tuple[int, int, int, int]]]:
    rows = sprite.rows.strip().splitlines()
    if len(rows) != SIZE:
        raise ValueError(f"{sprite.name} 有 {len(rows)} 行，预期 {SIZE} 行")
    palette = {symbol: ImageColor.getcolor(color, "RGBA") for symbol, color in sprite.palette.items()}
    colors = {".": TRANSPARENT, **palette}
    if len(set(colors.values())) != len(colors):
        raise ValueError(f"{sprite.name} 的色符有相同 RGBA")

    image = Image.new("RGBA", (SIZE, SIZE))
    for y, raw_line in enumerate(rows):
        row = raw_line.strip()
        if len(row) > SIZE or set(row) - colors.keys():
            raise ValueError(f"{sprite.name} 第 {y + 1} 行无效：{row!r}")
        for x, symbol in enumerate(row):
            image.putpixel((x, y), colors[symbol])
    return image, colors


def main() -> None:
    # 两张明暗底对照合在一个评委预览中，保留原图的像素边缘。
    zoom = 5
    tile = 102
    margin = 12
    gap = 12
    width = tile * 4 + margin * 2
    height = tile * 4 + margin * 2
    preview = Image.new("RGB", (2 * width + gap, height), "#7c818c")
    draw = ImageDraw.Draw(preview)
    draw.rectangle((0, 0, width - 1, height - 1), fill="#202534")
    draw.rectangle((width + gap, 0, 2 * width + gap - 1, height - 1), fill="#e9e4da")
    report = ["# PNG 回读矩阵", "", "坐标从左上角起，`.` 对应 `00000000`。",
              "矩阵与色表均逐像素核对实际导出的 PNG。SHA-256 来自导出文件。", ""]

    assert len(SPRITES) == SIZE
    for index, sprite in enumerate(SPRITES, 1):
        image, colors = paint(sprite)
        path = ROOT / f"{index:02}.png"
        image.save(path, format="PNG", compress_level=9)

        with Image.open(path) as exported:
            exported.load()
            assert exported.format == "PNG" and exported.mode == "RGBA"
            assert exported.size == (SIZE, SIZE) and exported.n_frames == 1
            bounds = exported.getbbox(alpha_only=True)
            assert bounds and exported.tobytes() == image.tobytes()
            rgba_to_symbol = {rgba: symbol for symbol, rgba in colors.items()}
            rows = ["".join(rgba_to_symbol[exported.getpixel((x, y))] for x in range(SIZE))
                    for y in range(SIZE)]
            used = set().union(*rows)
            count = sum(SIZE - row.count(".") for row in rows)
            sha = sha256(path.read_bytes()).hexdigest()
            report += [f"## {index:02} {sprite.name}", "",
                       f"可见像素 {count}，非透明包围盒（右下不含）`{bounds}`。",
                       f"SHA-256 `{sha}`", "",
                       "色表 " + " ".join(f"`{symbol}={bytes(rgba).hex().upper()}`"
                                          for symbol, rgba in colors.items() if symbol in used),
                       "", "```text", *rows, "```", ""]

            magnified = exported.resize((SIZE * zoom, SIZE * zoom), Image.Resampling.NEAREST)
            col, row = (index - 1) % 4, (index - 1) // 4
            x = margin + col * tile + (tile - SIZE * zoom) // 2
            y = margin + row * tile
            for offset, ink in ((0, "#a0a8be"), (width + gap, "#54514c")):
                preview.paste(magnified, (x + offset, y), magnified)
                draw.text((x + offset + SIZE * zoom // 2, y + 91), f"{index:02}",
                          fill=ink, anchor="mm")

    (ROOT / "pixel-matrices.md").write_text("\n".join(report), encoding="utf-8", newline="\n")
    preview.save(ROOT / "preview.png", format="PNG", compress_level=9)


if __name__ == "__main__":
    main()
