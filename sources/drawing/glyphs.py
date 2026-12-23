from engine import *
G={}
def g(name,uni=None):
    def d(f): G[name]=(f,uni if uni is None or isinstance(uni,(list,tuple)) else [uni]);return f
    return d
# each function returns contours, width, left class, right class  (s stem, r round, d diagonal, o open, or a number)
def stem(p,x,y0,y1,V=None): return rect(x,y0,x+(V or p.V),y1)
def bowl(p,W,y0,y1,V=None,H=None):
    """round bowl whose right side dissolves into a stem: Cajal join"""
    V=V or p.V;H=H or p.H
    xo=W-I(p,.12,.20,.20)*V; xi=W-V+I(p,.12,.06,.06)*V; cx=xo*.485
    return [ell(0,y0,xo,y1,(p.KO,p.JO,p.JO,p.KO),cx=cx),ell(V,y0+H,xi,y1-H,(p.KI,p.JI,p.JI,p.KI),True,cx=(V+xi)/2-.02*W)]
def arch(p,x0,x1,foot=0,X=None,V=None):
    X=X or p.X;V=V or p.V;H=p.H;T=X+O
    xl=x0+I(p,.12,.20,.20)*V;xi=x0+V-I(p,.12,.06,.06)*V;ys=X*.50;yr=X*.56
    cx=lerp(xl,x1,.53);ci=lerp(xi,x1-V,.52)
    return Ct((xl,ys),[quarter((xl,ys),(cx,T),'v',p.JO),quarter((cx,T),(x1,yr),'h',p.KO),('L',(x1,foot)),('L',(x1-V,foot)),('L',(x1-V,yr)),
        quarter((x1-V,yr),(ci,T-H),'v',p.KI),quarter((ci,T-H),(xi,ys),'h',p.JI),('L',(xl,ys))])
def dot(p,cx,cy,V=None):
    r=dr(p,V);return ell(cx-r,cy-r,cx+r,cy+r,.60)
def dr(p,V=None): return (V or p.V)*I(p,.86,.66,.56)
def tt(p): return (p.V+p.H)/2
@g('o',0x6f)
def _(p): return ring(p,0,-O,p.ow,p.X+O),p.ow,'r','r'
@g('a',0x61)
def _(p): return bowl(p,p.bw,-O,p.X+O)+[stem(p,p.bw-p.V,0,p.X)],p.bw,'r','s'
@g('d',0x64)
def _(p): return bowl(p,p.bw,-O,p.X+O)+[stem(p,p.bw-p.V,0,ASC)],p.bw,'r','s'
@g('q',0x71)
def _(p): return bowl(p,p.bw,-O,p.X+O)+[stem(p,p.bw-p.V,DESC,p.X)],p.bw,'r','s'
@g('b',0x62)
def _(p): return mx(bowl(p,p.bw,-O,p.X+O),p.bw)+[stem(p,0,0,ASC)],p.bw,'s','r'
@g('p',0x70)
def _(p): return mx(bowl(p,p.bw,-O,p.X+O),p.bw)+[stem(p,0,DESC,p.X)],p.bw,'s','r'
def hook(p,x,W,top):  # grapnel hook shared by g, j, y
    H=p.H*.97
    return stroke(p,[(x,top,270,p.V),(x,-35,270,p.V),(x-W*.50,DESC-O+H/2,180,H),(x-W*.93,DESC+I(p,72,82,88),I(p,122,124,128),tt(p)*.96)],cut0=0)
@g('g',0x67)
def _(p): return bowl(p,p.bw,-O+4,p.X+O)+[hook(p,p.bw-p.V/2,p.bw-p.V,p.X)],p.bw,'r','s'
@g('n',0x6e)
def _(p): return [stem(p,0,0,p.X),arch(p,0,p.nw)],p.nw,'s','n'
@g('h',0x68)
def _(p): return [stem(p,0,0,ASC),arch(p,0,p.nw)],p.nw,'s','n'
@g('m',0x6d)
def _(p):
    a=p.nw*I(p,.93,.93,.915);V=p.V*I(p,1,.98,.93);q=NS(**{**vars(p),'V':V})
    return [stem(q,0,0,p.X),arch(q,0,a),arch(q,a-V,2*a-V)],2*a-V,'s','n'
@g('u',0x75)
def _(p): return rot([stem(p,0,0,p.X),arch(p,0,p.nw)],p.nw,p.X),p.nw,'n','s'
@g('r',0x72)
def _(p):
    W=I(p,268,288,372)
    return [stem(p,0,0,p.X),stroke(p,[(p.V*.56,p.X*.5,90,p.V*.70,.60),(W*.93,p.X+O-p.H/2-1,0,p.H),(W,p.X+O-p.H/2-1,0,p.H)],cut1=80)],W,'s',.10
@g('i',0x69)
def _(p):
    r=dr(p);w=max(p.V,2*r);x=w/2
    return [stem(p,x-p.V/2,0,p.X),dot(p,x,DOT(p))],w,('s',(w-p.V)/2),('s',(w-p.V)/2)
def DOT(p): return p.X+I(p,150,152,158)+0
@g('dotlessi',0x131)
def _(p): return [stem(p,0,0,p.X)],p.V,'s','s'
def jbody(p):
    W=I(p,160,178,250);x=W-p.V/2
    return stroke(p,[(x,p.X,270,p.V),(x,-60,270,p.V),(0,DESC-O+p.H/2,180,p.H*.98)],cut0=0,cut1=80),W
@g('j',0x6a)
def _(p):
    c,W=jbody(p);r=dr(p);return [c,dot(p,W-p.V/2,DOT(p))],W,('s',W*.86),('s',max(0,r-p.V/2)*.6)
@g('dotlessj',0x237)
def _(p): c,W=jbody(p);return [c],W,('s',W*.86),'s'
@g('l',0x6c)
def _(p): return [stem(p,0,0,ASC)],p.V,'s','s'
def tail(p,top,W,cut):
    x=p.V/2;return stroke(p,[(x,top,270,p.V),(x,I(p,150,150,175),270,p.V),(W*.86,-O+p.H/2+6,0,p.H),(W,-O+p.H/2+6,0,p.H)],cut0=cut,cut1=80)
@g('l.ss01')
def _(p): W=I(p,170,186,262);return [tail(p,ASC,W,0)],W,'s',.25
@g('t',0x74)
def _(p):
    b=I(p,92,96,82);W=I(p,205,214,276)
    top=p.X+I(p,140,140,132)
    return sh([tail(p,top-p.V*.18,W,20)],b)+[rect(0,p.X-p.H,b+W-6,p.X)],b+W,.12,.18
@g('f',0x66)
def _(p):
    b=I(p,92,96,82);W=I(p,196,206,276)
    return [stroke(p,[(b+p.V/2,0,90,p.V),(b+p.V/2,ASC-I(p,155,158,182),90,p.V),(b+W*.90,ASC+6-p.H/2,0,p.H),(b+W,ASC+6-p.H/2,0,p.H)],cut0=0,cut1=80),rect(0,p.X-p.H,b+W-14,p.X)],b+W,.12,.06
def cshape(p,W,h,V,H,aper=1):
    th=(V+H)/2*.98;cy=h/2;cx=W*.52
    yo=I(p,.200,.205,.235)*h*aper;xe=W-I(p,18,30,52)
    return stroke(p,[(xe,h-yo,I(p,122,122,118),th),(cx,h+O-H/2,180,H),(V/2,cy,270,V),(cx,-O+H/2,360,H),(xe,yo,I(p,418,418,422),th)])
@g('c',0x63)
def _(p): W=I(p,480,494,574);return [cshape(p,W,p.X,p.V,p.H)],W,'r',.30
@g('e',0x65)
def _(p):
    W=I(p,528,540,624);X=p.X;V,H=p.V,p.H;yb=X*.475;h=H*I(p,1,.93,.80);cx=W*.505
    return [stroke(p,[(W-V/2,yb-h/2,90,V),(W-V/2,yb+h/2+4,90,V),(cx,X+O-H/2,180,H),(V/2,X*.5,270,V),(cx+4,-O+H/2,360,H),(W-I(p,34,46,66),X*I(p,.175,.18,.195),I(p,412,412,414),tt(p)*.97)],cut0=0),
        rect(V*.5,yb-h/2,W-V*.5,yb+h/2)],W,'r',.50
def sshape(p,W,h,V,H,f=1):
    th=(V+H)/2;sp=I(p,1.0,1.06,1.05)*th;e=I(p,14,20,30)*f
    uy=h*I(p,.738,.735,.725);ly=h*I(p,.262,.266,.278);A=I(p,-16,-17,-15);i=W*.035
    return stroke(p,[(W-e-8,h*I(p,.815,.805,.785),I(p,118,120,122),th*.95),(W*.50,h+O-H/2,180,H,.62),(i+V/2,uy,270,V*.98,.72),(W*.5,h*.507,360+A,sp,.72),(W-V/2,ly,270,V,.62),(W*.49,-O+H/2,180,H),(e-6,h*I(p,.18,.19,.21),I(p,118,120,122),th*.95)],k=.60)
