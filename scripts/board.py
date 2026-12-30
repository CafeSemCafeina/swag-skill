#!/usr/bin/env python3
"""One piece in layers, plus the board where the person changes it: photos, elements, texts, full piece.
  p=Piece('thorns',1440,1800,'#07110b'); p.photo('F1','Portrait','kept: main',img); p.layer('E1','Spider',mask_or_img,x,y,...); p.text('T1','soft',x,y,...)
  p.export('work')                   -> work/assets/*, work/flat.png, work/piece.json
  python3 board.py work              -> work/board.html, opens in any browser
  python3 board.py work urls.json    -> work/project/*.dc.html + canvas.json for a Design canvas. urls.json = {"E1.webp":"/_blob/..."}"""
import json,os,sys,html,math,datetime
import numpy as np,cv2
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import collage
from collage import *
from collage import blur,color
WEB={'pixel':('Silkscreen',400),'pixel-bold':('Silkscreen',700),'system':('Pixelify Sans',500),'terminal':('VT323',400),'condensed':('Anton',400),'sans':('Archivo',500),'sans-bold':('Archivo',800),'didone':('Bodoni Moda',700),'marker':('Permanent Marker',400),'hand':('Gochi Hand',400),'pen':('Reenie Beanie',400),'spray':('Rubik Wet Paint',400),'metal':('Metal Mania',400),'gothic':('Pirata One',400),'script':('Pinyon Script',400),'typewriter':('Special Elite',400),'wide':('Michroma',400),'mono':('Share Tech Mono',400)}
WORDS={'en':dict(photos='1 Photos',elements='2 Elements',texts='3 Texts',piece='4 Full piece',bring='Bring these to make it more yours',drop='Drop the file here',hint='Every item has a code. Move, resize or delete it in the full piece, or ask by code: "E3 smaller", "swap F2".',now='in the piece',alt='option',before='before',after='after'),
 'pt':dict(photos='1 Fotos',elements='2 Elementos',texts='3 Textos',piece='4 Peça completa',bring='Traga estes para ficar mais seu',drop='Solte o arquivo aqui',hint='Cada item tem um código. Mova, redimensione ou apague na peça completa, ou peça pelo código: "E3 menor", "troca a F2".',now='na peça',alt='opção',before='antes',after='depois')}
def _tile(im,m,shadow,glow,glow_color):
    """Bake shadow and glow into a transparent tile. Returns premultiplied color, alpha, padding."""
    p=80 if shadow or glow else 0;m=np.pad(np.asarray(m,'f4'),p);im=np.pad(np.asarray(im,'f4'),((p,p),(p,p),(0,0)),mode='edge') if p else np.asarray(im,'f4');h,w=m.shape;C=np.zeros((h,w,3),'f4');A=np.zeros((h,w),'f4')
    for f,c,b,dx,dy in((shadow,'#000000',18,6,14),(glow,glow_color,22,0,0)):
        if f:
            k=np.clip(blur(np.roll(m,(dy,dx),(0,1)),b)*f,0,1);C=C*(1-k[...,None])+color(c)*k[...,None];A=A*(1-k)+k
    a=m[...,None];return C*(1-a)+im*a,A*(1-m)+m,p
