"""Pictograms. Strokes only (no knock-outs), so every icon carries the weight axis like a letter does."""
from glyphs import *
ICON=[]   # (glyph name, trigger word, private-use codepoint, label)
# Real Unicode characters, wherever one honestly means the same thing. Private-use codes stay as a second route.
UNI={'brain':[0x1F9E0],'ship':[0x26F5],'anchor':[0x2693],'headphones':[0x1F3A7],'pill':[0x1F48A],'calendar':[0x1F4C5,0x1F5D3],'plug':[0x1F50C],'home':[0x2302,0x1F3E0],
     'bubble':[0x1F4AC,0x1F5E8],'talk':[0x1F5EA],'thought':[0x1F4AD,0x1F5EC],'ear':[0x1F442],'hearingaid':[0x1F9BB],'document':[0x1F4C4,0x1F5B9]}
def T(p): return I(p,18,40,64)
def ic(name,word,label):
    name='icon'+''.join(w.capitalize() for w in name.split('.'));cp=(ICON[-1][2]+1 if ICON else 0xe010)+(2 if word=='sound' else 0);  # two codes are left unused on purpose
    ICON.append((name,word,cp,label))
    def d(f):
        def h(p):
            c=f(p,T(p));xs=[q[0] for k in c for q in k.flat(8)];m=min(xs);return sh(c,-m),max(xs)-m,.8,.8
        G[name]=(h,UNI.get(word,[])+[cp]);return f
    return d
def line(pts,t,closed=False,taper=None,ten=.34):
    """smooth centre line through pts, offset both sides; taper=(start,end) thickness ratios"""
    n=len(pts);tan=[]
    for i in range(n):
        a=pts[(i-1)%n] if closed or i>0 else pts[i];b=pts[(i+1)%n] if closed or i<n-1 else pts[i]
        d=math.hypot(b[0]-a[0],b[1]-a[1]);tan.append(((b[0]-a[0])/d,(b[1]-a[1])/d))
    if not closed: # end tangents aim at the neighbour's handle
        for i,j in((0,1),(n-1,n-2)):
            s=1 if i==0 else -1;L=math.dist(pts[i],pts[j])*.4;h=(pts[j][0]-s*tan[j][0]*L,pts[j][1]-s*tan[j][1]*L);v=(s*(h[0]-pts[i][0]),s*(h[1]-pts[i][1]));d=math.hypot(*v);tan[i]=(v[0]/d,v[1]/d)
    th=[t if not taper else t*lerp(taper[0],taper[1],i/(n-1)) for i in range(n)]
    def sd(sg):
        P=[(q[0]-sg*u_[1]*h/2,q[1]+sg*u_[0]*h/2) for q,u_,h in zip(pts,tan,th)];S=[]
        for i in range(n if closed else n-1):
            j=(i+1)%n;L=math.dist(P[i],P[j])*ten*1.08
            S.append(('C',(P[i][0]+tan[i][0]*L,P[i][1]+tan[i][1]*L),(P[j][0]-tan[j][0]*L,P[j][1]-tan[j][1]*L),P[j]))
        return P,S
    A,SA=sd(1);B,SB=sd(-1)
    if closed:
        a,b=Ct(A[0],SA),Ct(B[0],SB);o=a if abs(a.area())>abs(b.area()) else b;i=b if o is a else a;i.hole=True;return [o,i]
    return [Ct(A[0],SA+[('L',B[-1])]+Ct(B[0],SB).rev().segs+[('L',A[0])])]
def gyri(p,pts,t,b=34,closed=False):
    """scalloped contour: one bulging arc per pair of points, round joins"""
    c=[];n=len(pts)
    for i in range(n if closed else n-1):
        a,q=pts[i],pts[(i+1)%n];A=math.degrees(math.atan2(q[1]-a[1],q[0]-a[0]));c.append(stroke(p,[(a[0],a[1],A+b,t),(q[0],q[1],A-b,t)],k=.62))
        c.append(ell(a[0]-t/2,a[1]-t/2,a[0]+t/2,a[1]+t/2,.5523))
    if not closed: a=pts[-1];c.append(ell(a[0]-t/2,a[1]-t/2,a[0]+t/2,a[1]+t/2,.5523))
    return c