def fixs(p,W,h,V,H,f=1):
    # same path with unwrapped angles so that every tangent pair meets
    return sshape(p,W,h,V,H,f)
@g('s',0x73)
def _(p): W=I(p,420,430,512);return [sshape(p,W,p.X,p.V*.97,p.H*I(p,1,.98,.92))],W,.42,.42
def vee(p,W,h,th,f=None,inv=False,cx=.5):
    a=solve_hw(th,W*cx+th*.5,h);f=(f if f else a*I(p,1.0,.94,.98));x=W*cx
    lx=x-f/2;rx=x+f/2
    # inner edges: horizontal offset a from the outer edges
    def at(xt,xb,y): return xb+(xt-xb)*y/h
    # intersection of inner-left (a..lx+a) and inner-right (W-a..rx-a)
    y=(lx+a-(rx-a))/(((W-a)-(rx-a))-(a-(lx+a)))*h
    xi=lx+a+(a-(lx+a))*y/h
    pts=[(0,h),(a,h),(xi,y),(W-a,h),(W,h),(rx,0),(lx,0)]
    if inv: pts=[(q[0],h-q[1]) for q in pts]
    return poly(*pts),a
@g('v',0x76)
def _(p): W=I(p,452,470,580);return [vee(p,W,p.X,p.V*.97)[0]],W,'d','d'
@g('w',0x77)
def _(p):
    W=I(p,390,400,470);t=p.V*I(p,.97,.94,.84);c,a=vee(p,W,p.X,t);d=W-a
    return [c]+sh([c],d),W+d,'d','d'
@g('x',0x78)
def _(p):
    W=I(p,430,452,570);a=solve_hw(p.V*.96,W,p.X);b=6
    return [diag(0,0,W-a-b,p.X,a),poly((W-a,0),(b,p.X),(b+a,p.X),(W,0))],W,'d','d'
@g('y',0x79)
def _(p):
    W=I(p,452,470,580);c,a=vee(p,W,p.X,p.V*.97);x=W/2;f=a*I(p,1.0,.94,.98);rx=x+f/2
    ang=math.degrees(math.atan2(-p.X,(rx-a/2)-(W-a/2)))  # direction down the right diagonal
    s=p.X/((W-a/2)-(rx-a/2));y1=-70;xx=lambda y:(rx-a/2)+y/s
    H=p.H
    return [c,stroke(p,[(W-a/2,p.X,ang,p.V*.97),(xx(y1),y1,ang,p.V*.97),(xx(y1)-I(p,150,150,175),DESC-O+H/2+4,-180,H*.98)],cut0=0,cut1=80)],W,'d','d'
@g('y.ss03')
def _(p):
    a=rot([stem(p,0,0,p.X),arch(p,0,p.nw)],p.nw,p.X)[1]
    return [a,hook(p,p.nw-p.V/2,p.nw-p.V*.6,p.X)],p.nw,'n','s'
@g('z',0x7a)
def _(p):
    W=I(p,408,424,520);h=p.H*.98;t=p.V*.97;a=solve_hw(t,W-4,p.X-2*h)
    return [rect(4,p.X-h,W-4,p.X),rect(0,0,W,h),diag(0,h-2,W-4-a,p.X-h+2,a)],W,.2,.2
@g('k',0x6b)
def _(p):
    W=I(p,430,444,560);return kshape(p,W,p.X,ASC,p.V*.96,I(p,.36,.37,.525),0),W,'s','d'
def kshape(p,W,h,top,t,yy,ex):
    V=p.V;xc=V*.5;y0=yy*h                # y0: where the arm's upper edge meets the stem's right edge
    a=t
    for _ in range(20):
        sl=(h-y0)/((W-10-a)-V); a=t*math.sqrt(1+sl*sl)/sl
    U=lambda x:y0+(x-V)*sl; Lo=lambda x:U(x-a)
    arm=poly((xc,U(xc)),(W-10-a,h),(W-10,h),(xc,Lo(xc)))
    xj=V+(W-V)*I(p,.25,.20,.085);yj=U(xj)-1
    b=t
    for _ in range(20): b=hw(t,W-b-xj,yj)
    # leg grows from inside the arm
    sg=yj/(W-b-xj);yt=yj
    leg=poly((xj,yt),(xj+min(a,b)*.98,yt),(W,0),(W-b,0))
    return [stem(p,0,0,top),arm,leg]
@g('a.ss02')
def _(p):
    W=I(p,430,446,540);X=p.X;V,H=p.V,p.H;yt=X*I(p,.575,.58,.60)
    return [stroke(p,[(I(p,40,42,40),X*I(p,.80,.79,.785),60,tt(p)*.97),(W*.50,X+O-H/2,0,H),(W-V/2,X*.62,-90,V),(W-V/2,0,-90,V)],cut1=0),
        stroke(p,[(W-V*.5,yt-H*.45,180,H*.86),(W*.44,yt-H*.45,180,H*.9),(V/2,X*.27,270,V*.98),(W*.42,-O+H/2,360,H),(W-V*.45,X*.33,450,V*.62)],k=.60,cut0=90)],W,.55,'s'
# ---------- capitals
def cp(p): return NS(**{**vars(p),'V':p.CV,'H':p.CH,'S':p.CS})
def cap(name,uni):
    def d(f): return g(name,uni)(lambda p:f(cp(p)))
    return d
@cap('O',0x4f)
def _(p): W=I(p,740,752,824);return ring(p,0,-O,W,C+O),W,'r','r'
@cap('Q',0x51)
def _(p):
    W=I(p,740,752,824);a=p.V*1.12
    return ring(p,0,-O,W,C+O)+[stroke(p,[(W*.60,C*.235,-40,p.V*.95),(W*.95,C*.235-W*.35*math.tan(rad(40)),-40,p.V*.95)])],W,'r','r'
@cap('C',0x43)
def _(p): W=I(p,672,684,756);return [cshape(p,W,C,p.V,p.H,1.12)],W,'r',.35
@cap('G',0x47)
def _(p):
    W=I(p,706,718,792);V,H=p.V,p.H;cx=W*.505;yb=C*.47
    return [stroke(p,[(W-I(p,58,66,80),C*I(p,.785,.775,.75),I(p,124,124,120),(V+H)/2*.98),(cx,C+O-H/2,180,H),(V/2,C/2,270,V),(cx,-O+H/2,360,H),(W-V/2-2,C*.36,450,V),(W-V/2-2,yb,450,V)],cut1=0),
        rect(W*.55,yb-H*.96,W-2-V*.3,yb)],W,'r',.8
def dbowl(p,x0,y0,x1,y1,V,H,sq=.42):
    """D-shaped lobe: flat start, superelliptic nose"""
    cy=(y0+y1)/2;r=(y1-y0)/2;xs=max(x0+V*.5,x1-r*I(p,1.12,1.12,1.10));xi=max(x0+V*1.0+2,xs-V*.10)
    o=Ct((x0,y0),[('L',(x0,y1)),('L',(xs,y1)),quarter((xs,y1),(x1,cy),'h',p.KO),quarter((x1,cy),(xs,y0),'v',p.KO),('L',(x0,y0))])
    i=Ct((x0+V,y0+H),[('L',(x0+V,y1-H)),('L',(xi,y1-H)),quarter((xi,y1-H),(x1-V,cy),'h',p.KI),quarter((x1-V,cy),(xi,y0+H),'v',p.KI),('L',(x0+V,y0+H))],True)
    return [o,i]
@cap('D',0x44)
def _(p): W=I(p,650,664,734);return dbowl(p,0,0,W,C,p.V,p.H),W,'s','r'
@cap('B',[0x42,0x392])
def _(p):
    W=I(p,540,556,650);m=C*.52;h=p.H*.95
    return dbowl(p,0,m-h/2,W-I(p,36,34,30),C,p.V*.96,p.H)+dbowl(p,0,0,W,m+h/2,p.V,p.H),W,'s',.62
@cap('P',0x50)
def _(p): W=I(p,540,556,640);return dbowl(p,0,C*.415,W,C,p.V,p.H)+[stem(p,0,0,C*.6)],W,'s',.45
@cap('R',0x52)
def _(p):
    W=I(p,552,570,664);b=W-14;y=C*.43;a=solve_hw(p.V*.98,W*.52,y);x=W*I(p,.45,.44,.39)
    return dbowl(p,0,y-p.H*.2,b,C,p.V,p.H)+[stem(p,0,0,C*.6),poly((x,y+p.H*.3),(x+a,y+p.H*.3),(W+4,0),(W+4-a,0))],W,'s','d'
