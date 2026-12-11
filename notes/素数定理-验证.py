import math
def sieve(n):
    s=bytearray(b'\x01')*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return s
def li(x,m=2000):
    a,b=2.0,float(x); h=(b-a)/m
    t=1.0/math.log(a)+1.0/math.log(b)
    for i in range(1,m):
        u=a+i*h; t+=(4.0 if i%2 else 2.0)/math.log(u)
    return t*h/3.0
N=10**6
s=sieve(N)
for n in [10,100,1000,10**4,10**5,10**6]:
    p=s[:n+1].count(1); L=li(n)
    print(n,p,round(L,4),round(p/L,6))
