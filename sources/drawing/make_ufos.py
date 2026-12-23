"""Draws Parleytum and writes sources/*.ufo + sources/*.designspace.  Run: python3 sources/drawing/make_ufos.py"""
import unicodedata as ud, math, os, json, shutil
import numpy as np, ufoLib2
from fontTools.designspaceLib import DesignSpaceDocument,AxisDescriptor,SourceDescriptor,InstanceDescriptor
from glyphs import *
from icons import ICON
MASTERS=(100,400,800)
WEIGHTS=[('Thin',100),('ExtraLight',200),('Light',300),('Regular',400),('Medium',500),('SemiBold',600),('Bold',700),('ExtraBold',800)]
RAKE=10
# ---- marks, drawn around x=0 above the x-height
def mk_marks(p):
    X=p.X;t=p.V*I(p,1,.90,.62);h=p.H*I(p,1,.94,.72);b=X+I(p,92,88,78);H=I(p,130,132,140);r=dr(p)*I(p,1.05,.94,.80);w=I(p,96,104,136)
    a=t*1.12;R={}
    R['acutecomb']=[poly((-a*.5-w*.18,b),(w*.42-a*.45,b+H),(w*.42+a*.75,b+H),(a*.35-w*.18,b))]
    R['gravecomb']=mx(R['acutecomb'],0)
    v,_=vee(p,I(p,230,240,310),H,t*.92,f=t*1.25,inv=True);c=sh([v],-I(p,230,240,310)/2,b)
    R['circumflexcomb']=c; R['caroncomb']=[k.map(lambda q:(q[0],2*b+H-q[1])) for k in c]
    s=I(p,84,90,122);R['dieresiscomb']=[ell(x-r,b+H*.5-r,x+r,b+H*.5+r,.6) for x in(-s,s)]
    R['dotaccentcomb']=[ell(-r*1.05,b+H*.5-r*1.05,r*1.05,b+H*.5+r*1.05,.6)]
    m=I(p,125,130,165);R['macroncomb']=[rect(-m,b+H*.5-h/2,m,b+H*.5+h/2)]
    q=I(p,92,98,122);R['ringcomb']=[ell(-q,b-6,q,b-6+2*q,p.KO),ell(-q+t*.8,b-6+h*.82,q-t*.8,b-6+2*q-h*.82,p.KI,True)]
    W=I(p,260,270,340);R['tildecomb']=sh([wave(p,W,b+H*.5,h,I(p,34,34,34))],-W/2)
    z=I(p,112,116,146);R['brevecomb']=[stroke(p,[(-z,b+H*.98,-86,t*.86),(0,b+h/2,0,h*.9),(z,b+H*.98,86,t*.86)],cut0=0,cut1=0)]
    d=I(p,62,70,100);R['hungarumlautcomb']=sh(R['acutecomb'],-d)+sh(R['acutecomb'],d)
    y=-I(p,60,56,50);bh_=I(p,120,130,150)
    R['commaaccentcomb']=[poly((-p.V*.40,y),(p.V*.62,y),(p.V*.10-bh_*.12,y-bh_),(-p.V*.42-bh_*.12,y-bh_))]
    R['cedillacomb']=[stroke(p,[(-t*.1,14,270,t*.8),(-t*.1,-52,270,t*.8)]),stroke(p,[(-t*.1-t*.4,-52-h*.4,0,h*.8),(I(p,14,16,24),-52-h*.4,0,h*.8),(I(p,76,82,104),-52-h*.4-I(p,52,56,66),270,t*.84),(0,DESC+I(p,2,4,10)+h*.4,180,h*.8),(-I(p,74,80,96),DESC+I(p,8,10,18)+h*.4,172,h*.8)],k=.6)]
    R['ogonekcomb']=[stroke(p,[(I(p,40,40,30),14,232,t*.8),(-I(p,36,40,56),-I(p,104,104,100),270,t*.92),(I(p,18,18,14),DESC+4+h*.4,360,h*.84),(I(p,70,74,92),DESC+12+h*.4,368,h*.84)],k=.6)]
    return R
