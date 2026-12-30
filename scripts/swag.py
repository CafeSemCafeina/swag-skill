"""Everything in collage.py plus the internet-subculture kit: scene, webcore, cybersigil, bootleg covers, CRT walls.
Usage: `from swag import *`. Run `python3 swag.py --test` for a sheet of these elements. All drawings are original, with no logos."""
import sys,math
import numpy as np,cv2
from collage import *
from collage import _D,_paint,_solid,_bevel,RETRO,rng,noise,blur,color
from PIL import Image
AERO=dict(body='#dfeaf7',bar='#7fa9e6',title='#ffffff',light='#ffffff',shadow='#5b7fb8',ink='#1b3a6b')

# ---------- treatments ----------
def mosaic(x,m,block=46,f=1.):
    """Big pixels behind, sharp person in front. m = cutout mask."""
    p=pixelate(x,block);p=p*(1-.25*f)+gray(p)[...,None]*.25*f;return (p*(1-m[...,None])+x*m[...,None]).astype('f4')
def motion(x,length=40,angle=0):
    """Camera shake."""
    k=np.zeros((length,length),'f4');c=length//2;d=np.array([math.cos(math.radians(angle)),math.sin(math.radians(angle))])*c
    cv2.line(k,tuple(int(v) for v in c-d),tuple(int(v) for v in c+d),1);return cv2.filter2D(x,-1,k/k.sum(),borderType=cv2.BORDER_REPLICATE)
def flash(x,tint='#dfe4e2',length=26,angle=8,f=.6):
    """Flash in the dark with a shaky hand: a sharp layer over a smeared one, washed out."""
    y=x*(1-f)+motion(x,length,angle)*f;g=gray(y)[...,None];y=g*.72+y*.28;return (curve(y,4.5,.42)*color(tint)).clip(0,1).astype('f4')
def crunch(x,width=90,q=12,sat=1.15):
    """Saved, sent and saved again: tiny image, hard JPEG, big pixels."""
    H,W=x.shape[:2];s=resize(x,width,max(8,int(width*H/W)));g=gray(s)[...,None];s=(g+(s-g)*sat).clip(0,1)
    b=cv2.resize(s,None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST);ok,e=cv2.imencode('.jpg',(b[...,::-1]*255).astype('u1'),[1,q]);b=cv2.imdecode(e,1)[...,::-1].astype('f4')/255
    return cv2.resize(b,(W,H),interpolation=cv2.INTER_NEAREST)
def smear(x,at=.6,axis='x'):
    """Freeze one line of pixels and drag it to the edge. Works on photos and on masks."""
    y=x.copy();n=int((x.shape[1] if axis=='x' else x.shape[0])*at)
    if axis=='x':y[:,n:]=x[:,n:n+1]
    else:y[n:]=x[n:n+1]
    return y
def decay(w,h,colors=('#0d1410','#1f3a2a','#5a2218','#2fa07c'),scale=1.):
    """Rotting poster layers, to sit behind everything."""
    y=_solid(w,h,colors[0])
    for i,c in enumerate(colors[1:]):
        n=noise(h,w,[(260*scale,.7),(70*scale,.45),(14*scale,.3),(3,.22)]);m=np.clip((n-.18-.12*i)*3.2,0,1)*(.8-.12*i);y=y*(1-m[...,None])+color(c)*m[...,None]
    return (y*(1+.1*noise(h,w,[(2,.8)])[...,None])).clip(0,1).astype('f4')
def glow_edges(m,r=10):return np.clip(blur(m,r)*1.4,0,1)

# ---------- line and shape masks ----------
def _blade(d,p0,p1,p2,t):
    """Curved stroke, sharp at both ends."""
    u=np.linspace(0,1,40)[:,None];P=(1-u)**2*np.array(p0)+2*u*(1-u)*np.array(p1)+u**2*np.array(p2);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-6
    N=np.c_[-T[:,1],T[:,0]]*(np.sin(np.pi*u**.75)*t);d.poly([tuple(q) for q in np.r_[P+N,(P-N)[::-1]]])
def sigil(w=600,h=900,seed=1,density=1.,weight=1.):
    """Cybersigil: thorny symmetric linework, new for every seed."""
    r=np.random.default_rng(seed);d=_D(w,h);c=w/2;u=min(w,h)/100*weight;_blade(d,(c,0),(c,h*.5),(c,h),u*1.5)
    for y in np.sort(r.uniform(.1,.9,int(9*density))):
        e=1-abs(y-.42)*1.25;L=w*.48*max(.25,e)*r.uniform(.55,1);s=r.choice([-1,1]);a=r.uniform(.05,.2)*h*s;b=r.uniform(-.12,.12)*h
        for k in(-1,1):
            q=(c+k*L*.55,y*h+a);z=(c+k*L,y*h+b);_blade(d,(c,y*h),q,z,u*r.uniform(1,2.3));_blade(d,(c+k*L*.35,y*h+a*.55),(c+k*L*.75,y*h-a*.25),(c+k*L*.62,y*h-a*1.1),u*1.1)
            _blade(d,z,(c+k*L*.8,y*h+b-a*.5),(c+k*L*.5,y*h+b-a*.35),u*.8)
    m=d.m();return np.maximum(m,m[:,::-1])
def tribal(w=900,h=300,weight=1.):
    """Wide mirrored tribal."""
    d=_D(w,h);c,y=w/2,h*.5;u=h/22*weight
    for k in(-1,1):
        for x0,y0,x1,y1,x2,y2,t in((.0,.3,.12,-.45,.3,-.05,1.6),(.03,.42,.2,.35,.27,-.32,1.2),(.12,.1,.32,-.5,.46,-.02,1.5),(.2,.3,.36,.42,.5,.08,1.2),(.26,.02,.34,.28,.44,.4,.9),(.0,-.05,.06,-.4,.02,-.5,1.),(.3,-.1,.42,-.42,.4,-.5,.8)):
            _blade(d,(c+k*w*x0,y+h*y0),(c+k*w*x1,y+h*y1),(c+k*w*x2,y+h*y2),u*t)
    return d.m()
def cross(r=200,style='tribal'):
    """Ornate cross: tribal (blades) or gem (solid, good with chrome)."""
    w,h=int(1.5*r),int(2.1*r);d=_D(w,h);c,y=w/2,h*.36
    if style=='gem':
        for a,L in((0,.7),(180,.7),(270,.7),(90,1.32)):
            t=math.radians(a);f=lambda p,q:(c+r*(p*math.cos(t)-q*math.sin(t)),y+r*(p*math.sin(t)+q*math.cos(t)))
            d.poly([f(0,-.09),f(L*.62,-.1),f(L*.72,-.25),f(L*.86,-.13),f(L,0),f(L*.86,.13),f(L*.72,.25),f(L*.62,.1),f(0,.09)])
        d.circle(c,y,r*.19);return d.m()
    for a,L in((0,.7),(180,.7),(270,.7),(90,1.32)):
        t=math.radians(a);f=lambda p,q:(c+r*(p*math.cos(t)-q*math.sin(t)),y+r*(p*math.sin(t)+q*math.cos(t)));_blade(d,f(-.1,0),f(L*.5,0),f(L,0),r*.075)
        for k in(-1,1):_blade(d,f(.05,0),f(.3,k*.34),f(L*.8,k*.05),r*.04);_blade(d,f(L*.55,0),f(L*.7,k*.3),f(L*.98,k*.22),r*.045)
    return d.m()
def flourish(w=600,h=700,seed=3,flowers=3):
    """Gothic brush corner: tendrils from the lower left, spirals, thorny flowers. Flip it for the other corners."""
    r=np.random.default_rng(seed);d=_D(w,h);u=min(w,h)/100
    for k in range(6):
        a=math.radians(14+k*14.5+r.uniform(-5,5));L=min(w,h)*r.uniform(.55,1.);x,y=L*math.cos(a),h-L*math.sin(a);_blade(d,(-10,h+10),(x*r.uniform(.1,.9),h-(h-y)*r.uniform(.3,1.2)),(x,y),u*1.5)
        R=min(w,h)*r.uniform(.06,.12);s=r.choice([-1,1]);p=[(x+R*(1-t)*math.cos(a+s*t*11)-R*math.cos(a),y+R*(1-t)*math.sin(a+s*t*11)-R*math.sin(a)) for t in np.linspace(0,.92,80)];d.line(p,u*.9);d.circle(*p[-1],u*1.5)
        for j in range(4):t=r.uniform(.25,.9);b=a+r.choice([-1,1])*r.uniform(.5,1.2);q=(x*t,h-(h-y)*t);l=min(w,h)*r.uniform(.06,.13);_blade(d,q,(q[0]+l*.6*math.cos(b),q[1]-l*.2*math.sin(b)),(q[0]+l*math.cos(b),q[1]-l*math.sin(b)),u*1.3)
    for k in range(flowers):
        x,y,R=w*r.uniform(.15,.72),h*r.uniform(.34,.86),min(w,h)*r.uniform(.06,.1)
        for j in range(6):a=j*math.pi/3+k;_blade(d,(x,y),(x+R*.6*math.cos(a+.25),y+R*.6*math.sin(a+.25)),(x+R*1.25*math.cos(a),y+R*1.25*math.sin(a)),R*.2)
    return d.m()
