# Layers and board

`scripts/board.py` keeps every photo, element and text apart, so the person can change one thing without redoing the rest.

## Codes

| Code | What | Where it shows |
|---|---|---|
| F1, F2... | photos; F1 is the main one | 1 Photos and 4 Full piece |
| E1, E2... | elements, with their origin | 2 Elements and 4 Full piece |
| P1, P2... | open slots for what the person brings | 2 Elements |
| T1, T1b... | texts; the letters are options | 3 Texts; T1 also in 4 |

Use the same code for the photo and its layer in the piece. Never renumber during adjustments: the person is using those codes to talk to you.

## Build

```python
from swag import *; from board import Piece      # with scripts/ in sys.path
p=Piece('Thorn garden',1440,1800,'#050b07',lang='en')            # lang of the board labels: en or pt
p.photo('F1','Portrait','side light, firm look',after,before)    # before is optional; used=False marks a reserve
p.layer('F1','Portrait',image,x,y,mask,angle=0,shadow=.8,kind='photo')
p.layer('E1','Spider','#eef4ea',x,y,mask,glow=.5,origin='traced from your tattoo')
p.layer('E2','Smiley',smiley(200),x,y,origin='code')             # cards (image, mask) go straight in
p.layer('E9','Grain',image,0,0,mask,op=.5,lock=True,origin='code, locked on top')
p.text('T1','soft, with thorns',0,96,'gothic',150,align='center',width=1440,options=[('handle with thorns','metal',104)])
p.text('T2','#LOUD',0,700,'condensed',300,align='center',width=1440,extrude=('#d3122e',14))  # hard 3D letters, still editable
p.lettering('T3','mimi numinum','gothic',120,options=[('nox perpetua','gothic',120)])            # words drawn as an element: only listed in Texts
p.ask('P1','Song screenshot','the song this scene is playing; becomes a small card')
p.export('work')        # work/assets, work/flat.png, work/piece.json
```

Layers go back to front. `x,y` is the top left corner before rotation. Shadow and glow are baked into the layer; angle is not, so it can still be turned. Bake effects that depend on what is behind (split, scanlines) into the background, or leave them for the flat PNG.

**Any style can be a Piece:** in the recipes, each `t.put(im,x,y,m,...)` becomes `p.layer(code,title,im,x,y,m,...)` and each `t.write` becomes `p.text`. Letters that were deformed (smear, melt, wavy) go in as an element, and `p.lettering` lists the plain words in Texts, with other lines to choose from.

## Deliver

- **Where there is a Design canvas** (claude.ai): create it from the Design type, upload every file in `work/assets`, save `urls.json` as `{"E1.webp":"/_blob/..."}` and run `python3 scripts/board.py work urls.json`. Publish the contents of `work/project` under `project/`. Then look at the board before calling it done.
- **Anywhere else:** `python3 scripts/board.py work` writes `work/board.html`, which opens in any browser next to its `assets` folder. It is for looking; changes come by code.

Always send `work/flat.png` too: it is the one ready to post.

## Adjust

Edit only the line of the code they named, run it again and upload only the files that changed. If they moved things on the Design canvas, read the current file first and carry their positions, sizes and words into your script, so nothing they did gets lost.