@cap('E',0x45)
def _(p):
    W=I(p,490,504,566);h=p.H
    return [stem(p,0,0,C),rect(p.V*.5,0,W,h),rect(p.V*.5,C-h,W-6,C),rect(p.V*.5,C*.515-h*.48,W-I(p,44,44,38),C*.515+h*.48)],W,'s',.30
@cap('F',0x46)
def _(p):
    W=I(p,470,484,546);h=p.H
    return [stem(p,0,0,C),rect(p.V*.5,C-h,W,C),rect(p.V*.5,C*.485-h*.48,W-I(p,48,48,42),C*.485+h*.48)],W,'s',.20
@cap('H',0x48)
def _(p):
    W=I(p,640,654,728);return [stem(p,0,0,C),stem(p,W-p.V,0,C),rect(p.V*.5,C*.515-p.H*.48,W-p.V*.5,C*.515+p.H*.48)],W,'s','s'
@cap('I',0x49)
def _(p): return [stem(p,0,0,C)],p.V,'s','s'
@cap('I.ss01',None)
def _(p):
    W=I(p,250,280,390);h=p.H*.94;return [stem(p,W/2-p.V/2,0,C),rect(0,0,W,h),rect(0,C-h,W,C)],W,.45,.45
@cap('J',0x4a)
def _(p):
    W=I(p,410,424,508);x=W-p.V/2
    return [stroke(p,[(x,C,270,p.V),(x,C*.31,270,p.V),(W*.44,-O+p.H/2,180,p.H),(p.V*.40+2,C*.245,I(p,98,98,100),p.V*.95)],cut0=0)],W,.25,'s'
@cap('K',0x4b)
def _(p): W=I(p,580,600,712);return kshape(p,W,C,C,p.V*.97,I(p,.34,.345,.44),0),W,'s','d'
@cap('L',0x4c)
def _(p): W=I(p,448,462,530);return [stem(p,0,0,C),rect(p.V*.5,0,W,p.H)],W,'s',.12
@cap('M',[0x4d,0x39c])
def _(p):
    W=I(p,790,806,900);V=p.V*I(p,1,.97,.92);t=p.V*I(p,.97,.92,.80);cx=W/2;a=solve_hw(t,cx+t*.5,C);f=a*I(p,1.0,.90,.92)
    return [stem(p,0,0,C,V),stem(p,W-V,0,C,V),vee(p,W,C,t)[0]],W,'s','s'
@cap('N',0x4e)
def _(p):
    W=I(p,670,686,772);V=p.V*I(p,1,.97,.93);a=solve_hw(p.V*I(p,1,.97,.92),W,C)
    return [stem(p,0,0,C,V),stem(p,W-V,0,C,V),poly((0,C),(a*1.02,C),(W,0),(W-a*1.02,0))],W,'s','s'
@cap('S',0x53)
def _(p): W=I(p,540,554,640);return [sshape(p,W,C,p.V*.98,p.H,1.4)],W,.45,.45
@cap('T',0x54)
def _(p): W=I(p,560,572,648);return [stem(p,W/2-p.V/2,0,C),rect(0,C-p.H,W,C)],W,.16,.16
@cap('U',0x55)
def _(p):
    W=I(p,620,634,714);V=p.V;y=C*.38
    return [stroke(p,[(V/2,C,270,V),(V/2,y,270,V),(W/2,-O+p.H/2,360,p.H),(W-V/2,y,450,V),(W-V/2,C,450,V)],cut0=0,cut1=0)],W,'s','s'
@cap('V',0x56)
def _(p): W=I(p,640,656,770);return [vee(p,W,C,p.V*.98)[0]],W,'d','d'
@cap('A',[0x41,0x391])
def _(p):
    W=I(p,640,660,776);c,a=vee(p,W,C,p.V*.98,inv=True);y=C*I(p,.245,.235,.20);h=p.H*.94
    s=(W/2-a*.5)/C;x0=s*(y)+a*.5
    return [c,rect(x0,y,W-x0,y+h)],W,'d','d'
@cap('W',0x57)
def _(p):
    W=I(p,520,532,610);t=p.V*I(p,.97,.94,.84);c,a=vee(p,W,C,t);d=W-a;return [c]+sh([c],d),W+d,'d','d'
@cap('X',0x58)
def _(p):
    W=I(p,590,612,742);a=solve_hw(p.V*.97,W,C);b=10
    return [diag(0,0,W-a-b,C,a),poly((W-a,0),(b,C),(b+a,C),(W,0))],W,'d','d'
@cap('Y',0x59)
def _(p):
    W=I(p,590,608,728);h=C*.60;q=[]
    c,a=vee(p,W,h,p.V*.97,f=p.V);return sh([c],0,C-h)+[stem(p,W/2-p.V/2,0,C-h+2)],W,'d','d'
@cap('Z',0x5a)
def _(p):
    W=I(p,540,556,644);h=p.H;a=solve_hw(p.V*.98,W-4,C-2*h)
    return [rect(8,C-h,W-4,C),rect(0,0,W,h),diag(0,h-2,W-4-a,C-h+2,a)],W,.3,.3
# ---------- figures (stem midway between lower and upper case)
def fp(p): return NS(**{**vars(p),'V':lerp(p.V,p.CV,.45),'H':lerp(p.H,p.CH,.35),'S':lerp(p.S,p.CS,.0)*.9})
def fig(name,uni):
    def d(f): return g(name,uni)(lambda p:f(fp(p)))
    return d
FW=lambda p:I(p,546,558,628)
@fig('zero',0x30)
def _(p): W=FW(p);return ring(p,0,-O,W,C+O),W,'r','r'
@fig('zero.slash',None)
def _(p):
    W=FW(p);t=p.V*I(p,.9,.72,.46);x0,x1=W*.30,W*.70;y0,y1=C*.25,C*.75
    ang=math.degrees(math.atan2(y1-y0,x1-x0));return ring(p,0,-O,W,C+O)+[stroke(p,[(x0,y0,ang,t),(x1,y1,ang,t)])],W,'r','r'
@fig('one',0x31)
def _(p):
    W=I(p,232,252,336);a=p.H*1.32
    return [stem(p,W-p.V,0,C),poly((0,C-I(p,118,118,112)-a),(0,C-I(p,118,118,112)),(W-p.V,C),(W-p.V*.3,C),(W-p.V*.3,C-a*.80))],W,.35,'s'
@fig('two',0x32)
def _(p):
    W=I(p,500,512,596);V,H=p.V,p.H
    return [stroke(p,[(I(p,26,34,48),C*I(p,.745,.74,.73),I(p,76,76,72),tt(p)*.98),(W*.49,C+O-H/2,0,H),(W-V/2-8,C*.705,-90,V),(V*.72,H*.42,-I(p,137,136,133),V*.98,.72)],cut1=0),rect(0,0,W,H)],W,.35,.35
@fig('three',0x33)
def _(p):
    W=I(p,500,516,604);V,H=p.V,p.H;m=C*.535;h=H*.93
    return [stroke(p,[(I(p,34,40,52),C*I(p,.80,.79,.775),I(p,62,62,60),tt(p)*.96),(W*.475,C+O-H/2,0,H),(W-V/2-I(p,30,28,24),C*.755,-90,V*.97),(W*.50,m,-180,h),(W*.31,m,-180,h)],k=.60,cut1=90),
        stroke(p,[(W*.31,m,0,h),(W*.50,m,0,h),(W-V/2,C*.265,-90,V),(W*.48,-O+H/2,-180,H),(I(p,14,20,34),C*I(p,.205,.21,.225),-I(p,242,242,240),tt(p)*.96)],k=.60,cut0=90)],W,.42,'r'
@fig('four',0x34)
def _(p):
    W=I(p,540,556,650);y=C*.175;xs=W-I(p,108,112,108)-p.V;t=p.V*.94;a=solve_hw(t,xs+p.V,C-y);h=p.H
    return [stem(p,xs,0,C),rect(p.V*.1,y,W,y+h),poly((0,y),(0,y+h),(xs+p.V*.55-a*.55,C),(xs+p.V*.6,C),(xs+p.V*.6,C*.97),(a*1.0,y+h*.9),(a*.8,y))],W,.25,.25
@fig('five',0x35)
def _(p):
    W=I(p,504,518,604);V,H=p.V,p.H;x=I(p,58,60,58);y=C*I(p,.475,.47,.45)
    return [rect(x+10,C-H,W-I(p,40,40,36),C),poly((x+12,C),(x+12+V*.96,C),(x-14+V*.96,y),(x-14,y)),
        stroke(p,[(x-14+V*.30,y+H*.5,I(p,34,32,24),H*.95),(W*.49,C*.625-H/2,0,H),(W-V/2,C*.305,-90,V),(W*.47,-O+H/2,-180,H),(I(p,12,18,30),C*I(p,.185,.195,.215),-I(p,240,240,238),tt(p)*.96)],k=.60,cut0=90)],W,.42,'r'
