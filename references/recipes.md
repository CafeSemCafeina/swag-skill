# Recipes 1 to 7

Styles 8 to 21 are in `recipes-swag.md`, 22 to 32 in `recipes-dream.md`.

## Setup

```bash
pip install -q numpy opencv-python-headless pillow onnxruntime   # add --break-system-packages if pip asks
python3 <skill>/scripts/collage.py --test elements.png            # sheet with every element
```
On first use, `cutout()` downloads a ~170 MB model from GitHub. Offline, use framed photos or draw the mask with `fix_mask(np.zeros(...), add=[...])`.

Every script starts like this:
```python
import sys; sys.path.insert(0,'<skill>/scripts')
from collage import *
```

## Functions

| Group | Functions |
|---|---|
| Input | `load(p)`, `assess(x)`, `develop(x,strength,warm)`, `crop(x,w,h,box)`, `frames(video,folder)`, `contact_sheet([(tag,photo)],out)` |
| Cutout | `cutout(x)`, `fix_mask(m,remove,add)`, `hair(x,m,zone)` |
| Treatment | `green`, `photocopy`, `halftone`, `dither(x,levels,block)`, `pixelate`, `night`, `cold`, `duotone(x,dark,light)` |
| Shape (mask) | `star`, `sparkle`, `symbols('+.@O*x')`, `dots(mask,width)`, `ornament(name)`, `trace(photo)`, `barcode`, `spray(m)`, `text` |
| Card (image, mask) | `window`, `alert`, `touch_menu`, `cursor`, `player`, `framed`, `scribbled`, `filmstrip`, `label`, `ransom`, `chrome(m)` |
| Canvas | `put`, `sticker`, `outline`, `stroke`, `rays`, `write`, `target`, `connect`, `grain`, `dust`, `fold`, `scanlines`, `save` |
| Check | `compare_sheet([pngs],out)`, `zoom(png,box,out,scale)` |

`box` is `(x0,y0,x1,y1)` in photo px, or fractions from 0 to 1. `t.put()` takes a photo, a card, or a color plus a mask: `t.put('#ffffff',x,y,star(90))`. It also takes `angle`, `shadow`, `glow`, `op`. In `write`, `fit_width=1350` makes the title fit.

**Ready ornaments:** `vines`, `flower`, `barbed`, `stars`, all drawn in code. A PNG at `me/ornaments/name.png` becomes `ornament('name')`.

**The person's own ornament:** `trace(crop of a tattoo, drawing or lace)`, then `dots(...)`. This is what gives a piece its own identity.

**Box coordinates in the HUD:** if the background is `crop(x,1440,1800,(0,270,1080,1620))`, the scale is 1080/1440 = 0.75, so photo px = canvas px * 0.75 (+270 on y).

## 1. Green diary
```python
t=Canvas(background=green(load(LANDSCAPE)))
t.put('#124d21',980,-40,dots(np.rot90(ornament('vines')),540,10.5,3.7))
t.put('#ffffff',-40,900,dots(ornament('vines'),900,10,3,True))
x=load(MAIN);s=.8;w,h=int(x.shape[1]*s),int(x.shape[0]*s)
t.sticker(green(resize(x,w,h),.6,.3),resize(cutout(x),w,h),1440-w,1800-h+60)
t.put(green(crop(load(SIDE1),600,570),.7),70,96)
t.put(green(crop(load(SIDE2),300,360),.7),60,1300)
t.put('#124d21',290,690,symbols('+.@O*.O.+'))
t.save('green-1.png',.016)
```

## 2. Windows
```python
x=load(MAIN);t=Canvas(background=cold(crop(x,1440,1800),.6))
t.put(window(dither(crop(x,600,440,(.3,.3,.7,.5)),4,2),600,440,'stare_43.bmp',tools=True,palette=True,status='1 object selected'),50,90,shadow=.5)
for i in range(6): t.put(alert('Photo too good.\nSave anyway?','OK'),690+i*38,1120+i*46,shadow=.35)
t.put(touch_menu(),380,1010); t.put(cursor(8),620,890)
t.scanlines(.05); t.save('windows.png',.03)
```
Person stepping out of the window: paste the window with the photo inside, then the same cutout on top at the same scale and position.

