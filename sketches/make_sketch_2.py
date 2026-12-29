"""Builds sketches/02-tabs.html from the CSV files."""
import csv,json,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=lambda f:list(csv.DictReader(open(f)))
# Scores and reasons come only from the sourced data files.
ABOUT=('BD','TS','RS','AC','SH','RB','PM')   # for these, 'detail' is our own short note: who said it, or the odds
P=[dict(id=r['id'],person=r['person'],year=r['year'],date=r['published'],url=r['url'],words=r['exact_words'],detail=r['detail'] if r['id'][:2] in ABOUT else '',theme=r['theme'],score='' if r['suggested_score']=='Too early' else r['suggested_score'],early=r['suggested_score']=='Too early',why=r['reason'],src=[u.strip() for u in r['evidence'].split('|') if u.strip()],thin=r['confidence']=='Low',later=r['year']!='2027' and 'eadline is' in r['note'],about=r['detail'] if r['id'][:2] in ABOUT else '') for r in R('predictions.csv') if r['year']=='2027' or r['suggested_score']!='Too early']
# Older calls that still can't be judged (later deadline, or numbers not out) stay in the CSV but off the site.
IDS={p['id'] for p in P};WHO={p['person'] for p in P}
H={}
for r in R('people.csv'):
    if r['person'] in WHO: H.setdefault(r['person'],dict(group=r['group'],photos=[]))['photos'].append(r['photo'])
notes={}
for b in open('IDEAS.md').read().split('\n## ')[1:]:
    n=b.split('.')[0]; notes[n]=next((l[6:] for l in b.split('\n') if l.startswith('Note: ')),'')
I={}
for r in R('ideas.csv'):
    if 15<int(r['question_number'])<100 or r['prediction_id'] not in IDS: continue
    q=I.setdefault(r['question_number'],dict(n=r['question_number'],q=r['question'],year=r['year'],yes=[],mid=[],no=[],note=notes[r['question_number']]))
    q[{'Yes':'yes','No':'no','In between':'mid'}[r['side']]].append(r['prediction_id'])
for a in R('ideas_answers.csv'):
    if a['question_number'] in I: I[a['question_number']].update(ans=a['draft_answer'],why=a['reason'],src=a['evidence'])
j=lambda x:json.dumps(x,ensure_ascii=False).replace('</','<\\/')
t=open('sketches/02-template.html').read().replace('/*P*/',j(P)).replace('/*H*/',j(H)).replace('/*I*/',j(list(I.values())))
import base64
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
face=lambda fam,file,w:f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b('fonts/'+file+'.woff2')}) format('woff2')}}"
t=t.replace('/*FONTS*/',''.join(face('Barlow',f'barlow-{w}',w) for w in(500,600,700))+face('Libre Baskerville','baskerville','400')).replace('/*ICON*/','data:image/svg+xml;base64,'+b('sketches/icon.svg'))
open('sketches/02-tabs.html','w').write(t)