def six(p):
    W=I(p,530,544,630);V,H=p.V,p.H;t=C*.625
    return ring(p,0,-O,W,t)+[stroke(p,[(V/2,(t-O)/2,90,V,.80),(W*.70,C,I(p,50,50,49),V*.97)],cut1=0)],W
@fig('six',0x36)
def _(p): c,W=six(p);return c,W,'r','r'
@fig('nine',0x39)
def _(p): c,W=six(p);return rot(c,W,C),W,'r','r'
@fig('seven',0x37)
def _(p):
    W=I(p,480,494,578);a=solve_hw(p.V*.98,W*.86,C);return [rect(0,C-p.H,W-2,C),poly((W*.14,0),(W*.14+a,0),(W,C-p.H*.5),(W,C),(W-a*.95,C-p.H*.5))],W,.2,.1
@fig('eight',0x38)
def _(p):
    W=I(p,520,536,626);m=C*.535;h=p.H*.92;i=I(p,30,30,30)
    return ring(p,i,m-h/2,W-i,C+O,p.V*.96)+ring(p,0,-O,W,m+h/2),W,.6,.6
# ---------- punctuation
def pd(p): return dr(p)*1.05
@g('period',0x2e)
def _(p): r=pd(p);return [dot(p,r,r,p.V*1.05)],2*r,.75,.75
@g('ellipsis',0x2026)
def _(p):
    r=pd(p);s=I(p,190,205,250);return [dot(p,r+i*s,r,p.V*1.05) for i in range(3)],2*r+2*s,.75,.75
@g('periodcentered',0xb7)
def _(p): r=pd(p);return [dot(p,r,C*.42,p.V*1.05)],2*r,.75,.75
@g('bullet',0x2022)
def _(p): r=I(p,70,84,118);return [dot(p,r,C*.42,r/I(p,.86,.66,.56))],2*r,.75,.75
@g('colon',0x3a)
def _(p): r=pd(p);return [dot(p,r,r,p.V*1.05),dot(p,r,p.X-r-10,p.V*1.05)],2*r,.8,.8
def blade(p,x,y,h,w=None):  # raked blade: comma, quotes
    w=w or p.V*I(p,1.25,1.20,1.0);d=h*math.tan(rad(20));t=w*.52
    return poly((x+d*.75,y),(x+d*.75+w,y),(x+t*.95,y-h),(x,y-h))
def bh(p): return I(p,172,196,216)
@g('comma',0x2c)
def _(p): h=bh(p);r=2*pd(p);return [blade(p,0,r*.92,h)],h*.27+p.V,.80,.75
@g('semicolon',0x3b)
def _(p): h=bh(p);r=pd(p);return [blade(p,0,2*r*.92,h),dot(p,h*.27+p.V*.5,p.X-r-10,p.V*1.05)],h*.27+p.V,.45,.7
def qs(p,n,low=False,left=False):
    h=bh(p);w=h*.27+p.V*1.02;s=w+I(p,46,38,26)-h*.06
    y=2*pd(p)*.92 if low else C+22
    c=[blade(p,i*s,y,h) for i in range(n)];W=(n-1)*s+w
    if left: c=[q.map(lambda z:(W-z[0],2*(C+22)-h-z[1])) for q in c]
    return c,W,.55,.55
g('quoteright',0x2019)(lambda p:qs(p,1));g('quotedblright',0x201d)(lambda p:qs(p,2))
g('quoteleft',0x2018)(lambda p:qs(p,1,left=True));g('quotedblleft',0x201c)(lambda p:qs(p,2,left=True))
g('quotesinglbase',0x201a)(lambda p:qs(p,1,True));g('quotedblbase',0x201e)(lambda p:qs(p,2,True))
def tick(p,x): w=p.V*1.02;h=I(p,210,215,235);return poly((x,C+20),(x+w,C+20),(x+w*.84,C+20-h),(x+w*.16,C+20-h))
@g('quotesingle',0x27)
def _(p): return [tick(p,0)],p.V*1.02,.8,.8
@g('quotedbl',0x22)
def _(p): s=p.V+I(p,96,84,62);return [tick(p,0),tick(p,s)],s+p.V*1.02,.8,.8
@g('exclam',0x21)
def _(p): r=pd(p);w=p.V*1.08;return [dot(p,r,r,p.V*1.05),poly((r-w/2,C),(r+w/2,C),(r+w*.36,C*I(p,.25,.28,.375)),(r-w*.36,C*I(p,.25,.28,.375)))],2*r,1,1
@g('exclamdown',0xa1)
def _(p): r=pd(p);w=p.V*1.08;X=p.X;return [dot(p,r,X-r,p.V*1.05),poly((r-w/2,X-C),(r+w/2,X-C),(r+w*.36,X-C*I(p,.25,.28,.375)),(r-w*.36,X-C*I(p,.25,.28,.375)))],2*r,1,1
def quest(p):
    W=I(p,420,434,524);V,H=p.V*1.02,p.H*1.02;r=pd(p);x=W*.47
    return [dot(p,x,r,p.V*1.05),stroke(p,[(I(p,22,28,44),C*I(p,.775,.77,.755),I(p,70,70,66),tt(p)*.98),(W*.485,C+O-H/2,0,H),(W-V/2,C*.735,-90,V),(x+W*.17,C*I(p,.475,.48,.52),-I(p,136,136,134),tt(p)*.98),(x,C*I(p,.25,.28,.365),-90,V*.96)],k=.60,cut1=0)],W
@g('question',0x3f)
def _(p): c,W=quest(p);return c,W,.4,.5
@g('questiondown',0xbf)
def _(p): c,W=quest(p);return [q.map(lambda z:(W-z[0],p.X-z[1])) for q in c],W,.5,.4
def hy(p,W,y=None): y=p.X*.47 if y is None else y;h=p.H*1.03;return [rect(0,y-h/2,W,y+h/2)],W
for n,un,w in(('hyphen',[0x2d,0xad,0x2010],lambda p:I(p,260,272,310)),('endash',0x2013,lambda p:500),('emdash',0x2014,lambda p:880)):
    g(n,un)(lambda p,w=w:(*hy(p,w(p)),.7,.7)); g(n+'.case')(lambda p,w=w:(*hy(p,w(p),C*.515),.7,.7))
@g('underscore',0x5f)
def _(p): return [rect(0,-110-p.H,500,-110)],500,0,0
def slash(p,W=None):
    W=W or I(p,310,330,430);t=C+ASC-C+60;y0,y1=-90,C+50;a=solve_hw(p.V*.92,W,y1-y0);return W,a,y0,y1
@g('slash',0x2f)
def _(p): W,a,y0,y1=slash(p);return [diag(0,y0,W-a,y1,a)],W,.2,.2
@g('backslash',0x5c)
def _(p): W,a,y0,y1=slash(p);return mx([diag(0,y0,W-a,y1,a)],W),W,.2,.2
@g('bar',0x7c)
def _(p): return [rect(0,-150,p.V*.9,C+110)],p.V*.9,1.3,1.3
@g('brokenbar',0xa6)
def _(p): return [rect(0,-150,p.V*.9,C*.33),rect(0,C*.55,p.V*.9,C+110)],p.V*.9,1.3,1.3
def par(p,dy=0):
    W=I(p,168,188,250);V=p.V*.98;y0,y1=-130+dy,C+80+dy;a=22
    return [stroke(p,[(W-V*.45,y1,180+a+40,V*.92),(V/2,(y0+y1)/2,270,V),(W-V*.45,y0,360-a-40,V*.92)],k=.74,cut0=0,cut1=0)],W
def brk(p,dy=0):
    W=I(p,170,186,248);y0,y1=-130+dy,C+80+dy;h=p.H*.96;return [rect(0,y0,p.V*.96,y1),rect(p.V*.4,y0,W,y0+h),rect(p.V*.4,y1-h,W,y1)],W
def brc(p,dy=0):
    W=I(p,236,256,330);V=p.V*.92;H=p.H*.95;y0,y1=-130+dy,C+80+dy;m=(y0+y1)/2;x=W*.50
    f=lambda s:stroke(p,[(W,m+s*((y1-y0)/2-H/2),180,H),(x,m+s*(y1-y0)*.34,180+90*s,V),(x,m+s*(y1-y0)*.13,180+90*s,V),(0,m,180,H*.98)],k=.62,cut0=90,cut1=90)
    return [f(1),f(-1)],W
for (l,r,f,ul,ur) in(('parenleft','parenright',par,0x28,0x29),('bracketleft','bracketright',brk,0x5b,0x5d),('braceleft','braceright',brc,0x7b,0x7d)):
    for suf,dy in(('',0),('.case',10)):
        o,c=(.75,.3) if f is not brk else (1,.35)
        g(l+suf,None if suf else ul)(lambda p,f=f,dy=dy,o=o,c=c:(*f(p,dy),o,c)); g(r+suf,None if suf else ur)(lambda p,f=f,dy=dy,o=o,c=c:(mx(*f(p,dy)),f(p,dy)[1],c,o))
