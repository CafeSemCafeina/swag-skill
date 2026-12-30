# Recipes 8 to 21

These use the extra kit: `from swag import *` (it already includes everything in `collage.py`). Setup is the same as in `recipes.md`.

## Extra functions

| Group | Functions |
|---|---|
| Treatment | `mosaic(x,mask,block)`, `motion(x,length,angle)`, `flash(x)`, `crunch(x,width,q)`, `smear(x,at,axis)`, `decay(w,h,colors)` |
| Linework (mask) | `sigil(w,h,seed)`, `tribal(w,h)`, `cross(r,'tribal'/'gem')`, `flourish(w,h,seed,flowers)`, `lace(w,h,side)`, `splatter(w,h,n)`, `crosshair(r,l,rings)`, `rows(text,w,n,size,font,seed)`, `paw(r)` |
| Made for `chrome(m)` | `spike(r)`, `hazard(r)`, `chain(w,size)`, `cross(r,'gem')` |
| Card (image, mask) | `smiley(r,mood,color,pixel)`, `cd(r,tag)`, `hypno(r)`, `studs(w,h)`, `crt(x,w,h,body,side)`, `phone(w,screen)`, `camera(w)`, `rating(big,top,bottom)`, `specimen(title,lines,small)`, `bubble(text)`, `skull(pixel)`, `media(x,w,h)`, `ripped(card,sides)`, `meme(text,size)` |

`smiley` moods: `xd`, `star`, `dead`, `wow`. `sigil` and `flourish` draw something new for every seed: try three or four and keep the best. Everything here is an original drawing. Do not swap in real console logos, rating marks, mascots or band names.

Set these constants to the person's photos: `SELFIE`, `BODY` (mirror or full body), `HAND` (hand, tattoo, detail), `PET`, `OBJECT`, `GROUND` (any texture). A missing one can be replaced by another. **Crop boxes are only a starting point: look at each photo and set them so faces stay whole and nothing covers them by accident.**

## 8. Concrete flash
```python
bw=lambda x,c=4.5,k=1.:(np.repeat(curve(gray(x),c,.45)[...,None],3,2)*k).astype('f4')
t=Canvas(background=bw(crop(load(GROUND),1440,1800),5,.5)); t.put('#c9ccd0',270,20,tribal(900,270),op=.8)
x=develop(load(SELFIE),.8); m=cutout(x); t.put(crop(bw(x),1100,1467),380,340,crop(np.dstack([m]*3),1100,1467)[...,0],shadow=.9)
e=star(170,5,.5,8); t.put('#e8e8e6',90,230,star(190,5,.5,8),shadow=.6); t.put(bw(crop(load(HAND),e.shape[1],e.shape[0])),115,255,e)
im,m=phone(200); t.put(im,50,720,m,angle=9,shadow=.7); im,m=cd(240,"i'm fine",sat=.2); t.put(im,-110,1300,m,shadow=.6); im,m=hypno(250); t.put(im,-90,1380,m,shadow=.7)
im,m=camera(390); t.put(im,480,1510,m,angle=-5,shadow=.8); t.put('#ffffff',480,1440,sparkle(130,.05),glow=1.)
t.put(label('TOO ONLINE','condensed',90),1000,1600,angle=-4,shadow=.6); t.scanlines(.05).save('concrete.png',.06)
```

## 9. Mall goth selfie
Put the smiley over the mouth only if the person likes the joke.
```python
t=Canvas(background='#0b0b0c'); t.put(crop(develop(load(SELFIE),.6),1010,1800),0,0); t.put('#0b0b0c',960,0,np.ones((1800,480),'f4'))
t.put('#e9ead8',1010,60,sigil(400,1680,5,1.8,1.8)); t.put('#0b0b0c',900,0,lace(120)); f=flourish(760,820,4,4); t.put('#0d0a12',-20,1000,f); t.put('#0d0a12',-10,-20,flourish(560,620,8,2)[::-1])
t.put(framed(dither(crop(load(HAND),240,240),2,3),8),1160,30)
g=curve(gray(t.x),3.4,.45)[...,None]; t.x=(color('#120f18')*(1-g)+color('#dfe3c4')*g).astype('f4')
t.write('do not disturb',60,1650,'gothic',120,'#e6e8cf',shadow=.8).save('mallgoth.png',.05)
```

