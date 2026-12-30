# Recipes 22 to 32

Same setup and import as `recipes-swag.md` (`from swag import *`), same photo constants: `SELFIE`, `BODY`, `HAND`, `PET`, `OBJECT`, `GROUND`. Crop boxes are starting points: look at each photo and set them.

## Extra functions

| Group | Functions |
|---|---|
| Background | `gradient(w,h,*colors)`, `water(w,h,deep,light,scale)`, `poolroom(w,h)` (picture, horizon), `leopard(w,h)`, `checker(w,h,size,a,b,wave)`, `gridfloor(w,h,cells)` (mask), `speedlines(w,h,x,y)` (mask) |
| Photo | `marble(x,light,dark)`, `manga(x,step,mid)`, `ink(x,mask)` (portrait as manga, keeps the face), `split(x,d,slices)` |
| Shape (mask) | `palm(h,seed)`, `dolphin(w)`, `cloud(w,h,seed)`, `heart(r)`, `butterfly(w)`, `globe(r)`, `wavy(mask,amp,period)`, `melt(mask,length)`, `crayon(mask)` |
| Card (image, mask) | `sun(r)`, `column(w,h)`, `orb(r,color,glass)`, `door(x,w,h)`, `daisy(r,photo)`, `gems(mask,size,color)`, `glitter(mask,color)`, `bow(w)`, `pearls(points,r)`, `doily(r)`, `oval(x,w,h)`, `block(letter,size,color)`, `rainbow(r)`, `liquid(w,h,seed)` |

## 22. Vaporwave
```python
t=Canvas(background='#1b0b3f'); t.put(gradient(1440,1110,'#170a3a','#5b2a9b','#f266b3','#ffc08f'),0,0); t.put(sun(430),290,330,glow=.5,glow_color='#ffb0d8')
t.put('#5ff2ff',0,1110,gridfloor(1440,690,8,2.2),glow=.6,glow_color='#5ff2ff'); t.put('#1a0a35',-190,250,palm(1000,2)); t.put('#1a0a35',960,330,palm(900,5)[:,::-1]); t.put(column(210,900),40,820,shadow=.6)
x=load(SELFIE); m=cutout(x); h=int(1080*x.shape[0]/x.shape[1]); t.put(resize(marble(x,'#ffeaf2','#4b2a86'),1080,h),205,1830-h,resize(m,1080,h),shadow=.7); t.put(column(210,900),1190,820,shadow=.6)
t.put(window(duotone(crop(load(HAND),430,250),'#2b1055','#8ff7ff'),430,250,'mood.avi',menu=None,theme=PINK,e=1.1),60,560,shadow=.5); t.put(alert('Feelings not found.','Buy more',w=430,theme=PINK),930,980,shadow=.5)
t.write('S O F T   R E S E T',720,95,'didone',120,anchor='c',fit_width=1240,glow=.5,glow_color='#ff5fb8'); t.scanlines(.07).save('vaporwave.png',.035)
```

## 23. Seapunk
```python
t=Canvas(background=water(1440,1800,'#0587a8','#d9fff4',7.)); g=np.repeat(np.clip((np.arange(620)-40)/220,0,1)[:,None],1440,1).astype('f4'); t.put(checker(1440,620,95,'#0bd3d3','#073a78',14),0,1180,g)
t.put('#ffffff',90,40,tribal(1260,310),op=.9); c=np.zeros((1080,1080),'f4'); cv2.circle(c,(540,540),520,1,-1,cv2.LINE_AA); r=c.copy(); cv2.circle(r,(540,540),442,0,-1,cv2.LINE_AA); i=c-r
t.put(chrome(r,30),180,370,shadow=.7); x=crop(develop(load(SELFIE)),1080,1080); t.put((x*.5+duotone(x,'#04305e','#d5fff5',4.5,.42)*.5).astype('f4'),180,370,i)
t.put(chrome(dolphin(540),24),40,1120,angle=8,shadow=.6); t.put(chrome(dolphin(520)[:,::-1],24),880,1090,angle=-6,shadow=.6)
for a,b,q,z in((60,470,105,0),(1220,520,80,0),(1270,800,96,.85),(70,980,80,.85),(330,330,40,.85)): t.put(orb(q,'#e8ffff' if z else '#1fd8d0',z),a,b)
t.put(chrome(cv2.dilate(wavy(text('WET WIFI','wide',210,fit_width=1240),26,520),np.ones((9,9))),12),60,1520,shadow=.8); t.save('seapunk.png',.025)
```

