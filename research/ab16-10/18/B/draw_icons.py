"""Render and check the 16 hand-placed inventory sprites with Python and Pillow."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw


# An entry holds its title, a palette, the first y row, then (x, pixel run)
# for each consecutive row. A dot leaves the original transparent pixel intact.
ICONS = [
    ('嘎枝刷怪蛋', 'o=342923 d=4e3c30 b=6c5543 m=88705a h=a48a6d l=ba9d79 g=67634b v=535844 e=ed913f E=ffcf66 s=3c3029', 0, [
        (6, 'ood'), (5, 'obmhd'), (4, 'oblhmdo'), (3, 'odmhbmhbo'),
        (3, 'obhmbbmdbo'), (2, 'odbhmsdbmdbo'), (2, 'obhbsdsdsbdo'),
        (1, 'obmmsEesEesbdo'), (1, 'obhbseEssEsvdo'), (1, 'obmbsEessEsbdo'),
        (1, 'odmbbssdbbvgdo'), (1, 'odmbhdmdggvbdo'), (2, 'obmdmbvvbgdo'),
        (2, 'odbbgvbgbddo'), (3, 'odvbgbddoo'), (5, 'oooodo'),
    ]),
    ('鹦鹉螺刷怪蛋', 'o=493339 d=704743 t=996045 s=bc7953 p=d79668 m=e9aa79 h=f5c695 l=ffdcac g=527270 b=344b55 k=292d39 w=b5c5b1', 0, [
        (6, 'odd'), (5, 'osmhpo'), (4, 'oshlhppdo'), (3, 'odphlmlhpdo'),
        (2, 'odphhpttpmhdo'), (2, 'oshlpdsphmhso'), (1, 'odpmhhdppssmhto'),
        (1, 'oshphhdphptmmto'), (1, 'odmplmtdttspsto'), (1, 'odsmmhpmpmssbbo'),
        (1, 'odtppssstttgbko'), (2, 'odssbpwbgkbo'), (2, 'odtbgbkwbgoo'),
        (3, 'oobgbbgbboo'), (4, 'obgbgbbo'), (6, 'oooo'),
    ]),
    ('恶魂刷怪蛋', 'o=68616b d=8f8791 m=aba4ad c=c3bec2 p=d8d4d3 w=eae7e1 h=f9f6ed e=71626b r=9a5155 s=562f38', 0, [
        (6, 'oddo'), (5, 'omhpmo'), (4, 'omwhwpdo'), (3, 'odphwppcmo'),
        (2, 'omwhhwwpmcdo'), (2, 'ocwhwppppcmo'), (1, 'odpwmpwwpmccdo'),
        (1, 'omppdewwedpcmo'), (1, 'ocwhppwppwpcmo'), (1, 'ocwwphrsrpccdo'),
        (1, 'odppwhrsrmcddo'), (1, 'odcwpwccpcmddo'), (2, 'ompcpmcpmdo'),
        (2, 'odcpdmpdmdo'), (3, 'odcmmdmdoo'), (5, 'oooooo'),
    ]),
    ('红石中继器', 'o=494446 d=625d5d s=89817b m=a6a09a p=c3bdb2 w=d8d2c4 h=ece7d8 r=742726 t=9d3229 v=bc4b31 R=e75a33 y=ffae63', 2, [
        (10, 'rty'), (10, 'ryR'), (10, 'rvt'), (8, 'powt'), (6, 'phhwtsw'),
        (4, 'phhwwmspwo'), (2, 'pmrtwpmtwphpo'), (0, 'opwwrRymrtwphpwo'),
        (0, 'ospwryRrtswwhwo'), (1, 'ospwrvtwppwhwo'), (2, 'ospwtwwppwo'),
        (3, 'odspmppwo'), (4, 'oddmsso'), (5, 'ooooo'),
    ]),
    ('红石比较器', 'o=494446 d=625d5d s=89817b m=a6a09a p=c3bdb2 w=d8d2c4 h=ece7d8 r=792d2b t=9f352c v=c64b32 R=e86039 y=ffae63', 1, [
        (10, 'ryR'), (10, 'rRt'), (10, 'rvt'), (8, 'powt'), (6, 'phhwtsw'),
        (4, 'phhwwmspwo'), (2, 'phtyRmtwpwtyro'), (0, 'opwryRtrtwprRtwo'),
        (0, 'ospwrvtvswprvtp'), (1, 'ospwtwwtswhtwo'), (2, 'ospwwpppwwo'),
        (3, 'odspmppwo'), (4, 'oddmsso'), (5, 'ooooo'),
    ]),
    ('漏斗', 'o=27272b d=343338 s=44434a m=53535b p=66676e h=7a7c83 l=909397 c=5f6066', 2, [
        (5, 'ppppp'), (2, 'ppmmlhhhmppo'), (0, 'opllppmssssmhhpo'),
        (0, 'ophhsdooooodmppo'), (0, 'ophmmsoooosmmppo'), (1, 'ohhmpcccmpppso'),
        (2, 'ohhpmmppmmso'), (3, 'opmmppmmso'), (4, 'omppmmsd'),
        (5, 'ommsdd'), (6, 'opsdo'), (6, 'opmdo'), (6, 'omddo'), (7, 'ooo'),
    ]),
    ('灯笼', 'o=29303b d=3d4856 s=526070 m=657385 p=81909c k=6e3929 b=9e4b2a a=cc6430 g=f69339 y=ffbf57 h=ffd981 w=fff0b0', 0, [
        (6, 'oddo'), (5, 'opd.sdoo'), (5, 'omd.sdoo'), (5, 'ompmsoo'),
        (4, 'opmpmssdo'), (3, 'oppmmsssddo'), (3, 'omkaggbksdo'), (3, 'opgyhhgbsdo'),
        (3, 'opahwhgbsdo'), (3, 'opghwhgyddo'), (3, 'omghhywassdo'), (3, 'omagyhygddo'),
        (3, 'omkaggbkddo'), (3, 'oppmsssdddo'), (4, 'oddsssddo'), (5, 'ooooooo'),
    ]),
    ('营火', 'o=352627 d=50352c s=6f4330 b=8c5837 t=ad7548 w=d0965f c=57423d e=8f3430 r=ba3929 a=e2542d g=fa7d35 y=ffad4b h=ffda78 l=fff0ac', 0, [
        (8, 'e'), (7, 'ra'), (7, 'aag'), (6, 'eagga'), (6, 'rggya'), (5, 'argyyga'),
        (3, 'e.ragyhggr'), (3, 'rrraghhygar'), (3, 'oagyhyllhyro'), (2, 'odagyhlhyhgaso'),
        (1, 'odbgghylhghasdo'), (0, 'odwwsrygggerswdo'), (0, 'otbwsdearrdsbwto'),
        (1, 'odsstwbsstwbdo'), (2, 'oodbwtstwbdo'), (5, 'odsoooodo'),
    ]),
    ('蜡烛', 'o=59432f d=80643d m=ac8c58 s=cbb07a p=e5ce9b h=f3dfb1 w=fff1c9 k=423534', 1, [
        (8, 'k'), (7, 'ko'), (7, 'od'), (6, 'mpms'), (5, 'ophhps'), (5, 'owswpmo'),
        (5, 'owhwpmo'), (5, 'ohhwpmo'), (5, 'ohpppmo'), (5, 'ohpppmo'),
        (5, 'owhppmo'), (5, 'ohhppmo'), (5, 'ohpppmo'), (5, 'ospsmdo'), (6, 'oddoo'),
    ]),
    ('铁门', 'o=55585d d=71767b s=94999b m=afb4b4 p=c4c9c8 w=dce0dd h=f2f3ea q=82898d k=656b6e', 0, [
        (4, 'oppwwpppo'), (4, 'ohwpwpwpd'), (4, 'oh..kw..d'), (4, 'oh..qw..d'),
        (4, 'ohwwwpwwd'), (4, 'oh..kw..d'), (4, 'oh..qw..d'), (4, 'ohwpppwpd'),
        (4, 'ohpwppmdd'), (4, 'ohpdwpkpd'), (4, 'ohpdwpmpd'), (4, 'ohppwpmpd'),
        (4, 'ohpppmpmd'), (4, 'ohpmpmppd'), (4, 'opmmmppmd'), (4, 'osdddsdso'),
    ]),
    ('诡异木门', 'o=173635 d=24504e s=295f5b m=337670 p=3e8a81 h=53a094 b=214746 k=162d2e r=36575b', 0, [
        (4, 'ompmhpmpo'), (4, 'ohpdmphmd'), (4, 'ohdbpddmd'), (4, 'ohb.spbmd'),
        (4, 'om..m..hd'), (4, 'oh..m..hd'), (4, 'ohp.m.mmd'), (4, 'omppppbmd'),
        (4, 'ohsdpddmd'), (4, 'ohmpsmpdd'), (4, 'ohpmppmrd'), (4, 'ompmsmdmd'),
        (4, 'ohpmsmpmd'), (4, 'ohmpsmpmd'), (4, 'ompmdbpmd'), (4, 'odddbdddo'),
    ]),
    ('白桦木告示牌', 'o=67543a d=8b7048 s=a38b5a m=bba371 p=cfb782 h=e2cd9b w=f1ddaf', 2, [
        (1, 'ohhhhhhhhhhhpo'), (1, 'owpppphhhhppmo'), (1, 'ohphhhpppppmpo'),
        (1, 'ohppppppmpmmmo'), (1, 'ohhhhpppppppmo'), (1, 'ohppppmmmpppmo'),
        (1, 'opppphpppmmpso'), (1, 'odssssssssssdo'), (6, 'opmo'), (6, 'opmo'),
        (6, 'ohmo'), (6, 'opmo'), (6, 'opso'), (6, 'odoo'),
    ]),
    ('悬挂式竹告示牌', 'o=675b30 d=8c7b43 s=ab994f m=c5b363 p=ddc979 h=eed88a w=fae6a0 q=434248 t=6b6c72 r=929198', 0, [
        (4, 'q......q'), (3, 'qrq....qrq'), (3, 'qtq....qtq'), (4, 't......t'),
        (3, 'qrq....qrq'), (3, 'qtq....qtq'), (2, 'ohthhhhhhthpo'),
        (1, 'owpmhhmhhmppmso'), (1, 'ohhmhpmhhmpwpso'), (1, 'opmmhpmhhmmmpso'),
        (1, 'owpmhpmmpmpppso'), (1, 'ohpmhpmhwmpwpso'), (1, 'ohpmmmmpwmpwpso'),
        (1, 'oppmppmppmmpmdo'), (2, 'odsssssssssdo'),
    ]),
    ('酿造台', 'o=393438 d=524b4b s=6e6460 m=8a7f72 p=a69a86 h=c1b39a b=7a532e g=aa762d y=d49d44 l=f5ca6e f=9b4b3e', 0, [
        (7, 'gb'), (7, 'lb'), (7, 'yb'), (7, 'yg'), (2, 'ods.ylb.sdo'),
        (2, 'omssdlydsmo'), (3, 'ommslysmo'), (4, 'odmyldo'), (5, 'odybs'),
        (6, 'olg'), (5, 'odybdo'), (3, 'odshyphsdo'), (1, 'odmpmmmmmpsdo'),
        (0, 'odpmfdmhpmdfmpdo'), (0, 'oosssssmssssddo'), (2, 'oooooooooooo'),
    ]),
    ('盔甲架', 'o=553f2e d=735439 s=936f4b m=b68b58 p=caa269 h=e0bb7c k=494647 a=686466 b=888282 c=aaa49e l=c0bab2', 0, [
        (7, 'dso'), (7, 'opdo'), (7, 'opdo'), (3, 'odopppmopdo'),
        (2, 'odmpphpphppdo'), (1, 'odmsdpmmdsmpdo'), (1, 'omdo.phm.odmo'),
        (1, 'odo..ppm..odo'), (6, 'opmpo'), (6, 'opmso'), (5, 'odmopdo'),
        (5, 'opo.opo'), (4, 'odmo..odo'), (3, 'kclpcccaccak'),
        (3, 'kbabbbabbbak'), (4, 'kkkkkkkkkk'),
    ]),
    ('村庄钟', 'o=523421 d=70452b s=926033 m=ae793e v=c68d3d g=e0aa43 y=efc054 h=ffdb72 p=ffe9a1 b=463a2d c=635744 r=84735b', 1, [
        (2, 'odbcccccccbdo'), (1, 'odsrcrrccrrcsdo'), (1, 'obbo..cyv..obbo'),
        (6, 'dyvso'), (5, 'dhhygvso'), (5, 'ohhygvvso'), (5, 'opphygvso'),
        (5, 'ohphygvso'), (5, 'ohhygvvso'), (4, 'dhhhyggvvso'), (3, 'dyyygggvvvmso'),
        (3, 'sphhyygggvvdo'), (3, 'odsmvvvvmsdo'), (5, 'oddvsdo'), (7, 'oso'),
    ]),
]


def render(spec):
    title, colors, first_y, rows = spec
    palette = {
        key: (*bytes.fromhex(value), 255)
        for key, value in (entry.split('=') for entry in colors.split())
    }
    image = Image.new('RGBA', (16, 16))
    for y, (x0, run) in enumerate(rows, first_y):
        if not (0 <= y < 16 and 0 <= x0 and x0 + len(run) <= 16):
            raise ValueError(f'{title}: run outside canvas at ({x0}, {y}): {run}')
        for x, symbol in enumerate(run, x0):
            if symbol != '.':
                image.putpixel((x, y), palette[symbol])
    return image


def main():
    out = Path(__file__).resolve().parent
    assert len(ICONS) == 16
    images = [render(spec) for spec in ICONS]
    assert len({image.tobytes() for image in images}) == 16
    preview = Image.new('RGB', (464, 484), '#303133')
    draw = ImageDraw.Draw(preview)
    report = []
    for i, (spec, image) in enumerate(zip(ICONS, images), 1):
        filename = f'{i:02}.png'
        path = out / filename
        png = BytesIO()
        image.save(png, format='PNG')
        path.write_bytes(png.getvalue())
        with Image.open(path) as reopened:
            assert (reopened.format, reopened.mode, reopened.size) == ('PNG', 'RGBA', (16, 16))
            assert reopened.tobytes() == image.tobytes()
            alpha = reopened.getchannel('A')
            histogram = alpha.histogram()
            assert histogram[0] > 0 and histogram[255] > 0 and sum(histogram[1:255]) == 0
            assert all(reopened.getpixel(xy) == (0, 0, 0, 0) for xy in ((0, 0), (0, 15), (15, 0), (15, 15)))
            colors = len(reopened.getcolors()) - 1
            bbox = ','.join(str(coord) for coord in alpha.getbbox())
        report.append(f'| {filename} | {spec[0]} | {histogram[255]} | {colors} | {bbox} | `{sha256(path.read_bytes()).hexdigest()}` |')
        x, y = 10 + ((i - 1) % 4) * 116, 8 + ((i - 1) // 4) * 120
        draw.rectangle((x - 2, y - 2, x + 97, y + 97), fill='#191a1c')
        for cy in range(4):
            for cx in range(4):
                shade = '#999a9c' if (cx + cy) % 2 else '#a4a5a7'
                x0, y0 = x + 24 * cx, y + 24 * cy
                draw.rectangle((x0, y0, x0 + 23, y0 + 23), fill=shade)
        large = image.resize((96, 96), Image.Resampling.NEAREST)
        preview.paste(large, (x, y), large)
        draw.text((x + 42, y + 100), f'{i:02}', fill='#e6e6e6')
    preview.save(out / 'self-check.png')
    print('\n'.join(report))


if __name__ == '__main__':
    main()
