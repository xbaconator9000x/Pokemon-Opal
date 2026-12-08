"""Eight-neighbour creek brush: all 47 path masks, native 16×16 grid."""
import itertools
import numpy as np
N,E,S,W,NE,SE,SW,NW=(1<<i for i in range(8))
NEIGHBORS={N:(0,-1),E:(1,0),S:(0,1),W:(-1,0),NE:(1,-1),SE:(1,1),SW:(-1,1),NW:(-1,-1)}
DIAGONALS=((NE,N,E),(SE,S,E),(SW,S,W),(NW,N,W))
def canonical(bits):
    for diagonal,a,b in DIAGONALS:
        if bits&(a|b)!=(a|b): bits &= ~diagonal
    return bits
KEYS=sorted({canonical(m) for m in range(256)})
assert len(KEYS)==47
def neighbors(cells,x,y):
    return canonical(sum(bit for bit,(dx,dy) in NEIGHBORS.items() if (x+dx,y+dy) in cells))
yy,xx=np.indices((16,16))
def shape(bits):
    """Whole tile is paintable; banks inset 2px. Corners are deliberate steps."""
    xside=np.where(xx<8,W,E)
    yside=np.where(yy<8,N,S)
    diag=np.where(yy<8,np.where(xx<8,NW,NE),np.where(xx<8,SW,SE))
    u=np.minimum(xx,15-xx);v=np.minimum(yy,15-yy)
    a,b=(bits&xside)!=0,(bits&yside)!=0
    return (a|(u>=2))&(b|(v>=2))&~(~a&~b&(u+v<6))&~(a&b&((bits&diag)==0)&(u+v<2))
def ink(b):
    """Colour the centre using only two pixels of actual surrounding geometry."""
    mid=b[16:32,16:32]
    up,left=b[15:31,16:32],b[16:32,15:31]
    down,right=b[17:33,16:32],b[16:32,17:33]
    down2,right2=b[18:34,16:32],b[16:32,18:34]
    return np.where(mid,np.where(~up|~left,15,np.where(~down|~right,8,np.where(~down2|~right2,13,14))),0).astype(np.uint8)
def locally(cells):
    canvas=np.zeros((48,48),bool)
    for x,y in cells:
        xx=(x+1)*16;yy=(y+1)*16
        canvas[yy:yy+16,xx:xx+16]=shape(neighbors(cells,x,y))
    return ink(canvas)
def asset(bits):
    cells={(0,0)}|{xy for bit,xy in NEIGHBORS.items() if bits&bit}
    return locally(cells)
def label(bits):
    return '+'.join(n for n,b in [('N',N),('E',E),('S',S),('W',W),('NE',NE),('SE',SE),('SW',SW),('NW',NW)] if bits&b) or 'island'
def verify():
    atlas={m:asset(m) for m in KEYS}
    for bits in range(256):
        cells={(0,0)}|{xy for bit,xy in NEIGHBORS.items() if bits&bit}
        assert np.array_equal(locally(cells),atlas[canonical(bits)]),bits
    # A five-by-five solid bed has no visible boundary whatsoever over
    # its interior 3×3 region, on top of the all-neighbourhood runtime rule.
    solid={(x,y) for x in range(5) for y in range(5)}
    assert neighbors(solid,2,2)==255 and np.all(atlas[255]==14)
    return atlas
if __name__=='__main__':
    verify();print('256 neighborhood tests, 47 canonical forms.')
