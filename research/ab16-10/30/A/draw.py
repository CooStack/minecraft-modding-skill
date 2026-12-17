"""用 Pillow 逐格落笔、导出和回读本轮 A 组的独立手稿。"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


ROOT = Path(__file__).resolve().parent
SIZE = 16
CLEAR = (0, 0, 0, 0)
HEX = "0123456789abcdef"

# 每行首字符是起笔横坐标（十六进制），其后每字符是一格。
# 单独的点表示整行透明，行内的点表示留空，未写的像素仍为初始透明。
SPRITES = (
    ("美西螈刷怪蛋", "H:ffede2 L:f6cfbd M:eda9a9 S:cf7f89 D:964d68 R:9b345c P:db5084 F:f380a0 E:522e49", """
    . 7HHL 5LHHHLL 4LHHLLLLM
    4LHLLMMLMS 3MLHLMLLLMMS 3PFMLLLLLMFP 2MPPFMLLLMFPRD
    2SMPPLEMLEPRSD 2SMFMLLMLSFPDS 2SMSMLPSLMMSSD 2DMSSMMMLMSSDD
    3DMMSMMSSSDSD 4DSSSSSSSDD 6DDDDDD .
    """),
    ("旋风人刷怪蛋", "H:a2bbc0 L:819fa8 M:658791 S:4d626d D:344352 F:e7e6d6 C:b2ccc4 T:7fafae E:354550", """
    . 7HHL 5LHHHLL 4LHHLLLLM
    4LHLTLLCMS 3MLHLCCLTLMMS 3MLMLFFMFFLMS 2MMLMFFLFFMLSD
    2SLMMEELLEEMSD 2SMTCMLLLMMSDS 2SMSTCCCTTMSSD 2DMLMMTSMLLCSD
    3DMTCCLCCCTSD 4DSSSTTTSDD 6DDDDDD .
    """),
    ("苦力怕刷怪蛋", "H:bacc75 L:9fb95c M:7fa04c S:52783b D:374c30 C:5e903f F:adca62 E:304032", """
    . 7HHL 5LHHMHL 4LHHLLFLM
    4LHFFCLLMS 3MLLMFLMFLCMS 3MCFLMMLLLMCS 2MMCFEEFLEEMSD
    2SLMMEELLEEMSD 2SLFMLLEELMMDS 2SMMCFEEEEMSSD 2DMMSMEMMECMDD
    3DMLCCMCMSSSD 4DSSMSSSSDD 6DDDDDD .
    """),
    ("铜剑", "H:ffe0aa L:f7b777 M:d78652 S:ad5d3e D:773b35 F:e89b66 C:bd7657 W:906349 B:57382e G:41292b", """
    . eLS cLHMD bLHFMD
    aLHFMD 9LHFMD 8LHFMD 3S...LHFMD
    3ML.LHFMD 3SMLHFMD 4SFMMDD 3WGSMDS
    2WGBDMS 1CGB.DSD 1SB....D .
    """),
    ("铁斧", "H:f2eee1 L:dadcd8 M:b9c4c2 S:859797 D:4e5d61 J:6c7775 W:af8055 C:8e603f B:60412f G:402e2b", """
    . 5JMD 4LHLMSD 3LHHMLLSD
    2JHHLMSLLSD 2JHLMMLJSLS 2DLMMSDDCJD 3DSSDJBWCG
    4D..BWCG 6BWCG 5BWCG 4BWCG
    3BWCG 2BWCG 2CGG .
    """),
    ("下界合金镐", "H:9b8e98 L:7c707d M:5f535f S:493e4b D:312936 J:4f4652 W:a77953 C:80563c B:5d4032 G:402e2b", """
    . 6LLMLM 4MLHMMLLML 4DSSJHMMMSSL
    7DSSMLJML 7BWGDSMLM 6BWCG.DJM 5BWCG..DSL
    4BWCG...DSM 3BWCG.....SD 2BWCG......D 1BWCG
    1WCG 1CG . .
    """),
    ("深色橡木门", "H:93653c L:7c512d M:633e23 S:4c301c D:36231a T:b9894a J:825a37", """
    . 3LLHLLHLLM 3LMLMMMLMS 3LSDMSDMSD
    3LSMMLMMMD 3LSMLMMLMD 3LJLLLJLSD 3LMLMMTJMD
    3LMLMMLMMD 3LSDMSDMSD 3LSMMLMLMD 3LSMLMMLMD
    3LJLLLJLSD 3LMLMMSMMD 3MSSMSSSSD .
    """),
    ("悬挂式苍白橡木告示牌", "H:edece1 L:d7dacd M:c1c6bb S:a3aba2 D:737f7a A:59615e B:818b83 C:aab3a9", """
    . 4C.....C 4BC...BC 5CB.BC
    5BC.CB 5BC.CB 4AB...AB 2LHHLLLHLLLLM
    1LHLLLMMHLLMMS 1HLLMLLLLMMLMS 1LLLLMLLLMLMMS 1LMLLLLLMMMLMS
    1MLLLMMLLLMMMM 1SSMSSSMSSSSSD . .
    """),
    ("涂蜡锈蚀铜链", "H:99c3a8 L:67a88d M:488b78 S:35695e D:294d47 K:b77d5c T:94684f B:735449", """
    . aLHHSK 9LM..SD 8LM...SD
    7HM...LSD 6HM...SMD 6LS.TMSD 6LDHMSD
    5MMLMD 4HSMMS 3LHSDLB 2LM..LT
    1LK...MS 1HS..KSD 1LMHMMD .
    """),
    ("火珊瑚", "H:f87956 L:ed5144 M:cc322e S:a62230 D:751f32 T:b93836 B:5b2435", """
    . 5HL...L 4LM...HM 2HM.M...MS..HL
    2LS.LH..MS..MS 2MS.ML..ML..SM 3LM.LS.HL..MS 1LM.MLMS.LM.HLM
    1MS.LSLM.LMLSML 2LHMS.MLMSLMSL 2MLSM.MLTSM.HL 1HLMSLMSMSLSMLS
    1MLSMMSMLSMMSSM 2SMLMMSMMLMSSD 3DSMSDSMSDSSD 5BDDBDDDB
    """),
    ("橙色坐垫", "H:ffc16a L:f5a044 M:e9862b S:cb5d22 D:a64722 B:793620 T:e47a2a", """
    . . . 4LHLHLLLM
    2MLHHLLLLHLLMS 1LHLLLLLMLLLLLMS 1LHHLMLLLLLMLLMS 0MLLLLMLLMLLMLMMS
    0MLLMLLLMLLLLLMMS 0SMMLLLLMLLLLMMTS 1DMMTTMMTMMTMSD 1STSSSSSSSSSSDB
    2DSSDTDSSSDDDB 3BDDBDDDDDB . .
    """),
    ("淡蓝色挽具", "H:b3dce6 L:83bbd3 M:559bc0 S:40759c D:2f4a6c A:a87853 T:805437 B:513b36 F:dbdcce J:a1a9a2 K:56646a", """
    . 4DLL 2DLLHLM 1DLHLLMSLLLS
    1LLHLMMMLHLLMS 0SLLLMMMHLLLLMMSD 0SLLMMSLLLMLMMSSD 1DMMMSLLMMSMSSDD
    2BATALMMSTAABDB 2DTTDTMHSTTTBDD 2DTB.DLHSTD.DBD 2DT...SHSTB..D
    2DB...SHSTB 2DB..BTJFFKB 2BDATB.KJFJB 8TKKB
    """),
    ("黄色染色玻璃板", "H:fff1a0b8 L:ffde70a1 M:e2b84086 S:c995328b D:b783306e P:efcd454c Q:fff1957c R:f6d86d65", """
    . 3LHHLLLLLLM 3LQPPPPPPPS 3HPQQPPPPPS
    3LPQQPPPPPS 3LPPQPPPPPS 3LPPPQPPPPS 3LPPPPPPPPS
    3LPPPPPPPPS 3LPPPPPRPPS 3LPPPPPPRPS 3MPPPPPPPPS
    3MPPPPPPPPS 3MSSMMMSSSD . .
    """),
    ("沙漠村庄地图", "H:fcdfaa L:f0cc91 M:dcae75 S:b68154 D:855d43 B:62413a V:9b6247 T:c58f54 R:b26f49 C:fae7b6", """
    . 3HHC 2CHLHHHCCLHCH 1LHLHHHLLHCLHL
    1SMLLHLHTTHLLS 2DBLVCVLTVCLM 2SBLVVVLTVVLM 2SBLHLHTTLHLMT
    2SBLTTTTTTLLMT 2SBLHLHTLVCVMT 2SBLVCVTLVVVMT 2SBLVVVRTLLMMS
    1LHLHLLLMLLMMSB 1CHLLMLMMLMMSDB 2SDDDSDDDSDDDB cBB
    """),
    ("苍白橡木树苗", "H:e5e2d4 L:cdd0c3 M:b5bdb2 S:8e9a91 D:6c7874 T:938675 W:7c6e61 B:584d48", """
    . 7LH 5MLHLL.M 3LMLLMH.LHLM
    2LHLM.LL.LHLLS 2LLSMLM.L.LMLS 2SLMSSM.WSHMLS 2M.SLMMSM.MSMS
    3LSM.SMWLMLS 3SMSLBWTWS.M 4D.BTTWMS 7BW
    7BW 7BW 6BWB 6BB
    """),
    ("蓝色蜡烛", "H:7198e8 L:5278d0 M:3b5abb S:31469d D:273372 B:20294f K:383444 W:635766 P:617bd5", """
    . 8W 7WK 7KK
    6HHL 5LHHLM 5LLHLS 5LHLPS
    5LHMMS 5LHMMS 5LMMPS 5LMMSS
    5LMSSD 5SLMSB 6DBB .
    """),
)


def sprite_from_rows(name, colors, rows):
    palette = {
        key: ImageColor.getcolor(f"#{color}", "RGBA")
        for key, color in (entry.split(":") for entry in colors.split())
    }
    rows = rows.split()
    if len(rows) != SIZE:
        raise ValueError(f"{name}: expected {SIZE} rows, got {len(rows)}")
    pixels = Image.new("RGBA", (SIZE, SIZE), CLEAR)
    for y, row in enumerate(rows):
        if row == ".":
            continue
        start = int(row[0], 16)
        if start + len(row[1:]) > SIZE:
            raise ValueError(f"{name}: row {y} extends past the right edge")
        for x, key in enumerate(row[1:], start):
            if key != ".":
                pixels.putpixel((x, y), palette[key])
    return pixels, palette


def export_readback(index, name, image, palette):
    path = ROOT / f"{index:02}.png"
    image.save(path, format="PNG")
    with Image.open(path) as png:
        if (png.format, png.mode, png.size, png.n_frames) != ("PNG", "RGBA", (SIZE, SIZE), 1):
            raise ValueError(f"{path.name}: unexpected PNG metadata")
        pixels = png.copy()
    if image.tobytes() != pixels.tobytes() or pixels.getbbox() is None:
        raise ValueError(f"{path.name}: PNG round-trip mismatch or blank canvas")

    keys = dict(zip(palette.values(), palette))
    keys[CLEAR] = "."
    grid = ["".join(keys[pixels.getpixel((x, y))] for x in range(SIZE)) for y in range(SIZE)]
    count = sum(SIZE - row.count(".") for row in grid)
    partial = sum(0 < alpha < 255 for alpha in pixels.getchannel("A").getdata())
    bounds = ",".join(str(value) for value in pixels.getbbox())
    used = sorted(set("".join(grid)) - {"."})
    legend = " ".join(key + "=#" + bytes(palette[key]).hex().upper() for key in used)
    text = [
        f"{path.name} {name} | 16x16 RGBA | 1 frame | visible={count} | partial_alpha={partial} | bounds=[{bounds})",
        f"SHA256 {sha256(path.read_bytes()).hexdigest()}",
        f".=#00000000 {legend}",
        f"   {HEX}",
        *(f"{HEX[y]}  {row}" for y, row in enumerate(grid)),
    ]
    return pixels, "\n".join(text)


def save_preview(pixels):
    step, tile = 112, 80
    sheet = Image.new("RGBA", (step * 4, step * 4), "#292b31")
    draw = ImageDraw.Draw(sheet)
    for index, image in enumerate(pixels):
        x = step * (index % 4) + (step - tile) // 2
        y = step * (index // 4) + 8
        draw.rectangle((x, y, x + tile - 1, y + tile - 1), fill="#65666e")
        sheet.alpha_composite(image.resize((tile, tile), Image.Resampling.NEAREST), (x, y))
        draw.text((x + tile // 2, y + tile + 6), f"{index + 1:02}", fill="#dedde2", anchor="mt")
    sheet.save(ROOT / "preview.png")


def main():
    drawn = [sprite_from_rows(*sprite) for sprite in SPRITES]
    results = [
        export_readback(index, name, pixels, palette)
        for index, ((name, _, _), (pixels, palette)) in enumerate(zip(SPRITES, drawn, strict=True), 1)
    ]
    header = "PNG 实际像素回读。图例为 RRGGBBAA，横纵坐标从 0 到 f，bounds 右下界不包含。"
    (ROOT / "matrices.txt").write_text(header + "\n\n" + "\n\n".join(text for _, text in results) + "\n", encoding="utf-8")
    save_preview([pixels for pixels, _ in results])


if __name__ == "__main__":
    main()
