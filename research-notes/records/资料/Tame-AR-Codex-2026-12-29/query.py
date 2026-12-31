"""UTF-8 / Python 3.9+ / no network, no execution of archived examples."""
from pathlib import Path
import sys,hashlib,json
root=Path(__file__).resolve().parent
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
def get(k):
 f=(root/k).resolve()
 if root not in f.parents:raise ValueError(k)
 return f.read_bytes()
def txt(k):return get(k).decode('utf-8-sig')
def records(k):return [json.loads(s) for s in txt('index/'+k+'.jsonl').splitlines() if s]
def sha(b):return hashlib.sha256(b).hexdigest()
t=json.loads(txt('index/by_id.json'))
docs={x['path']:x for x in records('documents')}
def resolve(arg):
 k=arg.upper().lstrip('T')
 if k.isdigit():return t['T'+str(int(k))]
 if arg in docs:return arg
 names=[i for i in docs if i.rsplit('/',1)[-1]==arg and 'variants/' not in i]
 if len(names)!=1:raise ValueError((arg,names))
 return names[0]
def check():
 failures=[];count=0
 for row in txt('SHA256SUMS.txt').splitlines():
  h,k=row.split('  ',1);count+=1
  if h!=sha(get(k)):failures.append(k)
 edits={d['path']:d['edits'] for d in records('link_changes')}
 for k,d in docs.items():
  b=get(k)
  if sha(b)!=d['sha256']:failures.append('copy '+k)
  if k in edits:
   s=b.decode('utf8')
   for pos,was,isnow in edits[k]:
    if s[pos:pos+len(isnow)]!=isnow:failures.append('link '+k)
    s=s[:pos]+was+s[pos+len(isnow):]
   b=s.encode('utf8')
  if sha(b)!=d['source_sha256']:failures.append('source '+k)
 for r in records('review_versions'):
  if docs[r['version']]['source_sha256']!=r['original_sha256']:failures.append(r['file'])
 for x in records('links'):
  if not (root/x['to']).exists():failures.append(str(x))
 if sorted(int(k[1:]) for k in t)!=list(range(1,len(t)+1)):failures.append('numbering')
 for x in records('audit_plan'):
  for k in x['files']:
   if not (root/k).is_file():failures.append(k)
 if failures:raise SystemExit('FAILED '+str(failures[:10]))
 print('OK',count,'files,',len(t),'T drafts,',len(docs),'source hashes,',len(records('review_versions')),'frozen entries,',len(records('links')),'links')
 print('File integrity only. No proof was certified or example script executed.')
args=sys.argv[1:]
if not args:print('python query.py verify | show T356 [first last] | refs T356 | find STRING [max] | tasks')
elif args[0]=='verify':check()
elif args[0]=='tasks':
 for r in records('audit_plan'):print(r['id'],r['question'])
elif args[0]=='show':
 k=resolve(args[1]);s=txt(k).splitlines()
 a=int(args[2]) if len(args)>2 else 1;b=int(args[3]) if len(args)>3 else len(s)
 print(k);print('\n'.join('%d\t%s'%(i,s[i-1]) for i in range(max(1,a),min(b,len(s))+1)))
elif args[0]=='refs':
 k=resolve(args[1]);g=json.loads(txt('index/citations.json'))
 print('outgoing\n'+'\n'.join(g.get(k,[]))+'\nincoming\n'+'\n'.join(x for x,y in g.items() if k in y))
elif args[0]=='find':
 phrase=args[1].casefold();limit=int(args[2]) if len(args)>2 else 30
 for k in list(sorted(root.glob('0*.md')))+list(docs):
  if isinstance(k,Path):k=k.name
  if k.endswith('.pdf'):continue
  for i,s in enumerate(txt(k).splitlines(),1):
   j=s.casefold().find(phrase)
   if j==-1:continue
   print('%s:%d %s'%(k,i,s[max(0,j-45):j+160]));limit-=1
   if limit<=0:sys.exit(0)
else:raise SystemExit('Unknown command')