def lace(w=120,h=1800,side='l'):
    """Vertical lace trim; side = where the scallops point."""
    d=_D(w,h);s=w*.62;d.rect(w*.42,0,w,h)
    for k in range(int(h/s)+2):d.circle(w*.44,k*s,s*.56)
    e=_D(w,h)
    for k in range(int(h/s)+2):
        y=k*s;e.circle(w*.36,y,s*.1);[e.circle(w*.44+s*.36*math.cos(a),y+s*.36*math.sin(a),s*.052) for a in np.linspace(math.pi*.55,math.pi*1.45,7)];e.poly([(w*.62,y-s*.14),(w*.7,y),(w*.62,y+s*.14),(w*.54,y)])
        for j in(-1,1):e.circle(w*.66,y+j*s*.32,s*.07)
        e.circle(w*.86,y,s*.08);e.circle(w*.86,y+s*.5,s*.05)
    m=np.clip(d.m()-e.m(),0,1);return m if side=='l' else m[:,::-1]
def splatter(w=600,h=600,n=90,drip=.5):
    """Ink splash."""
    a=np.zeros((h,w),'f4');cx,cy=w/2,h/2
    for _ in range(n):
        t=rng.uniform(0,2*math.pi);q=abs(rng.normal(0,.22))*min(w,h)*1.5;r=max(1,min(w,h)*.07*rng.power(.5)*max(.12,1-q/(min(w,h)*.55)));x,y=cx+q*math.cos(t),cy+q*math.sin(t)
        cv2.ellipse(a,(int(x),int(y)),(max(1,int(r*(1+q/min(w,h)*2))),max(1,int(r*.75))),math.degrees(t),0,360,1,-1,cv2.LINE_AA)
    for _ in range(int(14*drip)):x,y=int(rng.normal(cx,w*.12)),int(rng.normal(cy,h*.08));cv2.line(a,(x,y),(x,y+int(h*rng.uniform(.08,.3))),1,int(max(2,w*.008)),cv2.LINE_AA)
    return np.clip((blur(a,2.4)-.42)*7,0,1)
def crosshair(r=120,l=4,rings=2):
    R=int(r*1.35);d=_D(2*R,2*R)
    for k in range(rings):d.circle(R,R,r*(1-.36*k),l)
    for a in range(4):t=a*math.pi/2;d.line([(R+r*.3*math.cos(t),R+r*.3*math.sin(t)),(R+r*1.3*math.cos(t),R+r*1.3*math.sin(t))],l)
    return d.m()
def spike(r=150,points=11):
    """Thorny ball, made for chrome()."""
    R=int(r*1.1);d=_D(2*R,2*R);d.circle(R,R,r*.3)
    for k in range(points):
        a=2*math.pi*k/points;L=r*(1 if k%2==0 else .74)*rng.uniform(.9,1.05);w=.2;d.poly([(R+r*.27*math.cos(a-w*1.4),R+r*.27*math.sin(a-w*1.4)),(R+L*math.cos(a),R+L*math.sin(a)),(R+r*.27*math.cos(a+w*1.4),R+r*.27*math.sin(a+w*1.4))])
    return d.m()
def hazard(r=140):
    """Three-horned ring, made for chrome()."""
    R=int(r*1.15);d=_D(2*R,2*R);d.circle(R,R,r*.4,r*.1)
    for k in range(3):
        a=k*2*math.pi/3-math.pi/2;f=lambda p,b:(R+r*p*math.cos(a+b),R+r*p*math.sin(a+b))
        for s in(-1,1):_blade(d,f(.16,0),f(.62,s*1.05),f(1.05,s*.2),r*.1)
    return d.m()
def paw(r=60):
    d=_D(2*r,2*r);d.rect(r*.52,r*.95,r*1.48,r*1.72,r*.4)
    for x,y in((.32,.82),(.76,.42),(1.24,.42),(1.68,.82)):d.circle(r*x,r*y,r*.235)
    return d.m()
def chain(w=900,size=46):
    """Horizontal chain, made for chrome(). Rotate it in put()."""
    d=_D(w,size*1.6);y=size*.8;s=size*1.18;x=size
    k=0
    while x<w-size:
        if k%2:d.rect(x-size*.62,y-size*.13,x+size*.62,y+size*.13,size*.12)
        else:d.rect(x-size*.72,y-size*.42,x+size*.72,y+size*.42,size*.42,size*.2)
        x+=s*.78;k+=1
    return d.m()

