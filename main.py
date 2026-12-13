from os import getenv as G,listdir as L
I=G('MAKEFUN_INPUT_DIR','/input')
t=open(I+'/'+(f:=L(I)[0])).read().split()
p=1;o=''
while p<len(t):
 r=int(t[p]);a=t[p+2:][:r];p+=r+2
 w=len(a[0])+1
 g=[*'#'*w+'#'.join(a)+'#'*w]
 e=g.index('E');q={g.index('S')};d=0
 while q and e not in q:
  d+=1
  for x in q:g[x]='#'
  q={x+z for x in q for z in(1,-1,w,-w)if g[x+z]!='#'}
 o+=f'{d if e in q else-1}\n'
open(G('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)
