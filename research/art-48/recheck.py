"""在独立副本上试修第四轮的五个局部问题。"""
from PIL import Image, ImageDraw
from build import colors, font, root

edits = {
    '03B': ('回溯沙漏', '上下封框与星砂分色', [(7,0,'AA'),(7,1,'DEA'),(7,2,'DC'),
                                        (7,13,'EDC'),(7,14,'ABA'),(7,15,'AA')]),
    '07A': ('冰霜药水', '补瓶颈的两格透明区', [(8,5,'3'),(8,6,'4')]),
    '07B': ('冰霜药水', '补瓶颈的一格透明区', [(8,5,'4')]),
    '09B': ('草莓珍珠奶茶', '保留杯口与底座厚度', [(4,7,'655555443'),(5,13,'5544443')]),
    '11A': ('骑士纹章盾', '横臂右端补一格', [(11,6,'D')]),
}

sheet=Image.new('RGB',(650,850),'#141923')
pen=ImageDraw.Draw(sheet)
for x,label in [(340,'原稿'),(530,'修订稿')]:
    pen.text((x,25),label,font=font(18,True),fill='#eeeae1',anchor='mm')
for i,(code,(name,note,lines)) in enumerate(edits.items()):
    original=Image.open(root/'icons'/(code+'.png')).convert('RGBA')
    updated=original.copy()
    for x,y,keys in lines:
        for dx,key in enumerate(keys):
            updated.paste(colors[key],(x+dx,y,x+dx+1,y+1))
    y=50+i*159
    pen.rounded_rectangle((10,y,638,y+151),10,fill='#293240')
    pen.text((26,y+19),code,font=font(17,True),fill='#87e2c2')
    pen.text((26,y+51),name,font=font(21,True),fill='#fffef5')
    pen.text((26,y+90),note,font=font(16),fill='#cdd5df')
    for x,icon in [(340,original),(530,updated)]:
        big=icon.resize((128,128),Image.Resampling.NEAREST)
        sheet.paste(big,(x-64,y+12),big)
        sheet.paste(icon,(x+67,y+68),icon)
sheet.save(root/'recheck.png')
