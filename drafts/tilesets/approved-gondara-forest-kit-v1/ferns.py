"""Indexed, brush-ready understory for the Opal Ilex preview."""
from pathlib import Path
import json
import numpy as np
from PIL import Image,ImageDraw
import hns_io as h
from boardwalk import LEGIT,FILL
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'log-out'
OUT=ROOT/'ferns-out'

def blank(w,h):return Image.new('L',(w,h))
def frond(d, pts, side, highlight):
    # Pixel clusters follow the arch instead of drawing a round bush canopy.
    poly, vein=zip(*pts)
    # Cut one-pixel slots between leaflets against whatever is behind
    # this frond, so the crown is feathery instead of palm-like.
    layer=blank(*d._image.size)
    ink=ImageDraw.Draw(layer)
    ink.polygon(poly+tuple(reversed(vein)),fill=side)
    for i,((ax,ay),(bx,by)) in enumerate(zip(poly[:-1],poly[1:])):
        if max(abs(bx-ax),abs(by-ay))<3:continue
        cut=(round((ax+bx)/2),round((ay+by)/2))
        ink.point(cut,fill=0)
    ink.line(vein,fill=highlight,width=1)
    mask=layer.point(lambda x:255 if x else 0)
    d._image.paste(layer,(0,0),mask)

def tree():
    im=blank(32,32); d=ImageDraw.Draw(im)
    d.ellipse((10,26,22,30),fill=1);d.ellipse((12,26,20,29),fill=2)
    d.polygon([(14,11),(18,11),(17,24),(18,28),(13,28),(14,23)],fill=8)
    d.line([(15,15),(15,26)],fill=9,width=2)
    for y in (18,21,24):d.point((15,y),fill=10)
    # The viewed crown is elliptical, with the near fronds lower and darker.
    frond(d,[((9,3),(16,13)),((8,1),(13,8)),((4,2),(9,4)),((3,4),(5,5)),((4,6),(4,6))],4,5)
    frond(d,[((18,3),(16,13)),((21,1),(20,7)),((25,2),(24,5)),((28,5),(27,6)),((28,8),(28,8))],4,5)
    frond(d,[((15,9),(16,13)),((9,5),(11,10)),((4,6),(6,9)),((1,9),(3,11)),((1,14),(1,14))],4,6)
    frond(d,[((18,9),(16,13)),((23,6),(22,10)),((28,8),(27,12)),((30,13),(29,15)),((29,17),(29,17))],4,5)
    frond(d,[((14,10),(16,13)),((8,10),(12,15)),((4,12),(7,17)),((3,17),(4,20)),((4,21),(4,21))],3,5)
    frond(d,[((18,11),(16,13)),((22,11),(20,16)),((26,13),(23,18)),((28,17),(27,21)),((27,22),(27,22))],3,5)
    frond(d,[((16,12),(16,12)),((13,13),(17,16)),((10,16),(14,19)),((11,20),(13,22)),((12,23),(12,23))],4,5)
    frond(d,[((16,11),(16,11)),((19,13),(16,15)),((20,16),(17,19)),((21,19),(19,22)),((20,22),(20,24))],3,4)
    d.line([(13,11),(15,11),(17,12)],fill=6)
    for x,y,col in [(6,8,6),(10,9,5),(22,8,5),(6,15,5),(8,14,5),(23,15,4),(11,19,4),(8,4,5),(16,10,5),(17,3,5)]:
        if im.getpixel((x,y)):d.point((x,y),fill=col)
    return im

def low_a(shadow=True):
    im=blank(16,16);d=ImageDraw.Draw(im)
    if shadow:d.ellipse((3,11,13,14),fill=1)
    frond(d,[((3,5),(8,12)),((2,4),(5,8)),((0,6),(1,8)),((1,10),(1,10))],4,5)
    frond(d,[((7,3),(8,12)),((5,1),(8,6)),((5,4),(5,4))],4,6)
    frond(d,[((10,3),(8,12)),((13,3),(10,8)),((14,6),(14,6))],4,5)
    frond(d,[((10,8),(8,12)),((13,7),(11,11)),((15,9),(15,9))],3,5)
    d.point((8,12),fill=5)
    return im

