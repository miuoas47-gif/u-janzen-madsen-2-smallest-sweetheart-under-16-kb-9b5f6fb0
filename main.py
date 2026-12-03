import sys,os,json,re
from glob import glob
M={'happy':'yay','sad':'hug','tired':'rest','anxious':'calm','angry':'vent','excited':'hype','lonely':'beside','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I' and w[0].isupper()
a=sys.argv[1:]
i=a[0] if a else sorted(glob('/input/*.in'))[0]
d=json.load(open(i))
m={x.lower() for x in W(d['message']) if len(x)>2}
u=[h[6:] for h in d['history'] if h.startswith('user: ')]
r=[]
for l in u:
 if any(len(x)>2 and x.lower() in m for x in W(l)):r+=[w for w in W(l) if N(w) and w not in r]
e=[]
for w in W(d['message']):
 if N(w) and w not in e:e.append(w)
t=d['name']+', '+M[d['mood']]+'! '+('i remember '+', '.join(r)+', ' if r else '')+'always here for you and listening.'
o=a[1] if len(a)>1 else '/output/'+os.path.basename(i)[:-3]+'.out'
open(o,'w').write(json.dumps({'reply':t,'remember':e})+'\n')