## 24. Dreamcore
`GROUND` should be grass or plants. One calm sentence, slightly wrong.
```python
t=Canvas(background=gradient(1440,1800,'#4fa4ee','#a5d8ff','#fdf3e2'))
for a,b,w,h,s in((-260,330,860,360,1),(760,240,860,330,2),(980,-60,640,220,3)): t.put('#ffffff',a,b,cloud(w,h,s),op=.95)
y,x=np.mgrid[0:900,0:1440]; t.put(green(crop(develop(load(GROUND)),1440,900)),0,960,np.clip((y-120-70*np.sin(x/420+.6))/6,0,1).astype('f4')); t.put(door(soft_glow(develop(load(SELFIE),.5),.5),640,1120),330,440,shadow=.55)
for a,b,r,c in((30,1240,150,'#ffffff'),(1120,1330,170,'#ffd3ec'),(210,1560,120,'#fff2a8'),(980,1600,110,'#ffffff')): t.put(daisy(r,crop(develop(load(SELFIE)),300,300,(.32,.33,.52,.44)),14,c),a,b,shadow=.35)
t.put('#ff9fd0',70,700,butterfly(210),angle=14); t.write('you have been here before',720,96,'sans',92,anchor='c',glow=.9,glow_color='#2f78c4'); t.write('(it was a tuesday)',720,222,'sans',54,anchor='c',glow=.9,glow_color='#2f78c4'); t.x=soft_glow(t.x,.35); t.save('dreamcore.png',.03)
```

## 25. Liminal pool
The room is invented, so it is fine to stand in it. Never swap it for a real, recognizable place. Restraint is the style: one person, camera text, nothing else.
```python
r,hy=poolroom(); t=Canvas(background=(r*1.28).clip(0,1)); x=develop(load(BODY),.5); m=cutout(x); y,q=np.nonzero(m>.5); a,b,c,d=q.min(),y.min(),q.max(),int(y.min()+(y.max()-y.min())*.93); x,m=x[b:d,a:c],m[b:d,a:c]; w=int(530*m.shape[1]/m.shape[0]); x,m=resize(x,w,530),resize(m,w,530)
g=gray(x)[...,None]; x=((g*.45+x*.55)*np.array([.76,.87,.80])).astype('f4'); X,Y=830,855; v,u=np.mgrid[0:530,0:w].astype('f4'); s=(u+(9+v*.03)*np.sin(v/9)+6*np.sin(v/23)).astype('f4')
t.put(cv2.remap((x[::-1]*.55+color('#2fa79b')*.45).astype('f4'),s,v,1),X,Y+527,(cv2.remap(m[::-1].copy(),s,v,1)*np.clip(1-v/530*1.15,0,1)*.62).astype('f4')); t.put(x,X,Y,(m*np.clip((530-v+4*np.sin(u/13))/5,0,1)).astype('f4'))
t.x=split(t.x,3); t.write('REC',122,62,'terminal',74,shadow=.5); t.put('#ff3b30',70,84,np.asarray(orb(16)[1])); t.write('AM 3:33',1370,62,'terminal',74,anchor='r',shadow=.5); t.write('the pool is open. nobody else came.',1370,1662,'terminal',58,anchor='r',shadow=.5); t.scanlines(.10).save('liminal.png',.06)
```