def rr(x0,y0,x1,y1,r,hole=False):
    k=.60;return Ct((x0,y0+r),[('L',(x0,y1-r)),quarter((x0,y1-r),(x0+r,y1),'v',k),('L',(x1-r,y1)),quarter((x1-r,y1),(x1,y1-r),'h',k),('L',(x1,y0+r)),quarter((x1,y0+r),(x1-r,y0),'v',k),('L',(x0+r,y0)),quarter((x0+r,y0),(x0,y0+r),'h',k)],hole)
def rro(x0,y0,x1,y1,r,t): return [rr(x0,y0,x1,y1,r),rr(x0+t,y0+t,x1-t,y1-t,max(r-t*.8,8),True)]
def ro(cx,cy,rx,ry,t): return [ell(cx-rx,cy-ry,cx+rx,cy+ry,.58),ell(cx-rx+t,cy-ry+t,cx+rx-t,cy+ry-t,.58,True)]
def disc(x,y,r): return ell(x-r,y-r,x+r,y+r,.5523)
def seg(p,a,b,t):
    A=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]));return stroke(p,[(*a,A,t),(*b,A,t)])
def turn(cs,deg,cx,cy):
    a=u(deg);return [c.map(lambda z:(cx+(z[0]-cx)*a[0]-(z[1]-cy)*a[1],cy+(z[0]-cx)*a[1]+(z[1]-cy)*a[0])) for c in cs]
sul=(1,.62)
# ---------------- brains
def side(p,t):
    s=t*.86
    c=gyri(p,[(118,262),(44,330),(48,440),(112,546),(212,618),(330,660),(452,656),(566,616),(656,540),(704,440),(700,332),(640,262)],t)
    c+=line([(118,262),(166,262),(204,286)],t)                                   # orbital surface
    c+=line([(204,286),(172,238),(196,186),(290,172),(400,196),(500,214),(640,262)],t) # temporal lobe
    c+=line([(204,286),(300,322),(420,340),(520,372),(566,424)],s,taper=sul)     # Sylvian fissure
    c+=line([(412,654),(388,574),(414,506),(380,420),(392,382)],s,taper=sul)      # central sulcus
    c+=line([(258,634),(276,552),(240,478),(268,404)],s,taper=sul)
    c+=line([(560,612),(528,546),(560,492),(534,440)],s,taper=sul)
    c+=line([(120,540),(150,466),(116,396),(150,342)],s,taper=sul)
    c+=line([(698,420),(640,410),(610,350),(556,318)],s,taper=sul)
    c+=[disc(204,286,t/2)]
    c+=line([(268,244),(360,262),(456,288)],s,taper=(.7,.62))
    c+=line([(520,212),(542,142),(612,112),(676,146),(682,214),(652,262)],t)     # cerebellum
    c+=line([(536,176),(606,176),(680,190)],s*.8,taper=(1,.7))
    c+=line([(420,198),(424,130),(398,60),(392,10)],t)+line([(508,214),(498,140),(474,66),(470,10)],t) # brainstem
    return c
ic('brain','brain','Brain, left side')(side)
ic('brain.right','brainright','Brain, right side')(lambda p,t:mx(side(p,t),760))
def mir(c,x): return c+[k.map(lambda q:(2*x-q[0],q[1])) for k in c]
@ic('brain.top','braintop','Brain, from above')
def _(p,t):
    s=t*.86;x=300;g=t*.95
    h=gyri(p,[(x-g,30),(170,18),(86,92),(44,196),(28,316),(44,436),(92,552),(176,640),(x-g,676)],t,b=32)
    h+=line([(x-g,676),(x-g-6,520),(x-g+4,360),(x-g-6,190),(x-g,30)],t*.9)
    h+=line([(44,400),(110,384),(160,416),(232,396)],s,taper=sul)   # central sulcus
    h+=line([(92,552),(146,520),(176,560),(226,540)],s,taper=sul)
    h+=line([(60,470),(120,470),(168,488),(214,466)],s*.9,taper=sul) if False else []
    h+=line([(34,280),(104,296),(150,262),(222,290)],s,taper=sul)
    h+=line([(70,140),(126,170),(170,138),(228,168)],s,taper=sul)
    return mir(h,x)
