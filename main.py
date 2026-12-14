from os import*;del open
e=environ;i=e.get('MAKEFUN_INPUT_DIR','/input');o=e.get('MAKEFUN_OUTPUT_DIR','/output');f,=listdir(i)
L=open(i+'/'+f).read().splitlines();p=1;r=[]
for _ in' '*int(L[0]):
 R,C=map(int,L[p].split());p+=1;g='#'.join(L[p:p+R]);p+=R;w=C+1;s=g.index('S');t=g.index('E');d={s:0};q=[s]
 for x in q:
  for y in(x-1,x+1,x-w,x+w):
   if 0<=y<len(g)and g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 r+=[str(d.get(t,-1))]
open(o+'/'+f[:-2]+'out','w').write('\n'.join(r))