## 26. McBling
```python
t=Canvas(background=leopard(1440,1800,'#ff9fd0','#e0559f','#3a1026',1.25)); t.put(framed(soft_glow(crop(develop(load(SELFIE),.5),960,1240),.2),26,'#ff3f9f'),214,250,shadow=.7); f=np.ones((1340,1060),'f4'); f[46:-46,46:-46]=0; t.put(gems(f,23,'#fff0fa'),190,226)
for a,b,q,an,c in((-40,130,430,-16,'#ff4fae'),(1080,60,360,18,'#b45cff'),(1130,840,250,-10,'#ff4fae')): t.put(glitter(butterfly(q),c),a,b,angle=an,shadow=.5)
t.put('#a30d55',1000,1040,heart(200),shadow=.7); t.put(gems(heart(190),20,'#ff86cc'),1010,1050); z=text('BROKE','sans-bold',330,fit_width=1180); t.put('#b3125f',130,1360,cv2.dilate(z,np.ones((25,25))),shadow=.8); t.put(gems(z,13,'#ffffff'),130,1360)
z=np.pad(text('but make it sparkle','script',170),16); t.put('#b3125f',720-z.shape[1]/2,1570,cv2.dilate(z,np.ones((19,19))),shadow=.6); t.put('#ffffff',720-z.shape[1]/2,1570,z)
for a,b,r in((250,290,90),(1160,330,70),(1210,1190,80),(700,235,50)): t.put('#ffffff',a-r,b-r,sparkle(r,.08),glow=1.)
t.save('mcbling.png',.03)
```

## 27. Kidcore
Place the crown by eye: find the top of the head first.
```python
t=Canvas(background='#6fd0ff'); t.put(checker(1440,1800,120,'#ffd21f','#ffe773'),0,1120); y=np.mgrid[0:120,0:1440][0]; t.put('#2fb14a',0,1090,crayon(np.clip((y-20-16*np.sin(np.arange(1440)/70))/4,0,1).astype('f4'))); t.put(rainbow(690),30,250)
x=develop(load(SELFIE),.7); m=cutout(x); h=int(1000*x.shape[0]/x.shape[1]); t.sticker(resize(x,1000,h),resize(m,1000,h),220,1800-h+30,20,straight=3,shadow=.5)
p=develop(load(PET)); n=cutout(p); h=int(480*p.shape[0]/p.shape[1]); t.sticker(resize(p,480,h),resize(n,480,h),-20,1800-h-20,14,angle=-8,straight=3)
for i,c in enumerate('NAP TIME'):
    if c!=' ': t.put(block(c,150,('#e8322b','#2a6fe8','#2fb14a','#ff8a1f','#7a3fd0')[i%5]),95+i*158,40+(i%3)*18,angle=(-7,5,-3,8)[i%4],shadow=.45)
t.put('#ffb300',1110,820,star(150,5,.55,-8),shadow=.5); t.write('good\njob!',1297,935,'hand',84,'#7a2b00',anchor='c',angle=-8,align='center',leading=.95); z=meme('future ceo (napping)',112,'hand','#e8322b','#ffffff',12); t.put(z,720-z[0].shape[1]/2,1640,shadow=.4); t.save('kidcore.png',.02)
```

## 28. Coquette
```python
t=Canvas(background='#fff3ee'); y,x=np.mgrid[0:1800,0:1440]; t.put('#f7bccb',0,0,(((x//60)%2)*.5+((y//60)%2)*.5).astype('f4'),op=.42); t.put(doily(700,'#fffaf6'),20,230,shadow=.35)
s=soft_glow(develop(load(SELFIE),.6),.4); t.put(oval(crop(s,820,1060),820,1060,22,'#f7c7d2'),310,400,shadow=.45); t.put(pearls([(720+436*np.sin(q),930-556*np.cos(q)) for q in np.linspace(0,6.283,240)],17),0,0); t.put(bow(640),400,130,shadow=.5)
for p,X,a in((PET,70,-8),(OBJECT,1070,8)): t.put(oval(crop(develop(load(p),.6),300,370),300,370,14,'#fffaf6'),X,1330,angle=a,shadow=.4); t.put(bow(150),X+75,1280,angle=a)
l=np.rot90(lace(130,1440)); t.put('#fffaf6',0,1690,l,shadow=.3); t.put('#fffaf6',0,-20,l[::-1],shadow=.3); t.write('delicate, but with wifi',720,1490,'script',150,'#b3476a',anchor='c',fit_width=690,glow=1.,glow_color='#fffaf6')
for a in(106,1246): t.put('#e58ba4',a,286,heart(44))
t.save('coquette.png',.02)
```