def guil(p,n,dy=0):
    h=I(p,300,310,350);w=I(p,150,160,205);y=p.X*.47-h/2+dy;t=p.V*I(p,.9,.88,.70);a=t*1.25;s=I(p,150,170,228)
    c=[poly((i*s,y+h/2),(i*s+w-a*.6,y+h),(i*s+w+a*.4,y+h),(i*s+a,y+h/2),(i*s+w+a*.4,y),(i*s+w-a*.6,y)) for i in range(n)];return c,(n-1)*s+w+a*.4
for n,un,r,ur,k in(('guilsinglleft',0x2039,'guilsinglright',0x203a,1),('guillemotleft',0xab,'guillemotright',0xbb,2)):
    for suf,dy in(('',0),('.case',C*.515-512*.47)):
        g(n+suf,None if suf else un)(lambda p,k=k,dy=dy:(*guil(p,k,dy),.5,.5)); g(r+suf,None if suf else ur)(lambda p,k=k,dy=dy:(mx(*guil(p,k,dy)),guil(p,k,dy)[1],.5,.5))
@g('asterisk',0x2a)
def _(p):
    R=I(p,140,146,172);t=p.V*.80;cx,cy=R*.97,C-R+22
    return [stroke(p,[(cx,cy,a,t*.9),(cx+R*u(a)[0],cy+R*u(a)[1],a,t)]) for a in(90,162,234,306,18)],2*R*.97,.6,.6
@fig('ampersand',0x26)
def _(p):
    W=I(p,620,640,760);V,H=p.V*.97,p.H*.97
    A=I(p,131,131,130);d=u(A);x0=W-V*.72;L=C*.80/d[1]
    xu=I(p,170,176,214)
    return [stroke(p,[(W-V*.70,0,A,V),(xu+30,(W-V*.70-xu-30)*math.tan(rad(180-A)),A,V*.95),(xu-I(p,26,28,22),C*.775,90,V*.94),(xu+W*.17,C+O-H/2,0,H),(xu+W*I(p,.375,.375,.385),C*.80,-90,V*.94),(xu+W*.16,C*.525,-I(p,147,147,150),V*.86),(V/2,C*.215,-90,V),(W*.37,-O+H/2,0,H),(W-I(p,62,60,56),C*I(p,.40,.40,.42),I(p,76,76,78),V*.94)],k=.62,cut0=0,cut1=0)],W,.45,.15
@g('at',0x40)
def _(p0):
    W=I(p0,860,880,960);t=I(p0,20,56,92);h=I(p0,19,52,78);q=NS(**{**vars(p0),'V':t,'H':h});y0,y1=-150,C+20
    bw=I(p0,350,360,392);X=I(p0,360,366,384);x=W*.5-bw*.53;y=(y0+y1)/2-X/2;q2=NS(**{**vars(q),'X':X})
    b=sh(bowl(q2,bw,-6,X+6),x,y);sx=x+bw-t/2
    return b+[stroke(q,[(sx,y+X,270,t),(sx,y+X*.30,270,t),(sx+W*.105,y-6+h/2,360,h),(W-t/2,(y0+y1)/2+30,450,t),(W*.5,y1-h/2,540,h),(t/2,(y0+y1)/2,630,t),(W*.5,y0+h/2,720,h),(W*.76,y0+I(p0,62,66,76),746,h)],cut0=0)],W,.5,.5
@fig('dollar',0x24)
def _(p):
    W=I(p,520,532,616);v=p.V*.86;return [sshape(p,W,C,p.V*.97,p.H,1.4),rect(W/2-v/2,C-p.H*.6,W/2+v/2,C+92),rect(W/2-v/2,-92,W/2+v/2,p.H*.6)],W,.45,.45
@fig('cent',0xa2)
def _(p):
    W=I(p,470,484,562);v=p.V*.86;x=W*.52;return [cshape(p,W,p.X,p.V,p.H),rect(x-v/2,p.X-p.H*.6,x+v/2,p.X+100),rect(x-v/2,-100,x+v/2,p.H*.6)],W,.5,.3
@fig('sterling',0xa3)
def _(p):
    W=I(p,510,526,620);V,H=p.V,p.H;x=W*.26+V*.2
    return [stroke(p,[(W-I(p,40,44,50),C*.80,120,tt(p)*.96),(W*.60,C+O-H/2,180,H),(x,C*.70,270,V),(x,C*.18,270,V),(x-W*.14,H*.4,235,V*.8)],cut1=0),rect(0,0,W,H),rect(I(p,20,20,16),C*.43-H*.46,W*.74,C*.43+H*.46)],W,.35,.35
@fig('Euro',0x20ac)
def _(p):
    W=I(p,590,606,690);h=p.H*.84;b=I(p,56,58,56);d=I(p,56,70,98)
    return sh([cshape(p,W-b,C,p.V,p.H,1.12)],b)+[rect(0,C*.5+d-h/2,W*.70,C*.5+d+h/2),rect(0,C*.5-d-h/2,W*.66,C*.5-d+h/2)],W,.25,.3
@fig('yen',0xa5)
def _(p):
    W=I(p,540,556,660);h=C*.58;c,a=vee(p,W,h,p.V*.96,f=p.V);b=p.H*.84;y=I(p,150,150,130);d=I(p,120,128,176);x=W*.13
    return sh([c],0,C-h)+[stem(p,W/2-p.V/2,0,C-h+2),rect(x,y,W-x,y+b),rect(x,y+d,W-x,y+d+b)],W,'d','d'
@g('numbersign',0x23)
def _(p):
    W=I(p,570,586,690);t=p.V*.84;h=p.H*.84;k=70;d=I(p,190,196,228);x=W*.18
    return [diag(x,0,x+k,C,t),diag(x+d+10,0,x+d+k+10,C,t),rect(0,C*.28-h/2,W-24,C*.28+h/2),rect(24,C*.70-h/2,W,C*.70+h/2)],W,.4,.4
@g('percent',0x25)
def _(p):
    W=I(p,760,790,960);w=I(p,290,304,384);h=I(p,350,358,384);q=NS(**vars(p));v,hh=p.V*.86,p.H*.86
    a=p.V*.9;return ring(q,0,C+O-h,w,C+O,v,hh)+ring(q,W-w,-O,W,h-O,v,hh)+[diag(W*.23,0,W*.77-a*1.2,C,a*1.2)],W,.5,.5
def sq(p): return p.H*1.0
MY=lambda p:C*.44
MW=lambda p:I(p,480,480,520)
def mop(n,un):
    def d(f): return g(n,un)(lambda p:(f(p,MW(p),MY(p),sq(p)),MW(p),.75,.75))
    return d
@mop('plus',0x2b)
def _(p,W,y,h): return [rect(0,y-h/2,W,y+h/2),rect(W/2-h*.53,y-W/2,W/2+h*.53,y+W/2)]
@mop('minus',0x2212)
def _(p,W,y,h): return [rect(0,y-h/2,W,y+h/2)]
@mop('equal',0x3d)
def _(p,W,y,h): d=I(p,86,90,108);return [rect(0,y+s*d-h/2,W,y+s*d+h/2) for s in(1,-1)]
@mop('notequal',0x2260)
def _(p,W,y,h): d=I(p,86,90,108);return [rect(0,y+s*d-h/2,W,y+s*d+h/2) for s in(1,-1)]+[diag(W*.27,y-W/2,W*.73-h*1.1,y+W/2,h*1.1)]
@mop('plusminus',0xb1)
def _(p,W,y,h): m=y+50;r=W*.40;return [rect(0,m-h/2,W,m+h/2),rect(W/2-h*.53,m-r,W/2+h*.53,m+r),rect(0,0,W,h)]
@mop('multiply',0xd7)
def _(p,W,y,h):
    r=W*.40;c=W/2;return [stroke(p,[(c-r,y-s*r,45*s,h*1.03),(c+r,y+s*r,45*s,h*1.03)]) for s in(1,-1)]
@mop('divide',0xf7)
def _(p,W,y,h): d=I(p,165,170,196);return [rect(0,y-h/2,W,y+h/2),dot(p,W/2,y+d,p.V*.98),dot(p,W/2,y-d,p.V*.98)]
def chev(p,W,y,h,dy=0):
    H=W*.44;t=h*1.12;return poly((0,y+t*.5),(W,y+H+t*.5),(W,y+H-t*.6),(t*1.35,y),(W,y-H+t*.6),(W,y-H-t*.5),(0,y-t*.5))
