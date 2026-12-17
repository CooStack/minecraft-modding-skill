"""第 26 轮 B 组。字符对应逐点指定的 RGBA 像素，坐标从左上角起算。"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


ITEMS = [
    (
        "下界合金剑", "o:29232d d:3e3541 s:524950 m:695d62 h:847577 b:977e80 g:5c4644 t:886760",
        """
        .
        .............oo
        ............hso
        ...........hmsd
        ..........bmsdo
        .........hmsdo
        ........hmsdo
        ....o..hmsdo
        ....osbmsdo
        ....ohsddo
        .....omso
        ....otodso
        ...ogto.ooo
        .ohggo...o
        .osdo
        ..oo
        """,
    ),
    (
        "石斧", "o:343035 d:53525a m:707078 h:92919a l:acaab0 w:4c3329 t:765237 b:9d754b c:b58b57",
        """
        .
        .........ooo
        ........olhmo
        .......olhmmdo
        ......ohhmdmtbo
        ......ohdmdocto
        .......oddmobwo
        ........ooobwo
        .........obwo
        ........obto
        .......obtw
        ......obtw
        .....obtw
        ....obtw
        ....otw
        .....o
        """,
    ),
    (
        "金锄", "o:624119 d:976421 g:cb9322 y:ecbd36 l:f8d65d h:fff096 w:4a3126 t:805537 b:b1854c",
        """
        .
        .........oooo
        .......oolhlgo
        ......olhlydo
        .....olgoolydw
        .....odo..ogtw
        ..........obtw
        .........obtw
        ........obtw
        .......obtw
        ......obtw
        .....obtw
        ....obtw
        ...obtw
        ..obtw
        ...ow
        """,
    ),
    (
        "深色橡木树苗", "o:242f22 d:314326 m:465d29 g:587331 h:748c3b y:88994b w:372922 t:5e4230 b:88643b",
        """
        .
        ......dd
        ....odggdo.d
        ...dmhygmodmm
        ..dgghgmmdghgdo
        .odmggmdmghgmmo
        ..dmddgggmmmdo
        ...odmmdgmdodd
        ..dggdtwdtwm
        .omhmdo.btw
        ..ogmomtbt.d
        ....odbbtowghd
        ......wtbdgmmdo
        ......wbtwmdod
        .....owbtw
        ......wwww
        """,
    ),
    (
        "角珊瑚扇", "o:79521b d:a57624 m:ca982c g:e0af38 y:f0ca55 h:ffdf7b l:fff1a2",
        """
        .
        ......h
        ..y...l..h...y
        .gh..hym.yh.gh
        .dy..gyl..y.myh
        ..mh.dgy..yg.yd
        ..dg..myh.dg.gm
        ...mh..gyh.myg
        .y.dyg.dmy.gyd
        .gd.myg..ygym
        ..mh.dyg.hyyd
        ...myygmgmdd
        ....ddgygdo
        ......dgm
        ......omdo
        .......oo
        """,
    ),
    (
        "失活的气泡珊瑚扇", "o:464143 d:5b5556 m:716969 g:8b8380 y:a89e95 h:bcb2a6",
        """
        .
        .
        ...gg......y
        ..gyhg..m.hygg
        ..myym.ghg.ygm
        .y..gd.gyg.gd
        ghy.mg.mg.mgyg
        gygd.mgmygyghym
        .mgym.ygmgmyygd
        ...ggm.gygmgd
        ....dgmgygmdmg
        ......mygmggyym
        ......dgmgygmd
        .....ogmymdd
        .....omdo
        ......oo
        """,
    ),
    (
        "斑驳铜灯笼", "o:382a26 d:674232 c:925940 b:b87853 h:d89868 v:596d53 g:7e9e73 t:a5ae73 r:9c5a24 a:c27a2e y:eaa944 l:ffda76 f:fff0a6",
        """
        .......ooo
        ......ohbo
        ......co.co
        .......hgo
        .....odhgcdo
        ...oohhgbbccoo
        ..ogtbbcgcdvdco
        ...oylofloyro
        ...cflolyoaro
        ...hfyoylolyv
        ...gyloglovrv
        ...vlaobyoaro
        ...ovocbgogdo
        ..otgbhbbcdvdco
        ...oddcvddooo
        .....ooooooo
        """,
    ),
    (
        "涂蜡氧化铜链", "o:264c46 d:32665d m:488574 g:56a18d h:78b5a0 l:9bc5ad",
        """
        ............ooo
        ...........olhdo
        ..........olg.gd
        .........ohm..go
        .........hmd.gdo
        .......ohmodgmo
        ......olhomgdo
        .....olgoo.do
        ....ohd..md
        ...olm..ddo
        ..ohdmhgmo
        .ohd..gdo
        .hm..god
        .mo.gdo
        .dmhmo
        ..ooo
        """,
    ),
    (
        "蓝色染色玻璃板", "o:1a347dc8 d:254ba5e8 m:3472d4d8 g:4289e098 h:68b9faaf l:a6dbffe0 t:3f85e74e s:548dff69",
        """
        .
        ............mo
        ..........hldo
        ........hlmtmo
        ......hlmsttmo
        ....hlmsttttmo
        ...lmtsttggtmo
        ...mstttgtstmo
        ...msttttsgtmo
        ...msttttgtmdo
        ...msttttmdod
        ...msttmdod
        ...mtmdod
        ...mdod
        ...od
        .
        """,
    ),
    (
        "品红色坐垫", "o:5e2358 d:84286f m:ab318e p:c0409d g:d352ad h:e264bb l:ed7ac9 s:c66ba9",
        """
        .
        .
        .
        ......oghhhgo
        ....oghglghhgo
        ...ohglhllgghpo
        ..ogghlhhghgpmo
        .oghghhgghgppgmo
        .oghhgghgppggpdo
        .dggpgggppppmdod
        .opspppmmmddddo
        ..odmmmdsmsmdo
        ....oddmsmddo
        ......odddoo
        ........oo
        .
        """,
    ),
    (
        "灰色挽具", "o:27262c d:3b383e m:514b51 g:676367 h:878486 l:a3a1a0 r:615045 b:ad9165 y:d5bf8a",
        """
        .
        .
        .....od......do
        ....dlhodddogho
        ...ohhlhhgggmo
        ..oghhhgggmmdo
        .ohhhgggmmddrd
        .dgmmmmmddrgmo
        .odmrdgoybhgdo
        ..ogmo..bymgdo
        ..odm..ohgmdo
        ...dd..dhmo
        ...ogdodgdo
        ....omghdo
        .....oood
        .
        """,
    ),
    (
        "诡异菌索", "o:204238 d:245648 m:28725e g:288e76 h:3ba991 l:62c5ad b:795d46 s:b3885e",
        """
        .
        .
        ...g.......l
        ..lh..h...hg
        ...g..lg..g...g
        ...mh..g.hg..lh
        .h..g..h.g..hg
        .lg..m.g.g..g
        ..hg.m.m.h.hh
        ....g.gmhm.g...g
        .hg..mghgmhm..hg
        ..mh.gmmddmhghg
        ....hggghmmggd
        ..mgmmddbhgmd
        ....ghddbsdomg
        ......ddoo
        """,
    ),
    (
        "暖水海底废墟地图", "o:624831 d:95744d k:ba9457 h:dbbe7b l:f0d79a p:f6e7b5 s:9ec4b1 w:7ca9a9 t:58838a g:839b64 b:976d45 y:cf9b54 q:ad8150",
        """
        .
        ....ooooo
        ...opplhloooo
        ..oplhswshlplo
        ..ohswslwsllpdo
        .odlslwwslwsdo
        .ohlwsgslwslho
        .oplgsgswpqyho
        .ohlsglwsbybho
        .ohlswlwqyyqho
        .okhwltwbbbyho
        .odhswsswqpplo
        ..ohhlhhsllhdo
        ...ooodhpphko
        .......ooooo
        .
        """,
    ),
    (
        "烈焰人刷怪蛋", "o:563221 d:845020 b:884622 r:ad5f25 m:cd8528 g:e7a531 y:f6c24d h:ffda69 l:ffe794",
        """
        .
        .......ooo
        ......ohhyo
        .....ohlhgyo
        ....ohlbbhygo
        ....olhbbygyo
        ...oyyyhhyrgmo
        ...ohlhhgyrbmo
        ..oyhlggggbrgdo
        ..oyyrrgyhmgmdo
        ..ogrbbyyygmgdo
        ..ogyrrghgmmrdo
        ...ogggmrrmrbdo
        ...odgmmbbmddo
        ....oodddddoo
        ......ooooo
        """,
    ),
    (
        "铁鹦鹉螺铠甲", "o:36383d d:515761 m:6a727d g:929ca6 h:b5bcc1 l:dadcda f:edeee6 s:524639 b:8e7556",
        """
        .
        .....ooooo
        ....ollfhhooo
        ...olfhhggddmo
        ..ohlhggmhhdmoo
        ..ofhgmhlhlmgso
        .olhgdhfhhddgbo
        .ohmgdfgdo..so
        .ohgmdlgd...bo
        .ogmmofhm..so
        ..ogmdolhhmdo
        ..ohgmdooodhsbo
        ...olhgmmmmdgso
        ....oomgmmdooo
        ......ooooo
        .
        """,
    ),
    (
        "生牛肉", "o:63282e d:882e37 r:a93c44 m:c14c51 g:d35b60 h:e57476 p:f0958e f:f4aaa0 b:ae5759",
        """
        .
        .
        .....ooo
        ...oopppo
        ..ophhmgpo
        .ophmgggghpo
        .ohggmmmmghhoo
        .ohggpmgmmggghpo
        .obmhpgmmgggrhfo
        ..orbhpgrmmrrpbo
        ...odrmhpgmrpbo
        ....oodrrphhbo
        ......ooddrbo
        ........oooo
        .
        .
        """,
    ),
]


def make_pixels(palette_text, pixel_text):
    palette = {".": (0, 0, 0, 0)}
    for entry in palette_text.split():
        mark, hex_color = entry.split(":")
        palette[mark] = ImageColor.getcolor(f"#{hex_color}", "RGBA")
    rows = [line.strip() for line in pixel_text.strip().splitlines()]
    if len(rows) != 16 or any(len(row) > 16 for row in rows):
        raise ValueError(f"矩阵需为 16 行，每行不超过 16 格，实际长度为 {list(map(len, rows))}")
    return palette, [palette[mark] for row in rows for mark in row.ljust(16, ".")]


def render_items(directory):
    report = ["每个字符对应导出 PNG 中实际回读的一个 RGBA 像素。逐行自上而下，`.` 表示透明。"]
    images = []
    for index, (name, palette_text, pixel_text) in enumerate(ITEMS, start=1):
        try:
            palette, pixels = make_pixels(palette_text, pixel_text)
        except (KeyError, ValueError) as error:
            raise ValueError(f"{index:02d} {name}") from error

        filename = f"{index:02d}.png"
        path = directory / filename
        image = Image.new("RGBA", (16, 16))
        image.putdata(pixels)
        image.save(path)
        with Image.open(path) as saved:
            if (saved.format, saved.size, saved.mode, saved.n_frames) != ("PNG", (16, 16), "RGBA", 1):
                raise ValueError(f"{filename} 的文件规格错误")
            actual = list(saved.getdata())
            if actual != pixels or saved.getbbox() is None:
                raise ValueError(f"{filename} 和指定像素不符，或图像为空")
            images.append(saved.copy())

        marks = {value: mark for mark, value in palette.items()}
        used = set(actual)
        legend = " ".join(
            f"{mark}=#{bytes(value).hex().upper()}" for mark, value in palette.items() if value in used
        )
        count = sum(pixel[3] != 0 for pixel in actual)
        digest = sha256(path.read_bytes()).hexdigest()
        report.extend(["", f"{filename} {name} | 16×16 RGBA | 非透明像素 {count}", f"SHA256 {digest}", legend])
        report.extend("".join(marks[pixel] for pixel in actual[row:row + 16]) for row in range(0, 256, 16))

    (directory / "matrices.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    return images


def render_preview(images, path):
    tile_width, tile_height, scale = 112, 124, 6
    sheet = Image.new("RGBA", (4 * tile_width, 4 * tile_height), "#252831")
    draw = ImageDraw.Draw(sheet)
    sprite_size = 16 * scale
    for index, image in enumerate(images):
        left = index % 4 * tile_width + 8
        top = index // 4 * tile_height + 7
        for row in range(4):
            for column in range(4):
                x, y = left + 24 * column, top + 24 * row
                fill = "#bbc0c5" if (row + column) % 2 else "#d0d3d7"
                draw.rectangle((x, y, x + 23, y + 23), fill=fill)
        sheet.alpha_composite(image.resize((sprite_size, sprite_size), Image.Resampling.NEAREST), (left, top))
        draw.text((left + 40, top + 102), f"{index + 1:02d}", fill="#eaecf0")
    sheet.save(path)


if __name__ == "__main__":
    output_directory = Path(__file__).resolve().parent
    render_preview(render_items(output_directory), output_directory / "preview.png")