## 29. Breakcore
Tear the background first and the face last, lightly, so the person is still there. In `manga`, raise `mid` if the face goes blank.
```python
R='#ff1f3d'; C='#19e3ff'; t=Canvas(background='#ffffff'); t.put('#0b0b0c',0,0,speedlines(1440,1800,740,760,170,.44)); t.put(manga(crop(develop(load(HAND)),440,560),tone='#ff9fc0'),-20,50); t.put(manga(crop(develop(load(PET)),470,470),tone=C,mid=.35),1010,40); t.x=split(t.x,0,16,5)
x=develop(load(SELFIE),.6)**1.25; m=crop(np.dstack([cutout(x.astype('f4'))]*3),1180,1330)[...,0]; t.put(R,206,236,m); t.put(manga(crop(x.astype('f4'),1180,1330),step=9,mid=.46),160,210,m); t.put(framed(manga(crop(develop(load(SELFIE)),1300,320,(.2,.31,.86,.47)),step=8,tone=C),12,'#0b0b0c'),60,1180); t.x=split(t.x,8,4,12)
z=np.pad(text('BREAK','condensed',390,1.12),14); t.put('#0b0b0c',110,1388,cv2.dilate(z,np.ones((27,27))),angle=-4); t.put(R,110,1388,z,angle=-4); t.put(label('190 BPM / 0 HOURS','pixel-bold',52,C,'#0b0b0c',14),620,1700,angle=-3); t.put(label('do not perceive me','sans-bold',50,'#0b0b0c','#ffffff',14),30,1060,angle=-3)
t.write('!!',50,650,'condensed',300,R,angle=-10); t.put(smiley(96,'star',C),1180,1400,angle=12); t.save('breakcore.png',.03)
```

## 30. Acid graphics
The metal goes over the chest, never over the mouth: move the person up or the metal down.
```python
G='#c6ff1a'; t=Canvas(background='#070807'); g=np.repeat(np.clip((np.arange(900)-200)/380,0,1)[:,None],1440,1).astype('f4'); t.put(checker(1440,900,86,'#0b0c0a',G,46),0,900,g); t.put(G,640,-160,globe(560,4,.5,11))
x=load(SELFIE); m=cutout(x); h=int(1100*x.shape[0]/x.shape[1]); m=resize(m,1100,h)*np.clip((h-np.arange(h))/160,0,1)[:,None].astype('f4'); t.put(resize(duotone(develop(x),'#050604','#d8ff4a',6.5,.43),1100,h),250,-40,m)
t.put(liquid(1440,900,12,330,.34,60),0,900,shadow=.8); z=melt(text('MELTDOWN','condensed',420,fit_width=1330),210); t.put('#070807',50,1335,cv2.dilate(z,np.ones((21,21)))); t.put('#ffffff',55,1330,z)
for i in range(3): t.put('#ffffff' if i==1 else G,36+i*66,70,np.rot90(wavy(text('too late to sleep','wide',58),12,260,phase=i*1.6)))
t.put(smiley(135,'dead',G),60,960,angle=-14,shadow=.6); t.put('#ffffff',1170,60,barcode(230,60)); t.save('acid-graphics.png',.045)
```

