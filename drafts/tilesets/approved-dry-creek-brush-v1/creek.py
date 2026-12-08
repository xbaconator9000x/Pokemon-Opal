"""Reusable dry-wash metatiles. Compose paths from an atlas, never slice a map painting."""
import argparse, json, itertools
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from brush import verify,neighbors,label
DETAIL_MASKS=(10,55,110,155,205,255)
PILOTS={
 'A':sorted({(x,18) for x in range(8,21)}|{(x,19) for x in range(11,17)}),
 'B':sorted({(x,28) for x in range(11,20)}|{(18,y) for y in range(24,28)}|{(19,y) for y in range(24,28)}|
            {(16,22),(16,23),(16,24),(17,24),(17,25)}),
}
def pixels(path):
    a=np.array(Image.open(path),dtype=np.uint8)
    return a.reshape(-1,8,16,8).transpose(0,2,1,3).reshape(-1,8,8)
def rawpack(arr):
    arr=arr.reshape(-1,64)
    return (arr[:,0::2]|arr[:,1::2]<<4).tobytes()
def render(raw,desc,tiles,pal):
    out=np.zeros((raw.shape[0]*16,raw.shape[1]*16,3),np.uint8)
    for y,x in np.ndindex(raw.shape):
        for i,w in enumerate(desc[int(raw[y,x])&1023]):
            w=int(w); a=tiles[w&1023][::-1 if w&2048 else 1,::-1 if w&1024 else 1]
            xx=x*16+(i%2)*8; yy=y*16+(i//2%2)*8
            view=out[yy:yy+8,xx:xx+8]; c=pal[w>>12][a]
            if i<4:view[:]=c
            else:view[a!=0]=c[a!=0]
    return Image.fromarray(out)
def build(source,red,out):
    out.mkdir(exist_ok=True)
    layout=source/'data/layouts/Route46'
    rows=np.fromfile(layout/'map.bin','<u2').reshape(46,27)
    sets=[source/'data/tilesets/primary/johto_north_east',source/'data/tilesets/secondary/cherrygrove_city']
    tiles=np.vstack([pixels(s/'tiles.png') for s in sets])
    desc0=np.zeros((1024,8),'<u2');ats0=np.zeros(1024,'<u2')
    for off,s in zip((0,640),sets):
        d=np.fromfile(s/'metatiles.bin','<u2').reshape(-1,8)
        at=np.fromfile(s/'metatile_attributes.bin','<u2')
        desc0[off:off+len(d)]=d;ats0[off:off+len(at)]=at
    orig_pal=np.array([[list(map(int,line.split())) for line in (sets[i>=7]/'palettes'/f'{i:02d}.pal').read_text().splitlines()[3:19]] for i in range(13)],dtype=np.uint8)
    pal=orig_pal.copy()
    for slot, rgb in json.loads(red.read_text()).items():
        values=np.asarray(rgb,dtype=int)
        assert int(slot) in (0,1,5) and values.shape==(16,3) and np.all((values>=0)&(values<=255))
        pal[int(slot)]=values
    used=set(map(int,np.hstack((rows.ravel(),np.fromfile(layout/'border.bin','<u2')))&1023))
    usedraw=set(int(w)&1023 for i in used for w in desc0[i])
    free_meta=iter(i for i in range(1023,639,-1) if i not in used and not desc0[i].any() and not ats0[i])
    free_raw=iter(i for i in range(1023,639,-1) if i not in usedraw and not tiles[i].any())
    desc=desc0.copy();ats=ats0.copy();t=tiles.copy()
    assert len(tiles)==len(desc)==len(ats)==1024
    art=verify()
    for k in DETAIL_MASKS:
        dust=art[k].copy()
        for y,x,c in [(6,5,13),(6,6,8),(7,6,15),(7,7,15),(9,10,13),(9,11,13),(10,10,8),(11,10,15)]:
            if dust[y,x]==14:dust[y,x]=c
        art[256+k]=dust
    last={}
    for x,y in itertools.chain.from_iterable(PILOTS.values()):
        cell=int(rows[y,x]); i=cell&1023
        assert not cell&0xc00 and i in (0,1,8,9),(x,y,hex(cell))
        last[i]=int(ats0[i])
    assert len(set(last.values()))==1,last
    # All target cells share walkability and behaviour. One actual record per
    # piece, with the same stock base in both maps. Do not allocate per position.
    base=min(last)
    atlas={}
    seen={}
    floor=np.zeros((16,16),np.uint8)
    for i,w in enumerate(desc0[base,:4]):
        w=int(w); assert w>>12==0
        x=(i%2)*8;y=(i//2)*8
        floor[y:y+8,x:x+8]=tiles[w&1023][::-1 if w&2048 else 1,::-1 if w&1024 else 1]
    assert not any(tiles[int(w)&1023].any() for w in desc0[base,4:])
    for k,a in art.items():
        # Bank and earth share literal palette zero; bake them into the
        # background. A foreground decal would draw over the player's feet.
        a=np.where(a,a,floor)
        subt=[]
        for y,x in ((0,0),(0,8),(8,0),(8,8)):
            sub=a[y:y+8,x:x+8]; by=sub.tobytes()
            if not sub.any():subt.append(0);continue
            if by not in seen:seen[by]=next(free_raw);t[seen[by]]=sub
            subt.append(seen[by])
        i=atlas[k]=next(free_meta)
        desc[i]=[*subt,*desc0[base,4:]]
        ats[i]=ats0[base]
    assert np.array_equal(desc[list(used)],desc0[list(used)])
    assert np.array_equal(t[list(usedraw)],tiles[list(usedraw)])
    for name,path in PILOTS.items():
        new=rows.copy(); entries=[]; cells=set(path)
        for i,(x,y) in enumerate(path):
            key=neighbors(cells,x,y)
            if (x+3*y)%7==1 and (key+256) in atlas:key+=256
            new[y,x]=(rows[y,x]&0xfc00)|atlas[key]
            entries.append((x,y,key,atlas[key]))
        assert np.array_equal(ats0[rows&1023],ats[new&1023])
        assert np.array_equal(rows&0xfc00,new&0xfc00)
        new.tofile(out/f'{name}-map.bin')
        (out/f'{name}-placement.json').write_text(json.dumps(entries,indent=1)+'\n')
        full=render(new,desc,t,pal); full.save(out/f'{name}-full.png')
        cx,cy={'A':(14,19),'B':(16,25)}[name]
        box=(cx*16-112,cy*16-72,cx*16+128,cy*16+88)
        full.crop(box).save(out/f'{name}-1x.png')
    render(rows,desc0,tiles,orig_pal).crop((112,232,352,392)).save(out/'Stock-Route46-1x.png')
    for i in range(13):
        (out/f'pal-{i:02d}.pal').write_text('JASC-PAL\n0100\n16\n'+'\n'.join(' '.join(map(str,v)) for v in pal[i])+'\n',newline='\r\n')
    (out/'secondary.4bpp').write_bytes(rawpack(t[640:]))
    indexed=t[640:].reshape(-1,16,8,8).transpose(0,2,1,3).reshape(-1,128)
    im=Image.fromarray(indexed);im.putpalette([i*17 for i in range(16) for _ in range(3)]);im.save(out/'secondary.png',bits=4)
    desc[640:].tofile(out/'secondary-metatiles.bin');ats[640:].tofile(out/'secondary-attributes.bin')
    for i in (0,1,5):
        b=pal[i].astype('<u2')>>3
        (b[:,0]|b[:,1]<<5|b[:,2]<<10).tofile(out/f'palette-{i:02d}.gbapal')
    sheet=Image.new('RGB',(240,335),'#202925'); d=ImageDraw.Draw(sheet)
    for i,(key,im) in enumerate(art.items()):
        x=7+i%8*29;y=3+i//8*47
        c=np.where(im[...,None]>0,pal[0][im],pal[0][8])
        sheet.paste(Image.fromarray(c).resize((24,24),Image.Resampling.NEAREST),(x,y))
        d.text((x,y+25),f'{key:02X}',fill='white')
    sheet.save(out/'Atlas.png')
    (out/'brush-rules.json').write_text(json.dumps({f'{k:02X}':{'neighbors':label(k%256),'metatile':v,'sediment_variant':k>=256} for k,v in atlas.items()},indent=2)+'\n')
    common=set(e[2] for e in json.loads((out/'A-placement.json').read_text()))&set(e[2] for e in json.loads((out/'B-placement.json').read_text()))
    report={'reusable_metatiles':atlas,'47_main_styles':47,'sediment_variants':len(DETAIL_MASKS),'8px_patterns':len(seen),'same_pieces_used_in_both':sorted(common),'added_palette_banks':0,'stock_collision_elevation_behaviour_preserved':True,'canonical_neighborhoods_checked':256,'seamless_full_fill_verified':True}
    (out/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for a in ('hns_reference','red_reference','output'):p.add_argument(a,type=Path)
    a=p.parse_args();build(a.hns_reference,a.red_reference,a.output)