def dome(p,t,x):
    return gyri(p,[(x,640),(x-104,664),(x-212,630),(x-294,556),(x-336,452),(x-338,340),(x-300,246)],t,b=-32)
@ic('brain.front','brainfront','Brain, from the front')
def _(p,t):
    s=t*.86;x=360;h=dome(p,t,x)
    h+=line([(x-300,246),(x-262,170),(x-176,158),(x-128,214),(x-150,270)],t)         # temporal pole
    h+=line([(x-300,330),(x-232,316),(x-150,270),(x-72,236),(x,256)],s)              # frontal base
    h+=line([(x-104,662),(x-122,566),(x-88,486),(x-116,400),(x-92,330)],s,taper=sul)
    h+=line([(x-262,590),(x-220,512),(x-246,440),(x-206,384)],s,taper=sul)
    c=mir(h,x)+[seg(p,(x,644),(x,256),t*.9)]
    c+=mir(line([(x-64,238),(x-58,150),(x-46,80),(x-44,20)],t),x);return c
@ic('brain.back','brainback','Brain, from behind')
def _(p,t):
    s=t*.86;x=360;h=dome(p,t,x)
    h+=line([(x-300,246),(x-200,226),(x-96,250),(x,276)],t)
    h+=line([(x-104,662),(x-140,566),(x-96,478),(x-130,396),(x-100,330)],s,taper=sul)
    h+=line([(x-262,590),(x-222,506),(x-256,428),(x-216,340)],s,taper=sul)
    h+=line([(x-216,232),(x-246,166),(x-190,96),(x-92,84),(x,124)],t)                 # cerebellum
    h+=line([(x-232,190),(x-126,184),(x,206)],s*.8,taper=(.8,1))+line([(x-218,136),(x-116,134),(x,164)],s*.8,taper=(.8,1))
    c=mir(h,x)+[seg(p,(x,644),(x,124),t*.9)]
    c+=mir([seg(p,(x-46,104),(x-40,10),t)],x);return c
@ic('brain.midline','brainmid','Brain, midline section')
def _(p,t):
    s=t*.86
    c=gyri(p,[(150,250),(66,310),(44,420),(98,536),(204,614),(326,658),(452,656),(566,616),(656,540),(704,440),(700,332),(636,268)],t)
    c+=line([(150,250),(220,232),(290,252),(330,286)],t)
    c+=line([(236,316),(202,392),(268,464),(386,482),(500,440),(536,366),(500,336)],t*1.35,taper=(.8,1.15)) # corpus callosum
    c+=ro(400,350,72,50,t*.9)                                                          # thalamus
    c+=line([(150,320),(122,410),(176,508),(300,560),(440,560),(560,510)],s,taper=(.7,.9))  # cingulate sulcus
    c+=line([(560,510),(600,440),(650,400)],s,taper=(.9,.7))+[disc(560,510,s*.45)]+line([(446,558),(476,606),(470,652)],s,taper=(.7,1))+line([(228,540),(214,580),(204,612)],s,taper=(.7,1))
    c+=line([(330,300),(344,220),(326,160),(350,92),(352,10)],t)+line([(452,300),(452,220),(440,150),(434,90),(430,10)],t)
    c+=line([(452,236),(520,262),(636,268)],t)+line([(636,268),(692,206),(672,124),(590,88),(496,112),(452,176)],t)
    c+=line([(466,196),(540,184),(622,196)],s*.8,taper=(1.1,.5))+line([(530,186),(576,154),(610,132)],s*.7,taper=(1,.5))+line([(548,188),(588,214),(622,232)],s*.7,taper=(1,.5)) # arbor vitae
    return c