## 10. Mosaic cut
```python
def cut(p,w,h,b=46):
    x=develop(load(p),.7); m=np.dstack([cutout(x)]*3); return mosaic(crop(x,w,h),crop(m,w,h)[...,0],b)
t=Canvas(background='#8d9484'); t.put(cut(BODY,690,1800,54),0,0); t.put(crop(develop(load(HAND)),744,430),696,0); t.put(cut(PET,744,650,42),696,436); t.put(cut(SELFIE,744,708,50),696,1092)
for s,x,y,z in(('XD',26,20,170),(':3',1190,1470,250),('##',985,930,190)): t.put(meme(s,z),x,y)
t.put('#0b0b0c',40,1420,resize(text('whatever','script',260),620,360)); t.put(smiley(150),560,1000,angle=-9); t.put(skull(9),1310,20); t.save('mosaic.png',.03)
```

## 11. Acid rot
```python
t=Canvas(background=decay(1440,1800)); d=lambda p,w,h,c:duotone(crop(develop(load(p),1),w,h),'#050806',c,6,.4)
t.put(d(SELFIE,840,760,'#d8cfc8'),70,170,shadow=.7); t.put(smear(d(BODY,1270,150,'#a7c79b'),.62),170,960); t.put(d(BODY,1200,600,'#a9d59a'),240,1130,shadow=.7)
t.put('#e8fffb',915,20,sigil(470,1240,11,1.4,1.5),glow=.9,glow_color='#4fe0cf'); t.put(chrome(chain(1000,58),8),-160,40,angle=-28,shadow=.6)
for x,y,r in((160,900,125),(60,1080,60)): t.put('#a4ef5a',x,y,crosshair(r,9),glow=.4,glow_color='#a4ef5a')
m=text('nobody asked,\nso i drew it twice.','script',110)[:,::-1]; t.put('#4fe0cf',1420-m.shape[1],1480,m,glow=.5,glow_color='#4fe0cf')
t.put('#ffffff',40,1430,blur(star(110),3),glow=.7); t.write('log off?',150,680,'didone',74); t.save('acid.png',.07)
```
Keep crosshairs on objects and corners, never on a face or chest.

## 12. Bootleg cover
```python
x=develop(load(BODY),.7); m=crop(np.dstack([cutout(x)]*3),1440,1800); y=crop(x,1440,1800); g=np.repeat(gray(y)[...,None],3,2); L='#b9d8b8'
t=Canvas(background=(curve(g,5,.6)*color('#9fbf9c')*.42*(1-m)+curve(y*.55+g*.45,4.5,.42)*color('#dfeadb')*m).astype('f4'))
t.put('#d5ecd2',44,470,resize(np.rot90(text('INSOMNIA','wide',200)),150,1080),shadow=.7); t.put(rating('S','SWAG','CONTENT RATED BY\nMY GROUP CHAT',250,'#0b0f0b',L),46,56)
for i in range(6): t.put(label('just one more tab, i swear.','condensed',40,L if i%2==0 else '#7fa37f','#0b0f0b',7),900,130+i*62); t.put(L,1378,132+i*62,star(24,outline=3))
t.put('#76c21d',1000,640,splatter(520,700,150,1),op=.85); t.put(chrome(hazard(140),9),170,1290,shadow=.7); t.put(chrome(hazard(120),9),380,1470,shadow=.7)
t.put(skull(11,L,'#0b0f0b'),850,1560); t.put(L,1010,1560,barcode(340,90)); t.write('MADE IN MY ROOM',1010,1660,'condensed',52,L,fit_width=346); t.scanlines(.08).save('bootleg.png',.06)
```

