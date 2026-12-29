# Packs the sketch and its photos into one file: share/index.html (not in git)
import re,base64,os,io
from PIL import Image
s=open('sketches/02-tabs.html').read()
def emb(m):
    b=io.BytesIO();i=Image.open(m[1]).convert('RGB');i.thumbnail((240,240));i.save(b,'JPEG',quality=85)
    return '"data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()+'"'
s,n=re.subn(r'"(photos/[^"]+)"',emb,s)
s=s.replace('../${','${').replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="robots" content="noindex,nofollow">',1)
os.makedirs('share',exist_ok=True);open('share/index.html','w').write(s);print(n,'photos,',len(s)//1024,'KB, leftover paths:',s.count('photos/'))