# ---------------- sea
@ic('ship','ship','Pirate ship')
def _(p,t):
    c=[Ct((40,250),[('C',(120,214),(190,206),(300,206)),('L',(500,206)),('C',(580,206),(640,240),(700,310)),('C',(690,200),(650,110),(580,60)),('L',(170,60)),('C',(100,90),(60,160),(40,250))])]
    c+=[rect(228-t*.4,190,228+t*.4,600),rect(436-t*.4,190,436+t*.4,700)]
    def sail(x,y0,y1,w): return Ct((x,y0),[('C',(x+w*.30,y0+(y1-y0)*.30),(x+w*.30,y0+(y1-y0)*.70),(x+w*.04,y1)),('L',(x+w*.88,y1)),('C',(x+w*1.22,y0+(y1-y0)*.72),(x+w*1.22,y0+(y1-y0)*.28),(x+w,y0)),('L',(x,y0))])
    c+=[sail(120,252,400,196),sail(142,428,552,150),sail(338,252,412,196),sail(358,440,570,154)]
    y=606;c+=[Ct((436,y),[('L',(436,y+104)),('C',(490,y+126),(530,y+84),(592,y+104)),('L',(592,y)),('C',(530,y-20),(490,y+22),(436,y))])]
    c+=[ell(488,y+42,536,y+86,.62,True),rect(497,y+20,527,y+36)];c[-1].hole=True
    c+=[seg(p,(640,244),(740,356),t*.8)]
    c+=line([(0,20),(80,44),(160,8),(250,36),(340,4),(430,36),(520,4),(610,36),(700,8),(760,24)],t*.8)
    return c
@ic('anchor','anchor','Anchor')
def _(p,t):
    x=300;c=ro(x,622,78,78,t)+[rect(x-t/2,20,x+t/2,560),rect(x-120,480-t/2,x+120,480+t/2)]
    a=line([(x-230,220),(x-196,110),(x-110,44),(x,22)],t);a+=[poly((x-262,196),(x-226,312),(x-150,204))]
    return c+mir(a,x)
# ---------------- treatment
def cups(p,t): return [rr(30,60,170,330,62),rr(530,60,670,330,62)]
def band(p,t): return [stroke(p,[(62,230,90,t),(62,360,90,t),(350,650,0,t),(638,360,-90,t),(638,230,-90,t)],k=.60)]
@ic('headphones','headphones','Headphones')
def _(p,t): return band(p,t)+cups(p,t)
@ic('headphones.off','noheadphones','Nothing to wear')
def _(p,t): return band(p,t)+rro(30,60,170,330,62,t)+rro(530,60,670,330,62,t)+[seg(p,(70,0),(630,700),t*1.1)]
@ic('pill','pill','Capsule')
def _(p,t):
    r=125;x0,x1,y=20,660,350;m=340
    solid=Ct((m,y-r),[('L',(x0+r,y-r)),quarter((x0+r,y-r),(x0,y),'h',.5523),quarter((x0,y),(x0+r,y+r),'v',.5523),('L',(m,y+r)),('L',(m,y-r))])
    i=r-t;hole=Ct((m+t*.0+1,y-i),[('L',(x1-r,y-i)),quarter((x1-r,y-i),(x1-t,y),'h',.5523),quarter((x1-t,y),(x1-r,y+i),'v',.5523),('L',(m+1,y+i)),('L',(m+1,y-i))],True)
    o=Ct((m,y-r),[('L',(x1-r,y-r)),quarter((x1-r,y-r),(x1,y),'h',.5523),quarter((x1,y),(x1-r,y+r),'v',.5523),('L',(m,y+r)),('L',(m,y-r))])
    return turn([solid,o,hole],45,m,y)
@ic('tablet','tablet','Tablet')
def _(p,t): return ro(300,350,280,280,t)+[seg(p,(300-150,350-150),(300+150,350+150),t)]
@ic('bottle','bottle','Pill bottle')
def _(p,t):
    c=[rr(50,560,450,700,34),rect(96,500,404,570)]+rro(20,0,480,530,76,t)
    c+=[rect(20,366-t/2,480,366+t/2),rect(20,110-t/2,480,110+t/2)]
    return c+[rect(250-66,238-t*.6,250+66,238+t*.6),rect(250-t*.6,238-66,250+t*.6,238+66)]