## 13. Blur swag
```python
n=noise(1800,1440,[(90,.4),(22,.4),(4,.3)]); t=Canvas(background=np.repeat(np.clip(.72+.28*n,0,1)[...,None],3,2).astype('f4'))
for p,w,h,x,y,l,a in((BODY,640,860,0,150,46,70),(SELFIE,800,1010,640,0,26,8),(HAND,1160,790,280,1010,44,-28)): t.put(flash(crop(develop(load(p),.6),w,h),length=l,angle=a),x,y)
for s,x,y,w in((3,20,20,560),(5,330,560,520),(7,0,800,420)): t.put('#0b0b0c' if y<100 else '#ffffff',x,y,rows('?',w,3,48,'system',s))
q=smear(text('#SWAG','condensed',330,.62),.8,'y'); t.put('#d9dcda',640,0,np.ones((560,236),'f4'),op=.75); t.put('#0b0b0c',653,20,resize(q,210,520))
t.put('#0b0b0c',1240,0,sigil(230,1800,21,2.4,2.2)); t.put('#0b0b0c',-40,1060,flourish(620,760,6,2)); t.put('#0b0b0c',890,1240,cross(250)); t.write('who took this?',300,1690,'typewriter',58,shadow=.8).save('blur.png',.06)
```

## 14. Tribal desktop
```python
b=blur((noise(1800,1440,[(240,.7),(40,.3)])>.05).astype('f4'),1.2); t=Canvas(background=np.repeat((b*.82+.04)[...,None],3,2).astype('f4'))
for i,(x,y,w,h) in enumerate(((-120,-60,900,1000),(620,-200,1000,1100),(200,900,1300,1000))): t.put('#111113' if i%2 else '#f1f1ee',x,y,sigil(w,h,30+i,2.2,1.5),shadow=.3)
t.put(ripped(window(dither(crop(load(PET),520,240),3,4),520,240,'http://nobody.home',menu=('Back','Forward','Regret'),e=1.3),'br',70),-10,30,shadow=.6)
t.put(window(cold(crop(develop(load(BODY)),700,930)),700,930,'untitled - Me',tools=True,palette=True,status='For help, ask someone who slept.',e=1.35),470,235,shadow=.7)
t.put(studs(120,1100,60),0,560); t.put(chrome(cross(190,'gem'),12),10,1080,shadow=.7); t.put(specimen('Human',w=400),40,1370,shadow=.6); t.put(player(load(SELFIE),'7 am (extended mix)','the upstairs drill',640),760,1530,shadow=.6); t.save('tribal.png',.03)
```

## 15. Crunch triptych
```python
t=Canvas(background='#e9dfc8'); f=lambda p,w,h,n:curve(crunch(crop(load(p),w,h),n,10),3.2,.47)*np.array([1.06,.96,.78],'f4')
t.put(f(BODY,715,1800,62),0,0); t.put(f(BODY,717,896,58),723,0); t.put(f(SELFIE,717,896,52),723,904)
t.put('#17151d',400,730,cross(170)); m=text('WARNING','condensed',300,fit_width=700); t.put('#d3122e',10,1802-m.shape[0],m); t.write('low resolution, high confidence',24,1740-m.shape[0],'terminal',50,'#f6ead0')
t.write('seen, saved,\nsent again,\nnever deleted.',760,1460,'script',76,'#fff3da',shadow=.8); t.put(smiley(78,'dead',pixel=20),1262,1622); t.save('crunch.png',.03)
```