def low_b(shadow=True):
    im=blank(16,16);d=ImageDraw.Draw(im)
    if shadow:d.ellipse((1,11,15,14),fill=1)
    frond(d,[((4,6),(8,12)),((2,5),(4,9)),((1,7),(1,7))],3,5)
    frond(d,[((8,5),(8,12)),((10,4),(9,9)),((13,6),(13,6))],4,6)
    frond(d,[((5,8),(8,13)),((3,8),(4,12)),((1,10),(1,10))],3,4)
    frond(d,[((11,8),(8,12)),((14,8),(12,12)),((14,10),(14,10))],3,5)
    d.point((8,12),fill=4)
    return im

def edge_shading(im):
    """Retain every pixel footprint and the original lit fills."""
    a=np.asarray(im)
    z=a.copy()
    # Colours 1 and 2 are existing fig shade and dark leaf green.
    y,x=np.indices(a.shape)
    q=np.pad(a,1)
    n,s,w,e=q[:-2,1:-1],q[2:,1:-1],q[1:-1,:-2],q[1:-1,2:]
    leaf=(a>=2)&(a<=6)
    if a.shape==(32,32):
        # Favour the sun-away side of each leaf, leaving the upper edge open.
        under=leaf&(s==0)&(y>=6)&((n>0)|(e>0))
        end=leaf&(e==0)&(s>0)&(y>=11)&(x>=19)
        z[under|end]=np.minimum(z[under|end],2)
        # Short occlusion edges within the crown, not rings around each frond.
        pockets=leaf&(a>=3)&(a<=4)&(y>=12)&(y<=19)&(x>=8)&(x<=26)&((s==2)|((s==3)&(e==2)))
        z[pockets]=2
        z[under&(a<=3)&(y>=15)&(y<=20)&(x>=10)&(x<=23)]=1
    else:
        edge=leaf&(((s==0)&(n>0))|((e==0)&(s>0)&(x>=8)))&(y>=5)
        z[edge]=np.minimum(z[edge],2)
        z[leaf&(a<=4)&(s==1)&(y>=10)]=2
        z[leaf&(a<=4)&(s==1)&(x>=5)&(x<=12)]=1
        z[leaf&(a>=3)&(a<=4)&(y>=8)&(s==2)&(x>=7)]=2
    assert np.array_equal(a!=0,z!=0)
    assert np.all(z<=a)
    return Image.fromarray(z)

def shrub_shadow(draw, wide=False):
    # Mark exact stock Ilex shrub 0x005 shadow colours using primary-bank
    # indices 14 (outer) and 15 (inner). Leaves keep their separate fig bank.
    old=np.asarray(edge_shading(draw()))
    plant=np.asarray(draw(shadow=False))!=0
    z=np.zeros((16,16),np.uint8)
    for y,left,right in [(11,5,10),(12,3,12),(13,3,12),(14,4,11),(15,6,9)]:
        e=int(wide and y not in (11,15))
        z[y,left-e:right+e+1]=14
    for y,left,right in [(12,4,11),(13,4,11),(14,6,9)]:
        e=int(wide)
        z[y,left-e:right+e+1]=15
    z[plant]=old[plant]
    assert np.array_equal(z[plant],old[plant])
    return Image.fromarray(z)