@ic('calendar','calendar','30-day course')
def _(p,t):
    c=rro(20,20,620,620,96,t)+[rr(20,450,620,620,80),rect(170-t*.6,560,170+t*.6,700),rect(470-t*.6,560,470+t*.6,700)]
    r=I(p,20,27,36);return c+[disc(x,y,r) for y in(320,180) for x in(170,320,470)]
def plug(p,t,off):
    c=[rr(170,300,470,500,60),rect(170,400,470,520)] if not off else rro(170,300,470,520,60,t)
    c+=[rect(240-t*.6,500,240+t*.6,690),rect(400-t*.6,500,400+t*.6,690)]
    return c+line([(320,316),(318,220),(270,150),(170,130),(90,90),(60,0)],t)
ic('plug','plug','Plug')(lambda p,t:plug(p,t,False))
ic('plug.off','noplug','No charger')(lambda p,t:plug(p,t,True)+[seg(p,(90,40),(600,650),t*1.1)])
@ic('home','home','At home')
def _(p,t):
    c=[poly((0,330),(330,680),(660,330),(660-t*1.36,330),(330,680-t*1.42),(t*1.36,330))]
    return c+[rect(90,30,90+t,400),rect(570-t,30,570,400),rect(90,30,570,30+t)]+rro(260,30,400,270,20,t)
# ---------------- sound and conversation
def arcs(p,t,s=1):
    c=[]
    for i,r in enumerate((130,250,370)):
        a=48;d=u(a);x=60;c.append(stroke(p,[(x+r*d[0],350-r*d[1],90-a,t),(x+r,350,90,t),(x+r*d[0],350+r*d[1],90+a,t)],k=.5523*1.05))
    return c
ic('sound.right','sound','Sound, to the right')(arcs)
ic('sound.left','soundleft','Sound, to the left')(lambda p,t:mx(arcs(p,t),500))
def bub(x0,y0,x1,y1,r,t,tail,fill=False):
    """speech bubble with a blade tail"""
    tx,ty,b0,b1=tail;o=Ct((x0,y0+r),[('L',(x0,y1-r)),quarter((x0,y1-r),(x0+r,y1),'v',.6),('L',(x1-r,y1)),quarter((x1-r,y1),(x1,y1-r),'h',.6),('L',(x1,y0+r)),quarter((x1,y0+r),(x1-r,y0),'v',.6),('L',(b1,y0)),('L',(tx,ty)),('L',(b0,y0)),('L',(x0+r,y0)),quarter((x0+r,y0),(x0,y0+r),'h',.6)])
    if fill: return [o]
    R=max(r-t*.8,10);a,b,c_,d=x0+t,y0+t,x1-t,y1-t;f=(b1-b0);
    i=Ct((a,b+R),[('L',(a,d-R)),quarter((a,d-R),(a+R,d),'v',.6),('L',(c_-R,d)),quarter((c_-R,d),(c_,d-R),'h',.6),('L',(c_,b+R)),quarter((c_,b+R),(c_-R,b),'v',.6),('L',(a+R,b)),quarter((a+R,b),(a,b+R),'h',.6)],True)
    return [o,i]
@ic('bubble','bubble','Speech bubble')
def _(p,t): return bub(20,170,680,660,130,t,(150,10,170,330))
@ic('conversation','talk','Conversation')
def _(p,t):
    c=bub(0,150,440,470,104,t,(90,30,110,220),True)
    c+=[stroke(p,[(230,560,90,t),(330,660,0,t),(620,660,0,t),(730,550,-90,t),(730,360,-90,t),(630,252,-180,t),(530,252,-180,t)],k=.60),rect(230-t/2,530,230+t/2,562)]
    c+=[poly((560,252+t/2),(640+t*.5,252+t/2),(668+t*.2,130))]
    return c
