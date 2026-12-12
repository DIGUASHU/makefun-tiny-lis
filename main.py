from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());o=""
exec("t=[]\nfor x in[0]*next(a):x=next(a);j=bisect_left(t,x);t[j:j+1]=[x]\no+=str(len(t))+'\\n'\n"*next(a))
open('/output/'+f[:-2]+'out',"w").write(o)