class Piece:
    def __init__(s,name,w=1440,h=1800,background='#0b0b0c',lang='en'):s.name,s.w,s.h,s.bg,s.lang=name,w,h,background,lang;s.items=[];s.photos=[];s.asks=[];s.options=[]
    def photo(s,id,title,note,after,before=None,used=True):
        """A photo as it enters the board. before = untreated version, to show the difference."""
        s.photos.append(dict(id=id,title=title,note=note,after=after,before=before,used=used));return s
    def layer(s,id,title,im,x,y,m=None,angle=0,op=1.,shadow=0,glow=0,glow_color='#ffffff',origin='code',kind='element',lock=False):
        """im = photo, (image,mask) card, or color plus mask. x,y = top left corner. lock = texture over everything."""
        if isinstance(im,tuple):im,m=im
        if m is None:m=np.ones(im.shape[:2],'f4')
        if not(isinstance(im,np.ndarray) and im.ndim==3):im=np.broadcast_to(color(im),m.shape+(3,)).copy()
        c,a,p=_tile(im,m,shadow,glow,glow_color);s.items.append(dict(t='layer',id=id,title=title,x=float(x-p),y=float(y-p),w=a.shape[1],h=a.shape[0],angle=angle,op=op,origin=origin,kind=kind,lock=lock,c=c,a=a));return s
    def text(s,id,string,x,y,font='sans',size=60,ink='#ffffff',angle=0,align='left',width=None,glow='',options=(),extrude=None):
        """Live text, editable on the board. width is needed for center and right. options = [(string,font,size)] shown beside it. extrude = (color, depth) for hard 3D letters."""
        s.items.append(dict(t='text',id=id,s=string,x=x,y=y,font=font,size=size,ink=ink,angle=angle,align=align,width=width,glow=glow,extrude=extrude));s.options+=[dict(id=f'{id}{"bcdefgh"[i]}',s=o[0],font=o[1],size=o[2],ink=ink) for i,o in enumerate(options)];return s
    def lettering(s,id,string,font,size,options=()):
        """Words that were deformed and drawn as an element: list them here so the board still shows what they say, plus other lines to choose from."""
        s.options+=[dict(id=id+k,s=o[0],font=o[1],size=o[2],ink='#ffffff',on=not k) for k,o in zip(['']+list('bcdefgh'),[(string,font,size),*options])];return s
    def ask(s,id,title,why):
        """Something only the person can bring: a playlist screenshot, a frame they saved, a logo."""
        s.asks.append(dict(id=id,title=title,why=why));return s
    def flat(s):
        t=Canvas(s.w,s.h,s.bg)
        for i in s.items:
            if i['t']=='layer':
                c,a=i['c'],i['a'];x,y=i['x'],i['y']
                if i['angle']:
                    h,w=a.shape;M=cv2.getRotationMatrix2D((w/2,h/2),i['angle'],1);k,q=abs(M[0,0]),abs(M[0,1]);W,H=int(h*q+w*k)+2,int(h*k+w*q)+2;M[0,2]+=W/2-w/2;M[1,2]+=H/2-h/2;c=cv2.warpAffine(c,M,(W,H),flags=1);a=cv2.warpAffine(a,M,(W,H),flags=1);x-=(W-w)/2;y-=(H-h)/2
                x,y=int(round(x)),int(round(y));h,w=a.shape;x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,s.w),min(y+h,s.h)
                if x1>x0 and y1>y0:o=i['op'];k=a[y0-y:y1-y,x0-x:x1-x,None]*o;d=t.x[y0:y1,x0:x1];d[:]=d*(1-k)+c[y0-y:y1-y,x0-x:x1-x]*o
            else:
                m=collage.text(i['s'],i['font'],i['size'],align=i['align'],margin=0,leading=1.);X=i['x']+{'left':0,'center':.5,'right':1.}[i['align']]*((i['width'] or 0)-m.shape[1]);F=collage.font(i['font'],i['size'])
                for k in range((i.get('extrude') or (0,0))[1],0,-2):t.put(i['extrude'][0],X+k,i['y']+k,m,angle=i['angle'])
                t.put(i['ink'],X,i['y'],m,angle=i['angle'],glow=.9 if i['glow'] else 0,glow_color=i['glow'] or '#000000')
        return t.x.clip(0,1)
    def export(s,folder):
        A=os.path.join(folder,'assets');os.makedirs(A,exist_ok=True)
        def webp(f,c,a=None,side=None,light=False):
            if a is None:im=Image.fromarray((np.clip(c,0,1)*255).astype('u1'))
            else:u=np.where(a[...,None]>1e-3,c/np.maximum(a[...,None],1e-3),0);im=Image.fromarray((np.clip(np.dstack([u,a]),0,1)*255).astype('u1'),'RGBA')
            if side:im.thumbnail((side,side),Image.LANCZOS)
            im.save(os.path.join(A,f),quality=40 if light else 90,alpha_quality=10 if light else 100,method=5);return f
        J=dict(name=s.name,w=s.w,h=s.h,bg=s.bg,lang=s.lang,photos=[],items=[],options=s.options,asks=s.asks)
        for q in s.photos:J['photos'].append(dict(id=q['id'],title=q['title'],note=q['note'],used=q['used'],after=webp(q['id']+'.webp',q['after'],side=1100),before=webp(q['id']+'-before.webp',q['before'],side=1100) if q['before'] is not None else None,ratio=q['after'].shape[1]/q['after'].shape[0]))
        for i in s.items:
            k={a:b for a,b in i.items() if a not in('c','a')}
            if i['t']=='layer':g=float((i['c']@np.array([.299,.587,.114],'f4')).sum()/max(float(i['a'].sum()),1e-3));k['dark']=g<.22;k['src']=webp(i['id']+'-layer.webp' if i['kind']=='photo' else i['id']+'.webp',i['c'],None if i['a'].min()>.999 else i['a'],light=i['lock'])
            else:
                F=collage.font(i['font'],1000);a,d=F.getmetrics();top=min(F.getbbox(l or 'x')[1] for l in i['s'].split('\n')[:1])/1000;k['css_y']=i['y']-i['size']*((1-(a+d)/1000)/2+top)
            J['items'].append(k)
        json.dump(J,open(os.path.join(folder,'piece.json'),'w'),ensure_ascii=False,indent=1);collage.save(s.flat(),os.path.join(folder,'flat.png'));return sorted(os.listdir(A))
