#!/usr/bin/env python3
"""Pen and ink: hand-drawn cybersigilism. Wobbling nib lines, filigree cross, jewels, sigils, old letters nobody can read.
Usage: `from swag import *; from ink import *; from board import Piece`. Run `python3 ink.py sheet.png` for a sheet of these elements.
A drawing is (ink, cover): cover is the area where it hides what is behind. Page turns drawings into layers of a Piece."""
import math,sys
import numpy as np,cv2
from collage import *
from collage import blur,color
from swag import _smooth
W,H,K=1440,1800,2;R=math.pi/180
def _curve(pts,step):
    P=np.array(pts,'f8');L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return P,L,np.linspace(0,L[-1],max(6,int(L[-1]/step)))
def two(a):
    """Draw one side, mirror it around the middle of the canvas."""
    return tuple(two(q) for q in a) if isinstance(a,tuple) else np.maximum(a,a[:,::-1])
class Pen:
    """Every stroke wobbles, swells and dies like a nib. w,h = canvas; drawn at double size. Points are canvas px."""
    def __init__(s,seed=1,w=W,h=H,weight=.6):s.w,s.h,s.f=w,h,weight;s.a=np.zeros((h*K,w*K),'u1');s.c=np.zeros((h*K,w*K),'u1');s.r=np.random.default_rng(seed)
    def _poly(s,P,v):q=[(np.asarray(P,'f8')*K*16).round().astype('i4')];cv2.fillPoly(s.a,q,v,cv2.LINE_AA,4);cv2.fillPoly(s.c,q,255,cv2.LINE_AA,4)
    def _dot(s,x,y,r):cv2.circle(s.a,(int(x*K*16),int(y*K*16)),int(r*K*16),255,-1,cv2.LINE_AA,4)
    def line(s,pts,w=3,taper=(.1,.4),wobble=.5,smooth=True):
        """taper = share of the line that thins at each end; (0,.85) makes a thorn."""
        P=np.array(pts,'f8')
        if smooth and len(P)>2:P=np.array(_smooth([tuple(p) for p in P],12,False)+[tuple(P[-1])])
        P,L,q=_curve(P,4)
        if L[-1]<2:return s
        n=len(q);P=np.c_[np.interp(q,L,P[:,0]),np.interp(q,L,P[:,1])];T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-6;N=np.c_[-T[:,1],T[:,0]];u=np.linspace(0,1,n);k=max(3,n//7)
        P=P+N*np.interp(u,np.linspace(0,1,k),s.r.normal(0,wobble,k))[:,None];e=np.ones(n)
        if taper[0]:e*=np.clip(u/taper[0],0,1)**.7
        if taper[1]:e*=np.clip((1-u)/taper[1],0,1)**.7
        k=max(3,n//9);z=max(1.15,w*s.f)/2*(.35+.65*e)*np.interp(u,np.linspace(0,1,k),s.r.uniform(.7,1.25,k));z=np.where(e<.02,.15,z)[:,None];s._poly(np.r_[P+N*z,(P-N*z)[::-1]],255);return s
    def shape(s,pts,w=3,smooth=True):
        """Closed outline, empty inside, that hides what is behind it."""
        P=[tuple(p) for p in(_smooth([tuple(p) for p in pts],10,True) if smooth else pts)];s._poly(P,0);s.line(P+P[:2],w,(0,0),.5,False);n=len(P);i,l=int(s.r.integers(n)),int(n*s.r.uniform(.25,.5));return s.line([np.array(P[(i+j)%n])+s.r.normal(0,1.2,2) for j in range(0,l,3)],w*.6,(.2,.2),1.6)
    def dots(s,pts,gap=9,r=2.):
        """Beaded chain."""
        P,L,_=_curve(_smooth(pts,30,False),9)
        for q in np.arange(0,L[-1],gap):s._dot(np.interp(q,L,P[:,0]),np.interp(q,L,P[:,1]),r*s.r.uniform(.7,1.15))
        return s
    def scroll(s,p,angle,size,side=1,w=4,depth=2):
        """Acanthus curl: a stem that rolls up, with leaves off its back and a smaller curl inside."""
        n=60;t=np.linspace(0,1,n);th=angle*R+side*(t**1.5)*7.6;st=size*3.0/n*(1-t*.80);P=np.c_[p[0]+np.cumsum(np.cos(th)*st),p[1]+np.cumsum(np.sin(th)*st)];s.line(P[::3],w,(.05,.25),.4)
        s.line((P-np.c_[-np.sin(th),np.cos(th)]*side*(w*1.5)*(1-t[:,None]))[4:40:4],w*.45,(.3,.4),.3);s._dot(P[-1,0],P[-1,1],w*.9)
        for i in(12,22,31):a=th[i]-side*62*R;b=a+side*38*R;l=size*(.34-.006*i);q=P[i];s.line([q,q+l*.6*np.array([math.cos(a),math.sin(a)]),q+l*np.array([math.cos(b),math.sin(b)])],w*.75,(0,.6),.3)
        return s.scroll(P[16],th[16]/R-side*70,size*.52,-side,w*.75,depth-1) if depth else s
    def gem(s,x,y,a,b,rays=22,l=60):
        """Oval cut stone that shines."""
        for k in range(rays):t=2*math.pi*k/rays;c,d=math.cos(t),math.sin(t);m=l*(1 if k%2 else .45)*(1.5 if k%(rays//2)==0 else 1);s.line([(x+c*(a+5),y+d*(b+5)),(x+c*(a+m),y+d*(b+m))],2.4,(0,.8),.2,False)
        E=[(x+a*math.cos(t),y+b*math.sin(t)) for t in np.linspace(0,2*math.pi,26,endpoint=False)];I=[(x+(p-x)*.82,y+(q-y)*.82) for p,q in E];s.shape(E,3.4);s.line(I+I[:1],1.4,(0,0),.2)
        s._poly([(x-a*.42,y-b*.5),(x+a*.05,y-b*.66),(x-a*.1,y+b*.1),(x-a*.5,y+b*.05)],255);s._poly([(x+a*.2,y+b*.2),(x+a*.55,y-b*.05),(x+a*.35,y+b*.5)],255)
        for t in np.linspace(.3,2.6,9):s.line([(x+a*.8*math.cos(t),y+b*.8*math.sin(t)),(x+a*.52*math.cos(t),y+b*.52*math.sin(t))],1.4,(0,.7),.2,False)
        return s
    def vine(s,pts,size=70,step=62,w=4):
        """Stem that throws curls to both sides."""
        P,L,_=_curve(_smooth(pts,40,False),9);s.line(P[::8],w,(.1,.3),.5);k=0
        for q in np.arange(step*.4,L[-1]*.97,step):
            i=min(int(np.searchsorted(L,q)),len(P)-2);t=math.atan2(P[i+1,1]-P[i,1],P[i+1,0]-P[i,0])/R;d=1 if k%2 else -1;z=size*(1-.45*q/L[-1])*s.r.uniform(.75,1.15);s.scroll(P[i],t+d*34,z,d,w*.72,1);k+=1
            if s.r.random()<.55:o=(t-d*70)*R;l=z*s.r.uniform(.5,1.);s.line([P[i],P[i]+l*.6*np.array([math.cos(o),math.sin(o)]),P[i]+l*np.array([math.cos(o+d*.5),math.sin(o+d*.5)])],w*.8,(0,.85),.3)
        return s
    def art(s,mirror=False):o=(s.a,s.c);return two(o) if mirror else o
# ---------- ready drawings, all as (ink, cover) ----------
def rood(cx=720,cy=1390,top=560,bottom=400,arm=470,seed=51):
    """Filigree cross: hatched beams, a stone at the heart, vines in the corners."""
    m=W//2;d=Pen(seed);S=lambda x,y:(m+x,cy+y)
    for a,b,l in((0,-1,top),(1,0,arm),(0,1,bottom)):
        n=np.array([-b,a]);u=np.array([a,b]);q=lambda t,o:tuple(np.array(S(0,0))+u*t+n*o);d.shape([q(20,-15),q(l*.80,-11),q(l*.84,-26),q(l*.88,-9),q(l,0),q(l*.88,9),q(l*.84,26),q(l*.80,11),q(20,15)],3.2,False);d.line([q(24,0),q(l*.97,0)],2,(0,.3),.3,False)
        for t in np.arange(30,l*.8,8):d.line([q(t,14*(1-t/l*.3)),q(t+7,3+d.r.uniform(0,5))],1.6,(0,.6),.2,False)
        for t in(.34,.60):d.line([q(l*t,0),q(l*t+6,60),q(l*t+30,104)],4.4,(0,.85),.3)
    d.vine([S(24,-60),S(120,-150),S(250,-190),S(330,-90)],86);d.vine([S(24,70),S(130,170),S(240,300),S(150,430)],90,66);d.vine([S(20,-260),S(110,-360),S(90,-500)],62,60)
    for t,l in((-120,360),(-330,250),(130,430)):d.line([S(0,t),S(l,t+4)],2.4,(0,.8),.4)
    d.dots([S(200,-4),S(260,60),S(330,-4)]);g=Pen(seed+1);g.gem(m,cy,34,44,30,70);(a,c),(b,e)=d.art(True),g.art();o=(np.maximum(np.where(e>127,0,a),b).astype('u1'),np.maximum(c,e));return tuple(np.roll(q,(cx-m)*K,1) for q in o) if cx!=m else o
def jewels(seed=11):
    """Both top corners: curls, stones, hanging chains."""
    d=Pen(seed);x,y=W-64,64;d.scroll((x-20,y+6),172,120,-1,5,2);d.scroll((x-150,y+4),184,92,1,4,2);d.scroll((x-4,y+30),100,74,1,4,1);d.line([(x+20,y-8),(x-190,y-10),(x-400,y+2)],3.4,(0,.8),.4);d.line([(x+8,y-20),(x+10,y+240),(x,y+520)],3.4,(0,.8),.4);d.gem(x-12,y+14,20,28,18,38)
    for a,b,l in((x-96,y+20,120),(x-160,y+16,84),(x-226,y+10,150),(x-290,y+4,70)):d.dots([(a,b),(a+1,b+l/2),(a,b+l)],8,1.8);d.line([(a,b+l),(a-6,b+l+15),(a,b+l+28),(a+6,b+l+15),(a,b+l)],2.6,(0,0),.1,False)
    d.dots([(x-20,y+60),(x-60,y+170),(x-10,y+290)]);d.dots([(x-330,y+4),(x-250,y+84),(x-120,y+40)]);return d.art(True)
def wings(cx=720,cy=800,s=1.36,w=21,thick=False):
    """Great mirrored sigil whose claws fuse where they cross. Comes as a contour; thick=True fills it."""
    S=[]
    def claw(p,ang,L,curl,w,hooks=(),start=.45,pw=1.7,swell=.22):
        n=70;u=np.linspace(0,1,n);th=(ang+curl*u**pw)*R;st=L/(n-1);P=np.c_[p[0]+np.r_[0,np.cumsum(np.cos(th[:-1])*st)],p[1]+np.r_[0,np.cumsum(np.sin(th[:-1])*st)]];z=(w*np.interp(u,[0,swell,.55,1],[start,1,.55,0]))[:,None];N=np.c_[-np.sin(th),np.cos(th)];S.append(np.r_[P+N*z,(P-N*z)[::-1]])
        for t,d,l,c in hooks:i=int(t*(n-1));claw(P[i]-np.array([np.cos(th[i]),np.sin(th[i])])*w*.6,th[i]/R+d*24,l,d*c,z[i,0]*.72+1.2,(),.8,1.5,.1)
        return lambda t:P[int(t*(n-1))]
    def link(a,b,bow,w):
        a,b=np.array(a,'f8'),np.array(b,'f8');v=b-a;c=(a+b)/2+np.array([-v[1],v[0]])*bow;u=np.linspace(0,1,30)[:,None];P=(1-u)**2*a+2*u*(1-u)*c+u**2*b;T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-6;N=np.c_[-T[:,1],T[:,0]]*w*(1.5-np.sin(np.pi*u));S.append(np.r_[P+N,(P-N)[::-1]])
    F=[claw((cx+58*s+i*5*s,cy-70*s+i*24*s),a,l*s,c,w*(1-.05*i),((.34,-1,l*.22*s,70),(.50,1,l*.24*s,80),(.68,-1,l*.15*s,60)),.9,1.35) for i,(a,l,c) in enumerate([(-86,690,46),(-68,720,54),(-50,690,62),(-31,620,70),(-12,520,78),(8,420,86),(30,330,92)])]
    for i in range(6):
        for t,b in((.16,.22),(.36,-.18),(.56,.16)):link(F[i](t),F[i+1](t*.94),b,5.5)
    claw((cx+40*s,cy+60*s),70,330*s,-74,w*.8,((.4,1,90*s,70),(.6,-1,70*s,70)),.9);claw((cx+20*s,cy-110*s),-62,200*s,-60,w*.6,(),.9);link((cx-4,cy-60*s),(cx+90*s,cy+40*s),.2,8);link((cx-4,cy+70*s),(cx+80*s,cy-70*s),.2,7)
    a=np.zeros((H*K,W*K),'u1')
    for P in S:
        for q in(P,np.c_[2*cx-P[:,0],P[:,1]]):cv2.fillPoly(a,[(q*K*16).round().astype('i4')],255,cv2.LINE_AA,4)
    a=a.astype('f4')/255;a=np.maximum(a,np.clip((blur(a,17*K/2)-.46)*8+.5,0,1));return a if thick else contour(a)
def contour(m,k=7):
    """Only the outline of a mask, k px thick at the mask's own size."""
    return (cv2.morphologyEx((m>.5).astype('u1'),cv2.MORPH_GRADIENT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))*255).astype('u1')
# ---------- writing: texture, not a title ----------
LATIN=['nox est perpetua una dormienda','odi et amo quare id faciam','fortasse requiris nescio','sed fieri sentio et excrucior','soles occidere et redire possunt','nobis cum semel occidit brevis lux','vivamus atque amemus','rumoresque senum severiorum','omnes unius aestimemus assis']  # Catullus 5 and 85
def letter(size=32,n=9,width=460,lines=LATIN,start=0,seed=1):
    """Block of an old letter: slanted hand, lines that drift, ink that runs out."""
    r=np.random.default_rng(seed);h=int(size*1.08);M=np.zeros((h*n+size*2,width+260),'f4')
    for i in range(n):
        m=text(lines[(i+start)%len(lines)],'script',size,margin=4);b,k=m.shape;k=int(k*1.25);m=cv2.warpAffine(resize(m,k,b),np.float32([[1,-.28,.28*b],[r.normal(0,.012),1,0]]),(k+int(.28*b)+4,b+8));y=i*h;x=int(max(0,r.normal(6,12)+(r.random()<.25)*r.uniform(20,90)));q=m[:,:M.shape[1]-x];z=M[y:y+q.shape[0],x:x+q.shape[1]];np.maximum(z,q[:z.shape[0]],out=z)
    g=lambda s:(lambda q:q/q.std())(blur(r.standard_normal(M.shape).astype('f4'),s));M=M*np.clip(1.05+.42*g(7),0,1.15);return np.clip((M+.16*g(.9)*(M>.05)-.34)*3.2,0,1)
def spikes(word,cx=720,y=1716,size=34,w=3.2,seed=5):
    """Blackletter where every letter becomes the same row of thorns: a band-shirt word nobody can read. Few round letters read worst, and that is the point."""
    T={'i':1,'u':2,'n':2,'m':3,'o':2,'a':2,'v':2,'w':3,'h':2,'d':2,'p':2,'q':2,'b':2};X=size;g=X*.30
    def draw(x):
        d=Pen(seed);r=d.r;x0=x
        for ch in word.lower():
            if ch==' ':x+=g*1.1;continue
            k=T.get(ch,1)
            for j in range(k):
                up=.95*X if(ch in'lbtfhk' and j==0)or(ch=='d' and j==1) else(r.uniform(.5,1.3)*X if r.random()<.16 else 0);dn=.8*X if ch in'pqgy' and j==(0 if ch!='q' else 1) else(r.uniform(.5,1.5)*X if r.random()<.18 else 0)
                d.line([(x,y-up),(x+r.normal(0,1),y+X*.5),(x,y+X+dn)],w*2.6,(.10+.25*(up>0),.12+.3*(dn>0)),.4)
                for q in(y+X*.13,y+X*1.05):d.line([(x-g*.30,q),(x+g*.30,q-X*.18)],w*1.5,(.3,.3),.2,False)
                for l,q,e in((up,y-up*.75,y-up),(dn,y+X+dn*.6,y+X+dn)):
                    if l and r.random()<.7:c=r.choice([-1,1]);d.line([(x,q),(x+c*X*.23,e),(x+c*X*.58,e*.85+q*.15)],w*1.3,(0,.8),.3)
                if j<k-1:d.line([(x+g*.2,y-X*.02),(x+g*.8,y+X*.10)] if ch!='u' else [(x+g*.2,y+X*.9),(x+g*.8,y+X)],w*.8,(0,0),.1,False)
                x+=g
            if ch in'ecs':d.line([(x-g,y+X*.42),(x-g*.35,y+X*.30)],w*.9,(0,.5),.1,False)
            x+=g*.24
        d.line([(x0-X*1.9,y+X*.62),((x0+x)/2,y+X*.50),(x+X*1.9,y+X*.62)],w*1.1,(.45,.45),.5)
        for c,q in((-1,x0-g*.3),(1,x-g*.4)):d.line([(q,y+X*.3),(q+c*X*.9,y-X*.25),(q+c*X*1.9,y-X*.05)],w*2,(0,.85),.4);d.line([(q,y+X*.8),(q+c*X*.8,y+X*1.35),(q+c*X*1.5,y+X*1.05)],w*1.7,(0,.85),.4)
        return d,x-x0
    return draw(cx-draw(0)[1]/2)[0].a
# ---------- photo and masks into ink ----------
def silver(x,contrast=3.2,mid=.40):
    """Photo in silver black and white, sharp, to sit among drawings. Returns an image."""
    g=gray(develop(x,1.));g=np.clip(curve(g,contrast,mid)*.94+.02,0,1);g=np.clip(g+.35*(g-blur(g,2.2)),0,1);g=np.clip(g+blur(np.random.default_rng(3).standard_normal(g.shape).astype('f4'),.7)*.095*(.35+g*(1-g)*2),0,1);return (g[...,None]*np.array([1.,.995,.975])).astype('f4')
def etch(m,pitch=6.2,angle=32,edge=2.4):
    """Solid mask into an engraving: outline plus hatching that opens towards the light."""
    b=(m>.45).astype('u1');D=cv2.distanceTransform(b,cv2.DIST_L2,5);h=blur(np.sqrt(D),1.5);lit=np.clip(.46-(cv2.Sobel(h,5,1,0)*.6+cv2.Sobel(h,5,0,1)*.9)/8*1.5,0,1);yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]].astype('f4')
    t=.5+.5*np.sin(2*np.pi*(xx*math.sin(angle*R)+yy*math.cos(angle*R)+D*.35)/pitch);return np.maximum(np.clip((lit*1.05-t)*3+.5,0,1)*b,np.clip(edge+.6-D,0,1)*b).astype('f4')
def engrave(x,m,pitch=6.6,angle=-34,bend=28):
    """Photo into engraving: lines of light that thicken and bend with the volume. Returns a mask for light ink on dark paper."""
    g=gray(develop(x,1.));yy,xx=np.mgrid[0:g.shape[0],0:g.shape[1]].astype('f4');b=blur(g,9)*bend;f=lambda a,s,p:.5+.5*np.sin(2*np.pi*(xx*math.sin(a*R)+yy*math.cos(a*R)-s*b)/p);L=np.clip((g-.10)/.80,0,1)
    return (np.minimum(np.clip((L*1.12-f(angle,1,pitch))*3.2+.5,0,1),np.clip((L*1.75-f(angle+58,-.6,pitch*1.1))*3.2+.5,0,1))*m).astype('f4')
class Page:
    """Paper plus ink, writing into the layers of a Piece. Light or dark paper; the ink follows."""
    def __init__(s,piece,paper='#e9e6de',ink=None,seed=14):s.p=piece;s.c=color(paper).astype('f4');s.dark=s.c.mean()<.5;s.ink=color(ink or('#f2f1ec' if s.dark else '#0b0b0c'));s.seed=seed
    def paper(s,id='E1',title='Dirty paper',origin='code, dust and scratches, locked'):
        """Background with dust and scratches."""
        r=np.random.default_rng(s.seed);h,w=s.p.h,s.p.w;g=lambda q:(lambda n:n/n.std())(blur(r.standard_normal((h,w)).astype('f4'),q));k=np.clip((g(1.1 if s.dark else 1.5)-(2.75 if s.dark else 1.95)-.5*g(60))*2,0,1)*(.5 if s.dark else .85);d=Pen(s.seed+12,w,h)
        for _ in range(30):a=np.array([r.uniform(0,w),r.uniform(0,h)]);t=r.uniform(0,6.28);l=r.uniform(120,620);v=np.array([math.cos(t),math.sin(t)]);d.line([a,a+v*l*.5+r.normal(0,14,2),a+v*l],1.6 if s.dark else 2.4,(.3,.5),1.2)
        k=np.maximum(k,s._rough(d.a,1)*(.3 if s.dark else .55))[...,None];s.p.layer(id,title,(s.c*(1-k)+s.ink*k).astype('f4'),0,0,origin=origin,lock=True);return s
    def _rough(s,a,seed):
        """Bad photocopy: the edge of the ink eats and spits."""
        if a.dtype==np.uint8:a=a.astype('f4')/255
        if a.shape!=(s.p.h,s.p.w) and a.shape[0]==s.p.h*K:a=cv2.resize(a,(s.p.w,s.p.h),interpolation=cv2.INTER_AREA)
        n=blur(np.random.default_rng(seed).standard_normal(a.shape).astype('f4'),.8);return np.clip((a*1.25+n/n.std()*.34*np.clip(4*a*(1-a)+.12,0,1)-.5)*5+.5,0,1)
    def draw(s,id,title,art,x=0,y=0,ink=None,op=1.,cover=.9,rough=True,origin='code',angle=0,**k):
        """art = Pen.art(), a ready drawing or any mask. A full-canvas drawing is trimmed to what it uses, so the layer is easy to grab. k goes to Piece.layer."""
        a,c=art if isinstance(art,tuple) else(art,None);g=lambda q:cv2.resize(q,(s.p.w,s.p.h),interpolation=cv2.INTER_AREA) if q.shape[0]==s.p.h*K else q
        a=s._rough(a,s.seed+5) if rough else(g(a).astype('f4')/255 if a.dtype==np.uint8 else a.astype('f4'));a=a*op;c=np.zeros_like(a) if c is None else g(c).astype('f4')/255*cover;m=1-(1-a)*(1-c);u=np.where(m.max(1)>.01)[0];v=np.where(m.max(0)>.01)[0]
        if not len(u):return s
        z=(slice(max(u[0]-2,0),u[-1]+3),slice(max(v[0]-2,0),v[-1]+3));a,c,m=a[z],c[z],m[z];i=color(ink) if ink else s.ink;im=((s.c*(c*(1-a))[...,None]+i*a[...,None])/np.maximum(m,1e-3)[...,None]).astype('f4');s.p.layer(id,title,im,x+z[1].start,y+z[0].start,m.astype('f4'),origin=origin,angle=angle,**k);return s
    def letters(s,id,title,blocks,op=.75,lines=LATIN,origin='code, almost unreadable on purpose'):
        """blocks = [(x,y,size,lines)]: loose pieces of the same letter, all in one layer."""
        M=np.zeros((s.p.h,s.p.w),'f4')
        for i,(x,y,size,n) in enumerate(blocks):
            m=letter(size,n,lines=lines,start=i*3,seed=60+i);h,w=m.shape;a,b,c,e=max(x,0),max(y,0),min(x+w,s.p.w),min(y+h,s.p.h)
            if c>a and e>b:M[b:e,a:c]=np.maximum(M[b:e,a:c],m[b-y:e-y,a-x:c-x])
        return s.draw(id,title,M,op=op,rough=False,origin=origin)
def _sheet(out):
    from board import Piece
    p=Piece('ink',1440,1800,'#e9e6de');g=Page(p);g.paper();g.draw('E2','Sigil',wings(720,640,1.),ink='#d5121f');g.letters('E3','Letter',[(40,1080,30,8),(1000,1080,30,8)]);g.draw('E4','Cross',rood(720,1200,520,380,440));g.draw('E5','Jewels',jewels());g.draw('E6','Vine',Pen(4).vine([(80,420),(150,560),(90,720),(150,900)],80).vine([(1360,420),(1290,560),(1350,720),(1290,900)],80).art());z=np.pad(ornament('flower',300,320),6);g.draw('E7','Etched flower',etch(cv2.resize((blur(z,3)>.12).astype('f4'),None,fx=1.2,fy=1.2)),520,300);g.draw('E8','Thorn word',spikes('illuminum'));save(p.flat(),out)
if __name__=='__main__':_sheet(sys.argv[1] if len(sys.argv)>1 else 'ink-elements.png')
