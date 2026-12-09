import random, sys, math
seed=int(sys.argv[1]); fam=sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 500
random.seed(seed)
L0=random.randint(100,20000)
Q=[round(random.uniform(0,100),1) for _ in range(N)]
maxO=5000 if fam!='cost' else 50000
O=[random.randint(0,maxO) for _ in range(N)]
pin=[random.randint(1,100) for _ in range(N)]; pout=[random.randint(1,100) for _ in range(N)]
S=[[0.0]*N for _ in range(N)]; R=[[0.0]*N for _ in range(N)]
for i in range(N):
    for j in range(N):
        if i==j: continue
        if fam in('gain','free'): S[i][j]=round(random.uniform(60,100),2) if random.random()<0.03 else round(random.uniform(0,20),2)
        else: S[i][j]=round(random.uniform(0,100),2)
        R[i][j]=round(random.uniform(0,1),3) if fam!='risk' else (round(random.uniform(0.5,1),3) if random.random()<0.5 else 0.0)
h=list(range(N)); random.shuffle(h)
if fam in('tight','tight2'):
    h=sorted(range(N),key=lambda a:(O[a]/pin[a],a))
hp=[0]*N
for k,a in enumerate(h): hp[a]=k
edges=set(); M=5000 if fam=='dense' else (50 if fam=='free' else min(5000,N*5))
while len(edges)<M:
    a=random.randrange(N); b=random.randrange(N)
    if a==b: continue
    if a>b: a,b=b,a
    if b-a>N//4 and random.random()<0.7: continue
    edges.add((h[a]+1,h[b]+1))
w=N if fam in('gain','tight','tight2','dense','free') else (3 if fam=='narrow' else 60)
lr=[]
for i in range(N):
    k=hp[i]+1
    l=max(1,k-random.randint(0,w)); r=min(N,k+random.randint(0,w)); lr.append((l,r))
T=L0;c=0
for a in h: c+=pin[a]*T+pout[a]*O[a]; T+=O[a]
slack={'gain':2.0,'cost':1.05,'risk':1.5,'tight':1.03,'tight2':1.15,'free':1.5}.get(fam,1.3)
B=int(c*slack)
out=[f"{N} {L0} {B}"]
for i in range(N): out.append(f"{Q[i]} {O[i]} {pin[i]} {pout[i]}")
for i in range(N): out.append(" ".join(str(x) for x in S[i]))
for i in range(N): out.append(" ".join(str(x) for x in R[i]))
out.append(str(len(edges)))
for u,v in edges: out.append(f"{u} {v}")
for l,r in lr: out.append(f"{l} {r}")
print("\n".join(out))