UC={'gravecomb':0x300,'acutecomb':0x301,'circumflexcomb':0x302,'tildecomb':0x303,'macroncomb':0x304,'brevecomb':0x306,'dotaccentcomb':0x307,'dieresiscomb':0x308,'ringcomb':0x30a,'hungarumlautcomb':0x30b,'caroncomb':0x30c,'commaaccentcomb':0x326,'cedillacomb':0x327,'ogonekcomb':0x328}
REV={v:k for k,v in UC.items()}
SPACING={'grave':(0x60,'gravecomb'),'acute':(0xb4,'acutecomb'),'circumflex':(0x2c6,'circumflexcomb'),'caron':(0x2c7,'caroncomb'),'tilde':(0x2dc,'tildecomb'),'macron':(0xaf,'macroncomb'),'breve':(0x2d8,'brevecomb'),'dotaccent':(0x2d9,'dotaccentcomb'),'dieresis':(0xa8,'dieresiscomb'),'ring':(0x2da,'ringcomb'),'hungarumlaut':(0x2dd,'hungarumlautcomb'),'cedilla':(0xb8,'cedillacomb'),'ogonek':(0x2db,'ogonekcomb')}
NAMES={}
def GN(cp): return 'uni%04X'%cp
def composites():
    out={}
    for cp in list(range(0xc0,0x180))+[0x1cd,0x1ce,0x1cf,0x1d0,0x1d1,0x1d2,0x1d3,0x1d4,0x1e6,0x1e7,0x1fc,0x1fd,0x1fe,0x1ff,0x218,0x219,0x21a,0x21b]+list(range(0x1e80,0x1e86))+[0x1ebc,0x1ebd,0x1ef2,0x1ef3,0x1ef8,0x1ef9]:
        d=ud.normalize('NFD',chr(cp))
        if len(d)!=2: continue
        b,m=d;m=ord(m)
        if m not in REV: continue
        base={'Æ':'AE','æ':'ae','Ø':'Oslash','ø':'oslash'}.get(b,b)
        mark=REV[m]
        if mark=='cedillacomb' and b in 'GgKkLlNnRr': mark='commaaccentcomb'
        if base in 'ij': base={'i':'dotlessi','j':'dotlessj'}[base] if mark!='ogonekcomb' else base
        out[GN(cp)]=(cp,base,mark,b)
    return out
COMP=composites()
def sb(v,S,g):
    if isinstance(v,tuple): return S-v[1] if v[0]=='s' else v[1]
    return S*({'s':1,'n':.93,'r':.50,'d':.14,'o':.4}[v] if isinstance(v,str) else v)
CASEUP=set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
def iscap(n): return n[0] in CASEUP
def center(cs):
    xs=[q[0] for c in cs for q in c.flat(6)];return (min(xs)+max(xs))/2