E_=html.escape
def _fonts(names):
    d={}
    for n in names:f,w=WEB[n];d.setdefault(f,set()).add(w)
    return '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'+'&amp;'.join('family='+f.replace(' ','+')+(':wght@'+';'.join(map(str,sorted(w))) if w!={400} else '') for f,w in sorted(d.items()))+'&amp;display=swap">'
def _piece(J,u):
    o=[]
    for i in J['items']:
        r=f" transform: rotate({-i['angle']}deg);" if i['angle'] else ''
        if i['t']=='layer':o.append(f'<img src="{u(i["src"])}" alt="{E_(i["id"]+" "+i["title"])}"{" data-locked" if i["lock"] else ""} style="position: absolute; left: {i["x"]:.0f}px; top: {i["y"]:.0f}px; width: {i["w"]}px; height: {i["h"]}px; opacity: {i["op"]};{r}{" pointer-events: none;" if i["lock"] else ""}">')
        else:
            f,w=WEB[i['font']];g=f" text-shadow: 0 0 24px {i['glow']}, 0 0 8px {i['glow']};" if i['glow'] else (' text-shadow: '+', '.join(f"{k}px {k}px 0 {i['extrude'][0]}" for k in range(2,i['extrude'][1]+1,2))+';' if i.get('extrude') else '');b=f" width: {i['width']}px;" if i['width'] else ''
            o.append(f'<div style="position: absolute; left: {i["x"]:.0f}px; top: {i["css_y"]:.0f}px;{b} font-family: \'{f}\'; font-weight: {w}; font-size: {i["size"]}px; line-height: 1; color: {i["ink"]}; text-align: {i["align"]}; white-space: pre-line;{g}{r}">{E_(i["s"])}</div>')
    return f'<div style="position: relative; width: {J["w"]}px; height: {J["h"]}px; background: {J["bg"]}; overflow: hidden">\n'+'\n'.join(o)+'\n</div>'
BASE='box-sizing: border-box; padding: 72px; background: #101312; color: #f1efe9; font-family: Archivo, sans-serif; font-weight: 500; font-size: 30px; line-height: 1.35; display: flex; flex-direction: column; gap: 48px'
def _head(t,p=''):return f'<h1 style="margin: 0; font-family: Anton, sans-serif; font-weight: 400; font-size: 104px; line-height: 1.1">{E_(t)}</h1>'+(f'\n<p style="margin: 0; max-width: 1100px">{E_(p)}</p>' if p else '')
def _cap(id,t,n,on=True):return f'<div><b style="font-weight: 800; color: {"#ffd21f" if on else "#a9b0ab"}">{E_(id)}</b> <b style="font-weight: 800">{E_(t)}</b><br><span style="color: #c3c8c3; font-size: 26px">{E_(n)}</span></div>'
def sections(J,u):
    W=WORDS[J['lang']];S={};G='display: grid; grid-template-columns: repeat({}, minmax(0, 1fr)); gap: 44px; align-items: start'
    c=[]
    for q in J['photos']:
        im=lambda f,l:f'<img src="{u(f)}" alt="{E_(q["id"]+" "+q["title"]+" "+l)}" style="display: block; width: 100%; height: 460px; object-fit: contain; object-position: left bottom">'
        c.append(f'<div style="display: flex; flex-direction: column; gap: 16px{"; grid-column: span 2" if q["before"] else ""}">'+(f'<div style="{G.format(2).replace("44px","16px")}">{im(q["before"],W["before"])}{im(q["after"],W["after"])}</div>' if q['before'] else im(q['after'],''))+_cap(q['id'],q['title'],(W['before']+' / '+W['after']+': ' if q['before'] else '')+q['note']+(', '+W['now'] if q['used'] else ', '+W['alt']),q['used'])+'</div>')
    S['Photos']=(W['photos'],1440,f'<div style="width: 1440px; {BASE}">\n{_head(W["photos"],W["hint"])}\n<div style="{G.format(3)}">\n'+'\n'.join(c)+'\n</div>\n</div>')
    c=[f'<div style="display: flex; flex-direction: column; gap: 16px"><div style="height: 330px; background: {"#dfe3dc" if i.get("dark") else "#26332b"}; display: flex; align-items: center; justify-content: center"><img src="{u(i["src"])}" alt="{E_(i["id"]+" "+i["title"])}" style="max-width: 92%; max-height: 300px; object-fit: contain"></div>{_cap(i["id"],i["title"],i["origin"])}</div>' for i in J['items'] if i['t']=='layer' and i['kind']=='element']
    a=[f'<div style="display: flex; flex-direction: column; gap: 16px"><div data-picture-slot="contain" style="width: 100%; height: 330px; box-sizing: border-box; border: 4px dashed #ffd21f; background: #1c201e; color: #ffd21f; display: flex; align-items: center; justify-content: center; text-align: center">{E_(W["drop"])}</div>{_cap(q["id"],q["title"],q["why"])}</div>' for q in J['asks']]
    S['Elements']=(W['elements'],1440,f'<div style="width: 1440px; {BASE}">\n{_head(W["elements"])}\n<div style="{G.format(3)}">\n'+'\n'.join(c)+'\n</div>'+(f'\n<h2 style="margin: 0; font-family: Anton, sans-serif; font-weight: 400; font-size: 60px; line-height: 1.15; color: #ffd21f">{E_(W["bring"])}</h2>\n<div style="{G.format(3)}">\n'+'\n'.join(a)+'\n</div>' if a else '')+'\n</div>')
    def tx(i,on):f,w=WEB[i['font']];return f'<div style="display: flex; flex-direction: column; gap: 14px"><div style="font-family: \'{f}\'; font-weight: {w}; font-size: {min(i["size"],150)}px; line-height: 1.1; color: {i["ink"]}; white-space: pre-line{"; background: #dfe3dc; padding: 14px 20px; align-self: flex-start" if color(i["ink"]).mean()<.3 else ""}">{E_(i["s"])}</div>{_cap(i["id"],W["now"] if on else W["alt"],f,on)}</div>'
    S['Texts']=(W['texts'],1100,f'<div style="width: 1100px; {BASE}">\n{_head(W["texts"])}\n'+'\n'.join([tx(i,True) for i in sorted([i for i in J['items'] if i['t']=='text']+[i for i in J['options'] if i.get('on')],key=lambda i:i['id'])]+[tx(i,False) for i in J['options'] if not i.get('on')])+'\n</div>')
    S['Main']=(W['piece'],J['w'],_piece(J,u));return S
