"""Digital collage library. Images: numpy float32 RGB 0-1. Masks: float32 0-1.
Usage: see references/recipes.md. Run `python3 collage.py --test` for a sheet of every element."""
import os,math,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageOps

HERE=os.path.dirname(os.path.abspath(__file__))
FONTS=os.path.join(HERE,'..','assets','fonts')
NAMES={'pixel': 'silkscreen-latin-400-normal', 'pixel-bold': 'silkscreen-latin-700-normal', 'system': 'pixelify-sans-latin-500-normal', 'terminal': 'vt323-latin-400-normal', 'condensed': 'anton-latin-400-normal', 'sans': 'archivo-latin-500-normal', 'sans-bold': 'archivo-latin-800-normal', 'didone': 'bodoni-moda-latin-700-normal', 'marker': 'permanent-marker-latin-400-normal', 'hand': 'gochi-hand-latin-400-normal', 'pen': 'reenie-beanie-latin-400-normal', 'spray': 'rubik-wet-paint-latin-400-normal', 'metal': 'metal-mania-latin-400-normal', 'gothic': 'pirata-one-latin-400-normal', 'script': 'pinyon-script-latin-400-normal', 'typewriter': 'special-elite-latin-400-normal', 'wide': 'michroma-latin-400-normal', 'mono': 'share-tech-mono-latin-400-normal'}
CACHE=os.environ.get('SWAG_CACHE',os.path.expanduser('~/.cache/swag-skill'))
MODEL='https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx'
rng=np.random.default_rng(7)

def color(c):
    if isinstance(c,str):c=c.lstrip('#');return np.array([int(c[i:i+2],16)/255 for i in(0,2,4)],'f4')
    return np.array(c,'f4')