TN={'zero','one','two','three','four','five','six','seven','eight','nine'}
def make(w,ital=False):
    p=params(w);f=ufoLib2.Font();out={};sh_=math.tan(math.radians(RAKE)) if ital else 0
    sk=sk0=(lambda q:(q[0]+(q[1]-256)*sh_,q[1]))
    def add(name,cs,adv,unis):
        sk=(lambda q:q) if name.startswith('icon') else sk0
        gl=f.newGlyph(name);gl.width=round(adv);gl.unicodes=list(unis or []);gl.lib['public.truetype.overlap']=True;out[name]=(cs,adv)
        pen=gl.getPen();T=lambda q:tuple(round(v) for v in sk(q))
        for c in cs:
            c=NORM(name,c);pen.moveTo(T(c.start))
            for i,s in enumerate(c.segs):
                if s[0]=='C': pen.curveTo(*[T(q) for q in s[1:]])
                elif i<len(c.segs)-1: pen.lineTo(T(s[1]))
            pen.closePath()
        return gl
    def NORM(name,c): return c.norm().rev()   # PostScript direction; the TrueType build reverses it
    nd=add('.notdef',[rect(60,0,540,C),poly((60+40,40),(500,40),(500,C-40),(100,C-40),hole=True)],600,[])
    sp=I(p,250,248,232)
    for n,cp,wd in(('space',[0x20,0xa0],sp),('thinspace',[0x2009,0x202f],sp*.5),('zerowidthspace',[0x200b],0),('uni2028',[0x2028],0),('uni2029',[0x2029],0)): add(n,[],wd,cp)
    anc={}
    for n,(fn,un) in G.items():
        cs,W,l,r=fn(p);S=p.CS if iscap(n) else p.S*(.92 if n.split('.')[0] in TN else 1)
        L=sb(l,S,n);R=sb(r,S,n);add(n,sh(cs,L),L+W+R,un)
        cx=L+W/2
        if n in('a','d','q','g','b','p') : cx=L+W/2+(-6 if n in 'adqg' else 6)
        if n=='j' or n=='dotlessj': cx=L+W-p.V/2
        if n=='r': cx=L+W*.5
        if n=='L': cx=L+W*.40
        if n=='l': cx=L+W/2
        if n=='J': cx=L+W-p.CV/2-20
        anc[n]=(cx,L,W)
        if n in TN or n=='zero.slash':
            tw=676;add(n+'.tnum',sh(cs,(tw-W)/2-(I(p,20,16,0) if n=='one' else 0)),tw,[])
    MK=mk_marks(p)
    for n,cs in MK.items(): 
        gl=add(n,cs,0,[UC[n]])
    for n,(cp,m) in SPACING.items():
        cs=MK[m];xs=[q[0] for c in cs for q in c.flat(6)];a,b=min(xs),max(xs);S=p.S*.6;add(n,sh(cs,S-a),b-a+2*S,[cp])
    # anchors
    X=p.X
    LET=[n for n in G if n=='uni25CC' or n.split('.')[0] in set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')|{'dotlessi','dotlessj','AE','ae','Oslash','oslash','OE','oe'} and n!='germandbls']
    def A(gl,n,x,y): gl.appendAnchor({'name':n,'x':round(x+(y-256)*sh_),'y':y})
    for n in LET:
        b=n.split('.')[0];cx,L,W=anc[n];gl=f[n]
        top=C if iscap(b) else ASC if b in 'bdfhkl' and len(b)==1 else X
        A(gl,'top',cx,round(top));A(gl,'bottom',cx,0)
    for n in MK: A(f[n],'_bottom' if n in('commaaccentcomb','cedillacomb','ogonekcomb') else '_top',0,0 if n in('commaaccentcomb','cedillacomb','ogonekcomb') else round(X))
    def comp(name,cp,base,mark):
        b=base.split('.')[0];cx,L,W=anc[base];adv=out[base][1];gl=f.newGlyph(name);gl.width=round(adv);gl.unicodes=[cp] if cp else [];gl.lib['public.truetype.overlap']=True
        low=mark in('commaaccentcomb','cedillacomb','ogonekcomb');pen=gl.getPen();dy=0;x=cx
        if mark=='caroncomb' and b in('d','l','t','L'):
            gl.width=round(adv+I(p,70,64,60) if b!='L' else adv);pen.addComponent(base,(1,0,0,1,0,0))
            xx=L+W+I(p,56,44,26) if b!='L' else L+p.CV+I(p,110,100,60)
            if b=='t': xx-=I(p,60,62,60)
            h=bh(p);k=blade(p,0,0,h);top=ASC if b!='L' else C
            q=k.norm().rev();pts=[q.start]+[s[1] for s in q.segs[:-1]]
            pen.moveTo(*[tuple(round(v) for v in sk((pts[0][0]+xx,pts[0][1]+top)))])
            for z in pts[1:]: pen.lineTo(tuple(round(v) for v in sk((z[0]+xx,z[1]+top))))
            pen.closePath();A(gl,'top',cx,round(C if iscap(b) else ASC));A(gl,'bottom',cx,0);out[name]=(out[base][0]+sh([k],xx,top),gl.width);return
        if low:
            if mark=='ogonekcomb': x=L+W-(p.CV if iscap(b) else p.V)*.5-I(p,24,30,40) if b in 'aAuUiIdK' else L+W*.72 if b in 'eE' else cx
            if b=='g' : # comma turned above
                pass
        else: dy=(C-X-I(p,4,8,18)) if iscap(b) else (ASC-X-10) if b in('l','h','b','d','k') else 0
        if mark=='commaaccentcomb' and b=='g':
            m='commaturned';dy=0
            if m not in f:
                h=bh(p);k=[c.map(lambda q:(-q[0],-q[1])) for c in MK['commaaccentcomb']];ym=min(q[1] for c in k for q in c.pts());add(m,sh(k,0,X+I(p,80,76,66)-ym),0,[0x312])
            mark=m
        pen.addComponent(base,(1,0,0,1,0,0));pen.addComponent(mark,(1,0,0,1,round(x+dy*sh_),round(dy)))
        src=MK.get(mark) or out[mark][0]
        ov=mark=='commaturned' or not low;tp=C if iscap(b) else ASC if b in 'bdfhkl' and len(b)==1 else X
        A(gl,'top',cx,round(tp+(I(p,190,195,205) if ov else 0)));A(gl,'bottom',cx,round(DESC if not ov else 0))
        out[name]=(out[base][0]+sh(src,x,dy),adv)
    for n,(cp,base,mark,b) in COMP.items():
        comp(n,cp,base,mark)
        if base=='a': comp(n+'.ss02',None,'a.ss02',mark)
        if base=='y': comp(n+'.ss03',None,'y.ss03',mark)
        if base=='I': comp(n+'.ss01',None,'I.ss01',mark)
        if base=='l' and mark!='caroncomb': comp(n+'.ss01',None,'l.ss01',mark)
    return f,out,p
# ---- kerning from measured shapes
YS=np.arange(-200,770,15)
def prof(cs):
    lo=np.full(len(YS),np.inf);hi=np.full(len(YS),-np.inf)
    for c in cs:
        if c.hole: continue
        F=c.flat(10)
        for i in range(len(F)):
            (x0,y0),(x1,y1)=F[i-1],F[i]
            if y0==y1: continue
            m=(YS>=min(y0,y1))&(YS<=max(y0,y1));x=x0+(YS[m]-y0)/(y1-y0)*(x1-x0)
            lo[m]=np.minimum(lo[m],x);hi[m]=np.maximum(hi[m],x)
    return lo,hi
LOWER=list('abcdefghijklmnopqrstuvwxyz')+['a.ss02','y.ss03','l.ss01','ae','oe','oslash','germandbls']
UPPER=[chr(c) for c in range(65,91)]+['AE','OE','Oslash','Thorn','Eth','Lslash','I.ss01']
FIGS=['zero','one','two','three','four','five','six','seven','eight','nine']
PUN=['period','comma','hyphen','endash','quoteright','quotedblright','quoteleft','quotedblleft','quotesingle','quotedbl','slash','colon','semicolon','parenleft','parenright','question','exclam','asterisk','guilsinglright','guilsinglleft']
ALIAS={'quotedblright':'quoteright','quotedblleft':'quoteleft','quotedbl':'quotesingle','endash':'hyphen','emdash':'hyphen','semicolon':'colon','ellipsis':'period','guillemotright':'guilsinglright','guillemotleft':'guilsinglleft'}
def groups():
    fam={}
    for n,(cp,base,mark,b) in COMP.items():
        if mark=='caroncomb' and base in('d','l','t'): continue
        if base in('dotlessi','dotlessj','i','j'): continue
        fam.setdefault(base,[]).append(n)
        for a,s in(('a','.ss02'),('y','.ss03'),('I','.ss01'),('l','.ss01')):
            if base==a and not(base=='l' and mark=='caroncomb'): fam.setdefault(base+s,[]).append(n+s)
    for a,b in ALIAS.items(): fam.setdefault(b,[]).append(a)
    return fam
def kern(out,p,fam):
    KEY=[n for n in LOWER+UPPER+FIGS+PUN if n not in ALIAS]
    P={n:prof(out[n][0]) for n in KEY};A={n:out[n][1] for n in KEY};S=p.S
    lowset=set(LOWER);cap=S*2+I(p,150,140,120)
    zl=(YS>=0)&(YS<=p.X);zc=(YS>=0)&(YS<=C);R={}
    def gapv(a,b): return (A[a]-P[a][1])+P[b][0]
    def m(a,b,z): return np.minimum(gapv(a,b)[z],cap).mean()
    tl=np.mean([m(a,b,zl) for a,b in(('n','n'),('o','o'),('n','o'),('o','n'))]);tc=np.mean([m(a,b,zc) for a,b in(('H','H'),('O','O'),('H','O'),('O','H'))])
    for a in KEY:
        for b in KEY:
            la,lb=a in lowset,b in lowset;pa,pb=a in PUN,b in PUN
            if pa and pb and not {a,b}&{'quoteright','period','comma'}: continue
            if a in FIGS and b in FIGS: continue
            if (a in FIGS and b in PUN) or (b in FIGS and a in PUN): continue
            if b in('period','comma','colon') and a not in('r','v','w','y','f','T','V','W','Y','P','F','quoteright'): continue
            if a in('period','comma','colon') and b not in('T','V','W','Y','v','w','y','quoteright'): continue
            g=gapv(a,b)
            if pa or pb:
                q=a if pa else b;yy=np.isfinite(P[q][0]);z=yy&(YS>=0) if q not in('period','comma','slash','parenleft','parenright') else (YS>=0)&(YS<=(p.X if (la or lb) else C));t=tl
                if q in('hyphen','colon','period','comma','slash') : t=tl*1.0
                if q in('quoteright','quoteleft','quotesingle','asterisk'): z=(YS>=C-210)&(YS<=C)
                if not z.any(): continue
            elif la or lb: z=zl;t=tl
            else: z=zc;t=tc
            d=t-np.minimum(g[z],cap).mean();k=d*(.62 if d<0 else .35)
            if la and lb: k*=.80
            # keep a floor between the closest neighbouring points
            ra=P[a][1];lbp=P[b][0];mn=np.inf
            for s in range(-3,4):
                r2=np.roll(ra,s);v=(A[a]-r2)+lbp;v=v[np.isfinite(v)]
                if len(v): mn=min(mn,v.min())
            floor=S*(.62 if not(pa or pb) else .75)
            if k<0: k=max(k,min(0,floor-mn))
            if {a,b}&{'quoteright','quoteleft','quotesingle','asterisk','question'} and mn+k<S*(.62 if a in PUN and b in PUN else 1.1): k=S*(.62 if a in PUN and b in PUN else 1.1)-mn
            if b in('quoteright','quotesingle','asterisk','question') and a not in('A','L','Lslash'): k=max(k,I(p,10,10,6) if a in('t','f','r') else 0)
            k=max(k,-I(p,125,125,125))
            R[a,b]=int(round(k/2)*2)
    return R
FEA=None
def fea(names):
    n=set(names);T=[x for x in n if x.endswith('.tnum')]
    sub=lambda suf,ex=():'\n'.join(f'  sub {x[:-len(suf)]} by {x};' for x in sorted(n) if x.endswith(suf) and x[:-len(suf)] in n)
    L=['languagesystem DFLT dflt;','languagesystem latn dflt;','languagesystem latn ROM;','languagesystem latn MOL;','languagesystem latn TRK;','languagesystem grek dflt;']
    L.append('feature locl {\n script latn; language ROM; sub [uni0162 uni0163 uni015E uni015F] by [uni021A uni021B uni0218 uni0219];\n language MOL; sub [uni0162 uni0163 uni015E uni015F] by [uni021A uni021B uni0218 uni0219];\n} locl;')
    L.append("lookup iog { sub uni012F by dotlessi ogonekcomb; } iog;\nfeature ccmp {\n lookup dotless { sub i' @TOP by dotlessi; sub j' @TOP by dotlessj; sub i' ogonekcomb @TOP by dotlessi; } dotless;\n lookup iogc { sub uni012F' lookup iog @TOP; } iogc;\n} ccmp;")
    L.insert(0,'@TOP=[gravecomb acutecomb circumflexcomb tildecomb macroncomb brevecomb dotaccentcomb dieresiscomb ringcomb hungarumlautcomb caroncomb commaturned];')
    f9='zero one two three four five six seven eight nine'.split()
    sup=lambda s:' '.join(x+s for x in f9)
    L.append(f"@FIG=[{' '.join(f9)}];\n@NUM=[{sup('.numr')}];\n@DEN=[{sup('.dnom')}];")
    L.append("feature sups { sub @FIG by [%s]; } sups;"%sup('.sups'));L.append("feature subs { sub @FIG by [%s]; } subs;"%sup('.subs'));L.append("feature sinf { sub @FIG by [%s]; } sinf;"%sup('.subs'))
    L.append("feature numr { sub @FIG by @NUM; } numr;\nfeature dnom { sub @FIG by @DEN; } dnom;")
    L.append("feature frac {\n lookup F1 { sub @FIG by @NUM; } F1;\n lookup F2 { sub slash by fraction; } F2;\n lookup F3 { sub [fraction @DEN] @NUM' by @DEN; } F3;\n} frac;")
    L.append('feature case {\n'+sub('.case')+'\n} case;')
    ss1='\n'.join(f'  sub {x[:-5]} by {x};' for x in sorted(n) if x.endswith('.ss01') and x[:-5] in n)+'\n  sub zero by zero.slash;'
    L.append('feature ss01 {\n featureNames { name "Clinical: unmistakable I, l and 0"; };\n'+ss1+'\n} ss01;')
    L.append('feature ss02 {\n featureNames { name "Two-storey a"; };\n'+sub('.ss02')+'\n} ss02;')
    L.append('feature ss03 {\n featureNames { name "Grapnel y"; };\n'+sub('.ss03')+'\n} ss03;')
    L.append('feature zero { sub zero by zero.slash; sub zero.tnum by zero.slash.tnum; } zero;')
    L.append('feature tnum {\n'+'\n'.join(f'  sub {x[:-5]} by {x};' for x in sorted(T))+'\n} tnum;')
    L.append('feature dlig {\n sub hyphen greater by arrowright; sub less hyphen by arrowleft;\n sub parenleft h e l m parenright by iconHelm;\n sub parenleft s k u l l parenright by iconSkull;\n sub parenleft a h o y parenright by iconSkull;\n sub parenleft n e u r o n parenright by iconNeuron;\n'+'\n'.join(f' sub parenleft {" ".join(w)} parenright by {n_};' for n_,w,_,_ in ICON)+'\n} dlig;')
    return '\n'.join(L)
def family(ital):
    fam=groups();ms=[make(w,ital) for w in MASTERS];ks=[kern(o,p,fam) for f,o,p in ms]
    keep=[k for k in ks[0] if max(abs(x[k]) for x in ks)>=8]
    order=['.notdef','space']+[n for n in ms[0][0].keys() if n not in('.notdef','space')]
    ds=DesignSpaceDocument();ax=AxisDescriptor();ax.tag='wght';ax.name='Weight';ax.minimum,ax.default,ax.maximum=100,400,800;ds.addAxis(ax)
    F=fea(ms[0][0].keys());suf='-Italic' if ital else ''
    P=json.load(open(os.path.join(HERE,'..','project.json')));maj,mi=P['version'].split('.')
    for (f,o,p),K,w in zip(ms,ks,MASTERS):
        i=f.info;mn={100:'Thin',400:'Regular',800:'ExtraBold'}[w];st=(mn+' Italic').replace('Regular Italic','Italic') if ital else mn
        i.familyName='Parleytum';i.styleName=st;i.unitsPerEm=1000;i.ascender=ASC;i.descender=DESC;i.xHeight=round(p.X);i.capHeight=C
        i.versionMajor,i.versionMinor=int(maj),int(mi);i.italicAngle=-RAKE if ital else 0
        i.openTypeHheaAscender=i.openTypeOS2TypoAscender=960;i.openTypeHheaDescender=i.openTypeOS2TypoDescender=-250;i.openTypeHheaLineGap=i.openTypeOS2TypoLineGap=0
        i.openTypeOS2WinAscent=P['winAscent'];i.openTypeOS2WinDescent=P['winDescent']
        i.openTypeOS2Selection=[7,8];i.openTypeOS2Type=[];i.openTypeOS2VendorID='NONE';i.openTypeOS2WeightClass=w
        i.postscriptUnderlinePosition=-120;i.postscriptUnderlineThickness=60
        i.openTypeNameDesigner=P['designer'];i.openTypeNameManufacturer=P['manufacturer'];i.openTypeNameManufacturerURL=P['manufacturer_url'];i.openTypeNameDesignerURL=P['manufacturer_url']
        i.openTypeNameLicense='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org';i.openTypeNameLicenseURL='https://openfontlicense.org'
        i.copyright=f"Copyright {P['year']} The Parleytum Project Authors ({P['repo_url']})"
        if ital: i.openTypeHheaCaretSlopeRise,i.openTypeHheaCaretSlopeRun=1000,176;
        f.features.text=F;f.lib['public.glyphOrder']=order
        f.lib['public.openTypeCategories']={**{g.name:'base' for g in f if any(a.name in('top','bottom') for a in g.anchors)},**{n:'mark' for n in list(UC)+['commaturned'] if n in f}}
        f.lib['com.github.googlei18n.ufo2ft.filters']=[]
        used1={a for a,b in keep};used2={b for a,b in keep}
        for n in used1: f.groups['public.kern1.'+n]=[n]+[x for x in fam.get(n,[]) if x in f]
        for n in used2: f.groups['public.kern2.'+n]=[n]+[x for x in fam.get(n,[]) if x in f]
        for a,b in keep:
            if K[a,b] or True: f.kerning['public.kern1.'+a,'public.kern2.'+b]=K[a,b]
        fn=f"Parleytum-{st.replace(' ','')}.ufo";path=os.path.join(HERE,'..',fn);shutil.rmtree(path,ignore_errors=True);f.save(path)
        s=SourceDescriptor();s.path=path;s.filename=fn;s.location={'Weight':w};s.name=f'm{w}';s.familyName='Parleytum';s.styleName=st
        if w==400: s.copyInfo=s.copyFeatures=s.copyGroups=s.copyLib=True
        ds.addSource(s)
    for n,w in WEIGHTS:
        st=(n+(' Italic' if ital else '')).replace('Regular Italic','Italic');d=InstanceDescriptor();d.familyName='Parleytum';d.styleName=st;d.location={'Weight':w};d.name='Parleytum '+st;d.filename=f"instance_ufos/Parleytum-{st.replace(' ','')}.ufo"
        rib=st in('Regular','Italic','Bold','Bold Italic');d.styleMapFamilyName='Parleytum' if rib else 'Parleytum '+n;d.styleMapStyleName=st.lower() if rib else 'italic' if ital else 'regular';d.postScriptFontName='Parleytum-'+st.replace(' ','')
        ds.addInstance(d)
    ds.write(os.path.join(HERE,'..',f'Parleytum{suf}.designspace'));return len(keep),len(order)
HERE=os.path.dirname(os.path.abspath(__file__))
if __name__=='__main__':
    for ital in(False,True): print('kern pairs, glyphs',family(ital))