# ---------- cards: return (image,mask) ----------
def smiley(r=140,mood='xd',c='#ffd91f',pixel=0,ink='#14110c'):
    """Original round face. mood: xd, star, dead, wow. pixel>0 = pixel size."""
    R=int(r*1.08);n=2*R;im=_solid(n,n,c);yy,xx=np.mgrid[0:n,0:n];im*=(1.06-.3*np.clip(np.hypot(xx-R*.7,yy-R*.65)/(1.5*R),0,1))[...,None].astype('f4')
    P=lambda f,k:(lambda d:(f(d),_paint(im,d.m(),k)))(_D(n,n));l=r*.085
    if mood=='wow':P(lambda d:d.rect(R-r*.2,R+r*.12,R+r*.2,R+r*.74,r*.2),ink);P(lambda d:d.rect(R-r*.1,R+r*.44,R+r*.1,R+r*.7,r*.1),'#e0496b')
    else:
        a=np.linspace(.12,math.pi-.12,40);mouth=[(R+r*.62*math.cos(t),R+r*.14+r*.56*math.sin(t)) for t in a];P(lambda d:d.poly(mouth),ink);m2=[(R+r*.36*math.cos(t),R+r*.62-r*.2*math.sin(t)) for t in np.linspace(0,math.pi,30)];P(lambda d:d.poly(m2),'#e0496b');P(lambda d:d.poly([(R+r*.2,R+r*.18),(R+r*.38,R+r*.18),(R+r*.29,R+r*.38)]),'#ffffff')
    for s in(-1,1):
        x,y=R+s*r*.38,R-r*.26
        if mood=='xd':P(lambda d:d.line([(x+s*r*.17,y-r*.17),(x-s*r*.15,y),(x+s*r*.17,y+r*.17)],l),ink)
        elif mood=='dead':P(lambda d:(d.line([(x-r*.15,y-r*.15),(x+r*.15,y+r*.15)],l),d.line([(x-r*.15,y+r*.15),(x+r*.15,y-r*.15)],l)),ink)
        elif mood=='star':q=star(r*.27);P2=_paint(im,q,ink,x-q.shape[1]/2,y-q.shape[0]/2)
        else:P(lambda d:d.circle(x,y,r*.24),ink);P(lambda d:d.circle(x,y,r*.19),'#ffffff');P(lambda d:d.circle(x,y,r*.06),ink)
    d=_D(n,n);d.circle(R,R,r,r*.07);_paint(im,d.m(),ink);d=_D(n,n);d.circle(R,R,r);m=d.m()
    if pixel:s=max(8,n//pixel);im=cv2.resize(resize(im,s,s),(n,n),interpolation=cv2.INTER_NEAREST);m=(cv2.resize(cv2.resize(m,(s,s),interpolation=cv2.INTER_AREA),(n,n),interpolation=cv2.INTER_NEAREST)>.5).astype('f4')
    return im,m
def cd(r=200,tag='',ink='#17171c',sat=.5):
    """Burned disc with a marker note."""
    n=2*r;yy,xx=np.mgrid[0:n,0:n].astype('f4');dx,dy=xx-r,yy-r;q=np.hypot(dx,dy)/r;a=np.arctan2(dy,dx);h=((a*2/math.pi*180+q*150)%360).astype('f4')
    v=.8+.2*np.cos(a*4+.6);im=cv2.cvtColor(np.dstack([h,np.full_like(h,sat)*(.35+.65*np.abs(np.sin(a*2+.4))),v.astype('f4')]).astype('f4'),cv2.COLOR_HSV2RGB);im*=(1-.05*(np.sin(q*r*1.2)>0))[...,None].astype('f4')
    for a0,a1,k in((.0,.13,'#f2f2f4'),(.13,.33,'#cfd1d6')):z=((q>=a0)&(q<a1))[...,None];im=im*(1-z*.8)+color(k)*z*.8
    m=np.clip((1-q)*r,0,1)*np.clip((q-.075)*r,0,1);im=im.astype('f4')
    if tag:t=text(tag,'marker',r*.24);_paint(im,t,ink,r-t.shape[1]/2,r*.36)
    return im,m.astype('f4')
def hypno(r=220,turns=6,a='#0b0b0c',b='#f1efe9',points=5):
    """Star filled with a spiral."""
    m=star(r,points,.46,-6);n=m.shape[0];yy,xx=np.mgrid[0:n,0:n].astype('f4');c=n/2;q=np.hypot(xx-c,yy-c)/r;t=np.arctan2(yy-c,xx-c)
    s=np.clip(np.sin(q*turns*2*math.pi*1.2+t)*r*.09+.5,0,1)[...,None];e=cv2.erode(m,np.ones((9,9)));im=color(a)*(1-s)+color(b)*s;im=im*e[...,None]+color(a)*(1-e[...,None]);return im.astype('f4'),m
def studs(w,h,size=56,c='#c9ccd2'):
    """Pyramid studs on black."""
    yy,xx=np.mgrid[0:h,0:w];u=(xx%size)/size-.5;v=(yy%size)/size-.5;k=np.maximum(abs(u),abs(v));L=np.select([(-v>=abs(u)),(u>=abs(v)),(v>=abs(u))],[1.,.52,.2],.76);L=L+.12*np.sin(k*22);im=color(c)*np.clip(L,0,1.2)[...,None];im[k>.44]=.03;return im.clip(0,1).astype('f4'),np.ones((h,w),'f4')
def crt(x,w=380,h=300,body='#2a2a2d',side='r',lines=.22,glow=.25):
    """Old TV with the photo on the tube."""
    P=int(w*.2);W,H=w+int(w*.14)+(P if side else 0),h+int(h*.2)+(0 if side else int(h*.16));im=_solid(W,H,body);yy,xx=np.mgrid[0:H,0:W];im=im*(1.25-.5*yy/H)[...,None]+noise(H,W,[(2,.03)])[...,None]
    X,Y=int(w*.07),int(h*.1);d=_D(W,H);d.rect(X-12,Y-12,X+w+12,Y+h+12,30);_paint(im,d.m(),'#0b0b0c')
    s=crop(x,w,h);s=s+blur(np.clip(s-.55,0,1),14)*glow*2;s=s*(1-lines*((np.arange(h)//3)%2))[:,None,None];v,u=np.mgrid[-1:1:h*1j,-1:1:w*1j];s=s*np.clip(1.12-.42*(u**2*v**2+.45*(u**2+v**2)),0,1)[...,None]
    s=s+(np.exp(-((u+v*.4+.55)/.16)**2)*.09)[...,None];full=np.zeros((H,W,3),'f4');full[Y:Y+h,X:X+w]=s.clip(0,1);d=_D(W,H);d.rect(X,Y,X+w,Y+h,int(min(w,h)*.13));_paint(im,d.m(),full)
    if side:
        cx=X+w+12+(W-X-w-12)/2;q=P*.24
        for i in(0,1):d=_D(W,H);d.circle(cx,Y+h*(.16+.3*i),q);_paint(im,d.m(),'#101012');d=_D(W,H);d.circle(cx,Y+h*(.16+.3*i),q*.72,2);d.line([(cx,Y+h*(.16+.3*i)),(cx+q*.6*(1-2*i),Y+h*(.16+.3*i)-q*.5)],3);_paint(im,d.m(),'#a9a9ad')
        d=_D(W,H);[d.rect(cx-q,Y+h*.72+j*9,cx+q,Y+h*.72+j*9+3) for j in range(7)];_paint(im,d.m(),'#0c0c0d')
    else:
        d=_D(W,H);[d.circle(X+w*(.66+.09*j),H-h*.1,h*.035) for j in range(4)];_paint(im,d.m(),'#0c0c0d');d=_D(W,H);d.circle(X+w*.1,H-h*.1,h*.022);_paint(im,d.m(),'#d8382c')
    d=_D(W,H);d.rect(0,0,W-1,H-1,18);m=d.m();d=_D(W,H);d.rect(2,2,W-3,H-3,18,2);_paint(im,d.m()*.35,'#ffffff');return im.clip(0,1).astype('f4'),m
def phone(w=230,screen=None,c='#c7c9ce'):
    """Flip phone, open."""
    h=int(w*2.35);im=_solid(w,h,c);yy,xx=np.mgrid[0:h,0:w];im=(im*(1.12-.42*np.abs(xx/w-.42)-.1*(yy/h))[...,None]).astype('f4');P=lambda f,k:(lambda d:(f(d),_paint(im,d.m(),k)))(_D(w,h))
    P(lambda d:d.rect(w*.16,h*.07,w*.84,h*.385,12),'#26282c');sw,sh=int(w*.54),int(h*.235);s=screen if screen is not None else duotone(np.repeat(np.repeat(np.linspace(0,1,sh)[:,None],sw,1)[...,None],3,2).astype('f4'),'#3d5a48','#cfe6c8',2);im[int(h*.105):int(h*.105)+sh,int(w*.23):int(w*.23)+sw]=crop(s,sw,sh)
    P(lambda d:d.rect(w*.04,h*.445,w*.96,h*.49,8),'#6d7076');P(lambda d:d.circle(w*.5,h*.575,w*.17),'#8a8d94');P(lambda d:d.circle(w*.5,h*.575,w*.085),'#e3e5e8')
    for x in(.17,.83):P(lambda d:d.rect(w*(x-.09),h*.545,w*(x+.09),h*.565,6),'#3a3c42')
    for i in range(12):x,y=w*(.22+.28*(i%3)),h*(.69+.068*(i//3));P(lambda d:d.rect(x-w*.105,y-h*.022,x+w*.105,y+h*.022,9),'#2b2d32');t=text('123456789*0#'[i],'sans-bold',w*.085);_paint(im,t,'#e8eaed',x-t.shape[1]/2,y-t.shape[0]/2)
    d=_D(w,h);d.rect(w*.05,0,w*.95,h*.465,w*.13);d.rect(0,h*.47,w-1,h-1,w*.17);return im.clip(0,1),d.m()
def camera(w=460,c='#cfd2d8',name='swagshot'):
    """Pocket digital camera, invented model."""
    h=int(w*.64);im=_solid(w,h,c);yy,xx=np.mgrid[0:h,0:w];im=(im*(1.13-.4*yy/h)[...,None]).astype('f4');P=lambda f,k:(lambda d:(f(d),_paint(im,d.m(),k)))(_D(w,h));cx,cy=w*.6,h*.58
    P(lambda d:d.rect(0,h*.1,w,h*.125),'#8f939b')
    for r,k in((.215,'#8b8e96'),(.2,'#e6e8ec'),(.165,'#4a4d55'),(.145,'#c4c7ce'),(.115,'#15161a'),(.075,'#2c3350'),(.045,'#0a0b10')):P(lambda d:d.circle(cx,cy,w*r),k)
    P(lambda d:d.circle(cx-w*.035,cy-w*.035,w*.017),'#ffffff');P(lambda d:d.rect(w*.09,h*.2,w*.27,h*.36,6),'#f5f7fa');P(lambda d:d.rect(w*.1,h*.22,w*.26,h*.34,4),'#d5dae4')
    P(lambda d:d.circle(w*.88,h*.25,w*.022),'#d8382c');t=text(name,'sans-bold',w*.05);_paint(im,t,'#33363d',w*.07,h*.8);d=_D(w,h);d.rect(0,h*.07,w-1,h-1,w*.07);d.rect(w*.14,0,w*.32,h*.2,6);return im.clip(0,1),d.m()
def rating(big='S',top='SWAG',bottom='CONTENT RATED BY\nNOBODY',w=240,ink='#0b0d0b',paper='#e9ede6'):
    """Invented age-rating box."""
    h=int(w*1.42);im=_solid(w,h,ink);im[6:h-6,6:w-6]=color(paper);im[14:h-14,14:w-14]=color(ink);im[int(h*.17):int(h*.78),20:w-20]=color(paper)
    t=text(top,'sans-bold',40,fit_width=w*.8);t=resize(t,t.shape[1],h*.12);_paint(im,t,paper,(w-t.shape[1])/2,h*.045);b=text(big,'sans-bold',h*.55,stretch=1.1);s=min(1,w*.6/b.shape[1],h*.5/b.shape[0]);b=resize(b,b.shape[1]*s,b.shape[0]*s);H,W=b.shape;b=cv2.warpAffine(b,np.float32([[1,-.22,.11*H],[0,1,0]]),(W+int(.22*H),H));_paint(im,b,ink,(w-b.shape[1])/2,h*.475-H/2)
    t=text(bottom,'sans-bold',30,align='center',fit_width=w*.76);_paint(im,t,paper,(w-t.shape[1])/2,h*.79+(h*.17-t.shape[0])/2);return im,np.ones((h,w),'f4')
def specimen(title='Human',lines=('100%\nORGANIC','Contents\nvary by\nhour.'),small='INGREDIENTS: coffee, tabs, one good idea, eleven bad ones. Shake before meetings. Keep away from Mondays.',w=400):
    """Product label for a person."""
    h=int(w*1.02);im=_solid(w,h,'#f6f6f1');K='#0b0b0c';p=int(w*.06);t=text(title,'sans-bold',60,fit_width=w-2*p);_paint(im,t,K,p-4,p*.7);y=int(p*.7+t.shape[0]+6);im[y:y+5,p:w-p]=color(K)
    a=text(lines[0],'condensed',w*.12,leading=1.12);_paint(im,a,K,p,y+18);b=text(lines[1],'sans-bold',w*.062);_paint(im,b,K,w*.6,y+18);y2=y+18+max(a.shape[0],b.shape[0])+10;im[y2:y2+3,p:w-p]=color(K)
    out,l=[],''
    for q in small.split():
        if len(l+q)>44:out.append(l);l=''
        l+=q+' '
    s=text('\n'.join(out+[l]),'sans',w*.036,leading=1.35);_paint(im,s,K,p,y2+12);bc=barcode(int(w*.5),int(max(24,h-y2-s.shape[0]-34)));_paint(im,bc[:max(1,h-(y2+s.shape[0]+16)-14)],K,p,y2+s.shape[0]+16);return im,np.ones((h,w),'f4')
def bubble(s='woof',t=44,c='#2f66ff',ink='#ffffff',f='pixel-bold'):
    m=text(s,f,t);h,w=m.shape;W,H=w+50,h+30;im=_solid(W,H+22,c);_paint(im,m,ink,25,15);d=_D(W,H+22);d.rect(0,0,W-1,H,H*.42);d.poly([(W*.7,H-4),(W*.86,H-4),(W*.86,H+21)]);return im,d.m()
def skull(t=8,c='#f4f4f0',ink='#0b0b0c'):
    """Pixel skull sticker."""
    A=['..XXXXXXXXX..','.XoooooooooX.','XoooooooooooX','XoooooooooooX','XoXXXoooXXXoX','XoXXXoooXXXoX','XoXXooXooXXoX','XooooXXXooooX','.XoooooooooX.','..XoXoXoXoX..','..XoXoXoXoX..','...XXXXXXX...']
    a=np.array([[q!='.' for q in l] for l in A],'f4');v=np.array([[q=='o' for q in l] for l in A],'f4');k=np.ones((t,t),'f4');v=np.kron(v,k)[...,None];return (v*color(c)+(1-v)*color(ink)).astype('f4'),np.kron(a,k)
def media(x,w=620,h=440,status='Ready',pos=.08):
    """Glossy blue media player, invented skin."""
    W,H=w+40,h+150;yy,xx=np.mgrid[0:H,0:W];im=(color('#c9dcf6')*(1-(yy/H)[...,None]*.45)+color('#4f7fd0')*(yy/H)[...,None]*.45).astype('f4');im=im+(np.exp(-((yy-16)/14.)**2)*.35)[...,None].astype('f4');im[44:44+h,20:20+w]=crop(x,w,h);d=_D(W,H);d.rect(18,42,22+w,46+h,2,3);_paint(im,d.m(),'#2b4f97')
    for i in range(4):d=_D(W,H);d.circle(W/2-60+i*40,22,13);_paint(im,d.m(),'#f3f8ff');d=_D(W,H);d.circle(W/2-60+i*40,22,13,2);d.rect(W/2-66+i*40,18,W/2-54+i*40,26,2);_paint(im,d.m(),'#6b8fce')
    t=text(status,'sans-bold',24);_paint(im,t,'#1f7a3a',26,h+52);y=h+90;d=_D(W,H);d.rect(24,y,W-24,y+12,6);_paint(im,d.m(),'#f5f9ff');d=_D(W,H);d.rect(24+(w-10)*pos,y-5,24+(w-10)*pos+34,y+17,6);_paint(im,d.m(),'#46b06a')
    for i,x0 in enumerate((52,102,146,190,234)):
        r=25 if i==0 else 17;d=_D(W,H);d.circle(x0,H-26,r);_paint(im,d.m(),'#f4f8ff');d=_D(W,H);d.circle(x0,H-26,r,2);q=r*.42;yb=H-26
        [lambda:d.poly([(x0-q*.7,yb-q),(x0+q,yb),(x0-q*.7,yb+q)]),lambda:d.rect(x0-q*.8,yb-q*.8,x0+q*.8,yb+q*.8),lambda:(d.poly([(x0+q*.5,yb-q),(x0-q,yb),(x0+q*.5,yb+q)]),),lambda:(d.poly([(x0-q*.5,yb-q),(x0+q,yb),(x0-q*.5,yb+q)]),),lambda:(d.rect(x0-q,yb-q*.4,x0-q*.3,yb+q*.4),d.poly([(x0-q*.4,yb),(x0+q*.5,yb-q),(x0+q*.5,yb+q)]))][i]();_paint(im,d.m(),'#24488c')
    d=_D(W,H);d.poly([(W-150,H-20),(W-40,H-38),(W-40,H-20)]);_paint(im,d.m(),'#46b06a');d=_D(W,H);d.rect(0,0,W-1,H-1,24);return im.clip(0,1).astype('f4'),d.m()
def ripped(card,sides='br',strength=60):
    """Tear any card, such as a window."""
    im,m=card if isinstance(card,tuple) else(card,np.ones(card.shape[:2],'f4'));h,w=m.shape;p,q=torn(w,h,sides,strength);y=im*q[...,None]+color('#0c0c0d')*(1-q[...,None]);return y.astype('f4'),p*m
def rows(ch='?',w=900,n=5,t=40,f='pixel',seed=2):
    """Uneven rows of one repeated character or word."""
    r=np.random.default_rng(seed);a=np.zeros((int(n*t*2.3),w),'f4');y=0
    for _ in range(n):
        s=t*r.choice([.55,.8,1.25]);m=text(ch*400 if len(ch)==1 else (ch+' ')*60,f,s);L=int(w*r.uniform(.45,1));m=m[:,:L];x=int((w-m.shape[1])*r.random()) if r.random()<.5 else 0;h=min(m.shape[0],a.shape[0]-y)
        if h<=0:break
        a[y:y+h,x:x+m.shape[1]]=np.maximum(a[y:y+h,x:x+m.shape[1]],m[:h]);y+=int(m.shape[0]*r.uniform(.9,1.5))
    return a

# ---------- styles 22 to 30: vapor, sea, dream, liminal, bling, kid, coquette, break, acid ----------
def _smooth(pts,n=14,closed=True):
    """Catmull-Rom through the points."""
    P=[np.array(q,'f4') for q in pts];N=len(P);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i+k)%N] if closed else P[min(max(i+k,0),N-1)] for k in(-1,0,1,2))
        for t in np.linspace(0,1,n,endpoint=False):o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o
def _card(w,h,*layers,base='#000000'):
    """layers = (draw function, color)."""
    im=_solid(w,h,base);A=np.zeros((int(h),int(w)),'f4')
    for f,c in layers:d=_D(w,h);f(d);m=d.m();_paint(im,m,c);A=np.maximum(A,m)
    return im,A
def gradient(w,h,*stops):
    """Vertical gradient through the colors."""
    y=np.linspace(0,1,h);k=np.linspace(0,1,len(stops));c=np.array([color(q) for q in stops]);return np.repeat(np.dstack([np.interp(y,k,c[:,i]) for i in range(3)]).transpose(1,0,2),w,1).astype('f4')
def sun(r=300,top='#ffe66b',bottom='#ff3fa4',bands=7):
    d=_D(2*r,2*r);d.circle(r,r,r-1);m=d.m()
    for k in range(bands):y=int(r*(1.02+k*.98/bands));m[y:y+int(r*(.02+.014*k))]=0
    return gradient(2*r,2*r,top,bottom),m
def gridfloor(w,h,cells=9,l=1.5):
    """Perspective grid mask; horizon at the top edge."""
    y=(np.arange(h)+1.)[:,None]/h;x=(np.arange(w)-w/2)[None]/w;z=1/y;u=x*z*cells;v=z*cells*.55;a=np.abs(u-np.round(u))/(z*cells/w);b=np.abs(v-np.round(v))/(z*z*cells*.55/h)
    return (np.maximum(np.clip(l+.5-a,0,1),np.clip(l+.5-b,0,1))*np.clip(y*4-.35,0,1)).astype('f4')
def column(w=220,h=900,c='#f3dfe8',shade='#8f6fb0'):
    x=np.linspace(0,1,w)[None];s=.62+.38*np.sin(np.pi*x**.8);f=.5+.5*np.cos(x*2*np.pi*9);k=np.repeat(s*(.72+.28*f),h,0);H=int(w*.42);im=(color(shade)*(1-k[...,None])+color(c)*k[...,None]).astype('f4');m=np.zeros((h,w),'f4');q=int(w*.13);m[H:h-H,q:w-q]=1
    for a,b,i in((0,.36,0),(.36,.62,.05),(.62,1,.1)):
        for y0,y1 in((int(H*a),int(H*b)),(h-int(H*b),h-int(H*a))):z=int(w*i);m[y0:y1,z:w-z]=1;im[y0:y1]=(color(shade)*(1-s[...,None])+color(c)*s[...,None]);im[max(0,y1-4):y1]*=.7
    return im,m
def palm(h=900,seed=1):
    """Palm tree silhouette."""
    r=np.random.default_rng(seed);w=int(h*.8);d=_D(w,h);cx,cy=w*.5,h*.3
    for i in range(40):t=i/39;d.circle(cx+w*.09*math.sin(t*2.2),cy+(h-cy)*t,h*(.009+.008*t))
    for a in np.linspace(-205,25,9):
        a=math.radians(a+r.uniform(-7,7));L=h*r.uniform(.27,.35);p=[(cx+L*t*math.cos(a),cy+L*t*math.sin(a)+L*.42*t*t) for t in np.linspace(0,1,34)];d.line(p,h*.005)
        for j in range(3,33):
            (x0,y0),(x1,y1)=p[j],p[j+1] if j<33 else p[j];b=math.atan2(y1-y0,x1-x0);l=L*.24*math.sin(math.pi*min(1,j/33*.9+.12))
            for s in(-1,1):e=(x0+l*math.cos(b+s*.95),y0+l*math.sin(b+s*.95)+l*.3);_blade(d,(x0,y0),((x0+e[0])/2,(y0+e[1])/2-l*.06),e,h*.0045)
    return d.m()
def marble(x,light='#fff3f6',dark='#6b4a8f',veins=.12):
    """Portrait as a tinted plaster bust: light and texture only."""
    g=curve(gray(soft_glow(x,.3)),4.2,.42);H,W=g.shape;n=np.abs(noise(H,W,[(W/3,.7),(W/9,.35)]));g=np.clip(g-np.clip(.07-n,0,1)/.07*veins*g,0,1)[...,None];return (color(dark)*(1-g)+color(light)*g).astype('f4')
def water(w,h,deep='#0a6f9c',light='#c9fff6',scale=6.,t=1.3):
    """Pool light on tiles."""
    y,x=np.mgrid[0:h,0:w].astype('f8')/w*scale;px,py=x%(2*np.pi)-250,y%(2*np.pi)-250;ix,iy=px.copy(),py.copy();c=np.ones_like(px)
    for n in range(5):k=(t*9+23)*(1-3.5/(n+1));ix,iy=px+np.cos(k-ix)+np.sin(k+iy),py+np.sin(k-iy)+np.cos(k+ix);c+=1/np.hypot(px*.005/np.where(abs(np.sin(ix+k))<1e-6,1e-6,np.sin(ix+k)),py*.005/np.where(abs(np.cos(iy+k))<1e-6,1e-6,np.cos(iy+k)))
    c=np.clip(np.abs(1.17-(c/5)**1.4)**8*1.15,0,1);c=blur(c.astype('f4'),1.)[...,None];return (color(deep)*(1-c)+color(light)*c).astype('f4')
def orb(r=140,c='#25c7d9',glass=0):
    """Glossy ball. glass 0 to 1 = see-through bubble."""
    n=2*r;yy,xx=np.mgrid[0:n,0:n].astype('f4');u,v=(xx-r)/r,(yy-r)/r;q=np.hypot(u,v);z=np.sqrt(np.clip(1-q*q,0,1));L=np.clip(-.45*u-.6*v+.66*z,0,1);im=color(c)*(.25+.9*L[...,None])+np.clip((L-.93)/.07,0,1)[...,None]*.9+np.clip((q-.8)/.2,0,1)[...,None]*.35*np.clip(v+.3,0,1)[...,None]
    d=np.exp(-(((u+.1)/.55)**2+((v+.58)/.24)**2)*1.6);im=im+d[...,None]*.55;m=np.clip((1-q)*r,0,1);return im.clip(0,1).astype('f4'),(m*np.clip(1-glass*(1-np.clip(q**4+d*.8+np.clip((L-.93)/.07,0,1),0,1)),0,1)).astype('f4')
def dolphin(w=600):
    """Leaping dolphin silhouette, good with chrome."""
    P=[(.02,.50),(.10,.44),(.16,.36),(.27,.25),(.40,.19),(.46,.17),(.50,.06),(.56,.03),(.56,.18),(.68,.25),(.79,.38),(.86,.52),(.96,.50),(.99,.56),(.91,.62),(.90,.72),(.86,.78),(.82,.68),(.80,.60),(.70,.49),(.57,.42),(.47,.42),(.44,.54),(.37,.60),(.36,.45),(.26,.46),(.17,.50),(.09,.54)]
    h=int(w*.85);d=_D(w,h);d.poly([(x*w,y*w) for x,y in _smooth(P)]);return d.m()
def cloud(w=700,h=300,seed=1):
    r=np.random.default_rng(seed);a=np.zeros((h,w),'f4')
    for _ in range(16):x=r.uniform(.2,.8);q=r.uniform(.13,.26)*h*(1.5-abs(x-.5)*1.7);cv2.circle(a,(int(x*w),int(h*.66-q*.45)),int(q),1,-1)
    a[int(h*.72):]*=.5;n=noise(h,w,[(h/4,.5),(h/12,.35),(h/40,.18)]);return np.clip(blur(a,h*.05)*1.25+n*.22*blur(a,h*.09)-.12,0,1).astype('f4')
def door(x,w=420,h=820,c='#f7f4ee'):
    """Open door, standing alone, with x on the other side."""
    W,H=int(w*1.55),h+30;im=_solid(W,H,c);a=np.zeros((H,W),'f4');b=int(w*.07);a[:h,:w]=1;im[b:h,b:w-b]=crop(x,w-2*b,h-b);im[b:h,b:b+4]*=.6;im[:h,w-3:w]*=.8
    d=_D(W,H);d.poly([(w-b,b),(W-2,-h*.03+b*1.6),(W-2,h+28),(w-b,h)]);m=d.m();_paint(im,m,'#e2dcd0');a=np.maximum(a,m)
    for y0,y1 in((.1,.42),(.5,.9)):
        for k,z in((0,'#c9c1b2'),(5,'#efeae0')):d=_D(W,H);d.line([(w+w*.06+k,h*y0+k),(W-w*.09+k,h*y0-h*.004+k),(W-w*.09+k,h*y1+h*.012+k),(w+w*.06+k,h*y1+k),(w+w*.06+k,h*y0+k)],3);_paint(im,d.m(),z)
    d=_D(W,H);d.circle(W-w*.05,h*.5,w*.022);_paint(im,d.m(),'#b08d3c');return im,a
def daisy(r=160,x=None,petals=14,c='#ffffff',center='#f7c531'):
    """Flower; x puts a photo detail in the middle."""
    n=2*r;im=_solid(n,n,c);A=np.zeros((n,n),'f4')
    for k in range(petals):a=2*math.pi*k/petals;d=_D(n,n);_blade(d,(r+r*.2*math.cos(a),r+r*.2*math.sin(a)),(r+r*.6*math.cos(a+.05),r+r*.6*math.sin(a+.05)),(r+r*.98*math.cos(a),r+r*.98*math.sin(a)),r*.15);m=d.m();_paint(im,m,color(c)*(.9 if k%2 else 1));A=np.maximum(A,m)
    d=_D(n,n);d.circle(r,r,r*.4);m=d.m();q=_solid(n,n,center);k=int(r*.8)
    if x is not None:q[r-k//2:r-k//2+k,r-k//2:r-k//2+k]=crop(x,k,k)
    _paint(im,m,q);return im.astype('f4'),np.maximum(A,m)
def poolroom(w=1440,h=1800,wall='#dfe9d8',tile='#9fb5a8',pool='#2fa79b',length=34.,seed=3,horizon=.44):
    """Endless empty pool room that exists nowhere, traced in code. Returns the picture and the y of the horizon."""
    def shade(ox,oy,oz,dx,dy,dz,deep=0):
        W,T,F=4.2,3.6,0.;e=1e-6;tx=np.where(dx>0,(W-ox)/(dx+e),(-W-ox)/(dx-e));ty=np.where(dy>0,(T-oy)/(dy+e),(F-oy)/(dy-e));tz=(length-oz)/(np.maximum(dz,e));t=np.minimum(np.minimum(tx,ty),tz);X,Y,Z=ox+dx*t,oy+dy*t,oz+dz*t
        side=(tx<=ty)&(tx<=tz);up=(ty<tx)&(ty<=tz)&(dy>0);low=(ty<tx)&(ty<=tz)&(dy<=0);back=~(side|up|low);u=np.where(side,Z,X);v=np.where(side|back,Y,Z);px=t/(w*.95)*1.3
        g=lambda q,s:np.clip(1.25-np.abs(q/s-np.round(q/s))*s/np.maximum(px,.012),0,1)*np.clip(1.4-px*7,0,1);line=np.maximum(g(u,.36),g(v,.36));base=color(wall)*(1-.42*line[...,None])+color(tile)*.42*line[...,None]
        lamp=np.exp(-((Z%4.8-2.4)/1.7)**2);k=np.where(up,.52+.2*lamp,np.where(side,.5+.42*lamp*np.clip(Y/3.6+.25,0,1),.62));out=base*k[...,None]
        L=up&(np.abs(X)<.95)&(np.abs(Z%4.8-2.4)<.62);out[L]=(1.,1.,.94)
        ap=side&(np.abs(Z%4.8)<=4.8)&(np.abs(Z%4.8-2.4)<1.05)&(Y<2.55)&((np.floor(Z/4.8)+(X>0))%2==0);r=np.abs(Z%4.8-2.4)/1.05;ap&=Y<2.05+.5*np.sqrt(np.clip(1-r*r,0,1));out[ap]=(color(pool)*.22+.05*np.clip(1-Y[ap][:,None]/2.5,0,1))
        D=back&(np.abs(X)<1.1)&(Y<2.3);out[D]=(.02,.05,.05);return (out*np.exp(-t*.035)[...,None]+color(wall)*.32*(1-np.exp(-t*.035))[...,None]),t
    hy=int(h*horizon);yy,xx=np.mgrid[0:h,0:w].astype('f4');dx=(xx-w/2)/(w*.95);dy=-(yy-hy)/(w*.95);dz=np.ones_like(dx);oy=1.55;o,_=shade(0,oy,0,dx,dy,dz)
    lo=dy<-1e-4;t=np.where(lo,-oy/np.minimum(dy,-1e-4),0);X,Z=dx*t,t;wet=lo&(np.abs(X)<4.2)&(Z<length);n=noise(h,w,[(150,.5),(40,.3)]);rip=(np.sin(X*7+Z*3+n*2.2)*.5+np.sin(Z*9-X*4+n*3)*.5)*np.clip(.05/(1+Z*.12),0,1)
    R,_=shade(X,np.full_like(X,.001),Z,dx+rip,-dy+rip*.6,dz);f=np.clip(.25+.75*(1+dy/np.sqrt(1+dy*dy+dx*dx))**3,0,1)[...,None];g=lambda q:np.clip(1-np.abs(q/.5-np.round(q/.5))*9,0,1)
    b=color(pool)*(1-.22*np.maximum(g(X+rip*2),g(Z+rip*2))[...,None]);p=R*f+b*(1-f)*(.95-.4*np.clip(Z/length,0,1))[...,None];o=np.where(wet[...,None],p,o);return soft_glow(o.clip(0,1).astype('f4'),.3),hy
def gems(m,size=16,c='#ffd9f0',seed=4):
    """Rhinestones filling a mask: text, heart, star."""
    h,w=m.shape;r=np.random.default_rng(seed);s=size;yy,xx=np.mgrid[0:h,0:w];row=yy//int(s*.88);X=xx+(row%2)*s/2;cx=(X//s).astype(int);u=(X%s)/s-.5;v=(yy%int(s*.88))/int(s*.88)-.5;q=np.hypot(u,v);a=np.arctan2(v,u)
    f=r.uniform(.55,1.15,(row.max()+2,cx.max()+2))[row,cx];b=(.45+.6*f)*(.86+.16*np.cos(a*3+f*9))*(1.15-.75*q)+np.clip(1-np.hypot(u+.14,v+.16)/.12,0,1);im=(color(c)*b[...,None]+np.clip(b-1,0,1)[...,None]*.6).clip(0,1);k=cv2.resize(cv2.resize(m,(max(1,w//s),max(1,int(h/(s*.88)))),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_NEAREST)>.42
    return im.astype('f4'),(np.clip((.47-q)*s,0,1)*k).astype('f4')
def glitter(m,c='#ff5fb8',seed=5):
    r=np.random.default_rng(seed);n=cv2.resize(r.random((m.shape[0]//2+1,m.shape[1]//2+1)).astype('f4'),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_NEAREST)[...,None];return (color(c)*(.55+.6*n)+np.clip(n-.9,0,1)*7).clip(0,1).astype('f4'),m
def leopard(w,h,base='#f7a8d0',spot='#c9508f',ink='#2a0f1c',scale=1.,seed=11):
    r=np.random.default_rng(seed);im=_solid(w,h,base);s=104*scale;C=_D(w,h);I=_D(w,h)
    for j in range(-1,int(h/s/.8)+2):
        for i in range(-1,int(w/s)+2):
            x,y=(i+(j%2)*.5+r.uniform(-.2,.2))*s,(j*.8+r.uniform(-.18,.18))*s;q=s*r.uniform(.2,.3);e=r.uniform(.7,1.05);t=r.uniform(0,3);P=[(x+q*(1+r.uniform(-.16,.16))*math.cos(a),y+q*e*(1+r.uniform(-.16,.16))*math.sin(a)) for a in np.linspace(0,2*math.pi,8,endpoint=False)];C.poly(_smooth(P,5));Q=_smooth(P,6);n=len(Q);k=r.integers(2,4)
            for z in range(k):o=int((z+t)*n/k);L=int(n/k*r.uniform(.6,.8));I.line([Q[(o+u)%n] for u in range(L)],q*r.uniform(.42,.6));[I.circle(*Q[(o+u)%n],q*.22) for u in(0,L-1)]
            if r.random()<.5:I.circle(x+s*.42,y+s*r.uniform(-.1,.35),s*r.uniform(.035,.07))
    _paint(im,C.m(),spot);_paint(im,I.m(),ink);return im
def heart(r=120):
    t=np.linspace(0,2*np.pi,120);d=_D(2*r,2*r);d.poly([(r+r*.058*16*math.sin(a)**3,r*.94-r*.058*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in t]);return d.m()
def butterfly(w=400):
    h=int(w*.8);d=_D(w,h);c=w/2
    for k in(-1,1):
        f=lambda P:[(c+k*x*w,y*h) for x,y in _smooth(P)];d.poly(f([(.02,.42),(.14,.2),(.34,.03),(.49,.06),(.47,.26),(.36,.45),(.16,.52)]));d.poly(f([(.02,.5),(.18,.53),(.35,.58),(.38,.74),(.28,.95),(.2,.86),(.12,.72)]));_blade(d,(c,h*.36),(c+k*w*.06,h*.12),(c+k*w*.13,h*.03),w*.006)
    d.rect(c-w*.018,h*.3,c+w*.018,h*.8,w*.018);return d.m()
def bow(w=400,c='#f2a7bf',shade='#c45f83'):
    """Satin ribbon bow."""
    h=int(w*.86);im=_solid(w,h,c);A=np.zeros((h,w),'f4');X=lambda k,P:[(w/2+k*x*w,y*w) for x,y in _smooth(P)]
    for k in(-1,1):
        for P,g in(([(.02,.3),(.1,.42),(.2,.62),(.3,.84),(.2,.8),(.14,.84),(.06,.6),(.0,.36)],.86),([(.03,.24),(.14,.09),(.32,.02),(.46,.06),(.47,.24),(.44,.42),(.3,.44),(.13,.37)],1.)):
            d=_D(w,h);d.poly(X(k,P));m=d.m();yy,xx=np.mgrid[0:h,0:w];z=np.abs(xx-w/2)/(w/2);s=np.clip(.5+.5*np.sin(z*7+yy/w*5*(1 if g==1 else 2.4)),0,1)[...,None];q=(color(shade)*(1-s)+color(c)*s)*g+.18*s**6;_paint(im,m,q.clip(0,1).astype('f4'));A=np.maximum(A,m)
        d=_D(w,h);d.poly(X(k,[(.06,.24),(.17,.18),(.27,.2),(.24,.28),(.14,.3)]));_paint(im,d.m()*.75,shade)
        for y in(.16,.27,.34):d=_D(w,h);_blade(d,(w/2+k*w*.04,w*.25),(w/2+k*w*.12,w*(y+.01)),(w/2+k*w*.21,w*y),w*.004);_paint(im,d.m()*.6,shade)
    d=_D(w,h);d.rect(w*.44,w*.16,w*.56,w*.35,w*.045);m=d.m();_paint(im,m,c);A=np.maximum(A,m);d=_D(w,h);d.rect(w*.44,w*.29,w*.56,w*.35,w*.03);_paint(im,d.m()*.45,shade);return im.clip(0,1).astype('f4'),A
def pearls(pts,r=16,c='#fff4ee',size=None):
    """String of pearls through the points (canvas coordinates). size=(w,h) of the canvas."""
    w,h=size or(1440,1800);im=_solid(w,h,c);A=np.zeros((h,w),'f4');b,bm=orb(int(r),c);b=b*.55+color(c)*.45;P=np.array(pts,'f4');L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for s in np.arange(0,L[-1],2*r*.98):
        x,y=int(np.interp(s,L,P[:,0])-r),int(np.interp(s,L,P[:,1])-r);n=2*int(r)
        if x<0 or y<0 or x+n>w or y+n>h:continue
        k=bm[...,None];im[y:y+n,x:x+n]=im[y:y+n,x:x+n]*(1-k)+b*k;A[y:y+n,x:x+n]=np.maximum(A[y:y+n,x:x+n],bm)
    return im,A
def doily(r=300,c='#ffffff'):
    """Round paper lace."""
    n=2*r;d=_D(n,n);d.circle(r,r,r*.86);k=26
    for i in range(k):a=2*math.pi*i/k;d.circle(r+r*.86*math.cos(a),r+r*.86*math.sin(a),r*.115)
    e=_D(n,n)
    for i in range(k):
        a=2*math.pi*i/k;e.circle(r+r*.9*math.cos(a),r+r*.9*math.sin(a),r*.04)
        for q,s,o in((.76,.026,.5),(.68,.034,0),(.6,.018,.5)):b=a+o*2*math.pi/k;e.circle(r+r*q*math.cos(b),r+r*q*math.sin(b),r*s)
    return _solid(n,n,c),np.clip(d.m()-e.m(),0,1)
def oval(x,w=560,h=720,border=16,c='#ffffff'):
    d=_D(w,h);d.d.ellipse([0,0,w*3-1,h*3-1],fill=255);m=d.m();d=_D(w,h);d.d.ellipse([border*3,border*3,(w-border)*3,(h-border)*3],fill=255);im=_solid(w,h,c);_paint(im,d.m(),crop(x,w,h));return im,m
def block(ch='A',s=150,c='#e8322b',ink='#ffffff'):
    """Toy letter block."""
    p=int(s*.1);im=_solid(s,s,c);im[:p]=np.clip(color(c)*1.3+.1,0,1);im[:,:p]=np.clip(color(c)*1.15+.05,0,1);im[-p:]=color(c)*.6;im[:,-p:]=color(c)*.72;d=_D(s,s);d.rect(p*1.7,p*1.7,s-p*1.7,s-p*1.7,p*.6,p*.45);_paint(im,d.m()*.8,ink);t=text(ch,'sans-bold',s*.62);_paint(im,t,ink,s/2-t.shape[1]/2,s/2-t.shape[0]/2);d=_D(s,s);d.rect(0,0,s-1,s-1,p*.6);return im.astype('f4'),d.m()
def crayon(m,seed=6):
    """Waxy texture for any mask."""
    h,w=m.shape;n=noise(h,w,[(2.2,.9),(5,.5)]);s=np.sin((np.mgrid[0:h,0:w][0]*.8+np.mgrid[0:h,0:w][1]*.55)*.55+noise(h,w,[(30,1.)])*2);return np.clip(m*(.92+.5*n+.2*s),0,1).astype('f4')
def rainbow(r=300,colors=('#e8322b','#ff8a1f','#ffd21f','#2fb14a','#2a6fe8','#7a3fd0')):
    n=2*r;im=_solid(n,r,'#ffffff');A=np.zeros((r,n),'f4');b=r*.1
    for i,c in enumerate(colors):d=_D(n,r);d.circle(r,r,r-2-i*b,b);m=crayon(d.m(),i);_paint(im,m,c);A=np.maximum(A,m)
    return im,A
def checker(w,h,s=90,a='#ffffff',b='#0b0b0c',wave=0):
    y,x=np.mgrid[0:h,0:w].astype('f4')
    if wave:x,y=x+wave*np.sin(y/190)+wave*.5*np.sin(x/140),y+wave*np.sin(x/210+1)+wave*.4*np.sin(y/90)
    k=np.clip(np.sin(x*np.pi/s)*np.sin(y*np.pi/s)*s*.35+.5,0,1)[...,None];return (color(a)*(1-k)+color(b)*k).astype('f4')
def ink(x,m=None,dot=8):
    """Portrait as inked manga that keeps eyes, nose and mouth. m = cutout mask of the person. Use manga() for objects and hands."""
    g=gray(x).astype('f4');H,W=g.shape;m=np.ones((H,W),'f4') if m is None else m;k=max(20,min(H,W)/24);lo=.5+(g-blur(g*m,k)/(blur(m,k)+1e-3))*1.9;s=blur(np.clip((g-.33)*6,0,1).astype('f4'),k/4);v=np.clip(g*(1-s)+(lo*.62+g*.38)*s,0,1).astype('f4')
    y,q=np.mgrid[0:H,0:W].astype('f4');p=.5+.25*(np.cos((q+y)*2*np.pi/dot/1.414)+np.cos((q-y)*2*np.pi/dot/1.414));z=curve(np.repeat(v[...,None],3,2),4.6,.40)[...,0];o=np.clip((z-(.10+.72*p))*5+.5,0,1);o=np.where(z>.86,1,np.where(z<.10,0,o));e=blur(v,1.6)-blur(v,5)
    return np.repeat((o*(1-np.clip((-e-.022)*32,0,1)))[...,None],3,2).astype('f4')
def split(x,d=14,slices=0,seed=7):
    """Red and blue pulled apart; slices>0 also shifts horizontal bands."""
    y=x.copy();y[...,0]=np.roll(x[...,0],d,1);y[...,2]=np.roll(x[...,2],-d,1);r=np.random.default_rng(seed)
    for _ in range(slices):a=int(r.uniform(0,x.shape[0]*.97));b=a+int(r.uniform(.008,.05)*x.shape[0]);y[a:b]=np.roll(y[a:b],int(r.normal(0,.09)*x.shape[1]),1)
    return y
def manga(x,ink='#0b0b0c',paper='#ffffff',tone='#ffffff',step=7,mid=.42):
    """Photo as inked comic: solid blacks, dot tone, clean whites, line work."""
    g=gray(develop(x,.8));g=blur(cv2.bilateralFilter(g.astype('f4'),9,.12,9),1.);H,W=g.shape;y,xx=np.mgrid[0:H,0:W].astype('f4');p=.5+.25*(np.cos((xx+y)*2*np.pi/step/1.414)+np.cos((xx-y)*2*np.pi/step/1.414));z=curve(g,7,mid)
    b=np.clip((z-.2)*9,0,1);dt=np.where(z<.62,np.clip((z*1.15-p*.8)*6+.35,0,1),1.);e=np.clip((blur(g,2.2)-g-.018)*34,0,1);w=(b*dt*(1-e))[...,None];q=color(tone)*np.clip(1-(z[...,None]-.62)*6,0,1)+color(paper)*np.clip((z[...,None]-.62)*6,0,1);return (color(ink)*(1-w)+q*w).astype('f4')
def speedlines(w=1440,h=1800,x=720,y=800,n=150,inner=.4,seed=8):
    r=np.random.default_rng(seed);d=_D(w,h);R=math.hypot(w,h)
    for a in np.linspace(0,2*math.pi,n,endpoint=False):a+=r.uniform(-.02,.02);i=min(w,h)*inner*r.uniform(.85,1.35);t=r.uniform(.002,.011);d.poly([(x+i*math.cos(a),y+i*math.sin(a)),(x+R*math.cos(a-t),y+R*math.sin(a-t)),(x+R*math.cos(a+t),y+R*math.sin(a+t))])
    return d.m()
def liquid(w=900,h=900,seed=1,size=230,level=.22,radius=46):
    """Pool of molten chrome."""
    r=np.random.default_rng(seed);n=sum(a*cv2.resize(r.standard_normal((max(3,int(h/s)+3),max(3,int(w/s)+3))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC) for s,a in((size,.8),(size/2.6,.22)));yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];n=blur((n-np.clip(np.maximum(abs(xx),abs(yy))-.72,0,1)*7).astype('f4'),9);return chrome(np.clip((n-level)*26+.5,0,1).astype('f4'),radius)
def globe(r=300,l=3,tilt=.42,lines=9):
    """Wireframe sphere."""
    R=int(r*1.03);d=_D(2*R,2*R);d.circle(R,R,r,l);P=lambda la,lo:(math.cos(la)*math.sin(lo),math.sin(la)*math.cos(tilt)-math.cos(la)*math.cos(lo)*math.sin(tilt),math.sin(la)*math.sin(tilt)+math.cos(la)*math.cos(lo)*math.cos(tilt))
    def path(f):
        o=[]
        for t in np.linspace(0,1,90):
            x,y,z=f(t)
            if z>=0:o.append((R+r*x,R-r*y))
            elif len(o)>1:d.line(o,l);o=[]
            else:o=[]
        if len(o)>1:d.line(o,l)
    for i in range(1,lines):a=-math.pi/2+math.pi*i/lines;path(lambda t:P(a,-math.pi+2*math.pi*t))
    for i in range(lines*2):b=2*math.pi*i/(lines*2);path(lambda t:P(-math.pi/2+math.pi*t,b))
    return d.m()
def wavy(m,amp=40,period=300,axis='y',phase=0.):
    """Bend a mask like rubber."""
    p=int(abs(amp))+2;m=np.pad(m,p);h,w=m.shape;y,x=np.mgrid[0:h,0:w].astype('f4')
    if axis=='y':y=y+amp*np.sin(x*2*np.pi/period+phase)
    else:x=x+amp*np.sin(y*2*np.pi/period+phase)
    return cv2.remap(m.astype('f4'),x,y,cv2.INTER_LINEAR)
def melt(m,length=160,seed=9):
    """Letters dripping down."""
    h,w=m.shape;o=np.pad(m,((0,int(length*1.3)),(0,0)));r=np.random.default_rng(seed);b=(m>.5)
    for x0 in range(int(w*.02),w,max(8,w//46)):
        c=np.nonzero(b[:,min(w-1,x0)])[0]
        if len(c) and r.random()<.62:
            l=int(length*r.uniform(.2,1));t=int(max(3,w*r.uniform(.003,.0085)));y=int(c[-1]);cv2.line(o,(x0,y-6),(x0,y+l),1,2*t,cv2.LINE_AA);cv2.circle(o,(x0,y+l),int(t*1.35),1,-1,cv2.LINE_AA)
    return np.clip((blur(o.astype('f4'),4)-.42)*6,0,1)

def meme(s,t=120,f='condensed',c='#ffffff',ink='#000000',border=7,stretch=1.):
    """Outlined caption, 2000s forum style."""
    m=np.pad(text(s,f,t,stretch=stretch),border+3);b=np.clip(blur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*border+1,)*2)),1)*1.3,0,1);im=_solid(m.shape[1],m.shape[0],ink);_paint(im,m,c);return im,b

def _test2(out='swag-elements.png'):
    y,x=np.mgrid[0:600,0:480].astype('f4');f=np.dstack([.3+.5*x/480,.4+.4*y/600,.6-.3*x/480]).astype('f4');cv2.circle(f,(240,260),130,(.85,.65,.52),-1)
    for q in(200,285):cv2.circle(f,(q,240),16,(.1,.1,.1),-1)
    t=Canvas(1800,1960,'#4a4e54');fc=np.zeros((600,480),'f4');cv2.circle(fc,(240,260),130,1,-1)
    for i,(n,g) in enumerate((('mosaic',lambda q:mosaic(q,resize(fc,190,238),24)),('motion',lambda q:motion(q,30,10)),('flash',flash),('crunch',lambda q:crunch(q,40)),('smear',lambda q:smear(q,.62)),('decay',lambda q:decay(190,238)))):t.put(g(resize(f,190,238)),20+i*222,20);t.write(n,20+i*222,266,'terminal',30)
    for i,md in enumerate(('xd','star','dead','wow')):t.put(smiley(56,md,pixel=0 if i%2==0 else 6),1370+(i%2)*170,20+(i//2)*140)
    t.put(crt(f,300,240),20,320);t.put(crt(f,240,190,side=None,body='#b9a9ae'),470,330);t.put(media(f,380,250),790,310,shadow=.4);t.put(phone(140,f),1260,320,angle=-6,shadow=.4);t.put(camera(330),1440,340,shadow=.4)
    t.put(cd(130,'demo'),30,700);t.put(hypno(130),300,680);t.put(skull(12),660,740);t.put(rating(w=170),850,730);t.put(specimen(w=290),1060,710);t.put(bubble(),1400,730);t.put(ripped(window(f,240,150,'rip',menu=None,theme=AERO),'br',40),1400,820)
    W='#ffffff';x=20
    for n,m in(('sigil',sigil(260,380)),('cross',cross(180)),('cross gem',cross(180,'gem')),('flourish',flourish(320,380)),('crosshair',crosshair(80)),('splatter',splatter(300,300))):t.put(chrome(m,9) if 'gem' in n else W,x,1070,None if 'gem' in n else m);t.write(n,x,1462,'terminal',30);x+=m.shape[1]+22
    t.put(W,20,1530,tribal(520,170));t.put(chrome(spike(110),10),570,1500);t.put(chrome(hazard(100),8),830,1500);t.put(W,1080,1520,paw(70));t.put(chrome(chain(520,44),8),1250,1540);t.put(studs(520,112),1250,1640);t.put(W,20,1750,rows('?',700,3,34));t.put('#0b0b0c',800,1730,lace(110,210));t.save(out,0)

def _test3(out='swag-elements-2.png'):
    y,x=np.mgrid[0:600,0:480].astype('f4');f=np.dstack([.3+.5*x/480,.4+.4*y/600,.6-.3*x/480]).astype('f4');cv2.circle(f,(240,260),130,(.85,.65,.52),-1)
    for q in(200,285):cv2.circle(f,(q,240),16,(.1,.1,.1),-1)
    t=Canvas(1800,1920,'#4a4e54');W='#ffffff'
    for i,(n,g) in enumerate((('marble',marble(f)),('manga',manga(f)),('split',split(f,18,8)),('water',water(480,600)),('leopard',leopard(480,600)),('checker',checker(480,600,60,wave=40)),('gradient',gradient(480,600,'#2b1055','#ff5fb8','#ffe66b')),('poolroom',poolroom(480,600)[0]))):t.put(resize(g,190,238),20+i*222,20);t.write(n,20+i*222,266,'terminal',30)
    t.put(sun(140),20,330);t.put('#ff7ad9',320,400,gridfloor(420,200));t.put(column(110,330),770,320);t.put(W,880,310,palm(360));t.put(orb(90),1190,330);t.put(orb(70,'#d8fbff',.8),1210,530);t.put(chrome(dolphin(360),12),1400,330)
    t.put(W,20,700,cloud(420,200));t.put(door(f,170,330),470,680);t.put(daisy(130,f),760,700);t.put(gems(heart(130),15),1040,690);t.put(gems(text('LUXE','sans-bold',130),11,'#ffffff'),1310,690);t.put(glitter(butterfly(300)),1320,840)
    t.put(bow(330),20,1080);t.put(pearls([(400,1120),(520,1260),(700,1290),(860,1120)],16,size=(1800,1920)),0,0);t.put(doily(150),900,1070);t.put(oval(f,220,290),1230,1080)
    for i,c in enumerate('KID'):t.put(block(c,110,('#e8322b','#2a6fe8','#2fb14a')[i]),1480+i*100,1100+(i%2)*20,angle=(i-1)*7)
    t.put(rainbow(150),1480,1260);t.put(W,20,1460,resize(speedlines(900,900,450,450),340,340));t.put(liquid(420,360,3,110,.15,26),400,1440);t.put(W,860,1450,globe(160));t.put(W,1230,1470,wavy(text('ACID','wide',110),24,260));t.put('#b8ff2a',1230,1640,melt(text('DRIP','condensed',150),110))
    t.save(out,0)
if __name__=='__main__':
    if '--test2' in sys.argv:_test3(sys.argv[-1] if sys.argv[-1].endswith('.png') else 'swag-elements-2.png');sys.exit()
    if '--test' in sys.argv:_test2(sys.argv[2] if len(sys.argv)>2 else 'swag-elements.png')
