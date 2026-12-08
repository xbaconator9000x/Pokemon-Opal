"""Relayer one wet-tropics fig family on the actual Ilex forest metatile grid."""
from hns_io import *
import collections,hashlib
from PIL import ImageFont
bank = 10
pal = np.array([tuple(bytes.fromhex(s)) for s in (
    '000000','203A28','274D27','356129','61883B','7CA345','A5C35C','C4D879',
    '514638','817452','B4A274','2D6039','000000','000000','000000','000000')],np.uint8)
pal=(pal.astype(int)//8)*255//31
# The diagonal corners of stock tree-foot tiles contain actual Ilex grass.
# Their four colours must survive bit-for-bit in the native palette.
pal[12:16]=palette[8][12:16]
cmap = {0x288:(0,0),0x289:(1,0),0x28a:(2,0),0x290:(0,1),0x291:(1,1),0x292:(2,1),
        0x298:(0,0),0x299:(1,0),0x29a:(2,0),0x2a0:(0,1),0x2a1:(1,1),0x2a2:(2,1),
        0x2a8:(0,2),0x2a9:(1,2),0x2aa:(2,2),0x2ae:(0,0),0x2af:(2,0),
        0x2b0:(0,2),0x2b1:(1,2),0x2b2:(2,2)}
def lo(points):
 return [(int(x),int(y)) for x,y in points]
# Lobe silhouettes share a broad horizontal shoulder, not a row of pointed crowns.
canvas=Image.new('P',(48,32),3);d=ImageDraw.Draw(canvas)
def lobe(out,base,high):
 d.polygon(lo(out),fill=3);d.polygon(lo(base),fill=5);d.polygon(lo(high),fill=6)
lobe([(3,0),(18,-2),(23,2),(26,6),(24,12),(18,17),(10,16),(5,13),(1,8)],[(4,1),(14,-1),(21,2),(24,6),(21,11),(16,14),(8,13),(4,10),(3,7)],[(5,2),(10,0),(17,0),(20,3),(19,6),(14,6),(10,9),(6,8)])
lobe([(24,-1),(36,-2),(43,2),(47,6),(47,12),(39,16),(30,13),(23,10),(20,5)],[(25,1),(35,-1),(42,3),(45,6),(44,10),(38,13),(32,11),(27,11),(23,7)],[(26,2),(34,0),(39,2),(41,4),(37,6),(32,6),(29,8),(25,7)])
lobe([(12,11),(23,8),(31,11),(37,15),(37,22),(30,27),(23,28),(14,24),(10,20)],[(13,12),(22,10),(29,12),(34,15),(35,20),(30,24),(25,25),(19,24),(13,21),(12,17)],[(16,13),(23,11),(29,13),(32,15),(31,18),(25,17),(21,20),(16,18)])
lobe([(-1,11),(6,10),(12,14),(15,19),(14,25),(10,29),(4,31),(-1,28)],[(-1,13),(6,12),(10,15),(13,19),(12,23),(8,26),(3,27),(-1,25)],[(0,14),(5,13),(9,15),(10,18),(8,20),(4,20),(0,17)])
lobe([(38,12),(47,11),(49,21),(47,29),(42,30),(36,27),(32,23),(32,18)],[(38,14),(46,13),(48,18),(47,24),(43,27),(38,26),(34,22),(34,18)],[(38,15),(43,14),(46,15),(47,18),(43,20),(40,18),(37,19)])
# Sparse tiny paired leaf marks; decorative rather than stippled.
# Low foliage covers the gap between the broad lobes and the lower lip.
lobe([(8,22),(13,21),(23,24),(30,25),(33,29),(27,32),(14,33),(8,30)],[(11,23),(17,23),(23,25),(28,26),(30,28),(25,30),(16,31),(11,28)],[(13,24),(18,24),(20,25),(24,25),(25,26),(21,28),(15,28),(13,27)])
for x,y in [(10,3),(13,4),(31,3),(37,5),(20,14),(26,15),(41,17),(6,17),(19,20),(29,21)]:
 d.line(((x,y),(x+1,y)),fill=7)
crowns=np.asarray(canvas).copy()
# Second silhouette leans the opposite way and breaks the conspicuous
# uniform high scallop in a row. Wide branches share the native low rim.
alt=Image.fromarray(np.ascontiguousarray(crowns[:,::-1]))
q=ImageDraw.Draw(alt)
q.polygon([(4,10),(12,4),(22,2),(28,3),(34,7),(37,11),(32,15),(25,15),(20,17),(11,17),(5,15)],fill=3)
q.polygon([(6,10),(13,6),(23,4),(29,5),(34,8),(35,11),(31,13),(25,13),(19,15),(12,15),(7,13)],fill=5)
q.polygon([(9,10),(15,7),(23,5),(29,6),(31,8),(27,9),(22,8),(17,10),(12,12)],fill=6)
q.line([(13,9),(16,8)],fill=7)
canopies=(crowns,np.asarray(alt).copy())
rawtiles={};banktiles=T.copy()
base_secondary=max(max(np.nonzero(T[640:].any(axis=(1,2)))[0]),max((int(w)&1023)-640 for m in met for q in m for w in q if (int(w)&1023)>=640))+1
def pack(q):
 a=np.asarray(q,np.uint8); k=a.tobytes()
 if k not in rawtiles:
  n=640+base_secondary+len(rawtiles);assert n<1024
  rawtiles[k]=n;banktiles[n]=a
 return rawtiles[k]|bank<<12
def original_layer(v,which=1):
 a=np.zeros((16,16),np.uint8);banks=np.zeros_like(a)
 for j,w in enumerate(words(v)[which*4:which*4+4]):
  x=(j%2)*8;y=(j//2)*8
  a[y:y+8,x:x+8]=unpack(w);banks[y:y+8,x:x+8]=int(w)>>12
 return a,banks
def tree_art(v,joined=False,variant=0):
 x,y=cmap[v]
 which=0 if v in [0x2b0,0x2b1,0x2b2] else 1
 a,b=original_layer(v,which); result=np.zeros_like(a)
 if y<2:
  green=(a>0)&(a<=5)
  result[green]=canopies[variant][y*16:y*16+16,x*16:x*16+16][green]
  # Keep the native silhouette and darken its original rim, not the whole crown.
  result[(a==4)&green]=np.minimum(result[(a==4)&green],3)
  # Round edge clusters with a brighter half above the native shadow.
  r=(a==2)&green&(result==3);result[r]=4
  r=(a==1)&green&(result==5);result[r]=6
  result[(a==5)&(b==8)]=11
  if v==0x2a1:
   # At the last hanging leaves, draw two slanted buttress root tips.
   for j,k in ((13,7),(14,6),(14,7),(15,5),(15,6),(13,9),(14,9),(15,10)):
    if a[j,k]!=0: result[j,k]=9 if k in (6,7,9) else 8
  for q,c in [(8,8),(12,12),(13,13),(14,14),(15,15)]:
   result[a==q]=c
 else:
  for q,c in [(3,11),(4,1),(5,11),(6,8),(7,9),(8,8),(12,12),(13,13),(14,14),(15,15)]:
   result[a==q]=c
  if x==1:
   z=Image.fromarray(result)
   d=ImageDraw.Draw(z)
   d.polygon([(5,0),(10,0),(11,5),(14,7),(15,9),(13,9),(10,8),(8,6),(7,8),
              (4,10),(1,10),(1,9),(4,7),(5,5)],fill=8)
   d.polygon([(6,0),(9,0),(9,3),(7,6),(5,8),(2,9),(5,6),(6,3)],fill=9)
   d.polygon([(9,2),(10,4),(12,7),(14,8),(13,8),(10,7),(8,5)],fill=9)
   d.line([(7,2),(7,4),(6,6),(4,8)],fill=10)
   result=np.asarray(z).copy()
  outside=(a>=12)&(b==8)
  result[outside]=a[outside]
  # Cast a small contact shadow down/right from the new buttress roots.
  # Use the existing two shade colours; never fill the metatile corners.
  spill=np.zeros_like(outside)
  if x==1:
   root=np.isin(result,[8,9,10])
   near=np.zeros_like(root)
   near[1:,:]|=root[:-1,:]
   near[1:,1:]|=root[:-1,:-1]
   near[2:,1:]|=root[:-2,:-1]
   near[:7,:]=False
   result[near&(result==11)]=1
   # Single-pixel bevel where a foreground root flares towards the oval rim.
   spill[13,2:14]=outside[13,2:14]&root[10,1:13]
   assert np.count_nonzero(spill)<=2
   result[spill]=11
  assert np.array_equal(pal[result[outside&~spill]],palette[8][a[outside&~spill]]), hex(v)
 # A shaded skirt links adjacent crowns only where their stock silhouettes meet.
 # Outer boundary and roots remain unmodified when there is open path beside them.
 assert np.array_equal(result==0,a==0), (v,np.unique(a[result==0]))
 if joined and y<2:
  for j in range(16):
   for k in range(5):
    q=15-k if x==2 else k
    if result[j,q] in (12,13,14,15):
     result[j,q]=3+(j%12 in (5,6,7,8) and k>=1) if j%8!=0 else 2
  for j in range(4,13):
   length=(1,2,3,4,4,3,3,2,1)[j-4]
   for k in range(length):
    q=15-k if x==2 else k
    if result[j,q] in (0,12,13,14,15):
     result[j,q]=4 if 6<=j<=9 or (k>=2 and 4<=j<=10) else 3
 return result,which
newtiles=P/'native';newtiles.mkdir(exist_ok=True)
pals={**palette,bank:pal}
ms={}; changed=l.copy()
for y,x in np.argwhere(np.isin(lv,list(cmap))):
 v=int(lv[y,x]); cx,cy=cmap[v]; dx=-1 if cx==0 else 1
 nv=int(lv[y,x+dx]) if 0<=x+dx<lv.shape[1] else 0
 joined=(cx in (0,2) and cy<2 and cmap.get(nv)==(2-cx,cy)
         and bool(l[y,x]&0x0c00) and bool(l[y,x+dx]&0x0c00))
 variant=((x-cx)//3+(y-cy)//3)&1 if cy<2 else 0
 mark=(v,joined,variant)
 if mark not in ms:
  a,h=tree_art(v,joined,variant)
  ws=np.array(words(v)).copy()
  for j in range(4):
   u=j%2*8;b=j//2*8
   ws[h*4+j]=pack(a[b:b+8,u:u+8])
  ms[mark]=(640+len(met[1])+len(ms),ws,attribute(v))
 i=ms[mark][0]
 changed[y,x]=(l[y,x]&0xfc00)|i
# Retint stock crown fringe only when directly above a fig crown centre. The
# same stock IDs elsewhere can mean a hedge or grass and remain untouched.
for y,x in np.argwhere(np.isin(lv,[0x281,0x283,0x285])):
 if y+1>=lv.shape[0] or cmap.get(int(lv[y+1,x]))!=(1,0):continue
 v=int(lv[y,x]);mark=(v,False,0)
 if mark not in ms:
  a,h=original_layer(v)
  z=np.zeros_like(a)
  for old,new in [(1,6),(2,5),(3,4),(4,3)]:
   z[a==old]=new
  assert np.array_equal(z>0,a>0)
  ws=np.array(words(v)).copy()
  for j in (2,3):
   u=(j%2)*8;ws[4+j]=pack(z[8:,u:u+8])
  ms[mark]=(640+len(met[1])+len(ms),ws,attribute(v))
 changed[y,x]=(l[y,x]&0xfc00)|ms[mark][0]
assert np.array_equal(changed&0xfc00,l&0xfc00)
assert all(m[2]==attribute(v) for (v,_,_),m in ms.items())
assert all(bank!=int(w)>>12 for v in np.unique(lv) for w in words(int(v)) if unpack(w).any())
by_id={n:w for n,w,_ in ms.values()}
def nrender(i):
 return render(by_id[i] if i in by_id else words(i), pals,banktiles)
stock=maprender(lv,lambda i:render(words(i))); candidate=maprender(changed&1023,nrender)
for label,origin in [('row',(42,3)),('corner',(54,22))]:
 x,y=origin;box=(x*16,y*16,x*16+240,y*16+160)
 stock.crop(box).save(P/f'{label}-stock.png')
 candidate.crop(box).save(P/f'{label}-fig.png')
candidate.resize((656,584),Image.Resampling.NEAREST).save(P/'map-mini.png')
tiles=(base_secondary+len(rawtiles)+15)//16*16
ar=banktiles[640:640+tiles].reshape(-1,16,8,8).transpose(0,2,1,3).reshape(-1,128)
im=Image.fromarray(ar);im.putpalette([i*17 for i in range(16) for _ in range(3)]); im.save(newtiles/'secondary.png',bits=4)
np.concatenate([met[1],np.array([v[1] for v in ms.values()])]).astype('<u2').tofile(newtiles/'metatiles.bin')
np.concatenate([attrs[1],np.array([v[2] for v in ms.values()])]).astype('<u2').tofile(newtiles/'attributes.bin')
changed.astype('<u2').tofile(newtiles/'map.bin')
(newtiles/'10.pal').write_text('JASC-PAL\n0100\n16\n'+'\n'.join(' '.join(map(str,row)) for row in pal)+'\n',newline='\r\n')
report={'Ilex_stock_sha':hashlib.sha256((L/'map.bin').read_bytes()).hexdigest(),'metatiles':len(ms),'tile_patterns':len(rawtiles),'bank':bank,'outer_canopy_coverage_preserved':True,'internal_crown_joins':True,'preserved_cell_collision_and_elevation':True,'preserved_metatile_attributes':True}
(P/'fig-report.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
