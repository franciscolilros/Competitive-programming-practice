import sys,math
t=open(sys.argv[1]).read().split(); o=[int(x)-1 for x in open(sys.argv[2]).read().split()]
it=iter(t); N=int(next(it)); L0=int(next(it)); B=int(next(it))
A=[[float(next(it)) if k==0 else int(float(next(it))) for k in range(4)] for _ in range(N)]
S=[[float(next(it)) for _ in range(N)] for _ in range(N)]
R=[[float(next(it)) for _ in range(N)] for _ in range(N)]
M=int(next(it)); ed=[(int(next(it))-1,int(next(it))-1) for _ in range(M)]
lr=[(int(next(it))-1,int(next(it))-1) for _ in range(N)]
assert sorted(o)==list(range(N))
pos={a:k for k,a in enumerate(o)}
assert all(pos[u]<pos[v] for u,v in ed) and all(lr[i][0]<=pos[i]<=lr[i][1] for i in range(N))
T=L0;c=0
for a in o: c+=A[a][2]*T+A[a][3]*A[a][1]; T+=A[a][1]
Q=sum(a[0] for a in A); G=sum(S[o[k]][o[k+1]] for k in range(N-1)); E=sum(R[o[k]][o[k+1]] for k in range(N-1))
if c>B: print(0.0); sys.exit()
print(round(100*(Q+G)/(Q+100*(N-1))*math.exp(-c/B)*math.exp(-0.002*E),4))