"""Six original indexed compact-lizard cells; no stock pixels copied."""
from PIL import Image,ImageDraw
from pathlib import Path
R=Path(__file__).resolve().parent
side=Image.open(R/'side_pose.png');pal=side.getpalette()
def blank():
 a=Image.new('P',(32,32),0);a.putpalette(pal);return a
def side_frame(phase):
 a=blank();a.paste(side,(0,1))
 if phase:
  d=ImageDraw.Draw(a)
  # Erase first pose's lower contacts only; reattach alternate diagonal footfalls.
  d.rectangle((9,26,25,30),fill=0)
  d.polygon([(12,23),(15,23),(16,27),(17,29),(15,30),(13,30),(12,27)],fill=1)
  d.polygon([(13,24),(14,24),(15,27),(16,29),(14,29)],fill=4)
  d.polygon([(20,23),(23,23),(22,27),(21,30),(18,30),(19,28)],fill=1)
  d.polygon([(21,24),(22,24),(21,28),(20,29),(19,29)],fill=4)
  d.line([(16,30),(18,30)],fill=1);d.line([(19,30),(22,30)],fill=1)
 return a
def down_frame(phase):
 a=blank();d=ImageDraw.Draw(a)
 # Short tail emerges behind the body and ends in one small coloured stone.
 d.polygon([(19,20),(23,17),(24,14),(23,12),(25,12),(26,16),(24,20),(21,23)],fill=1)
 d.polygon([(21,19),(23,17),(24,15),(25,16),(23,20)],fill=4)
 d.polygon([(22,9),(25,9),(27,11),(27,13),(25,15),(22,14),(21,12)],fill=1)
 d.polygon([(22,10),(25,10),(26,12),(24,14),(22,13)],fill=12)
 d.point((23,10),fill=7);d.point((25,11),fill=13);d.point((23,13),fill=14)
 # Rear legs first, joined beneath a compact low body.
 for xx,dx in ((12,1 if phase else -1),(20,-1 if phase else 1)):
  d.polygon([(xx-1,23),(xx+1,23),(xx+dx+1,29),(xx+dx+1,30),(xx+dx-2,30),(xx+dx-1,28)],fill=1)
  d.line([(xx,24),(xx+dx,29)],fill=4,width=1)
 d.polygon([(11,18),(15,16),(20,17),(23,21),(21,27),(12,27),(9,23)],fill=1)
 d.polygon([(12,19),(15,17),(19,18),(21,21),(20,25),(13,25),(11,23)],fill=4)
 d.polygon([(13,19),(16,18),(20,20),(19,23),(13,23)],fill=5)
 # Folded frill flanks short face without a circular face ring.
 d.polygon([(9,16),(12,12),(16,13),(19,12),(23,16),(22,21),(19,22),(13,22),(10,21)],fill=1)
 d.polygon([(11,16),(13,14),(16,15),(19,14),(21,17),(20,20),(12,20)],fill=5)
 d.line([(11,17),(12,20)],fill=7);d.line([(21,17),(20,20)],fill=7)
 d.polygon([(13,17),(16,16),(19,17),(20,20),(19,22),(13,22),(12,20)],fill=4)
 d.point((14,19),fill=1);d.point((18,19),fill=1)
 d.line([(15,21),(18,21)],fill=6)
 # Front pair grows from the chest and alternates opposite the rear pair.
 for xx,dx in ((11,-1 if phase else 1),(21,1 if phase else -1)):
  d.polygon([(xx-1,22),(xx+1,22),(xx+dx+1,27),(xx+dx+2,30),(xx+dx-2,30),(xx+dx-1,27)],fill=1)
  d.line([(xx,23),(xx+dx,28)],fill=4,width=1)
 return a
def up_frame(phase):
 a=blank();d=ImageDraw.Draw(a)
 # Tail tip is hidden behind the folded frill in this camera angle.
 for xx,dx in ((12,-1 if phase else 1),(20,1 if phase else -1)):
  d.polygon([(xx-1,23),(xx+1,23),(xx+dx+1,29),(xx+dx+1,30),(xx+dx-2,30),(xx+dx-1,28)],fill=1)
  d.line([(xx,24),(xx+dx,29)],fill=4)
 d.polygon([(11,18),(15,16),(20,17),(23,21),(21,27),(12,27),(9,23)],fill=1)
 d.polygon([(12,19),(15,17),(19,18),(21,21),(20,25),(13,25),(11,23)],fill=4)
 d.polygon([(13,18),(16,17),(20,19),(19,23),(13,23)],fill=5)
 d.polygon([(10,17),(12,13),(16,12),(20,13),(22,17),(21,21),(11,21)],fill=1)
 d.polygon([(12,17),(13,14),(16,13),(19,14),(20,17),(19,20),(13,20)],fill=5)
 d.line([(13,17),(14,20)],fill=7);d.line([(19,17),(18,20)],fill=7)
 d.polygon([(13,13),(16,11),(19,13),(19,17),(13,17)],fill=1)
 d.polygon([(14,13),(16,12),(18,13),(18,16),(14,16)],fill=4)
 for xx,dx in ((11,1 if phase else -1),(21,-1 if phase else 1)):
  d.polygon([(xx-1,22),(xx+1,22),(xx+dx+1,27),(xx+dx+2,30),(xx+dx-2,30),(xx+dx-1,27)],fill=1)
  d.line([(xx,23),(xx+dx,28)],fill=4)
 return a
sheet=Image.new('P',(192,32),0);sheet.putpalette(pal)
for cell,im in enumerate([down_frame(0),down_frame(1),up_frame(0),up_frame(1),side_frame(0),side_frame(1)]):sheet.paste(im,(cell*32,0))
sheet.save(R/'overworld.png')