@mop('less',0x3c)
def _(p,W,y,h): return [chev(p,W,y,h)]
@mop('greater',0x3e)
def _(p,W,y,h): return mx([chev(p,W,y,h)],W)
@mop('lessequal',0x2264)
def _(p,W,y,h): return sh([chev(p,W,0,h*I(p,1,.96,.80))],0,y+I(p,66,70,92))+[rect(0,-10,W,h*.92-10)]
@mop('greaterequal',0x2265)
def _(p,W,y,h): return mx(sh([chev(p,W,0,h*I(p,1,.96,.80))],0,y+I(p,66,70,92)),W)+[rect(0,-10,W,h*.92-10)]
def tild(p,W,y,h,A=None):
    A=A or I(p,46,44,40);return stroke(p,[(h*.45,y-A*.9,82,h),(W*.27,y+A*.72,0,h),(W*.73,y-A*.72,0,h,.55),(W-h*.45,y+A*.9,82,h)],k=.60)
def wave(p,W,y,h,A):  # single tilde stroke built from four quarter waves
    return stroke(p,[(h*.42,y-A,78,h*.94),(W*.265,y+A*.70,0,h),(W*.5,y,-32,h*1.02),(W*.735,y-A*.70,0,h),(W-h*.42,y+A,78,h*.94)],k=.60)
@mop('asciitilde',0x7e)
def _(p,W,y,h): return [wave(p,W,y,h,I(p,70,74,84))]
@mop('approxequal',0x2248)
def _(p,W,y,h): d=I(p,92,96,112);return [wave(p,W,y+d,h*.95,I(p,54,54,52)),wave(p,W,y-d,h*.95,I(p,54,54,52))]
@g('asciicircum',0x5e)
def _(p):
    W=I(p,420,430,500);c,a=vee(p,W,300,p.V*.86,inv=True);return sh([c],0,C-300),W,.5,.5
@g('degree',0xb0)
def _(p): W=I(p,240,256,350);return ring(p,0,C+O-W,W,C+O,p.V*I(p,.9,.8,.62),p.H*I(p,.9,.86,.80)),W,.6,.6
@g('infinity',0x221e)
def _(p):
    w=I(p,370,380,480);t=p.V*I(p,.94,.94,.84);h=I(p,300,310,400);y=MY(p);v=p.H*I(p,1,1,.84)
    return ring(p,0,y-h/2,w,y+h/2,t,v)+ring(p,w-t,y-h/2,2*w-t,y+h/2,t,v),2*w-t,.5,.5
@g('radical',0x221a)
def _(p):
    W=I(p,560,580,680);t=p.V*.9;return [poly((0,C*.42),(W*.13,C*.42),(W*.13+t*.2,C*.42),(W*.34,C*.12),(W*.62,C+60),(W,C+60),(W,C+60-p.H),(W*.62+t*.62,C+60-p.H),(W*.34+t*.55,0),(W*.34-t*.55,0),(W*.13-t*.35,C*.42-p.H),(0,C*.42-p.H))],W,.3,.3
def arrow(p,deg,L=None):
    L=L or I(p,620,630,690);h=p.H*1.02;r=I(p,190,196,232);y=C*.40;d=r/math.sqrt(2);W=L
    cs=[stroke(p,[(0,0,0,h),(L-h*.75,0,0,h)])]+[poly((L-d-h*.75,s*(d+0)),(L-d-h*.75+h*.72,s*(d+h*.72)),(L,0),(L-h*1.44,0)) for s in(1,-1)]
    a=u(deg);c=L/2
    return [q.map(lambda z:(c+(z[0]-c)*a[0]-z[1]*a[1],y+(z[0]-c)*a[1]+z[1]*a[0])) for q in cs],L
for n,un,dg in(('arrowright',0x2192,0),('arrowleft',0x2190,180),('arrowup',0x2191,90),('arrowdown',0x2193,270),('arrownortheast',0x2197,45),('arrowsoutheast',0x2198,315)):
    def f(p,dg=dg):
        c,L=arrow(p,dg);xs=[q[0] for z in c for q in z.pts()];m=min(xs);return sh(c,-m),max(xs)-m,.7,.7
    g(n,un)(f)
@g('section',0xa7)
def _(p):
    W=I(p,430,444,526);V,H=p.V*.90,p.H*.84;y0,y1=-110,C+O;m=(y0+y1)/2;h=(y1-y0);r=h*I(p,.215,.22,.225)
    up=stroke(p,[(W-I(p,26,34,44),m+h*I(p,.40,.392,.38),120,(V+H)/2*.95),(W*.5,y1-H/2,180,H),(W*.07+V/2,m+h*.345,270,V),(W*.60,m+r-H*.35,340,H*1.1)],k=.62)
    return ring(p,0,m-r,W,m+r,V,H)+[up]+[c.map(lambda q:(W-q[0],2*m-q[1])) for c in [up]],W,.45,.45
@g('paragraph',0xb6)
def _(p):
    W=I(p,500,516,600);v=p.V*.86;return [ell(0,C*.40,W*.8,C,.6),rect(W*.40,C*.40,W-v,C),rect(W-v,-110,W,C),rect(W-v*2-I(p,70,64,46),-110,W-v-I(p,70,64,46),C*.6)],W,.4,'s'
@g('dagger',0x2020)
def _(p): W=I(p,360,370,430);return [rect(W/2-p.V/2,-110,W/2+p.V/2,C+20),rect(0,p.X-p.H,W,p.X)],W,.4,.4
@g('daggerdbl',0x2021)
def _(p): W=I(p,360,370,430);return [rect(W/2-p.V/2,-110,W/2+p.V/2,C+20),rect(0,p.X-p.H,W,p.X),rect(0,60,W,60+p.H)],W,.4,.4
@mop('logicalnot',0xac)
def _(p,W,y,h): return [rect(0,y+50-h/2,W,y+50+h/2),rect(W-h*1.06,y+50-W*.42,W,y+50)]
@g('currency',0xa4)
def _(p):
    W=I(p,430,440,500);y=C*.44;r=W*.32;c=W/2;t=p.V*.86;h=p.H*.94;k=r*.72;R=W/2
    return ring(p,c-r,y-r,c+r,y+r,t,h)+[stroke(p,[(c+k*a,y+k*b,math.degrees(math.atan2(b,a)),h),(c+R*a,y+R*b,math.degrees(math.atan2(b,a)),h)]) for a in(-1,1) for b in(-1,1)],W,.6,.6
@g('uni25CC',0x25cc)
def _(p):
    r=I(p,15,24,34);R=215;c=R+r;y=p.X/2
    return [ell(c+R*u(a)[0]-r,y+R*u(a)[1]-r,c+R*u(a)[0]+r,y+R*u(a)[1]+r,.5523) for a in range(0,360,30)],2*c,.6,.6
# ---------- small figures: drawn heavier, then reduced
def small(p):
    s=.60;q=params(p.w,V=p.V*I(p,1.35,1.32,1.17),CV=p.CV*I(p,1.35,1.30,1.12),H=p.H*I(p,1.35,1.32,1.15),CH=p.CH*I(p,1.35,1.30,1.12),X=p.X);return q,s
SUP={'one':0xb9,'two':0xb2,'three':0xb3,'zero':0x2070,'four':0x2074,'five':0x2075,'six':0x2076,'seven':0x2077,'eight':0x2078,'nine':0x2079}
SUB={n:0x2080+i for i,n in enumerate('zero one two three four five six seven eight nine'.split())}
def mk(n,dy):
    def f(p):
        q,s=small(p);c,W,l,r=G[n][0](q);return sh(c,0,dy,s),W*s,.42,.42
    return f
for n in SUB:
    g(n+'.sups',SUP[n])(mk(n,C-.6*C+14)); g(n+'.subs',SUB[n])(mk(n,-125)); g(n+'.numr')(mk(n,C*.4)); g(n+'.dnom')(mk(n,0))
@g('fraction',0x2044)
def _(p): W=I(p,330,340,400);a=solve_hw(p.V*.88,W,C);return [diag(0,0,W-a,C,a)],W,('n',-I(p,50,40,40)),('n',-I(p,50,40,40))
def fr(a,b):
    def f(p):
        S=p.S;c=[];x=0
        for n in(a+'.numr','fraction',b+'.dnom'):
            q,W,l,r=G[n][0](p);l=l[1] if isinstance(l,tuple) else l*S;r=r[1] if isinstance(r,tuple) else r*S
            c+=sh(q,x+(l if x else 0));x+=(l if x else 0)+W+r
        return c,x-r,.42,.42
    return f
g('onehalf',0xbd)(fr('one','two'));g('onequarter',0xbc)(fr('one','four'));g('threequarters',0xbe)(fr('three','four'))
def tscale(p):  # drawn capitals for the trademark
    q=params(p.w,CV=p.CV*I(p,1.35,1.15,.95),CH=p.CH*I(p,1.35,1.15,.95));return q
@g('trademark',0x2122)
def _(p):
    q=tscale(p);s=.44;a,Wa,_,_=G['T'][0](q);b,Wb,_,_=G['M'][0](q);k=I(p,34,34,30);return sh(a,0,C*(1-s),s)+sh(b,Wa*s+k,C*(1-s),s),(Wa+Wb)*s+k,.5,.5