## 16. Twin stare
Person on one side, pet or friend on the other, both looking at the camera.
```python
t=Canvas(background='#14161a'); d=lambda p,w,k:(curve(np.repeat(gray(crop(develop(load(p),.5),w,1800))[...,None],3,2),3.6,.5)*np.array([.86,.9,.93])*k).astype('f4')
t.put(d(SELFIE,850,.92),0,0); t.put(d(PET,590,.62),850,0)
for s,x,y,w in((3,20,30,900),(5,880,40,540),(4,0,1420,760)): t.put('#dfe4e6',x,y,rows('?',w,3,54,'system',s),op=.8)
t.put(chrome(cross(320,'gem'),16),640,860,shadow=.9); t.write('#SWAG',20,1610,'sans-bold',190,shadow=.7,stretch=.8)
for i in range(3): t.write('same stare, better hair',1420,1610+i*56,'typewriter',44,'#d5283c',anchor='r')
t.save('twin.png',.05)
```

## 17. Cyan cartridge
```python
C='#7ff5e0'; t=Canvas(background='#020303'); d=lambda p,w,h,b=2:duotone(pixelate(crop(develop(load(p),.8),w,h),b),'#020606','#a5ffe9',7,.44)
t.put(d(HAND,470,430,3),80,130); q=resize(text('WHO\nASKED','wide',150,leading=1.2),190,75); t.put('#ffffff',590,130,(cv2.resize(q,(760,300),interpolation=cv2.INTER_NEAREST)>.45).astype('f4'))
t.put(d(SELFIE,830,1010),360,480); t.put('#020303',200,480,np.ones((1010,162),'f4')); t.put('#ffffff',232,640,resize(np.rot90(text('NIGHTMODE','wide',120)),100,760),glow=.4,glow_color=C)
t.put(motion(d(BODY,760,460),9),620,1290); t.put('#5fd6c4',1205,500,sigil(210,760,17,1.5,1.5),op=.9)
t.write('0x0000  open eyes\n0x0ed1  load coffee\n0x1da2  wait\n0x2c73  retry',60,1556,'mono',30,C); t.scanlines(.16).save('cyan.png',.06)
```

## 18. Webcam scene
```python
t=Canvas(background='#0b0b0c'); f=lambda p,w,h,n=300:(curve(crunch(crop(load(p),w,h),n,38,1.),3.6,.46)*np.array([1.06,.93,.66])+np.array([.05,.02,.07])).clip(0,1).astype('f4')
t.put(f(SELFIE,1440,950,420),0,0); t.put(f(HAND,500,844),0,956); t.put(f(OBJECT,250,844),506,956); t.put(f(BODY,678,844),762,956)
im,m=smiley(205,'wow',pixel=26); t.put('#0d0b10',865,1030,np.ones((470,470),'f4')); t.put(im,1100-m.shape[1]/2,1265-m.shape[0]/2,m); k=skull(19); t.put(k,720-k[0].shape[1]/2,850,shadow=.6)
for i in range(5): t.put('#17161a',642,1092+i*140,star(62,5,.42,-14+i*3),glow=.55)
t.put('#d23a1c',1110,50,resize(text('<333*','condensed',220),290,230),shadow=.6); t.write('xoxo',1400,1600,'gothic',170,'#f6d9a8',anchor='r',shadow=.7); t.dust(250,40,'#ffd9b0').save('webcam.png',.05)
```

## 19. Blue night stack
```python
B='#2456b8'; t=Canvas(background='#05070f'); t.put('#25407f',700,-80,flourish(900,900,9,5)[::-1,::-1],op=.8); t.put('#1c3163',-60,950,flourish(900,900,9,5),op=.7)
f=lambda p,w,h:(curve(crop(develop(load(p),.9),w,h)*.5+gray(crop(develop(load(p),.9),w,h))[...,None]*.5,3.2,.42)*np.array([.62,.72,1.15])+np.array([.02,.03,.12])).clip(0,1).astype('f4')
for p,w,h,x,y in((SELFIE,1120,560,150,60),(BODY,1230,620,50,610),(PET,960,560,420,1210)): t.put(framed(f(p,w,h),14,B),x,y,shadow=.6)
for x,y,r,a in((190,-20,95,20),(20,170,105,-14),(1210,1560,95,16)): t.put('#2f7dff',x,y,paw(r),angle=a,shadow=.4)
t.put(bubble('meow',52),700,40); t.put(smiley(150,'xd','#3f6fd8'),20,470,angle=-12,shadow=.5); t.put('#5b93ee',800,500,resize(text('#SWAG','sans-bold',300),620,270),shadow=.8)
t.put('#1746c8',30,1260,resize(text('SLEEP\nIS FOR\nTUESDAY','condensed',150,leading=1.12),370,520)); t.put('#6aa0f2',560,1600,star(74),shadow=.5); t.save('blue.png',.07)
```

