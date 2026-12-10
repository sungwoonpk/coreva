import random, time, sys
sys.setrecursionlimit(10000)
# --- CSP: 3-coloring of random graphs (pickup slots)
def graph(n,deg,seed,k=3):
    r=random.Random(seed)
    # planted solution so instance is satisfiable
    col=[r.randrange(k) for _ in range(n)]
    E=set(); m=int(n*deg/2)
    while len(E)<m:
        a,b=r.randrange(n),r.randrange(n)
        if a!=b and col[a]!=col[b]: E.add((min(a,b),max(a,b)))
    adj=[set() for _ in range(n)]
    for a,b in E: adj[a].add(b); adj[b].add(a)
    return adj
def solve(adj,k,mrv=False,fc=False,ac=False,limit=2_000_000):
    n=len(adj); dom=[set(range(k)) for _ in range(n)]; asg=[None]*n; cnt=[0]
    class Lim(Exception): pass
    def consistent(v,c): return all(asg[u]!=c for u in adj[v])
    def choose():
        un=[v for v in range(n) if asg[v] is None]
        if not mrv: return un[0]
        return min(un,key=lambda v:(len(dom[v]) if fc or ac else sum(consistent(v,c) for c in range(k)), -sum(asg[u] is None for u in adj[v])))
    def propagate(q,saved):
        while q:
            x,y=q.pop()
            if asg[x] is not None: continue
            # revise x against y
            dy={asg[y]} if asg[y] is not None else dom[y]
            if len(dy)==1:
                c=next(iter(dy))
                if c in dom[x]:
                    dom[x].discard(c); saved.append((x,c))
                    if not dom[x]: return False
                    q.extend((z,x) for z in adj[x] if asg[z] is None and z!=y)
        return True
    def bt(left):
        if left==0: return True
        v=choose()
        for c in (sorted(dom[v]) if fc or ac else range(k)):
            cnt[0]+=1
            if cnt[0]>limit: raise Lim
            if not consistent(v,c): continue
            asg[v]=c; saved=[]; ok=True
            if fc:
                for u in adj[v]:
                    if asg[u] is None and c in dom[u]:
                        dom[u].discard(c); saved.append((u,c))
                        if not dom[u]: ok=False
            if ac and ok:
                ok=propagate([(u,v) for u in adj[v] if asg[u] is None],saved)
            if ok and bt(left-1): return True
            asg[v]=None
            for u,cc in saved: dom[u].add(cc)
        return False
    try: s=bt(n); return s,cnt[0]
    except Lim: return None,cnt[0]
import statistics
print('--- coloring n=60 variables, 3 colours, average degree 4.7, 20 instances')
for name,kw in [('plain backtracking',{}),('+ forward checking',{'fc':True}),('+ MRV + degree',{'mrv':True}),('+ forward checking + MRV',{'fc':True,'mrv':True}),('+ arc consistency + MRV',{'ac':True,'mrv':True})]:
    res=[solve(graph(60,4.7,s),3,**kw) for s in range(20)]
    c=[x[1] for x in res]; print(f'{name:28s} median assignments {statistics.median(c):.0f}  max {max(c)}  unsolved {sum(x[0] is None for x in res)}')
# --- min-conflicts n-queens
def minconf(n,seed,maxsteps=10**6):
    r=random.Random(seed)
    col=[0]*n; rows=[0]*n; d1=[0]*(2*n); d2=[0]*(2*n)
    def add(c,rw,s): rows[rw]+=s; d1[rw+c]+=s; d2[rw-c+n]+=s
    def conf(c,rw): return rows[rw]+d1[rw+c]+d2[rw-c+n]
    # greedy init
    for c in range(n):
        if n<=2000:
            best=min(range(n),key=lambda rw:(conf(c,rw),r.random()))
        else:
            best=None
            for _ in range(40):
                rw=r.randrange(n)
                if best is None or conf(c,rw)<conf(c,best): best=rw
        col[c]=best; add(c,best,1)
    init=sum(1 for c in range(n) if conf(c,col[c])>3)
    steps=0
    while steps<maxsteps:
        bad=[c for c in range(n) if conf(c,col[c])>3]
        if not bad: return steps,init
        for _ in range(min(len(bad),50)):
            c=r.choice(bad)
            if conf(c,col[c])<=3: continue
            add(c,col[c],-1)
            if n<=2000: best=min(range(n),key=lambda rw:(conf(c,rw),r.random()))
            else:
                cands=[r.randrange(n) for _ in range(200)]+[col[c]]; best=min(cands,key=lambda rw:(conf(c,rw),r.random()))
            col[c]=best; add(c,best,1); steps+=1
    return None,init
print('--- min-conflicts n-queens, 10 runs')
for n in [8,100,1000]:
    res=[minconf(n,s,20000) for s in range(10)]
    ok=[x[0] for x in res if x[0] is not None]; print('n',n,'solved',len(ok),'/10 median repair steps',statistics.median(ok) if ok else None,'median conflicted queens at start',statistics.median(x[1] for x in res))
# --- random 3-SAT phase transition with DPLL (unit propagation + most frequent variable)
def dpll(cl,cnt):
    cnt[0]+=1
    while True:
        unit=next((c[0] for c in cl if len(c)==1),None)
        if unit is None: break
        cl=assign(cl,unit)
        if cl is None: return False
    if not cl: return True
    freq={}
    m=min(len(c) for c in cl)
    for c in cl:
        if len(c)==m:
            for l in c: freq[l]=freq.get(l,0)+1
    v=max(freq,key=lambda l:freq[l]+freq.get(-l,0))
    for lit in (v,-v):
        n=assign(cl,lit)
        if n is not None and dpll(n,cnt): return True
    return False
def assign(cl,lit):
    out=[]
    for c in cl:
        if lit in c: continue
        if -lit in c:
            c=[x for x in c if x!=-lit]
            if not c: return None
        out.append(c)
    return out
def rand3(n,m,r):
    return [[v if r.random()<.5 else -v for v in r.sample(range(1,n+1),3)] for _ in range(m)]
print('--- random 3-SAT, 75 variables, 100 instances per ratio')
for ratio in [2,3,3.5,4,4.3,4.6,5,6,7,8]:
    sat=0;calls=[]
    for s in range(100):
        r=random.Random(int(ratio*1000)+s); c=[0]; sat+=dpll(rand3(75,int(ratio*75),r),c); calls.append(c[0])
    print(ratio,'satisfiable',sat,'% median DPLL calls',statistics.median(calls),'mean',round(statistics.mean(calls)))