def circ(ch,s):
    def f(p):
        W=760;q=tscale(p);t=I(p,20,48,72);c,w,_,_=G[ch][0](q);n=NS(**vars(p))
        return ring(n,0,-O,W,C+O,t,t*.95)+sh(c,W/2-w*s/2,C/2-C*s/2,s),W,.5,.5
    return f
g('copyright',0xa9)(circ('C',.50));g('registered',0xae)(circ('R',.50))
def ordn(ch):
    def f(p):
        q=params(p.w,V=p.V*I(p,1.35,1.25,1.05),H=p.H*I(p,1.35,1.25,1.0));c,W,_,_=G[ch][0](q);s=.60;h=p.H*.8;return sh(c,0,C-q.X*s,s)+[rect(0,C-q.X*s-h-60,W*s,C-q.X*s-60)],W*s,.5,.5
    return f
g('ordfeminine',0xaa)(ordn('a'));g('ordmasculine',0xba)(ordn('o'))
# ---------- other Latin
@g('ae',0xe6)
def _(p):
    a,W,_,_=G['a.ss02'][0](p);e,We,_,_=G['e'][0](p);return a+sh(e,W-p.V),W-p.V+We,.55,.5
@g('oe',0x153)
def _(p):
    e,We,_,_=G['e'][0](p);return ring(p,0,-O,p.ow,p.X+O)+sh(e,p.ow-p.V),p.ow-p.V+We,'r',.5
def ostroke(cs,W,h,t,p): return cs+[diag(W*.06,-34,W*.94-t*1.15,h+34,t*1.15)]
@g('oslash',0xf8)
def _(p): return ostroke(ring(p,0,-O,p.ow,p.X+O),p.ow,p.X,p.V*I(p,.95,.75,.48),p),p.ow,'r','r'
@g('Oslash',0xd8)
def _(p): c,W,_,_=G['O'][0](p);return ostroke(c,W,C,p.CV*I(p,.95,.75,.48),p),W,'r','r'
@cap('AE',0xc6)
def _(p):
    W=I(p,880,900,1010);h=p.H;xs=I(p,436,440,480);a=solve_hw(p.V*.98,xs+p.V*.5,C);y=C*.22
    return [diag(0,0,xs+p.V*.0,C,a),stem(p,xs,0,C),rect(xs+p.V*.5,0,W,h),rect(xs+p.V*.1,C-h,W-6,C),rect(xs+p.V*.5,C*.515-h*.48,W-44,C*.515+h*.48),rect(xs*(y/C)+a*.5,y,xs+p.V*.5,y+h*.94)],W,'d',.3
@cap('OE',0x152)
def _(p):
    W=I(p,1010,1026,1130);h=p.H;xs=I(p,560,566,600)
    c=dbowl(p,0,0,xs+p.V,C,p.V,p.H);c=mx(c,xs+p.V)
    return c+[rect(xs+p.V*.5,0,W,h),rect(xs+p.V*.5,C-h,W-6,C),rect(xs+p.V*.5,C*.515-h*.48,W-44,C*.515+h*.48)],W,'r',.3
@g('germandbls',0xdf)
def _(p):
    W=I(p,480,496,590);V,H=p.V,p.H;m=p.X*.80
    return [stroke(p,[(V/2,0,90,V),(V/2,ASC*.72,90,V),(W*.45,ASC+O-H/2,0,H),(W*.86-V/2,ASC*.765,-90,V*.96),(W*.47,m,-180,H*.92)],k=.60,cut0=0,cut1=90),
        stroke(p,[(W*.47,m,0,H*.92),(W-V/2,p.X*.38,-90,V),(W*.52,-O+H/2,-180,H),(W*.36,-O+H/2,-180,H)],k=.60,cut0=90,cut1=90)],W,'s','r'
@g('germandbls.cap',0x1e9e)
def _(p0):
    p=cp(p0);W=I(p,580,596,690);V,H=p.V,p.H
    return [stroke(p,[(V/2,0,90,V),(V/2,C*.66,90,V),(W*.46,C+O-H/2,0,H),(W*.70,C+O-H/2,0,H)],cut0=0,cut1=90),diag(W*.50,C*.50,W*.84-V*.6,C-H*.5,V*.9),rect(W*.66,C-H+O,W*.86,C+O),
        stroke(p,[(W*.44,C*.545,0,H*.94),(W*.56,C*.545,0,H*.94),(W-V/2,C*.27,-90,V),(W*.56,-O+H/2,-180,H),(W*.36,-O+H/2,-180,H)],k=.60,cut0=90,cut1=90)],W,'s','r'
@g('thorn',0xfe)
def _(p): return mx(bowl(p,p.bw,-O,p.X+O),p.bw)+[stem(p,0,DESC,ASC)],p.bw,'s','r'
@cap('Thorn',0xde)
def _(p): W=I(p,540,556,640);return [stem(p,0,0,C)]+dbowl(p,0,C*.20,W,C*.79,p.V,p.H),W,'s',.5
@cap('Eth',[0xd0,0x110])
def _(p): W=I(p,650,664,734);b=I(p,50,52,50);return sh(dbowl(p,0,0,W,C,p.V,p.H),b)+[rect(0,C*.515-p.H*.45,W*.5,C*.515+p.H*.45)],W+b,.2,'r'
@g('dcroat',0x111)
def _(p): c,W,l,r=G['d'][0](p);y=ASC-I(p,110,112,120);return c+[rect(W*.48,y-p.H*.42,W+I(p,56,56,44),y+p.H*.42)],W,'r','s'
@g('eth',0xf0)
def _(p):
    W=p.ow;V=p.V
    return ring(p,0,-O,W,p.X*.94)+[stroke(p,[(W*.25,ASC,-35,V*.92,.62),(W-V/2,p.X*.42,-90,V)],cut0=90),poly((W*.20,p.X+66),(W*.20,p.X+66+p.H*.72),(W*.80,ASC-6),(W*.80,ASC-6-p.H*.72))],W,'r','r'
@g('lslash',0x142)
def _(p): b=I(p,80,82,74);W=p.V+2*b;y=ASC*.46;return [stem(p,b,0,ASC),poly((0,y-60-p.H*.5),(0,y-60+p.H*.6),(W,y+60+p.H*.5),(W,y+60-p.H*.6))],W,.2,.2
@cap('Lslash',0x141)
def _(p):
    b=I(p,56,58,52);W=I(p,448,462,530);y=C*.46;return sh([stem(p,0,0,C),rect(p.V*.5,0,W,p.H)],b)+[poly((0,y-70-p.H*.5),(0,y-70+p.H*.6),(b*2+p.V+60,y+80+p.H*.5),(b*2+p.V+60,y+80-p.H*.6))],W+b,.2,.12
@g('hbar',0x127)
def _(p): c,W,l,r=G['h'][0](p);y=ASC-I(p,110,112,120);return c+[rect(-I(p,60,60,48),y-p.H*.42,W*.52,y+p.H*.42)],W,'s','n'
@cap('Hbar',0x126)
def _(p):
    W=I(p,640,654,728);b=46;y=C*.76;return sh([stem(p,0,0,C),stem(p,W-p.V,0,C),rect(p.V*.5,C*.48-p.H*.48,W-p.V*.5,C*.48+p.H*.48)],b)+[rect(0,y-p.H*.42,W+2*b,y+p.H*.42)],W+2*b,.2,.2
@g('longs',0x17f)
def _(p):
    b=I(p,92,96,82);c,W,l,r=G['f'][0](p);return [c[0],rect(0,p.X-p.H,b+p.V*.5,p.X)],W,.12,.06
def pair(a,b,k):
    def f(p):
        S=p.CS if a=='I' else p.S;c,W,l,r=G[a][0](p);d,V,l2,r2=G[b][0](p);return c+sh(d,W+S*k),W+S*k+V,'s','s'
    return f
g('IJ',0x132)(pair('I','J',1.2));g('ij',0x133)(pair('i','j',1.0))
@fig('rupee',0x20b9)
def _(p):
    W=I(p,500,514,604);h=p.H*I(p,.9,.84,.68);m=C*I(p,.745,.74,.71);b=C*I(p,.47,.465,.42);a=solve_hw(p.V*.96,W*.74,b)
    return [rect(0,C-h,W,C),rect(0,m-h/2,W,m+h/2),stroke(p,[(0,C-h/2,0,h),(W*.34,C-h/2,0,h),(W*.76-p.V/2,(C-h/2+b)/2,-90,p.V*.94),(W*.34,b,-180,h),(0,b,-180,h)],k=.60,cut0=90,cut1=90),poly((W*.12,b+h*.5),(W*.12+a,b+h*.5),(W*.92,0),(W*.92-a,0))],W,.3,.2