## 20. CRT wall
Nine tight details: eyes, pet's eye, hand, object. One TV should be the odd one out.
```python
t=Canvas(background='#070707'); T=[lambda x:x,lambda x:pixelate(x,18),lambda x:np.repeat(gray(x)[...,None],3,2),lambda x:duotone(x,'#1a0f4a','#d9ffb0'),lambda x:halftone(x,8)]; P=[SELFIE,HAND,PET,OBJECT]
G=((56,380,390,280,'#2a2a2d','r'),(592,352,330,240,'#3a3a3e',None),(960,400,360,250,'#a9abaf',None),(70,755,420,290,'#b9a3aa',None),(570,700,300,410,'#26262a',None),(950,770,370,270,'#45474c',None),(60,1165,370,290,'#22242c','r'),(560,1200,350,270,'#2b2b2e','r'),(1040,1130,250,300,'#232326',None))
for i,(x,y,w,h,c,s) in enumerate(G): t.put(crt(T[i%5](crop(develop(load(P[i%4])),500,380,(.3,.25,.7,.55))),w,h,c,s),x,y,shadow=.5)
t.write('ALL EYES\nON TABS',80,70,'didone',130,'#f1efe8',leading=1.05); t.write('03h',1360,70,'didone',130,'#f1efe8',anchor='r'); t.write('we never close',720,1575,'sans-bold',96,'#f1efe8',anchor='c')
t.write('NOTICE',80,1690,'sans-bold',30,'#d8382c'); t.write('For private staring only. Blinking is allowed between ads.',80,1722,'sans',25,'#d9d6cc'); t.dust(420,8); t.x=(t.x+blur(np.clip(t.x-.45,0,1),12)*.55).clip(0,1).astype('f4'); t.save('crt.png',.07)
```

## 21. Buffering eyes
The box must frame both eyes: use fractions of the photo.
```python
x=crop(develop(load(SELFIE),.9),1440,1800,(.27,.2,.81,.74)); y=((curve(x*.45+gray(x)[...,None]*.55,3.4,.42))*np.array([.86,.86,1.1])+np.array([.08,.07,.17])).clip(0,1).astype('f4'); t=Canvas(background=soft_glow(blur(y,1.2),.6))
for i in range(6): t.write('still buffering?',640+i*28,980+i*92,'sans',116,'#eef1ff',op=.8)
for i in range(9): t.put(alert('Nap failed.','OK','Error',400,e=1.15),540+i*44,-60+i*34,shadow=.25)
t.put(media(crop(y,820,560,(.03,.2,.52,.48)),820,560,'Ready-ish'),60,560,shadow=.5); t.put(chrome(spike(190,12),16),620,930,shadow=.5)
t.put(player(load(HAND),'Vapor Kettle','the neighbors',760),300,1450,shadow=.4); t.put(cd(270),1130,1420,shadow=.4); t.put(chrome(sparkle(230,.12),14),1010,1310,shadow=.4)
for x0,y0,r in((110,410,46),(1280,850,54),(60,1320,60)): t.put('#ffffff',x0,y0,sparkle(r,.09),glow=1.)
t.save('buffering.png',.035)
```