## 3. Photocopy zine
```python
t=Canvas(background='#c5161c'); t.put('#6d070b',0,0,np.clip(noise(1800,1440,[(300,.5),(60,.3),(4,.2)]),0,1)*.45)
t.rays(930,1010,1250,15,.1)
x=load(MAIN);w=1100;h=int(w*x.shape[0]/x.shape[1])
t.sticker(photocopy(resize(x,w,h),7,.42),resize(cutout(x),w,h),390,1800-h+120,16,'#f6f3ea',straight=9)
t.write('SHORT LINE',45,60,'marker',200,'#f3efe6',angle=3,shadow=.5,fit_width=1350)
for i,f in enumerate((SIDE1,SIDE2)): t.put(scribbled(photocopy(crop(load(f),390,250),6)),30,1150+i*285)
t.put(label('short line here','hand',52,'#f6f3ea','#111111',crooked=9),40,395,angle=5)
X=690
for q in ransom('LIVE',92):
    if q is None: X+=30; continue
    t.put(q[0],X,1600,q[1],angle=q[2],shadow=.35); X+=q[0].shape[1]+4
t.fold(860).dust(500,24); t.save('zine.png',.05)
```

## 4. HUD
```python
x=load(MAIN);t=Canvas(background=crop(x,1440,1800)); t.x=curve(t.x*.95,3.4,.45); t.scanlines(.1)
t.target(40,40,1400,1760,None,'#ff2d2d',3); t.target(500,600,1290,880,'#GLASSES',t=30)
t.connect((280,430),(500,700),l=3,node=6)
t.put(framed(dither(crop(x,400,200,(.4,.3,.9,.45)),4,2),6,'#2b4bff'),80,170)
t.put(label('GLASSES: ACCEPTED','terminal',38,'#0c0f0a','#b8ff5a',6),80,385)
t.write('SIGNAL: WEAK',1370,1690,'pixel',36,anchor='r'); t.save('hud.png',.05)
```

## 5. Scribbled diary
```python
t=Canvas(1440,2560,'#15120f'); t.put('#2a241d',0,0,np.clip(noise(2560,1440,[(500,.6),(4,.2)]),0,1)*.5)
x=load(MAIN);w,h=1000,1000;cx=(0,.12,1,.68);y=night(crop(x,w,h,cx),f=.3,sat=.7);m=crop(np.repeat(cutout(x)[...,None],3,2),w,h,cx)[...,0]
t.put(scribbled(y,'#f4f1ea',5),194,260); t.outline(m,220,286,'#f4f1ea',9)
t.put(framed(night(crop(load(SIDE1),560,640),f=.3),20,'#efeae0',96),80,1380,angle=-5,shadow=.6)
t.put(framed(night(crop(load(SIDE2),560,640),f=.3),20,'#efeae0',96),740,1480,angle=4,shadow=.6)
t.write('chapter 1',230,170,'hand',84,'#f4f1ea'); t.stroke([(240,268),(420,258),(640,272)],'#f4f1ea',6)
t.put('#f4f1ea',1210,1290,star(70,outline=7,irregular=.08)); t.save('diary.png',.04)
```

## 6. Digital gothic
```python
t=Canvas(background=duotone(crop(load(LANDSCAPE),1440,1800),'#040507','#5f7f9c',7,.6)); t.put('#000000',0,0,np.ones((1800,860),'f4')*.88)
t.put(photocopy(crop(load(MAIN),760,1000),6,.45,paper='#dfe8f2'),90,420,shadow=.8)
t.put('#dfe6ee',900,120,ornament('flower',440,850)); t.put(chrome(star(190,5,.3,12)),930,1330,shadow=.6)
t.write('no signal',110,170,'gothic',210,'#e9eef4'); t.put('#ffffff',820,330,sparkle(90,.06)); t.dust(500,40).save('gothic.png',.05)
```

## 7. Chrome editorial
```python
x=load(MAIN);t=Canvas(background='#eceae6'); t.write('noise',60,80,'didone',300,'#2417e6',fit_width=1320)
w=1200;h=int(w*x.shape[0]/x.shape[1]); t.sticker(resize(x,w,h),resize(cutout(x),w,h),120,1800-h+560,10)  # so o topo do cabelo encosta node title
f=crop(x,1500,330,(.1,.3,.95,.45)); p,q=torn(1500,330,'tb',34); t.put(f*q[...,None]+color('#f6f3ee')*(1-q[...,None]),-30,1180,p,angle=-2,shadow=.45)
t.put(chrome(star(240,5,.36,-12)),960,1340,shadow=.4); t.put('#111111',70,1690,barcode(200,60)); t.fold(900).save('editorial.png',.03)
```
Where the strip and the person land depends on the photo: build it, look, adjust.
