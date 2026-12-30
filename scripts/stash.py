#!/usr/bin/env python3
"""The person's stash: photos kept without metadata or repeats, with a searchable index.
  stash.py add PHOTO_OR_VIDEO... --type person --desc "..." --tags a,b [--star] [--note "..."]
  stash.py list [--type T] [--tag X] [--star]
  stash.py sheet out.png [--type T] [--tag X] [--star]
  stash.py used FILE... --in piece-name
  stash.py pack out.skill [--public]
Types: person, pet, object, landscape, texture, screenshot. Folder: SWAG_HOME or <skill>/me."""
import argparse,json,os,re,sys,unicodedata,zipfile
import numpy as np
from PIL import Image,ImageOps
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
HOME=os.environ.get('SWAG_HOME',os.path.join(ROOT,'me'));STASH=os.path.join(HOME,'stash');INDEX=os.path.join(STASH,'index.json')
TYPES=('person','pet','object','landscape','texture','screenshot')
def read():return json.load(open(INDEX,encoding='utf-8')) if os.path.exists(INDEX) else []
def store(i):
    os.makedirs(STASH,exist_ok=True)
    with open(INDEX,'w',encoding='utf-8') as f:f.write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in i)+'\n]\n')
def fingerprint(im):
    a=np.asarray(im.convert('L').resize((17,16),Image.BOX)).astype(int);return ''.join('1' if v else '0' for v in (a[:,1:]>a[:,:-1]).ravel())
def slug(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower();return re.sub(r'[^a-z0-9]+','-',s).strip('-')[:44] or 'photo'
def add(files,type,desc,tags=(),star=False,note='',side=None):
    """Returns the saved names. Re-encoding to WebP drops location, date and device."""
    index=read();new=[]
    if type not in TYPES:sys.exit(f'type must be one of {TYPES}')
    for a in files:
        if a.lower().endswith(('.mp4','.mov','.webm','.mkv')):
            sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import tempfile;from collage import frames
            new+=add([p for _,p in frames(a,tempfile.mkdtemp(),2)],type,desc,list(tags)+['video'],star,note,side);index=read();continue
        im=ImageOps.exif_transpose(Image.open(a)).convert('RGB');h=fingerprint(im);d=next((x for x in index if sum(p!=q for p,q in zip(x['hash'],h))<6),None)
        if d:print('already here:',d['file']);continue
        im.thumbnail((side or (1900 if star else 1400),)*2,Image.LANCZOS);b=slug(desc);k=1
        while os.path.exists(os.path.join(STASH,f'{b}-{k:02d}.webp')):k+=1
        n=f'{b}-{k:02d}.webp';os.makedirs(STASH,exist_ok=True);im.save(os.path.join(STASH,n),quality=80,method=6)
        x=dict(file=n,type=type,desc=desc,tags=sorted(set(tags)),size=list(im.size),star=star,used=[],hash=h)
        if note:x['note']=note
        index.append(x);new.append(n);store(index)
    return new
def pick(a):return [x for x in read() if (not a.type or x['type']==a.type) and (not a.tag or a.tag in x['tags']) and (not a.star or x['star'])]
README='Your photos live here and never reach the repository (see .gitignore).\nUse scripts/stash.py add to keep them without metadata or repeats.\n'
def pack(out,public=False):
    """.skill package, without the files that only matter on GitHub. Public ships an empty me/ folder, with nothing from the person."""
    base='swag-skill';n=0
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        for r,ds,fs in os.walk(ROOT):
            ds[:]=[d for d in ds if d not in('__pycache__','.git')]
            for f in fs:
                p=os.path.join(r,f);rel=os.path.relpath(p,ROOT)
                if rel.split(os.sep)[0]=='me' or f.endswith(('.skill','.zip')) or os.path.abspath(p)==os.path.abspath(out) or rel.split(os.sep)[0] in('README.md','README.pt-BR.md','CONTRIBUTING.md','CONTRIBUTING.pt-BR.md','examples','docs','.gitignore','.github') or (not public and rel=='LICENSE'):continue
                z.write(p,f'{base}/{rel}');n+=1
        if public:
            z.writestr(f'{base}/me/profile.md',open(os.path.join(ROOT,'assets','profile-template.md'),encoding='utf-8').read());z.writestr(f'{base}/me/stash/README.md',README);z.writestr(f'{base}/me/ornaments/README.md','White-on-black PNGs. The file name becomes ornament("name").\n');n+=3
        else:
            for r,_,fs in os.walk(HOME):
                for f in fs:p=os.path.join(r,f);z.write(p,f'{base}/me/{os.path.relpath(p,HOME)}');n+=1
    print(out,n,'files',round(os.path.getsize(out)/1e6,1),'MB')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('action',choices=('add','list','sheet','used','pack'));p.add_argument('targets',nargs='*')
    for o in('type','desc','tags','tag','note'):p.add_argument('--'+o,default='')
    p.add_argument('--in',dest='piece',default='');p.add_argument('--star',action='store_true');p.add_argument('--public',action='store_true');a=p.parse_args()
    if a.action=='add':print('\n'.join(add(a.targets,a.type,a.desc or 'photo',[t for t in a.tags.split(',') if t],a.star,a.note)))
    elif a.action=='list':
        for x in pick(a):print(('* ' if x['star'] else '  ')+x['file'],'|',x['type'],'|',','.join(x['tags']),'|','x'.join(map(str,x['size'])),('| used: '+','.join(x['used'])) if x['used'] else '',('| NOTE: '+x['note']) if x.get('note') else '')
    elif a.action=='sheet':
        sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from collage import contact_sheet
        contact_sheet([(x['file'][:-5],os.path.join(STASH,x['file'])) for x in pick(a)],a.targets[0],230,9)
    elif a.action=='used':
        i=read()
        for x in i:
            if x['file'] in a.targets and a.piece not in x['used']:x['used'].append(a.piece)
        store(i)
    else:pack(a.targets[0],a.public)
