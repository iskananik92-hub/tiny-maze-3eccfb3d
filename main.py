from glob import*
n=glob('/input/*')[0]
N=open(n).read().split()[::-1].pop
w=open('/output'+n[6:-2]+'out','w').write
for _ in[0]*int(N()):
 R=int(N());W=int(N())+1;g='#'*W+'#'.join([N()for _ in[0]*R])+'#'*W;d=0;v=f={g.find('S')};e=g.find('E')
 while f and{e}-f:d+=1;f={x+d for x in f for d in(1,-1,W,-W)if'#'!=g[x+d]}-v;v|=f
 w(f'{d*(e in f)or-1}\n')