# ---------- Greek for neuroscience and statistics
@g('mu',[0xb5,0x3bc])
def _(p): c=rot([stem(p,0,0,p.X),arch(p,0,p.nw)],p.nw,p.X);return c+[stem(p,0,DESC,p.X*.6)],p.nw,'s','s'
@g('alpha',0x3b1)
def _(p):
    W=I(p,560,576,680);V=p.V;xs=p.bw-V*.5
    return bowl(p,p.bw,-O,p.X+O)+[stroke(p,[(xs+14,p.X,-94,V*.96),(xs,p.X*.42,-90,V),(xs+I(p,64,78,132),p.H*.42,-6,p.H*.86)],k=.62,cut0=0,cut1=84)],p.bw+I(p,52,40,47),'r',.3
@g('beta',0x3b2)
def _(p):
    W=I(p,490,506,600);V,H=p.V,p.H;m=p.X*.80
    return [stroke(p,[(V/2,DESC,90,V),(V/2,ASC*.72,90,V),(W*.46,ASC+O-H/2,0,H),(W*.90-V/2,ASC*.765,-90,V*.96),(W*.50,m,-180,H*.92),(W*.32,m,-180,H*.92)],k=.60,cut0=0,cut1=90),
        stroke(p,[(W*.32,m,0,H*.92),(W*.50,m,0,H*.92),(W-V/2,p.X*.38,-90,V),(W*.49,-O+H/2,-180,H),(V*.45,p.X*.22,-240,V*.6)],k=.60,cut0=90)],W,'s','r'
@g('gamma',0x3b3)
def _(p):
    W=I(p,452,470,580);c,a=vee(p,W,p.X,p.V*.97);return [c,stem(p,W/2-p.V/2,DESC,p.V*.5)],W,'d','d'
@g('delta',0x3b4)
def _(p):
    W=p.ow*.985;V,H=p.V,p.H;t=p.X*.93
    return ring(p,0,-O,W,t)+[stroke(p,[(W*.86,ASC*.90,I(p,140,140,142),tt(p)*.92),(W*.54,ASC+O-H/2,180,H*.96),(W*.25,ASC*.85,270,V*.92),(W*.52,ASC*.655,335,V*.95),(W-V/2,p.X*.44,270,V)],k=.60)],W,'r','r'
@g('theta',0x3b8)
def _(p): W=I(p,480,494,580);h=p.H*.92;return ring(p,0,-O,W,ASC+O)+[rect(p.V*.5,ASC/2-h/2,W-p.V*.5,ASC/2+h/2)],W,'r','r'
@g('lambda',0x3bb)
def _(p):
    W=I(p,470,488,596);a=solve_hw(p.V*.97,W*.80,ASC);x=W*.10;y=ASC*.60;b=solve_hw(p.V*.95,W*.60,y);xt=x+(W-a-x)*(1-y/ASC)
    return [poly((x,ASC),(x+a,ASC),(W,0),(W-a,0)),poly((0,0),(b,0),(xt+a*.9,y),(xt+a*.0,y+0))],W,'d','d'
@g('pi',0x3c0)
def _(p):
    W=I(p,540,556,660);i=I(p,96,98,96);return [rect(0,p.X-p.H,W,p.X),stem(p,i,0,p.X-p.H*.5),stem(p,W-i-p.V,0,p.X-p.H*.5)],W,.2,.2
@g('sigma',0x3c3)
def _(p): W=p.ow;return [ell(0,-O,W,p.X,p.KO),ell(p.V,-O+p.H,W-p.V,p.X-p.H,p.KI,True),rect(W*.5,p.X-p.H,W+I(p,50,50,34),p.X)],W+I(p,50,50,34),'r',.1
@cap('Delta',[0x394,0x2206])
def _(p):
    W=I(p,640,660,776);c,a=vee(p,W,C,p.V*.98,inv=True);return [c,rect(a*.5,0,W-a*.5,p.H)],W,'d','d'
@cap('Sigma',[0x3a3,0x2211])
def _(p):
    W=I(p,540,556,650);h=p.H;xm=W*I(p,.55,.56,.60);t=p.V*1.18
    return [rect(0,C-h,W-6,C),rect(0,0,W,h),poly((0,C),(t*1.05,C-h*.2),(xm,C*.5),(t*1.05,h*.2),(0,0),(0,h-2),(xm-t*1.12,C*.5),(0,C-h+2))],W,.4,.3
@cap('Omega',[0x3a9,0x2126])
def _(p):
    W=I(p,740,752,824);V,H=p.V,p.H;x=W*.335;b=I(p,30,30,24)
    f=lambda s:s
    return [stroke(p,[(x-V*.10,H*.5,I(p,126,126,128),V*.7,.70),(V/2,C*.52,90,V),(W/2,C+O-H/2,0,H),(W-V/2,C*.52,-90,V),(W-x+V*.10,H*.5,-I(p,126,126,128),V*.7)],cut0=0,cut1=0),rect(b,0,x+V*.30,H),rect(W-x-V*.30,0,W-b,H)],W,.4,.4
@cap('Gamma',0x393)
def _(p): W=I(p,440,454,520);return [stem(p,0,0,C),rect(p.V*.5,C-p.H,W,C)],W,'s',.12
@cap('Theta',0x398)
def _(p): W=I(p,740,752,824);h=p.H*.94;return ring(p,0,-O,W,C+O)+[rect(W*.30,C/2-h/2,W*.70,C/2+h/2)],W,'r','r'
@cap('Lambda',0x39b)
def _(p): W=I(p,640,656,770);return [vee(p,W,C,p.V*.98,inv=True)[0]],W,'d','d'
@cap('Pi',0x3a0)
def _(p): W=I(p,620,634,710);return [stem(p,0,0,C),stem(p,W-p.V,0,C),rect(p.V*.5,C-p.H,W-p.V*.5,C)],W,'s','s'
@g('omega',0x3c9)
def _(p):
    W=I(p,690,706,840);V,H=p.V*.96,p.H;X=p.X;q=W/2
    f=stroke(p,[(W*.19,X-H*.2,205,V*.9,.70),(V/2,X*.40,270,V),(W*.26,-O+H/2,360,H),(q,X*.36,450,V),(q,X*.62,450,V)],cut1=0)
    return [f]+mx([f],W),W,'r','r'
# ---------- pictograms (also reached with discretionary ligatures)
@g('iconHelm',[0x2388,0xe000])
def _(p):
    R=300;c=R+80;y=C*.5;t=I(p,20,44,72)
    cs=[ell(c-R,y-R,c+R,y+R,.5523),ell(c-R+t*1.2,y-R+t*1.2,c+R-t*1.2,y+R-t*1.2,.5523,True),ell(c-88,y-88,c+88,y+88,.5523),ell(c-88+t*.8,y-88+t*.8,c+88-t*.8,y+88-t*.8,.5523,True)]
    for i in range(8):
        a=22.5+45*i;d=u(a);cs.append(stroke(p,[(c+(88-t*.4)*d[0],y+(88-t*.4)*d[1],a,t*.8),(c+(R+76)*d[0],y+(R+76)*d[1],a,t*1.15)]))
    return cs,2*c,.7,.7
@g('iconSkull',[0x2620,0x1F480,0xe001])
def _(p):
    W=560;x=W/2
    cs=[ell(20,190,W-20,C+20,.66,cy=460),rect(150,60,W-150,260)]
    cs+=[ell(96,330,248,480,.64,True),ell(W-248,330,W-96,480,.64,True),poly((x,322),(x-40,248),(x+40,248),hole=True)]
    cs+=[poly((x+s*62-11,60),(x+s*62-11,170),(x+s*62+11,170),(x+s*62+11,60),hole=True) for s in(-1,0,1)]
    return cs,W,.7,.7
@g('iconNeuron',[0xe002])
def _(p):
    # pyramidal cell after Cajal: soma, apical dendrite with tuft, basal dendrites, axon
    x=330;t=I(p,14,28,46)
    def br(*n): return stroke(p,[(a,b,c,d*t) for a,b,c,d in n],k=.6)
    cs=[Ct((x,430),[('C',(x+22,330),(x+92,250),(x+92,212)),('C',(x+92,150),(x-92,150),(x-92,212)),('C',(x-92,250),(x-22,330),(x,430))]),
        br((x,330,90,1.7),(x,560,90,1.1)),br((x,520,90,1.1),(x-120,740,112,.55)),br((x,520,90,1.1),(x+120,740,68,.55)),br((x,470,90,1),(x-190,600,150,.5)),br((x,440,90,1),(x+190,570,30,.5)),
        br((x-60,195,205,1.5),(x-250,70,235,.55)),br((x+60,195,-25,1.5),(x+250,70,-55,.55)),br((x-120,160,212,1),(x-300,190,170,.5)),br((x+120,160,-32,1),(x+300,190,10,.5)),
        br((x,190,270,1.0),(x,-60,270,.7),(x+70,-150,310,.6))]
    return cs,2*x,.6,.6
