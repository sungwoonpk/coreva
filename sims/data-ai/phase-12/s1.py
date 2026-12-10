import random, heapq, itertools, statistics
# --- agents: books appear in lockers on a 4x4 grid
def run(agent, seed, steps=400, p=0.015, sense_all=False):
    r=random.Random(seed); N=4
    books=set(); pos=(0,0); got=0; moves=0; mem={}; waited=0
    order=[(x,y if x%2==0 else N-1-y) for x in range(N) for y in range(N)]
    # snake patrol order
    order=[]
    for y in range(N):
        xs=range(N) if y%2==0 else range(N-1,-1,-1)
        order+= [(x,y) for x in xs]
    cycle=order+order[::-1][1:-1]; ci=0
    ages={}
    for t in range(steps):
        for x in range(N):
            for y in range(N):
                if (x,y) not in books and r.random()<p: books.add((x,y)); ages[(x,y)]=t
        if pos in books:
            books.remove(pos); got+=1; waited+=t-ages[pos]; continue
        if agent=='random': d=r.choice([(1,0),(-1,0),(0,1),(0,-1)])
        elif agent=='patrol':
            ci=(ci+1)%len(cycle); tx=cycle[ci]; d=(tx[0]-pos[0],tx[1]-pos[1])
        elif agent=='sees':
            if books:
                tx=min(books,key=lambda b:abs(b[0]-pos[0])+abs(b[1]-pos[1]))
                d=((tx[0]>pos[0])-(tx[0]<pos[0]),0) if tx[0]!=pos[0] else (0,(tx[1]>pos[1])-(tx[1]<pos[1]))
            else: d=(0,0)
        elif agent=='memory':
            # go to the locker not visited for longest, ties by distance
            mem[pos]=t
            tx=min(((x,y) for x in range(N) for y in range(N) if (x,y)!=pos),key=lambda c:(mem.get(c,-10**6)+ (abs(c[0]-pos[0])+abs(c[1]-pos[1]))*3))
            d=((tx[0]>pos[0])-(tx[0]<pos[0]),0) if tx[0]!=pos[0] else (0,(tx[1]>pos[1])-(tx[1]<pos[1]))
        nx,ny=pos[0]+d[0],pos[1]+d[1]
        if 0<=nx<N and 0<=ny<N and (nx,ny)!=pos: pos=(nx,ny); moves+=1
    return got, moves, waited/max(got,1), len(books)
for a in ['random','patrol','memory','sees']:
    R=[run(a,s) for s in range(300)]
    print(f'{a:8s} collected {statistics.mean(x[0] for x in R):.1f}  moves {statistics.mean(x[1] for x in R):.0f}  avg wait {statistics.mean(x[2] for x in R):.1f}  left over {statistics.mean(x[3] for x in R):.1f}  score(collected*10-moves) {statistics.mean(10*x[0]-x[1] for x in R):.0f}')
# --- state space: pickup route on 8x8 grid with walls
def make(k,seed):
    r=random.Random(seed); W=12
    walls={(r.randrange(W),r.randrange(W)) for _ in range(28)}
    free=[(x,y) for x in range(W) for y in range(W) if (x,y) not in walls]
    start=(0,0); walls.discard(start)
    # reachable
    seen={start}; st=[start]
    while st:
        c=st.pop()
        for d in [(1,0),(-1,0),(0,1),(0,-1)]:
            n=(c[0]+d[0],c[1]+d[1])
            if 0<=n[0]<W and 0<=n[1]<W and n not in walls and n not in seen: seen.add(n); st.append(n)
    L=r.sample(sorted(seen-{start}),k)
    return W,walls,start,L,len(seen)
def solve(W,walls,start,L,h):
    full=(1<<len(L))-1; idx={p:i for i,p in enumerate(L)}
    def man(a,b): return abs(a[0]-b[0])+abs(a[1]-b[1])
    def mst(pts):
        if not pts: return 0
        ins={pts[0]}; tot=0; rest=set(pts[1:])
        while rest:
            d,p=min((min(man(q,p) for q in ins),p) for p in rest); tot+=d; ins.add(p); rest.remove(p)
        return tot
    def H(pos,mask):
        rem=[L[i] for i in range(len(L)) if not mask>>i&1]
        if h=='zero' or not rem: return 0
        if h=='count': return len(rem)
        if h=='farthest': return max(man(pos,p) for p in rem)
        if h=='mst': return mst(rem)+min(man(pos,p) for p in rem)
    s=(start,0); g={s:0}; pq=[(H(*s),0,0,s)]; c=0; exp=0
    while pq:
        f,_,gg,(pos,mask)=heapq.heappop(pq)
        if gg>g[(pos,mask)]: continue
        if mask==full: return gg,exp
        exp+=1
        for d in [(1,0),(-1,0),(0,1),(0,-1)]:
            n=(pos[0]+d[0],pos[1]+d[1])
            if 0<=n[0]<W and 0<=n[1]<W and n not in walls:
                m=mask|(1<<idx[n]) if n in idx else mask
                ng=gg+1
                if ng<g.get((n,m),1e9):
                    g[(n,m)]=ng; c+=1; heapq.heappush(pq,(ng+H(n,m),-ng,ng,(n,m)))
print('--- pickup route, 12x12 grid')
for k in [3,6,9]:
    res={h:[] for h in ['zero','count','farthest','mst']}; free=[]
    for s in range(15):
        W,walls,start,L,nf=make(k,s); free.append(nf)
        base=None
        for h in res:
            cost,exp=solve(W,walls,start,L,h); res[h].append(exp)
            base=base or cost; assert cost==base,(h,cost,base)
    print('k',k,'free cells',statistics.mean(free),'states',round(statistics.mean(free)*2**k),{h:round(statistics.mean(v)) for h,v in res.items()})
