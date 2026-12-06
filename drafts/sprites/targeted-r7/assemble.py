from pathlib import Path
from PIL import Image
import sys, zipfile, io
r = Path(__file__).resolve().parent
with zipfile.ZipFile(sys.argv[1]) as archive:
    name = next(n for n in archive.namelist() if n.endswith('/front_1.png'))
    front = Image.open(io.BytesIO(archive.read(name)))

def place(image, rows, x, y, scale=1):
    for j, row in enumerate(rows.strip('\n').splitlines()):
        for i, char in enumerate(row):
            if char == ' ':
                continue
            for dy in range(scale):
                for dx in range(scale):
                    image.putpixel((x+i*scale+dx,y+j*scale+dy),int(char,16))

back = Image.new('P',(64,64))
back.putpalette(front.getpalette())
place(back, '''
           111111
        11143333111
     111443333222211
   114443333322222221
  1433311113333222221
 13111    11333322221
 1      11133333322211
      113433333222211
    1144331113322221
    13111   13322211      11
    1       1122211      1911
            163221      19841
          116632211    118431
        116776322211 1134431
      116899763333221133431
     168993366333222143331
    168933333433222233331
   168333334433332222211
   16333444433333222221
  16333444433332222211
  1333433333333222221
 14333113333332222221
 14331 13333322226621
 13331 13332222267621
 13321 12222222687621
 12221 1122266777621
 12331112778887766211
  12333316887766622221
   11111166766622222211
       11332222223322211
      1133322221133322221
     1133332221 1233322211
    11333322211 11233322221
   11333332211   12233322211
   1333332221    11223332221
  13333322211     12233322211
''', 2, 2, 1)
# Expand pixel spacing to the 64px canvas using nearest neighbor, then crop at the lower edge.
back = back.crop((0,0,32,38)).resize((56,63),Image.Resampling.NEAREST).crop((0,0,56,63))
canvas=Image.new('P',(64,64))
canvas.putpalette(front.getpalette())
canvas.paste(back,(4,1))
canvas.save(r/'yulgard-back.png')

life=Image.open(r.parent/'targeted-r6/lifegiver/overworld.png')
down='''
           111
           1dc1
          11c71
         14411
      1115451
    114555441
   14554444911
  1455511149411
  15411444111151
  11145555441111
  114151551441
   1455555441
   1146664411
  141111111141
 1411       141
 111        111
'''
up='''
     11111
    1455541
   145555441
  11455554411
 1511455441151
 1411144411141
  11455544411
  14555555441
   1455554441
   1445544411
  14144444141
 1411444411141
 111 14441 111
     1451
     1dc1
      11
'''
for cell in range(4):
    x=cell*32
    life.paste(0,(x,0,x+32,32))
    rows=(down if cell<2 else up).strip('\n').splitlines()
    if cell==1:
        rows[-2:] = ['  141       1411','  111        111']
        rows[7]='  14555111494111'
    if cell==3:
        rows[4]='  151455441151'
        rows[11:13]=[' 141144441141',' 111 14441 111']
    place(life,'\n'.join(rows),x+7,15)
life.save(r/'lifegiver-overworld.png')

yarta=Image.open(r.parent/'targeted-r6/yartamuti/overworld.png')
face='''
    44566665544
  44566666665544
 443345666543344
 43c345555543c34
 443455555544344
  445566655544
   44555555544
    44544544
     443344
      4444
'''
for cell in (0,1):
    place(yarta,face,cell*64+24,49)
yarta.save(r/'yartamuti-overworld.png')