def export():
    OUT.mkdir(exist_ok=True)
    oldmap=np.fromfile(BASE/'map.bin','<u2').reshape(h.l.shape)
    newmap=oldmap.copy()
    desc=list(np.fromfile(BASE/'metatiles.bin','<u2').reshape(-1,8))
    oldcount=len(desc)
    attr=list(np.fromfile(BASE/'attributes.bin','<u2'))
    oldtiles=(BASE/'secondary.4bpp').read_bytes()
    a=np.frombuffer(oldtiles,dtype=np.uint8)
    raw=np.stack((a&15,a>>4),axis=-1).reshape(-1,8,8)
    tiles=h.T.copy();tiles[640:640+len(raw)]=raw
    pal=dict(h.palette)
    native=np.fromfile(BASE/'10.gbapal','<u2')
    pal[10]=(np.stack((native&31,native>>5&31,native>>10&31),axis=1)*255//31).astype(np.uint8)
    assert pal[10].shape==(16,3)
    cached={}; records={}
    def pack(q, bank=10):
        if not q.any():return 0
        k=q.tobytes()
        if k not in cached:
            i=640+len(raw)+len(cached)
            assert i<1024
            cached[k]=i;tiles[i]=q
        return cached[k]|bank<<12
    def place(name, image, x,y):
        z=np.array(image);assert np.max(z)<=15
        for j in range(z.shape[0]//16):
            for i in range(z.shape[1]//16):
                xy=(x+i,y+j)
                assert xy not in FILL and xy not in records
                xx,yy=xy
                v=int(oldmap[yy,xx]);b=v&1023
                assert b in LEGIT and not v&0xc00, (xy,hex(v))
                under=h.words(b)
                assert not any(np.any(h.unpack(w)) for w in under[4:])
                patch=z[16*j:16*(j+1),16*i:16*(i+1)]
                tile=640+len(desc);assert tile<1024
                newmap[yy,xx]=(v&0xfc00)|tile
                ground=[];overlay=[]
                for quadrant,(Y,X) in enumerate(((0,0),(0,8),(8,0),(8,8))):
                    q=patch[Y:Y+8,X:X+8]
                    shadow=q>=14
                    if shadow.any():
                        assert int(under[quadrant])>>12==0
                        base=np.where(shadow,q,h.unpack(under[quadrant]))
                        ground.append(pack(base,bank=0))
                    else:
                        ground.append(int(under[quadrant]))
                    overlay.append(pack(np.where(shadow,0,q)))
                desc.append(ground+overlay)
                attr.append(h.attribute(b)|0x1000)
                records[xy]={'piece':name,'metatile':tile}
    place('tree fern',edge_shading(tree()),41,10)
    place('tree fern',edge_shading(tree()),62,22)
    for xy in ((46,9),(63,15),(55,28),(61,24)):place('upright clump',shrub_shadow(low_a),*xy)
    for xy in ((47,9),(63,21),(56,26),(62,24)):place('low clump',shrub_shadow(low_b,wide=True),*xy)
    clipped=tiles[640:640+((len(raw)+len(cached)+15)//16)*16]
    assert len(clipped)<=384 and np.array_equal(oldmap&0xfc00,newmap&0xfc00)
    assert np.count_nonzero(oldmap!=newmap)==len(records)
    q=clipped.reshape(-1,64)
    (OUT/'secondary.4bpp').write_bytes((q[:,::2]|q[:,1::2]<<4).tobytes())
    z=clipped.reshape(-1,16,8,8).transpose(0,2,1,3).reshape(-1,128)
    im=Image.fromarray(z);im.putpalette([j*17 for j in range(16) for _ in range(3)]);im.save(OUT/'secondary.png',bits=4)
    for name in ('10.gbapal','10.pal'):(OUT/name).write_bytes((BASE/name).read_bytes())
    ds=np.array(desc,dtype='<u2');ds.tofile(OUT/'metatiles.bin')
    np.array(attr,dtype='<u2').tofile(OUT/'attributes.bin')
    newmap.astype('<u2').tofile(OUT/'map.bin')
    assert (OUT/'secondary.4bpp').read_bytes().startswith(oldtiles)
    assert ds[:oldcount].tobytes()==(BASE/'metatiles.bin').read_bytes()
    def block(n):return ds[n-640] if n>=640 else h.words(n)
    for name,(x,y) in [('trail',(39,5)),('gully',(56,16)),('turn',(49,21))]:
        for grid,tag in [(newmap,'ferns'),(oldmap,'boardwalk')]:
            h.maprender((grid[y:y+10,x:x+15]&1023),lambda i:h.render(block(i),pal,tiles)).save(OUT/f'{name}-{tag}.png')
    for name,sprite in [('tree-fern',edge_shading(tree())),('low-upright',shrub_shadow(low_a)),('low-spreading',shrub_shadow(low_b,wide=True))]:
        preview_pal=pal[10].copy()
        if name!='tree-fern':
            raw=(h.palette[0][14:16].astype(np.uint16)>>3)
            preview_pal[14:16]=raw*255//31
        sprite.putpalette(preview_pal.flatten().tolist()+[0]*(768-48))
        sprite.save(OUT/f'{name}.png',transparency=0,bits=4)
    (OUT/'placements.json').write_text(json.dumps({'locations':{f'{x},{y}':r for (x,y),r in records.items()},
      'added_palette_banks':0,'added_patterns':len(cached),'changed_cells':len(records),'production_collision':False},indent=2)+'\n')
if __name__=='__main__':export()