def _ellipse(n):return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def blur(x,s):return cv2.GaussianBlur(x,(0,0),s) if s>0 else x
def noise(h,w,scales):
    """Sum of smooth noises: scales=[(size_px,weight),...]"""
    n=np.zeros((h,w),'f4')
    for s,a in scales:
        n+=a*cv2.resize(rng.standard_normal((max(2,int(h/s)+2),max(2,int(w/s)+2))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
    return n

# ---------- input ----------
def load(p):
    """Open a photo, honoring EXIF rotation."""
    return np.asarray(ImageOps.exif_transpose(Image.open(p)).convert('RGB')).astype('f4')/255
def save(x,p):Image.fromarray((np.clip(x,0,1)*255).astype('u1')).save(p)
def resize(x,w,h):
    return cv2.resize(x,(int(w),int(h)),interpolation=cv2.INTER_AREA if x.shape[1]>w else cv2.INTER_CUBIC).clip(0,1)
def crop(x,w,h,box=None):
    """Cut box=(x0,y0,x1,y1), in px or fractions if all <=1, and fill w x h without distortion."""
    H,W=x.shape[:2];x0,y0,x1,y1=box or(0,0,W,H)
    if max(x0,y0,x1,y1)<=1:x0,x1,y0,y1=x0*W,x1*W,y0*H,y1*H
    cw,ch=x1-x0,y1-y0
    if cw/ch>w/h:n=ch*w/h;x0+=(cw-n)/2;x1=x0+n
    else:n=cw*h/w;y0+=(ch-n)/2;y1=y0+n
    return resize(x[max(0,int(y0)):int(y1),max(0,int(x0)):int(x1)].copy(),w,h)
def contact_sheet(items,out,side=300,cols=6):
    """Numbered contact sheet. items=[(tag,path_or_array)]"""
    n=math.ceil(len(items)/cols);S=Image.new('RGB',(cols*(side+4),n*(side+4)))
    for i,(r,f) in enumerate(items):
        x=load(f) if isinstance(f,str) else f;im=ImageOps.contain(Image.fromarray((x*255).astype('u1')),(side,side))
        ImageDraw.Draw(im).text((5,3),str(r),fill=(255,0,0),font_size=22,stroke_width=2,stroke_fill=(255,255,255));S.paste(im,(i%cols*(side+4),i//cols*(side+4)))
    S.save(out)
def frames(video,folder,step=.75,prefix='q'):
    """Save the sharpest frame of every `step` seconds. Returns [(tag,path)]."""
    os.makedirs(folder,exist_ok=True);c=cv2.VideoCapture(video);fps=c.get(5) or 30;m={};i=0
    while 1:
        ok,x=c.read()
        if not ok:break
        b=int(i/fps/step);g=cv2.cvtColor(cv2.resize(x,None,fx=360/x.shape[1],fy=360/x.shape[1]),cv2.COLOR_BGR2GRAY);s=cv2.Laplacian(g,cv2.CV_64F).var()
        if b not in m or s>m[b][0]:m[b]=(s,i,x)
        i+=1
    out=[]
    for b in sorted(m):
        _,i,x=m[b];p=f'{folder}/{prefix}_{i}.png';cv2.imwrite(p,x);out.append((f'{prefix}_{i}',p))
    return out

# ---------- cutout ----------
_sess=None
def cutout(x,cutoff=.35):
    """Mask of the main subject: person, pet or object. Downloads the model (~170 MB) on first use. Always check with zoom()."""
    global _sess
    import onnxruntime as ort
    if _sess is None:
        p=os.path.join(CACHE,'isnet.onnx')
        if not os.path.exists(p):
            os.makedirs(CACHE,exist_ok=True);subprocess.run(['curl','-fsSL','-o',p+'.tmp',MODEL],check=True);os.replace(p+'.tmp',p)
        _sess=ort.InferenceSession(p)
    e=(cv2.resize(x,(1024,1024),interpolation=cv2.INTER_AREA)-.5).transpose(2,0,1)[None].astype('f4')
    o=_sess.run(None,{_sess.get_inputs()[0].name:e})[0][0,0];o=(o-o.min())/(o.max()-o.min()+1e-6)
    a=cv2.resize(o,x.shape[1::-1],interpolation=cv2.INTER_CUBIC).clip(0,1).astype('f4')
    n,l,st,_=cv2.connectedComponentsWithStats((a>cutoff).astype('u1'))
    if n>2:
        k=1+int(np.argmax(st[1:,4]));a*=blur(cv2.dilate((l==k).astype('f4'),_ellipse(15)),3).clip(0,1)
    return np.clip((a-cutoff*.6)/(.9-cutoff*.6),0,1)
def fix_mask(a,remove=(),add=(),smooth=3):
    """Fix a mask by hand with polygons in photo px. Clears leftover background, fills holes."""
    for ps,v in((add,1),(remove,0)):
        for p in ps:
            m=cv2.fillPoly(np.zeros(a.shape,'u1'),[np.array(p,'i4')],1).astype('f4');m=blur(m,smooth);a=a*(1-m)+v*m
    return a.astype('f4')
def hair(x,a,zone,limit=.46):
    """Dark hair on a light background: inside the zone polygons, keep only what is dark."""
    z=np.zeros(a.shape,'u1');[cv2.fillPoly(z,[np.array(p,'i4')],1) for p in zone];z=blur(z.astype('f4'),6)
    return np.maximum(a*(1-z),np.clip((limit-x.max(2))/.2,0,1)*z).astype('f4')

# ---------- photography ----------
def assess(x):
    """Technical check of the photo, as a list of notes to guide the person. Never judges looks."""
    H,W=x.shape[:2];g=gray(resize(x,800,800*H/W));a=[]
    if min(H,W)<1000:a.append(f'low resolution ({W}x{H}): use it small or ask for the original file')
    n=cv2.Laplacian((g*255).astype('u1'),cv2.CV_64F).var()
    if n<45:a.append('soft focus: works as photocopy, halftone or at a small size')
    if (g>.965).mean()>.12:a.append('large blown-out area: good for a dreamy mood, bad for print')
    if np.median(g)<.2:a.append('dark: develop() helps; gothic, HUD and diary suit it')
    if g.std()<.13:a.append('low contrast: develop() or photocopy()')
    return a or ['technically good']
def develop(x,strength=1.,warm=0.):
    """Improve the PHOTO, not the person: exposure, color, local contrast, sharpness. Never alters face or body."""
    x=x.clip(0,1).astype('f4');m=x.reshape(-1,3).mean(0);x=x*(1+(m.mean()/(m+1e-4)-1)*.3*strength)
    g=gray(x);a,b=np.percentile(g,(.6,99.4));x=((x-a*.8*strength)/max(.2,1-(a*.8+(1-b)*.8)*strength)).clip(0,1);md=float(np.median(gray(x)));x=x**(1+(np.clip(math.log(.45)/math.log(np.clip(md,.05,.95)),.62,1.35)-1)*.7*strength)
    g=gray(x);c=cv2.createCLAHE(1.6,(6,6)).apply((blur(g,2)*255).astype('u1')).astype('f4')/255;x=x*np.clip(1+.5*strength*(blur(c,4)/(blur(g,4)+.02)-1),.75,1.35)[...,None]  # smooth gain, no banding in skies
    k=max(1.,x.shape[1]/1400);x=x+.45*strength*(x-blur(x,1.4*k));return (x*np.array([1+.05*warm,1,1-.06*warm],'f4')).clip(0,1).astype('f4')

# ---------- treatments ----------
def green(x,strength=1.,glow=.42,haze=.05):
    """Nature diary: vivid greens, pale sky, old digicam glow. Skin untouched."""
    hsv=cv2.cvtColor(x.clip(0,1).astype('f4'),cv2.COLOR_RGB2HSV);h,s,v=[hsv[...,i] for i in range(3)]
    sw=np.clip(s/.16,0,1)*np.clip((blur(v,2)-.30)/.35,0,1)
    g=np.exp(-((h-88)/34)**2)*sw;b=np.exp(-((h-215)/32)**2)*sw;r=np.exp(-(np.minimum(h,360-h)/16)**2)*np.clip((s-.45)/.3,0,1)
    h=h+g*(98-h)*.38*strength-b*14;s=s*(1+.30*g*strength-.52*b-.16*r);v=v**.88+g*.07*strength+b*.10
    x=cv2.cvtColor(np.dstack([h%360,s.clip(0,1),v.clip(0,1)]).astype('f4'),cv2.COLOR_HSV2RGB)*(1-haze)+haze*np.array([.8,1,.86],'f4')
    return soft_glow(x,glow)
def soft_glow(x,f=.4):
    k=x.shape[1]/1440;x=1-(1-x)*(1-blur(np.clip(x-.42,0,1),6+26*k)*f);sf=blur(x,2+5*k)
    return (x*.8+np.maximum(x,sf)*.2).clip(0,1).astype('f4')
def gray(x,channel=None):
    """channel='r' lightens skin, 'b' makes it dramatic."""
    return x[...,'rgb'.index(channel)] if channel else x@np.array([.3,.59,.11],'f4')
def curve(g,c=6,m=.5):
    f=lambda t:1/(1+np.exp(-c*(t-m)));return ((f(g)-f(0))/(f(1)-f(0))).astype('f4')
def photocopy(x,contrast=8,mid=.45,grain=.12,black='#0c090b',paper='#eeeae0',channel=None):
    """Photocopy: high contrast, local edges, grain."""
    g=gray(x,channel);k=x.shape[1]/1000;g=np.clip(g+.3*(g-blur(g,28*k))+.35*(g-blur(g,1.5)),0,1);g=curve(g,contrast,mid)
    g=np.clip(g+grain*noise(*g.shape,[(1.6,.7),(3,.3)])*(1-abs(2*g-1)*.6),0,1)[...,None];return (color(black)*(1-g)+color(paper)*g).astype('f4')
def duotone(x,dark,light,contrast=5,mid=.5):
    g=curve(gray(x),contrast,mid)[...,None];return (color(dark)*(1-g)+color(light)*g).astype('f4')
def halftone(x,step=9,angle=35,dark='#0c090b',light='#eeeae0',contrast=5,mid=.48):
    """Print halftone."""
    H,W=x.shape[:2];g=curve(gray(x),contrast,mid);yy,xx=np.mgrid[0:H,0:W].astype('f4');t=math.radians(angle);f=math.pi/step
    u=xx*math.cos(t)+yy*math.sin(t);v=-xx*math.sin(t)+yy*math.cos(t);p=.5+.25*(np.cos(2*f*u)+np.cos(2*f*v))
    m=np.clip((g-p)*step*.55+.5,0,1)[...,None];return (color(dark)*(1-m)+color(light)*m).astype('f4')
def dither(x,levels=2,block=3,colors=('#0a0a0c','#f4f6fb')):
    """Black and white broken into pixels with ordered dithering. Great inside windows."""
    H,W=x.shape[:2];g=curve(gray(resize(x,W//block,H//block)),6,.5);B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+.03
    b=np.tile(B,(g.shape[0]//4+1,g.shape[1]//4+1))[:g.shape[0],:g.shape[1]];q=(np.floor(g*(levels-1)+b).clip(0,levels-1)/(levels-1)).astype('f4')
    q=cv2.resize(q,(W,H),interpolation=cv2.INTER_NEAREST)[...,None];return (color(colors[0])*(1-q)+color(colors[1])*q).astype('f4')
def pixelate(x,block=14):
    H,W=x.shape[:2];return cv2.resize(resize(x,max(1,W//block),max(1,H//block)),(W,H),interpolation=cv2.INTER_NEAREST)
def night(x,tint='#3a3025',f=.55,sat=.55):
    """Dark, warm and muted (scribbled diary)."""
    g=gray(x)[...,None];y=(g*(1-sat)+x*sat)**1.25;return (y*(1-f*.35)+y*color(tint)*f*.9+color(tint)*.05).clip(0,1).astype('f4')
def cold(x,f=1.):
    """Night flash blue."""
    g=gray(x)[...,None];y=curve(g*.5+x*.5,5,.5);return (y*np.array([1-.26*f,1-.10*f,1+.10*f],'f4')+np.array([0,.012,.04],'f4')*f).clip(0,1).astype('f4')

# ---------- shapes and text ----------
class _D:
    """Antialiased drawing: ImageDraw at 3x, returns a mask."""
    def __init__(s,w,h):s.S=3;s.w,s.h=int(w),int(h);s.im=Image.new('L',(s.w*3,s.h*3),0);s.d=ImageDraw.Draw(s.im)
    def poly(s,p,v=255):s.d.polygon([(a*3,b*3) for a,b in p],fill=v)
    def line(s,p,l,v=255):s.d.line([(a*3,b*3) for a,b in p],fill=v,width=max(1,int(l*3)),joint='curve')
    def circle(s,x,y,r,l=None):s.d.ellipse([(x-r)*3,(y-r)*3,(x+r)*3,(y+r)*3],**({'outline':255,'width':int(l*3)} if l else {'fill':255}))
    def rect(s,x0,y0,x1,y1,r=0,l=None):s.d.rounded_rectangle([x0*3,y0*3,x1*3,y1*3],r*3,**({'outline':255,'width':int(l*3)} if l else {'fill':255}))
    def m(s):return np.asarray(s.im.resize((s.w,s.h),Image.LANCZOS)).astype('f4')/255
def font(n,t):
    """n = alias in NAMES, or path to the person's own font file."""
    return ImageFont.truetype(os.path.join(FONTS,NAMES[n]+'.woff2') if n in NAMES else n,int(t),layout_engine=ImageFont.Layout.BASIC)  # BASIC avoids unreadable ligatures
def text(s,f='sans',t=40,stretch=1.,leading=1.1,align='left',margin=6,fit_width=None):
    """Text mask (accepts \\n and accents). fit_width = size the text to fit N px."""
    if fit_width:t=t*(fit_width-2*margin)/max(1,ImageDraw.Draw(Image.new('L',(8,8))).multiline_textbbox((0,0),s,font=font(f,t))[2]*stretch)
    F=font(f,t);b=ImageDraw.Draw(Image.new('L',(8,8))).multiline_textbbox((0,0),s,font=F,spacing=t*(leading-1),align=align)
    im=Image.new('L',(int(b[2]-b[0])+2*margin,int(b[3]-b[1])+2*margin),0);ImageDraw.Draw(im).multiline_text((margin-b[0],margin-b[1]),s,font=F,fill=255,spacing=t*(leading-1),align=align)
    if stretch!=1:im=im.resize((int(im.width*stretch),im.height),Image.LANCZOS)
    return np.asarray(im).astype('f4')/255
def star(r,points=5,inner=.42,angle=0,irregular=0,outline=None):
    R=r*1.25;d=_D(2*R,2*R);p=[]
    for k in range(points*2):
        q=(r if k%2==0 else r*inner)*(1+irregular*rng.uniform(-1,1));t=math.radians(angle)-math.pi/2+math.pi*k/points;p.append((R+q*math.cos(t),R+q*math.sin(t)))
    d.line(p+p[:2],outline) if outline else d.poly(p)
    return d.m()
def sparkle(r,thin=.13):
    d=_D(2*r,2*r);p=[(r+(r if k%2==0 else r*thin)*math.sin(k*math.pi/4),r-(r if k%2==0 else r*thin)*math.cos(k*math.pi/4)) for k in range(8)];d.poly(p);return d.m()
def chrome(m,radius=14):
    """Turn a mask into metal. Returns (image,mask)."""
    b=(m>.5).astype('u1');d=cv2.distanceTransform(np.pad(b,1),cv2.DIST_L2,5)[1:-1,1:-1];h=blur(np.sqrt(np.clip(1-(1-np.clip(d/radius,0,1))**2,0,1))*radius,2.2)
    gy=cv2.Sobel(h,5,0,1)/8*1.5;gx=cv2.Sobel(h,5,1,0)/8*1.5;n=1/np.sqrt(1+gx**2+gy**2);yy=np.mgrid[0:m.shape[0],0:m.shape[1]][0]/m.shape[0]
    u=np.clip(.5+.5*(-gy*n*.85-gx*n*.25)+.1*np.sin(yy*9-gx*n*5),0,1);ks=[0,.16,.3,.43,.485,.53,.66,.8,.92,1]
    cs=np.array([[.03,.03,.05],[.2,.2,.23],[.68,.7,.74],[.97,.97,.97],[.08,.08,.11],[.2,.21,.26],[.55,.57,.62],[.93,.94,.95],[1,1,1],[.76,.78,.83]])
    return np.dstack([np.interp(u,ks,cs[:,i]) for i in range(3)]).astype('f4'),blur(m,.6)
def spray(m,softness=7):
    """Grainy spray-paint edge."""
    return ((blur(m,softness)+.0)>rng.random(m.shape)).astype('f4')
def ornament(n='vines',w=900,h=520):
    """Line ornament drawn in code: vines, flower, barbed, stars. Or a name in me/ornaments, or a path to a PNG mask."""
    me=os.path.join(os.environ.get('SWAG_HOME',os.path.join(HERE,'..','me')),'ornaments',n+'.png');n=me if os.path.exists(me) else n
    if os.path.exists(n):return np.asarray(Image.open(n).convert('L')).astype('f4')/255
    d=_D(w,h);l=max(5,h/52)
    def spiral(x,y,r,a,s,v=1.6):
        p=[(x+s*0+r*(1-t)*math.cos(a+s*t*v*2*math.pi)-r*math.cos(a),y+r*(1-t)*math.sin(a+s*t*v*2*math.pi)-r*math.sin(a)) for t in np.linspace(0,.93,90)];d.line(p,l);d.circle(*p[-1],l*1.3)
    def leaf(x,y,t,a):
        p=[(x+t*u*math.cos(a)-k*t*.24*math.sin(math.pi*u)*math.sin(a),y+t*u*math.sin(a)+k*t*.24*math.sin(math.pi*u)*math.cos(a)) for k,us in((1,np.linspace(0,1,20)),(-1,np.linspace(1,0,20))) for u in us];d.poly(p)
    if n=='vines':
        f=lambda x:h*.5+h*.17*math.sin(x/w*2.1*math.pi);d.line([(x,f(x)) for x in np.linspace(w*.04,w*.96,160)],l*1.2)
        for k,u in enumerate(np.linspace(.12,.9,6)):
            x=w*u;y=f(x);c=1 if k%2 else -1;spiral(x,y,h*(.17+.05*(k%3)),math.pi/2*c,c);leaf(x+w*.05,f(x+w*.05),h*.21,-c*1.0);leaf(x+w*.02,f(x+w*.02),h*.13,c*2.3)
    elif n=='flower':
        cx,cy,R=w/2,h*.42,min(w,h)*.4
        for k in range(6):
            a=k*math.pi/3-math.pi/2;b=lambda u,s:(cx+R*(u*math.cos(a)-s*.3*math.sin(math.pi*u**.8)*math.sin(a)),cy+R*(u*math.sin(a)+s*.3*math.sin(math.pi*u**.8)*math.cos(a)));d.line([b(u,1) for u in np.linspace(.08,1,24)]+[b(u,-1) for u in np.linspace(1,.08,24)],l);d.line([b(u,0) for u in(.12,.62)],l*.7)
        d.line([(cx,cy+R*.2),(cx-R*.1,cy+R),(cx+R*.15,h*.99)],l*1.2);leaf(cx,cy+R*1.05,R*.8,-.5)
    elif n=='barbed':
        for s_ in(1,-1):d.line([(x,h/2+s_*h*.022*math.sin(x/w*26*math.pi)+h*.1*math.sin(x/w*2*math.pi)) for x in np.linspace(0,w,400)],l*.8)
        for x in np.linspace(w*.06,w*.94,9):
            y=h/2+h*.1*math.sin(x/w*2*math.pi)
            for a in(1.0,2.1,-1.0,-2.1):d.poly([(x-l,y),(x+l,y),(x+h*.17*math.cos(a),y+h*.17*math.sin(a))])
    else:
        for x,y,t in((.2,.5,.42),(.5,.36,.28),(.72,.6,.36),(.9,.25,.16)):
            p=[(w*x+h*t*(1 if k%2==0 else .4)*math.sin(k*math.pi/5+.2),h*y-h*t*(1 if k%2==0 else .4)*math.cos(k*math.pi/5+.2)) for k in range(10)];d.line(p+p[:2],l)
    return d.m()
def trace(x,limit=.6,window=61):
    """Extract dark linework (tattoo, drawing, lace) as a mask, to become an ornament."""
    x=resize(x,900,900*x.shape[0]/x.shape[1]);r=blur(x[...,0].copy(),1.5);b=blur(cv2.dilate(r,np.ones((window,window))),window/2);return ((r/b)<limit).astype('f4')
def dots(m,w,step=10,radius=3.4,square=False,cutoff=.36):
    """Turn a mask into a dot grid of width w."""
    n=max(4,int(w/step));g=cv2.resize(m,(n,int(n*m.shape[0]/m.shape[1])),interpolation=cv2.INTER_AREA)>cutoff;d=_D((n+1)*step,(g.shape[0]+1)*step)
    for j,i in zip(*np.nonzero(g)):
        x,y=(i+1)*step,(j+1)*step;d.rect(x-radius,y-radius,x+radius,y+radius) if square else d.circle(x,y,radius)
    return d.m()
def symbols(s,t=20,l=2.8,vao=16):
    """* hollow star, + solid star, O o rings, . dot, @ spiral, x sparkle."""
    d=_D(len(s)*(t*1.3+vao)+t*3,t*5);cx=t*1.5;cy=t*2.5
    for c in s:
        if c in'*+':
            r=t*(1 if c=='*' else .55);p=[(cx+(r if k%2==0 else r*.42)*math.sin(k*math.pi/5),cy-(r if k%2==0 else r*.42)*math.cos(k*math.pi/5)) for k in range(10)]
            d.line(p+p[:2],l) if c=='*' else d.poly(p)
        elif c in'oO':d.circle(cx,cy+(t*.6 if c=='o' else -t*.35),t*(.36 if c=='o' else .55),l)
        elif c=='.':d.circle(cx,cy,l*.9)
        elif c=='@':d.line([(cx+t*.95*k/160*math.cos(5.2*math.pi*k/160),cy+t*.95*k/160*math.sin(5.2*math.pi*k/160)) for k in range(161)],l)
        elif c=='x':d.poly([(cx+(t*1.15 if k%2==0 else t*.2)*math.sin(k*math.pi/4),cy-(t*1.15 if k%2==0 else t*.2)*math.cos(k*math.pi/4)) for k in range(8)])
        cx+=(t*1.3+vao)*(.62 if c in'.o+' else 1)
    return d.m()
def barcode(w,h):
    d=_D(w,h);x=0
    while x<w-6:l=float(rng.choice([2,3,4,7]));d.rect(x,0,x+l,h);x+=l+float(rng.choice([2,3,5]))
    return d.m()
def torn(w,h,sides='bt',strength=30,core=10):
    """Torn paper. Returns (paper_mask,photo_mask); sides: t b l r."""
    yy,xx=np.mgrid[0:h,0:w].astype('f4');d=np.full((h,w),1e3,'f4')
    for q,dist in(('t',yy),('b',h-1-yy),('l',xx),('r',w-1-xx)):
        if q in sides:d=np.minimum(d,dist-strength+noise(h,w,[(160,.45),(42,.25),(11,.12),(3,.05)])*strength)
    return np.clip(d+.5,0,1),np.clip((d-core*(1+.7*noise(h,w,[(30,.6),(7,.4)])))/1.6,0,1)

# ---------- ready-made cards: return (image,mask) for Canvas.put ----------
def _solid(w,h,c):return np.ones((int(h),int(w),3),'f4')*color(c)
def _paint(im,m,c,x=0,y=0):
    h,w=m.shape;x,y=int(x),int(y);x0,y0=max(0,x),max(0,y);x1,y1=min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1>x0 and y1>y0:a=m[y0-y:y1-y,x0-x:x1-x,None];s=im[y0:y1,x0:x1];s[:]=s*(1-a)+(c if getattr(c,'ndim',1)==3 else color(c))*a
def framed(x,border=14,c='#ffffff',base=None,radius=0):
    """Bordered photo; base>border makes a polaroid; radius rounds corners."""
    h,w=x.shape[:2];b=base or border;im=_solid(w+2*border,h+border+b,c);im[border:border+h,border:border+w]=x;d=_D(im.shape[1],im.shape[0]);d.rect(0,0,d.w-1,d.h-1,radius);return im,d.m()
def scribbled(x,c='#f4f1ea',l=4,passes=3):
    """Photo with a hand-scribbled frame."""
    h,w=x.shape[:2];p=26;im=np.pad(x,((p,p),(p,p),(0,0)),mode='edge');d=_D(w+2*p,h+2*p)
    for _ in range(passes):
        j=lambda:float(rng.uniform(-8,8));q=[(p,p),(p+w,p),(p+w,p+h),(p,p+h),(p,p)]
        for a,b in zip(q,q[1:]):
            ux,uy=np.sign(b[0]-a[0])*rng.uniform(4,20),np.sign(b[1]-a[1])*rng.uniform(4,20);d.line([(a[0]-ux+j(),a[1]-uy+j()),((a[0]+b[0])/2+j()*.6,(a[1]+b[1])/2+j()*.6),(b[0]+ux+j(),b[1]+uy+j())],l*rng.uniform(.5,1))
    m=d.m();im=im*(1-m[...,None])+color(c)*m[...,None];a=np.zeros(m.shape,'f4');a[p:-p,p:-p]=1;return im,np.maximum(a,m)
def filmstrip(photos,w,h,paper='#0b0b0c',hole='#f2f0ea'):
    """Film strip. w,h = size of each frame."""
    n=len(photos);g=16;b=52;im=_solid(n*(w+g)+g,h+2*b,paper)
    for i,x in enumerate(photos):im[b:b+h,g+i*(w+g):g+i*(w+g)+w]=crop(x,w,h)
    d=_D(im.shape[1],im.shape[0])
    for x in range(10,im.shape[1]-24,44):
        for y in(13,h+b+13):d.rect(x,y,x+24,y+26,5)
    _paint(im,d.m(),hole)
    return im,np.ones(im.shape[:2],'f4')
def label(s,f='sans-bold',t=44,background='#ffffff',ink='#0a0a0a',pad=12,crooked=0):
    """Text strip; crooked>0 looks cut with scissors."""
    m=text(s,f,t,margin=pad+4);h,w=m.shape;d=_D(w,h);j=lambda:float(rng.uniform(0,crooked));d.poly([(j(),j()),(w-j(),j()),(w-j(),h-j()),(j(),h-j())]);im=_solid(w,h,background);_paint(im,m,ink);return im,d.m()
def ransom(s,t=70):
    """Ransom note letters, one scrap each. Returns [(image,mask,angle)], None for a space."""
    P=[('#ffffff','#111111'),('#111111','#ffffff'),('#c8231c','#ffffff'),('#e9dfc6','#1a1a1a'),('#8d8d8a','#111111')];F=['sans-bold','didone','typewriter','condensed','marker'];o=[]
    for c in s:
        if c==' ':o.append(None);continue
        a,b=P[rng.integers(5)];o.append((*label(c,F[rng.integers(5)],t*rng.uniform(.8,1.2),a,b,8,6),float(rng.uniform(-9,9))))
    return o
RETRO=dict(body='#c3c3c3',bar='#10108a',title='#ffffff',light='#ffffff',shadow='#7b7b7b',ink='#111111')
PINK=dict(body='#d9d6da',bar='#d2a9cf',title='#ffffff',light='#ffffff',shadow='#b0679c',ink='#c43f88')
BLUE=dict(body='#ece9d8',bar='#2456dd',title='#ffffff',light='#ffffff',shadow='#0d2f9c',ink='#111111')
def _bevel(im,x0,y0,x1,y1,k,theme,baixo=False,e=3):
    a,b=(theme['shadow'],theme['light']) if baixo else(theme['light'],theme['shadow']);x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    if k is not None:im[y0:y1,x0:x1]=color(k)
    im[y0:y0+e,x0:x1]=color(a);im[y0:y1,x0:x0+e]=color(a);im[y1-e:y1,x0:x1]=color(b);im[y0:y1,x1-e:x1]=color(b)
def window(x=None,w=600,h=440,title='untitled',menu=('File','Edit','View','Help'),status=None,palette=False,tools=False,theme=RETRO,e=1.):
    """Generic retro window (original drawing, no logos). x = photo inside. e = interface scale."""
    B=int(46*e);Mn=int(38*e) if menu else 0;R=int(36*e) if status else 0;P=int(84*e) if palette else 0;T=int(92*e) if tools else 0;p=int(9*e)
    WW,HH=w+T+2*p+6,h+B+Mn+R+P+2*p+6;im=_solid(WW,HH,theme['body']);_bevel(im,0,0,WW,HH,None,theme);im[6:B,6:WW-6]=color(theme['bar'])
    _paint(im,text(title,'system',26*e),theme['title'],14*e,(B-26*e)/2-1)
    for i,s in enumerate('x_' if WW<340 else 'xo_'):
        q=int(28*e);x0=WW-12-(i+1)*(q+4);y0=int((B+6-q)/2);_bevel(im,x0,y0,x0+q,y0+q,theme['body'],theme);d=_D(q,q);u=q*.3
        d.line([(u,u),(q-u,q-u)],2.4*e) if s=='x' else None;d.line([(q-u,u),(u,q-u)],2.4*e) if s=='x' else None
        d.rect(u*.9,u*.9,q-u*.9,q-u*.9,0,2*e) if s=='o' else None;d.rect(u,q-u*1.2,q-u,q-u*.8) if s=='_' else None;_paint(im,d.m(),theme['ink'],x0,y0)
    xx=16*e
    for s in menu or():m=text(s,'system',22*e);_paint(im,m,theme['ink'],xx,B+(Mn-m.shape[0])/2);xx+=m.shape[1]+12*e
    X,Y=p+T,B+Mn+p;_bevel(im,X-3,Y-3,X+w+3,Y+h+3,'#ffffff',theme,True)
    if x is not None:im[Y:Y+h,X:X+w]=crop(x,w,h)
    if T:
        q=int(40*e)
        for k in range(14):
            x0,y0=p+(k%2)*(q+2),Y+(k//2)*(q+2)
            if y0+q>Y+h:break
            _bevel(im,x0,y0,x0+q,y0+q,theme['body'],theme,k==4);d=_D(q,q);u=q*.26;v=q-u;l=2*e
            [lambda:d.poly([(u,v),(q*.35,u),(v,q*.4),(q*.6,v)]),lambda:d.rect(u,u,v,v,0,l),lambda:d.poly([(u,q*.6),(q*.5,u),(v,q*.42),(q*.52,v)]),lambda:(d.circle(q*.45,q*.55,q*.22),d.line([(q*.6,q*.4),(v,u)],l)),lambda:d.line([(u,v),(v,u)],l*2),lambda:(d.circle(q*.44,q*.44,q*.18,l),d.line([(q*.57,q*.57),(v,v)],l*1.6)),lambda:d.line([(q*.5,u*.8),(q*.5,v)],l*3),lambda:(d.circle(q*.35,q*.35,l),d.circle(q*.6,q*.3,l),d.circle(q*.45,q*.55,l),d.circle(q*.65,q*.62,l),d.circle(q*.3,q*.7,l)),lambda:d.line([(u,u),(v,v)],l),lambda:d.line([(u,v),(q*.35,u),(q*.65,v),(v,u)],l),lambda:d.rect(u*.8,u*1.2,q-u*.8,q-u*1.2,0,l),lambda:d.line([(u,v),(u,q*.4),(q*.55,u),(v,v),(u,v)],l),lambda:d.circle(q*.5,q*.5,q*.24,l),lambda:d.rect(u,u,v,v,q*.12,l)][k]();_paint(im,d.m(),theme['ink'],x0,y0)
    if P:
        cs='000000 7f7f7f 7b0f12 7c7a16 147a1c 137b7b 121a80 7a167c 7d7a45 0f3f3c 2a86e8 1c3f80 5a22e0 7b4316 ffffff c3c3c3 e5191c f7ee2b 2ee23a 2be5ea 1c2cf0 ea2ce8 f8f59a 35e58c 9bf4f2 8683e6 ee1f7a f28648'.split();q=int(30*e);y0=HH-R-P+int(8*e)
        for k,c in enumerate(cs):
            x0=p+int(8*e)+(k%14)*(q+4);yy=y0+(k//14)*(q+4)
            if x0+q<WW-8:_bevel(im,x0,yy,x0+q,yy+q,'#'+c,theme,True,2)
    if R:_bevel(im,p,HH-R-2,WW-p,HH-8,None,theme,True,2);_paint(im,text(status,'system',20*e),theme['ink'],p+10,HH-R+2*e)
    return im,np.ones(im.shape[:2],'f4')
def alert(msg,button='OK',title='Warning',w=460,theme=RETRO,e=1.,icon='!'):
    m=text(msg,'system',25*e,leading=1.25);h=int(max(m.shape[0],70*e)+110*e);im,a=window(None,int(max(w,m.shape[1]+130*e)),h,title,None,theme=theme,e=e);W=im.shape[1];B=int(46*e);im[B+4:-6,6:-6]=color(theme['body'])
    d=_D(66*e,60*e);d.poly([(33*e,2),(64*e,56*e),(2,56*e)]);_paint(im,d.m(),'#f5d90a',24*e,B+26*e);t=text(icon,'sans-bold',36*e);_paint(im,t,'#111111',57*e-t.shape[1]/2,B+44*e)
    _paint(im,m,theme['ink'],108*e,B+30*e);b=text(button,'system',25*e);bw=b.shape[1]+50*e;x0=(W-bw)/2;y0=im.shape[0]-64*e;_bevel(im,x0,y0,x0+bw,y0+42*e,theme['body'],theme);_paint(im,b,theme['ink'],x0+25*e,y0+(42*e-b.shape[0])/2);return im,a
def touch_menu(items=('Select','Select all','Paste'),t=30):
    ms=[text(i,'sans',t) for i in items];h=int(t*2.1);w=sum(m.shape[1]+44 for m in ms);im=_solid(w,h+16,'#1b1b1d');d=_D(w,h+16);d.rect(0,0,w-1,h,12);d.poly([(w*.5-16,h-1),(w*.5+16,h-1),(w*.5,h+15)]);x=0
    for i,m in enumerate(ms):
        _paint(im,m,'#f5f5f5',x+22,(h-m.shape[0])/2);x+=m.shape[1]+44
        if i<len(ms)-1:im[:h,x-1:x+1]=color('#4a4a4e')
    return im,d.m()
def cursor(t=5,hand=False):
    """Pixel mouse arrow, t = pixel size."""
    A=['X...........','XX..........','XoX.........','XooX........','XoooX.......','XooooX......','XoooooX.....','XooooooX....','XoooooooX...','XooooooooX..','XoooooXXXXX.','XooXooX.....','XoX.XooX....','XX..XooX....','X....XooX...','.....XooX...','......XX....']
    a=np.array([[0 if c=='.' else 1 for c in l] for l in A],'f4');v=np.array([[1 if c=='o' else 0 for c in l] for l in A],'f4');k=np.ones((t,t),'f4');v=np.kron(v,k);return np.repeat(v[...,None],3,2),np.kron(a,k)
def player(cover,track,artist,w=520,pos=.35,times=('1:07','3:51')):
    """Generic music card, unbranded."""
    h=int(w*.38);im=_solid(w,h,'#17171a');c=int(h*.52);im[18:18+c,18:18+c]=crop(cover,c,c);x=c+40;_paint(im,text(track,'sans-bold',w*.055),'#ffffff',x,22);_paint(im,text(artist,'sans',w*.045),'#a8a8ad',x,22+w*.075)
    d=_D(w,h);y=h*.66;d.rect(18,y,w-18,y+5,2);_paint(im,d.m(),'#55555b');d=_D(w,h);z=18+(w-36)*pos;d.rect(18,y,z,y+5,2);d.circle(z,y+2.5,8);cx=w/2;cy=h*.84;d.rect(cx-12,cy-14,cx-4,cy+14);d.rect(cx+4,cy-14,cx+12,cy+14)
    for s in(-1,1):d.poly([(cx+s*60,cy-12),(cx+s*84,cy),(cx+s*60,cy+12)]);d.rect(min(cx+s*86,cx+s*91),cy-12,max(cx+s*86,cx+s*91),cy+12)
    _paint(im,d.m(),'#ffffff')
    for t,xx in zip(times,(18,w-18)):m=text(t,'sans',w*.034);_paint(im,m,'#a8a8ad',xx-6 if xx==18 else xx-m.shape[1]+6,y+12)
    a=_D(w,h);a.rect(0,0,w-1,h-1,22);return im,a.m()

# ---------- canvas ----------
class Canvas:
    def __init__(s,w=1440,h=1800,background='#ffffff'):
        s.w,s.h=w,h;s.x=(crop(background,w,h) if isinstance(background,np.ndarray) else _solid(w,h,background)).copy()
    def put(s,im,x,y,m=None,angle=0,op=1.,shadow=0,glow=0,glow_color='#ffffff'):
        """Paste im (photo, color or (image,mask)) with its corner at x,y. angle in degrees; shadow/glow = strength 0-1."""
        if isinstance(im,tuple):im,m=im
        if m is None:m=np.ones(im.shape[:2],'f4')
        if not(isinstance(im,np.ndarray) and im.ndim==3):im=np.broadcast_to(color(im),m.shape+(3,)).copy()
        im,m=im.astype('f4'),np.asarray(m,'f4')
        if angle:
            h,w=m.shape;M=cv2.getRotationMatrix2D((w/2,h/2),angle,1);c,q=abs(M[0,0]),abs(M[0,1]);W,H=int(h*q+w*c)+2,int(h*c+w*q)+2;M[0,2]+=W/2-w/2;M[1,2]+=H/2-h/2
            im=cv2.warpAffine(im,M,(W,H),flags=3,borderMode=cv2.BORDER_REPLICATE).clip(0,1);m=cv2.warpAffine(m,M,(W,H),flags=1).clip(0,1);x-=(W-w)/2;y-=(H-h)/2
        x,y=int(round(x)),int(round(y))
        for f,c,b,dx,dy in((shadow,'#000000',16,6,14),(glow,glow_color,20,0,0)):
            if f:p=70;s._blit(None,blur(np.pad(m,p),b)*f,x-p+dx,y-p+dy,color(c))
        s._blit(im,m*op,x,y);return s
    def _blit(s,im,m,x,y,c=None):
        h,w=m.shape;x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,s.w),min(y+h,s.h)
        if x1<=x0 or y1<=y0:return
        a=m[y0-y:y1-y,x0-x:x1-x,None];b=c if im is None else im[y0-y:y1-y,x0-x:x1-x];d=s.x[y0:y1,x0:x1];d[:]=d*(1-a)+b*a
    def sticker(s,im,m,x,y,border=12,c='#fbfcf7',angle=0,straight=0,shadow=.4):
        """Cutout with a paper border. straight>0 simplifies the edge (scissors); small holes are ignored."""
        p=border+30;m=np.pad(m,p);im=np.pad(im,((p,p),(p,p),(0,0)),mode='edge');b=cv2.morphologyEx((m>.35).astype('u1'),cv2.MORPH_OPEN,_ellipse(5));b=cv2.morphologyEx(cv2.dilate(b,_ellipse(2*border+1)),cv2.MORPH_CLOSE,_ellipse(41))
        cs,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);b[:]=0
        cv2.fillPoly(b,[cv2.approxPolyDP(k,straight,True) if straight else k for k in cs if cv2.contourArea(k)>2000],1);f=np.clip((blur(b.astype('f4'),2.5)-.5)*3+.5,0,1);a=m*f;y2=(_solid(m.shape[1],m.shape[0],c)*(1-a[...,None])+im*a[...,None])
        return s.put(y2,x-p,y-p,f,angle=angle,shadow=shadow)
    def outline(s,m,x,y,c='#ffffff',l=8,gap=26,jitter=5,smooth=9):
        """Loose pen line around the subject."""
        p=gap+20;b=cv2.dilate((np.pad(m,p)>.4).astype('u1'),_ellipse(2*gap+1));b=(blur(b.astype('f4'),smooth)>.5).astype('u1');cs,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k=max(cs,key=cv2.contourArea)[:,0].astype('f4')
        t=noise(1,len(k),[(60,1)])[0]*jitter;k=k+np.c_[t,np.roll(t,37)]+[x-p,y-p];inner=(k[:,0]>-l)&(k[:,0]<s.w+l)&(k[:,1]>-l)&(k[:,1]<s.h+l);H,W=m.shape
        outside=((k[:,0]-x<=2)|(k[:,0]-x>=W-2)|(k[:,1]-y>=H-2));ok=inner&~outside
        if (~ok).any():i=int(np.argmax(~ok));k=np.roll(k,-i,0);ok=np.roll(ok,-i)
        d=_D(s.w,s.h);start=None
        for i in range(len(k)+1):
            if i<len(k) and ok[i]:start=i if start is None else start
            elif start is not None:
                if i-start>30:d.line([tuple(q) for q in k[start:i:3]],l)
                start=None
        return s.put(c,0,0,d.m())
    def stroke(s,pts,c='#ffffff',l=6,dry=.3):
        """Pen stroke through the points."""
        P=np.array(pts,'f4');n=len(P);o=[]
        for i in range(n-1):
            a,b,q,e=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
            for t in np.linspace(0,1,30):o.append(tuple(.5*((2*b)+(-a+q)*t+(2*a-5*b+4*q-e)*t*t+(-a+3*b-3*q+e)*t**3)))
        d=_D(s.w,s.h);d.line(o,l);[d.circle(*o[k],l/2) for k in(0,-1)];m=d.m()*np.clip(1.05+dry*noise(s.h,s.w,[(3,.8)]),0,1);return s.put(c,0,0,m)
    def rays(s,x,y,r,n=13,inner=.12,c='#0a0a0a',irregular=.35,angle=0):
        d=_D(s.w,s.h);p=[]
        for k in range(2*n):q=(r*(1-irregular*rng.random()) if k%2==0 else r*inner);t=math.radians(angle)+math.pi*k/n;p.append((x+q*math.cos(t),y+q*math.sin(t)))
        d.poly(p);return s.put(c,0,0,d.m())
    def write(s,t,x,y,f='sans',size=40,c='#ffffff',angle=0,anchor='l',**k):
        """anchor: l left, c center, r right."""
        q={a:k.pop(a) for a in('stretch','leading','align','fit_width') if a in k};m=text(t,f,size,**q);x-={'l':0,'c':m.shape[1]/2,'r':m.shape[1]}[anchor];return s.put(c,x,y,m,angle=angle,**k)
    def target(s,x0,y0,x1,y1,tag=None,c='#ff2d2d',l=4,ink='#ffffff',f='pixel',t=24):
        """Tracking box with a tag (HUD)."""
        d=_D(s.w,s.h);d.rect(x0,y0,x1,y1,0,l);s.put(c,0,0,d.m())
        if tag:im=label(tag,f,t,c,ink,6);s.put(im,x0,y0-im[0].shape[0]+2)
        return s
    def connect(s,*pts,c='#ffffff',l=2,node=0):
        d=_D(s.w,s.h);d.line(pts,l);[d.circle(*p,node) for p in pts if node];return s.put(c,0,0,d.m())
    def grain(s,f=.02):
        n=noise(s.h,s.w,[(1.3,.8),(2.6,.35)]);s.x=(s.x+n[...,None]*f*(1.15-s.x.mean(2,keepdims=True))*1.4).clip(0,1).astype('f4');return s
    def dust(s,n=300,scratches=16,c='#efeae0'):
        a=np.zeros((s.h,s.w),'f4')
        for _ in range(scratches):x,y=int(rng.uniform(0,s.w)),int(rng.uniform(0,s.h));cv2.line(a,(x,y),(x+int(rng.normal(0,14)),y+int(rng.uniform(60,420))),float(rng.uniform(.12,.38)),1,cv2.LINE_AA)
        for _ in range(n):cv2.circle(a,(int(rng.uniform(0,s.w)),int(rng.uniform(0,s.h))),int(rng.choice([1,1,1,2])),float(rng.uniform(.2,.6)),-1,cv2.LINE_AA)
        return s.put(c,0,0,a)
    def fold(s,y):
        yy=np.arange(s.h)[:,None]+3*noise(s.h,s.w,[(300,.7),(20,.2)]);s.put('#000000',0,0,(np.exp(-((yy-y-9)/9)**2)*.16).astype('f4'));return s.put('#f0ece4',0,0,(np.exp(-((yy-y)/1.7)**2)*np.clip(.3+.3*noise(s.h,s.w,[(24,.8)]),0,1)*.7).astype('f4'))
    def scanlines(s,f=.06,step=4):s.x*=(1-f*((np.arange(s.h)//(step//2))%2))[:,None,None].astype('f4');return s
    def save(s,p,grain=.02):
        if grain:s.grain(grain)
        save(s.x,p);return p
def compare_sheet(paths,out,h=900):
    ims=[Image.open(c).convert('RGB') for c in paths];ims=[i.resize((int(i.width*h/i.height),h)) for i in ims];S=Image.new('RGB',(sum(i.width for i in ims)+12*(len(ims)-1),h),(20,20,20));x=0
    for i in ims:S.paste(i,(x,0));x+=i.width+12
    S.save(out)
def zoom(p,box,out,scale=1.):
    """Magnified crop of the finished piece, to check hair edges and text."""
    i=Image.open(p).crop(box);i.resize((int(i.width*scale),int(i.height*scale)),Image.LANCZOS).save(out)

def _test(out='elements.png'):
    y,x=np.mgrid[0:600,0:480].astype('f4');f=np.dstack([.3+.5*x/480,.4+.4*y/600,.6-.3*x/480]).astype('f4');cv2.circle(f,(240,260),130,(.85,.65,.52),-1);cv2.circle(f,(200,240),16,(.1,.1,.1),-1);cv2.circle(f,(285,240),16,(.1,.1,.1),-1)
    t=Canvas(1800,1500,'#4a4e54')
    for i,(n,g) in enumerate([('green',green),('photocopy',photocopy),('halftone',halftone),('dither',dither),('pixelate',pixelate),('night',night),('cold',cold),('duotone',lambda q:duotone(q,'#102b12','#d6ffb0'))]):t.put(g(resize(f,190,238)),20+i*222,20);t.write(n,20+i*222,266,'terminal',30)
    t.put(window(f,420,300,'collage.bmp',tools=True,palette=True,status='ready'),20,320,shadow=.4);t.put(alert('You look too good.\nContinue anyway?','Yes'),620,320,shadow=.4);t.put(window(f,300,200,'eye',theme=PINK,menu=None),1220,320,angle=-4,shadow=.4)
    t.put(touch_menu(),620,600);t.put(cursor(5),1130,560);t.put(player(f,'Track name','artist'),620,700,shadow=.4);t.put(framed(resize(f,200,220),14,base=54),1200,600,angle=6,shadow=.4);t.put(scribbled(resize(f,220,180)),1500,620);t.put(filmstrip([f,f,f],150,150),20,960,angle=2,shadow=.4)
    t.put(chrome(star(110,5,.38,8)),640,950);t.put('#ffffff',900,960,spray(star(90,5,.4)));t.put('#ffffff',1120,980,sparkle(80));t.put('#ffffff',1290,960,dots(ornament('flower',420,520),160,6,2.3));t.put('#ffffff',1470,980,dots(ornament('vines'),320,9,3,True));t.put('#ffffff',620,1230,symbols('+.@O*.O.+x'));t.put('#111111',1100,1250,barcode(180,60))
    X=20
    for q in ransom('collage'):t.put(q[0],X,1280,q[1],angle=q[2],shadow=.3);X+=q[0].shape[1]+2
    for i,n in enumerate(sorted(NAMES)):t.write(n,540+(i%6)*210,1362+(i//6)*42,n,23)
    t.target(1308,960,1436,1165,'#01');t.save(out,0)
if __name__=='__main__':
    import sys
    if '--test' in sys.argv:_test(sys.argv[2] if len(sys.argv)>2 else 'elements.png')
