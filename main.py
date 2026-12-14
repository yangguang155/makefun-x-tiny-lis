import os,glob,bisect
os.makedirs('/output',511,1)
for f in glob.glob('/input/*.in'):
 it=map(int,open(f).read().split());o=''
 for _ in[0]*(g:=it.__next__)():
  d=[]
  for _ in[0]*g():x=g();j=bisect.bisect_left(d,x);d[j:j+1]=[x]
  o+=f'{len(d)}\n'
 open(f'/output/{f[7:-3]}.out','w').write(o)