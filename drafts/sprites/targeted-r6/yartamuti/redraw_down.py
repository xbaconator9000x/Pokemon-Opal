"""Coherent short-snout down face on two pinned R4 oversized follower frames."""
from PIL import Image,ImageDraw
from pathlib import Path
R=Path(__file__).resolve().parents[2]
src=Image.open(R/'targeted-r4/yartamuti/overworld.png');out=src.copy();d=ImageDraw.Draw(out)
for cell in (0,1):
 x=cell*64
 # One joined face plane, short muzzle and quiet closed mouth.
 d.polygon([(x+25,50),(x+28,48),(x+32,47),(x+36,48),(x+40,50),(x+40,55),(x+37,58),(x+28,58),(x+25,55)],fill=4)
 d.polygon([(x+27,50),(x+30,49),(x+35,49),(x+38,51),(x+38,54),(x+36,56),(x+29,56),(x+27,54)],fill=5)
 d.polygon([(x+28,54),(x+31,52),(x+35,52),(x+38,54),(x+37,57),(x+35,59),(x+30,59),(x+28,57)],fill=4)
 d.polygon([(x+30,54),(x+33,53),(x+36,54),(x+36,56),(x+30,56)],fill=5)
 # Set-back eye sockets with one opal point each; no high contrast patches.
 d.point((x+28,51),fill=3);d.point((x+37,51),fill=3)
 d.point((x+28,50),fill=12);d.point((x+37,50),fill=12)
 # Two subtle nostrils and one continuous closed mouth line.
 d.point((x+31,56),fill=3);d.point((x+35,56),fill=3)
 d.line([(x+30,58),(x+35,58)],fill=3,width=1)
 # Soften the inherited internal black oval; retain only the outside silhouette.
 for yy in range(49,59):
  for xx in range(23,42):
   px=x+xx
   if out.getpixel((px,yy)) in (1,2) and all(out.getpixel((px+dx,yy+dy))!=0 for dx,dy in ((-1,0),(1,0),(0,-1),(0,1))):
    out.putpixel((px,yy),3)
 # Clear detached tooth highlights from the lower jaw; do not change legs.
 for yy in (60,61):
  for xx in range(29,38):
   if src.getpixel((x+xx,yy))==10:out.putpixel((x+xx,yy),2)
out.save(Path(__file__).resolve().parent/'overworld.png')