def wl(p,x0,x1,y,a,t,n=4):
    w=(x1-x0)/n;return line([(x0+i*w/2,y+(a if i%4==1 else -a if i%4==3 else 0)) for i in range(2*n+1)],t)
@ic('bubble.noise','noise','Speech lost in noise')
def _(p,t): return bub(20,170,680,660,130,t,(150,10,170,330))+wl(p,150,550,500,26,t*.85)+wl(p,150,550,340,26,t*.85)
@ic('bubble.words','words','Speech understood')
def _(p,t): return bub(20,170,680,660,130,t,(150,10,170,330))+[rect(160,500-t*.45,540,500+t*.45),rect(160,340-t*.45,420,340+t*.45)]
@ic('thought','thought','Tangled thought')
def _(p,t):
    n=44;P=[]
    for i in range(n):
        q=2*math.pi*i/n;P.append((330+285*math.sin(3*q+.5)*(.86+.14*math.sin(q)),455+205*math.sin(4*q+.2)*(.84+.16*math.cos(q))))
    return line(P+P[:2],t*I(p,.9,.72,.60))+ro(330,160,58,52,t*.55)+[disc(330,60,I(p,20,26,32))]
@ic('ear','ear','Ear')
def _(p,t):
    c=line([(60,430),(84,570),(196,668),(340,660),(446,560),(456,420),(396,310),(330,230),(318,130),(262,36),(160,20),(94,80)],t)
    return c+line([(162,430),(186,526),(262,562),(338,512),(346,424),(296,360),(230,330),(214,262),(236,200)],t*.9,taper=(.8,.8))
@ic('hearingaid','hearingaid','Hearing aid')
def _(p,t):
    c=line([(260,650),(120,560),(66,400),(96,220),(196,110),(284,140),(286,232),(232,300),(222,420),(270,520),(330,590)],t)+line([(260,650),(306,650),(330,590)],t)
    return c+line([(306,640),(420,600),(476,480),(470,370)],t*.8)+[rr(410,240,530,380,56),disc(150,330,I(p,18,26,36))]
# ---------------- science and site furniture
@ic('myelin','myelin','Myelinated axon')
def _(p,t):
    c=ro(110,350,100,100,t)+[disc(110,350,I(p,26,34,42))]
    for a in(115,165,215,255): d=u(a);c+=[stroke(p,[(110+92*d[0],350+92*d[1],a,t*.9),(110+200*d[0],350+200*d[1],a,t*.5)])]
    c+=[seg(p,(204,350),(880,350),t*.8)]
    for i in range(3): c.append(rr(262+i*190,280,262+i*190+156,420,62))
    c+=line([(876,350),(930,400),(980,430)],t*.8,taper=(1,.6))+line([(876,350),(930,300),(980,270)],t*.8,taper=(1,.6));return c
@ic('demyelin','demyelin','Myelin loss')
def _(p,t):
    c=ro(110,350,100,100,t)+[disc(110,350,I(p,26,34,42))]
    for a in(115,165,215,255): d=u(a);c+=[stroke(p,[(110+92*d[0],350+92*d[1],a,t*.9),(110+200*d[0],350+200*d[1],a,t*.5)])]
    c+=[seg(p,(204,350),(880,350),t*.8)]
    for x,w,h in((270,64,34),(372,40,24),(486,84,38),(622,36,22),(726,60,32)): c+=ro(x+w/2,350,w/2+14,h+18,min(t*.6,24))
    c+=line([(876,350),(930,400),(980,430)],t*.8,taper=(1,.6))+line([(876,350),(930,300),(980,270)],t*.8,taper=(1,.6));return c
@ic('play','play','Watch')
def _(p,t): return ro(330,350,320,320,t)+[poly((250,210),(250,490),(480,350))]
@ic('document','document','Publication')
def _(p,t):
    c=[poly((40,0),(40,700),(340,700),(520,520),(520,0)),poly((40+t,t),(40+t,700-t),(340-t*.42,700-t),(520-t,520-t*.42),(520-t,t),hole=True)]
    return c+[rect(140,y-t*.42,x,y+t*.42) for y,x in((400,340),(270,420),(140,420))]
