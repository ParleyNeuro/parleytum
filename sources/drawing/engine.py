"""Parleytum drawing engine. Every outline is generated from the numbers in this file and glyphs.py."""
import math
from types import SimpleNamespace as NS
def lerp(a,b,t): return a+(b-a)*t
# masters: Thin 100, Regular 400, ExtraBold 800
M={ 'V':(22,76,170),'H':(20,67,130),'CV':(23,82,184),'CH':(21,71,140),'S':(86,80,56),'CS':(90,86,64),
    'X':(508,512,532),'ow':(540,560,642),'bw':(520,540,632),'nw':(440,458,556),
    'KI':(.635,.655,.67),'KO':(.63,.625,.63),'JO':(.60,.565,.56),'JI':(.625,.70,.74)}
C=700; ASC=745; DESC=-205; O=11
def params(w,**over):
    d={}
    for k,(a,b,c) in M.items(): d[k]=lerp(a,b,(w-100)/300) if w<=400 else lerp(b,c,(w-400)/400)
    d.update(over); d['w']=w; return NS(**d)
def I(p,a,b,c): return lerp(a,b,(p.w-100)/300) if p.w<=400 else lerp(b,c,(p.w-400)/400)
def rad(a): return a*math.pi/180
def u(a): return (math.cos(rad(a)),math.sin(rad(a)))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
class Ct:
    def __init__(s,start,segs,hole=False): s.start,s.segs,s.hole=start,segs,hole
    def pts(s):
        yield s.start
        for g in s.segs:
            for q in g[1:]: yield q
    def map(s,f): return Ct(f(s.start),[(g[0],)+tuple(f(q) for q in g[1:]) for g in s.segs],s.hole)
    def flat(s,n=14):
        out=[s.start];c=s.start
        for g in s.segs:
            if g[0]=='L': out.append(g[1])
            else:
                a,b,d=g[1:]
                for i in range(1,n+1):
                    t=i/n;m=1-t
                    out.append(tuple(m**3*c[j]+3*m*m*t*a[j]+3*m*t*t*b[j]+t**3*d[j] for j in(0,1)))
            c=g[-1]
        return out
    def area(s):
        f=s.flat();return sum(cross(f[i-1],f[i]) for i in range(len(f)))/2
    def rev(s):
        p=[s.start]+[g[-1] for g in s.segs];segs=[]
        for i in range(len(s.segs)-1,-1,-1):
            g=s.segs[i]
            segs.append(('L',p[i]) if g[0]=='L' else ('C',g[2],g[1],p[i]))
        return Ct(p[-1],segs,s.hole)
    def norm(s):  # solids clockwise, holes counter-clockwise
        return s.rev() if (s.area()>0)!=s.hole else s
def poly(*pts,hole=False): return Ct(pts[0],[('L',q) for q in pts[1:]]+[('L',pts[0])],hole)
def rect(x0,y0,x1,y1): return poly((x0,y0),(x0,y1),(x1,y1),(x1,y0))
def quarter(a,b,first,k):
    """quarter superellipse a->b; first='v' leaves a vertically, 'h' horizontally"""
    if first=='v': return ('C',(a[0],a[1]+(b[1]-a[1])*k),(b[0]-(b[0]-a[0])*k,b[1]),b)
    return ('C',(a[0]+(b[0]-a[0])*k,a[1]),(b[0],b[1]-(b[1]-a[1])*k),b)
def ell(x0,y0,x1,y1,k,hole=False,cx=None,cy=None):
    """k: number or (tl,tr,br,bl)"""
    if not isinstance(k,tuple): k=(k,)*4
    cx=(x0+x1)/2 if cx is None else cx; cy=(y0+y1)/2 if cy is None else cy
    l,t,r,b=(x0,cy),(cx,y1),(x1,cy),(cx,y0)
    return Ct(l,[quarter(l,t,'v',k[0]),quarter(t,r,'h',k[1]),quarter(r,b,'v',k[2]),quarter(b,l,'h',k[3])],hole)
def ring(p,x0,y0,x1,y1,V=None,H=None):
    V=p.V if V is None else V;H=p.H if H is None else H
    return [ell(x0,y0,x1,y1,p.KO),ell(x0+V,y0+H,x1-V,y1-H,p.KI,True)]
def side(P,D,ks):
    segs=[]
    for i in range(len(P)-1):
        a,b,da,db=P[i],P[i+1],D[i],D[i+1];k=ks[i]
        if k is None: segs.append(('L',b));continue
        den=cross(da,db);w=(b[0]-a[0],b[1]-a[1])
        if abs(den)>1e-4: s=cross(w,db)/den;t=cross(da,w)/den*1; 
        else: s=t=-1
        # a + s da = b - t db
        if abs(den)>1e-4: t=cross(da,w)/cross(da,db)
        if s<=0 or t<=0: s=t=math.hypot(*w)*.55
        segs.append(('C',(a[0]+da[0]*s*k,a[1]+da[1]*s*k),(b[0]-db[0]*t*k,b[1]-db[1]*t*k),b))
    return segs
def stroke(p,nodes,k=None,cut0=None,cut1=None):
    """nodes (x,y,angle,thickness[,tension of the segment leaving it]); equal angles => straight line"""
    k=p.KO if k is None else k
    D=[u(n[2]) for n in nodes];L=[];R=[]
    for i,n in enumerate(nodes):
        d=D[i];nx,ny=-d[1]*n[3]/2,d[0]*n[3]/2
        a=[nx,ny];b=[-nx,-ny]
        c=cut0 if i==0 else cut1 if i==len(nodes)-1 else None
        if c is not None:
            cd=u(c)
            for q in(a,b):
                m=-cross(q,cd)/cross(d,cd);q[0]+=m*d[0];q[1]+=m*d[1]
        L.append((n[0]+a[0],n[1]+a[1]));R.append((n[0]+b[0],n[1]+b[1]))
    ks=[None if abs(nodes[i][2]-nodes[i+1][2])<1e-6 else (nodes[i][4] if len(nodes[i])>4 else k) for i in range(len(nodes)-1)]
    f=side(L,D,ks);D2=[(-d[0],-d[1]) for d in D][::-1]
    b=side(R[::-1],D2,ks[::-1])
    return Ct(L[0],f+[('L',R[-1])]+b+[('L',L[0])])
def mx(cs,W): return [c.map(lambda q:(W-q[0],q[1])) for c in cs]
def rot(cs,W,h): return [c.map(lambda q:(W-q[0],h-q[1])) for c in cs]
def sh(cs,dx=0,dy=0,s=1): return [c.map(lambda q:(q[0]*s+dx,q[1]*s+dy)) for c in cs]
def hw(th,dx,dy): return th*math.hypot(dx,dy)/abs(dy)   # horizontal width of a diagonal of thickness th
def solve_hw(th,run,h,n=12):
    """diagonal spanning horizontal extent `run` (outer edges) over height h: returns horizontal width"""
    x=th
    for _ in range(n): x=hw(th,run-x,h)
    return x
def diag(x0,y0,x1,y1,w): return poly((x0,y0),(x1,y1),(x1+w,y1),(x0+w,y0))
