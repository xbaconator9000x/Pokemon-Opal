"""R5 isolated Lifegiver tail and gait, Yartamuti source unchanged; pinned R4 inputs."""
from pathlib import Path
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parent
src=R.parent/'targeted-r4'/'lifegiver'
for name in ('anim_front','back','overworld'):
 im=Image.open(src/(name+'.png'))
 out=im.copy();d=ImageDraw.Draw(out)
 if name=='anim_front':
  for f in (0,64):
   # Cover only the R4 tip; attach the larger stone to the terminal tail shaft.
   y=f+(29 if f==0 else 28)
   d.polygon([(51,y-1),(53,y-4),(56,y-5),(59,y-3),(60,y),(59,y+3),(56,y+4),(53,y+2),(51,y+1)],fill=1)
   d.polygon([(52,y-1),(54,y-3),(57,y-4),(59,y-2),(59,y+1),(57,y+3),(54,y+2)],fill=12)
   d.polygon([(55,y-3),(58,y-2),(58,y),(56,y+1),(54,y)],fill=13)
   d.polygon([(53,y+1),(55,y+1),(57,y+2),(56,y+3)],fill=14)
   d.point((55,y-2),fill=7);d.point((56,y-3),fill=7)
 if name=='overworld':
  # Distinct two-frame footfalls in each supported facing, on the same grounded y=29.
  # Each pose retains two fore and two hind limb contacts; rear contacts are shorter and dimmer.
  for cell in range(6):
   x0=cell*32
   # Clear only existing lower limb pixels, never body above y=24 or silhouette elsewhere.
   for y in range(25,30):
    for x in range(6,27):
     if im.getpixel((x0+x,y))!=0:out.putpixel((x0+x,y),0)
   d=ImageDraw.Draw(out)
   if cell in (0,1):
    pairs=([(10,25,8,29),(21,25,23,29),(13,25,14,29),(18,25,17,29)] if cell==0 else
           [(10,25,12,29),(21,25,19,29),(13,25,12,29),(18,25,20,29)])
   elif cell in (2,3):
    pairs=([(10,25,8,29),(21,25,23,29),(13,25,14,29),(18,25,17,29)] if cell==2 else
           [(10,25,12,29),(21,25,19,29),(13,25,12,29),(18,25,20,29)])
   else:
    pairs=([(13,25,10,29),(19,25,21,29),(15,25,14,29),(21,25,23,29)] if cell==4 else
           [(13,25,15,29),(19,25,18,29),(15,25,13,29),(21,25,22,29)])
   for i in (3,2,1,0):
    sx,sy,fx,fy=pairs[i]
    shade=5 if i<2 else 4
    d.line([(x0+sx,sy),(x0+fx,fy-1)],fill=1,width=3 if i<2 else 2)
    d.line([(x0+sx,sy),(x0+fx,fy-1)],fill=shade,width=1)
    d.line([(x0+fx-2,fy),(x0+fx+2,fy)],fill=1,width=1)
    d.point((x0+fx,fy),fill=shade)
  # South-facing curl exposes its terminal tip above the right shoulder; north hides it.
  for cell in (0,1):
   x=cell*32
   d=ImageDraw.Draw(out)
   d.polygon([(x+20,1),(x+22,1),(x+24,3),(x+23,5),(x+21,5),(x+19,3)],fill=1)
   d.polygon([(x+20,2),(x+22,2),(x+23,3),(x+22,4),(x+20,4)],fill=12)
   d.point((x+21,2),fill=13);d.point((x+20,3),fill=14);d.point((x+22,2),fill=7)
  # A saturated opal stone is the literal end of each lateral tail, not a detached glint.
  for cell in (4,5):
   x=cell*32
   d=ImageDraw.Draw(out)
   d.polygon([(x+27,7),(x+29,7),(x+30,9),(x+29,11),(x+27,11),(x+26,9)],fill=1)
   d.polygon([(x+27,8),(x+29,8),(x+29,10),(x+27,10)],fill=12)
   d.point((x+28,8),fill=13);d.point((x+27,10),fill=14);d.point((x+29,9),fill=7)
 out.save(R/'lifegiver'/(name+'.png'))
Image.open(R/'lifegiver/anim_front.png').crop((0,0,64,64)).save(R/'lifegiver/front.png')
for name in ('normal','shiny'):(R/'lifegiver'/(name+'.pal')).write_bytes((src/(name+'.pal')).read_bytes())