def build(folder,urls=None):
    J=json.load(open(os.path.join(folder,'piece.json'),encoding='utf-8'));u=(lambda f:urls[f]) if urls else(lambda f:'assets/'+f);S=sections(J,u);F=_fonts({i['font'] for i in J['items']+J['options'] if 'font' in i}|{'condensed','sans','sans-bold'})
    if not urls:
        b=''.join(f'<section>{x}</section>' for _,_,x in S.values());p=os.path.join(folder,'board.html');open(p,'w',encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><title>{E_(J["name"])}</title>{F}<style>body{{margin:0;background:#e9ebe8;display:flex;gap:80px;padding:80px;align-items:flex-start;width:max-content}}</style>{b}');return p
    P=os.path.join(folder,'project');os.makedirs(P,exist_ok=True);C=dict(v=3,createdOnFiles=dict(v=1,at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')),title=J['name'],launch=dict(view='canvas'),pages=[],boards={},order=[],notes={},designSystems=[]);x=0
    n=lambda k,c:math.ceil(k/c);H=dict(Photos=460+n(sum(2 if q['before'] else 1 for q in J['photos']),3)*640,Elements=300+n(sum(i['t']=='layer' and i['kind']=='element' for i in J['items']),3)*500+(130+n(len(J['asks']),3)*520 if J['asks'] else 0),Texts=330+sum(min(i['size'],150)*1.1*(i['s'].count('\n')+1)+162 for i in J['items']+J['options'] if 'font' in i),Main=J['h'])
    for k,(t,w,b) in S.items():
        h=int(H[k]);b=b.replace('box-sizing: border-box; padding: 72px;',f'min-height: {h}px; box-sizing: border-box; padding: 72px;',1);f=k+'.dc.html';C['boards'][f]=dict(x=x,y=0,w=w,h=h,title=t);C['order'].append(f);x+=w+80
        open(os.path.join(P,f),'w',encoding='utf-8').write(f'<!doctype html>\n<html lang="{"pt-BR" if J["lang"]=="pt" else "en"}">\n<head>\n<meta charset="utf-8">\n<title>{E_(t)}</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n{F}\n<style>\nbody{{margin:0}}\n</style>\n</helmet>\n{b}\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{{"$preview":{{"width":{w},"height":{h}}}}}\'>\nclass Component extends DCLogic {{\nrenderVals() {{\nreturn {{}};\n}}\n}}\n</script>\n</body>\n</html>\n')
    C['order']=['Main.dc.html']+[f for f in C['order'] if f!='Main.dc.html'];json.dump(C,open(os.path.join(P,'canvas.json'),'w',encoding='utf-8'),ensure_ascii=False);return P
if __name__=='__main__':print(build(sys.argv[1],json.load(open(sys.argv[2])) if len(sys.argv)>2 else None) if len(sys.argv)>1 else __doc__)