## 31. Thorn garden
Written in layers, as every final piece should be (see `board.md`). Trade `barbed` and `flower` for linework traced from the person's own tattoo or drawing. Keep skin natural: only the background goes green. Crop bright sky out of `GROUND`, so the white linework has something dark behind it.
```python
from board import Piece
L='#eef4ea'; dusk=lambda x,k=1.:(curve(x*.8+gray(x)[...,None]*.2,3.2,.46)*np.array([.8,1.,.86])*k).clip(0,1).astype('f4'); warm=lambda x:(curve(x,3.,.46)*np.array([.97,.975,.9])).clip(0,1).astype('f4')
p=Piece('Thorn garden',1440,1800,'#050b07'); g=dusk(blur(crop(load(GROUND),1440,1800),2),.55); p.photo('F4','Leaves','background, darkened',g); p.layer('F4','Leaves',g,0,0,kind='photo')
p.layer('E1','Halo',L,420,240,ornament('flower',600,640),glow=.5,glow_color='#9fd8a8',origin='code'); z=ornament('barbed',800,520)
p.layer('E2','Left thorns',L,-160,860,z,angle=62,op=.9,origin='code'); p.layer('E3','Right thorns',L,800,860,z[:,::-1],angle=-62,op=.9,origin='code')
for c,n,f,x in(('F2','Hand',HAND,70),('F3','Pet',PET,958)): q=warm(crop(develop(load(f)),400,560)); p.photo(c,n,'support',q); p.layer(c,n,framed(q,6,L),x,330,shadow=.8,kind='photo')
b=load(SELFIE); s=develop(b,.75); m=cutout(b); h=int(1150*s.shape[0]/s.shape[1]); p.photo('F1','Portrait','side light',s,b); p.layer('F1','Portrait',resize(warm(s),1150,h),145,max(1800-h+20,700),resize(m,1150,h),shadow=.9,kind='photo')
o=develop(load(OBJECT),.5); n=cutout(o); h=int(620*o.shape[0]/o.shape[1]); p.photo('F5','Flower','the only warm color',o); p.layer('F5','Flower',resize(o,620,h),-70,1230,resize(n,620,h),angle=6,shadow=.8,kind='photo')
p.layer('E4','Sparkle','#ffffff',1130,1230,sparkle(54,.07),glow=1.,glow_color='#d8ffd0',origin='code'); p.layer('E5','Symbols',L,560,20,symbols('+.@O*.o+'),origin='code')
p.text('T1','soft, with thorns',0,96,'gothic',150,L,align='center',width=1440,options=[('handle with thorns','metal',104),('do not water me','typewriter',78)])
p.ask('P1','Song screenshot','what is playing in this scene'); p.ask('P2','Manga or anime frame','one you already saved'); p.export('thorns')
```

## 32. Ink relic
Needs `scripts/ink.py`. Everything is a drawing with a transparent cover, so lines hide what is behind them like real ink. `MINE` is the person's own linework: `trace()` of a tattoo or drawing.

`cutout()` often keeps only the arm when the hand is close to the lens: check with `zoom()` and bring the rest of the body back with `fix_mask(m,add=[...])` before composing.
```python
from ink import *; from board import Piece
MINE=ornament('flower')
p=Piece('Ink relic',1440,1800,'#e9e6de'); g=Page(p,'#e9e6de'); g.paper(); g.draw('E2','Red sigil',wings(720,800),ink='#d5121f',origin='code, mirrored')
g.letters('E3','Old letter',[(-60,1190,32,8),(1090,1440,30,9),(1090,250,30,7),(330,1330,28,11)]); g.draw('E4','Filigree cross',rood(720,1390)); g.draw('E5','Corner jewels',jewels()); g.draw('E6','Vines',Pen(71).vine([(30,640),(70,760),(34,900),(84,1040),(40,1180)],70).vine([(1412,560),(1370,430),(1405,300)],60).art())
z=(blur(resize(MINE,640,640*MINE.shape[0]/MINE.shape[1]),1.5)>.4).astype('f4'); g.draw('E7','Your linework',z,820,260,origin='traced from your tattoo or drawing')
x=load(HAND); m=cutout(x); h=int(1236*x.shape[0]/x.shape[1]); s=silver(x); p.photo('F1','Hand to the camera','silver, tattoo and outfit in sight',s,x); p.layer('F1','Hand to the camera',resize(s,1236,h),100,1800-h,resize(m,1236,h),kind='photo')
g.draw('E8','Thorn word',spikes('mimi numinum',720,1716)); p.lettering('T1','mimi numinum','gothic',120,options=[('nox perpetua','gothic',120)]); p.ask('P1','A real handwritten page','no names on it; becomes the letter in the background'); p.export('relic')
```
**Variations:** `Page(p,'#000000')` turns the ink white by itself. `etch(mask)` makes a solid shape look engraved. `engrave(photo,mask)` turns a photo into engraved lines, for light ink on dark paper. `rood` moves with `cx,cy` and `top,bottom,arm`. For new ornaments use `Pen`: `line`, `shape`, `dots`, `scroll`, `gem`, `vine`; `art(mirror=True)` mirrors one side.
