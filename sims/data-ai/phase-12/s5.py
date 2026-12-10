import heapq, random, time, itertools, statistics
# STRIPS blocks world: facts as strings, actions with pre, add, delete
def actions(n):
    B=[chr(65+i) for i in range(n)]; A=[]
    for x in B:
        A.append((f'pickup({x})',{('clear',x),('ontable',x),('handempty',)},{('holding',x)},{('ontable',x),('clear',x),('handempty',)}))
        A.append((f'putdown({x})',{('holding',x)},{('ontable',x),('clear',x),('handempty',)},{('holding',x)}))
        for y in B:
            if x!=y:
                A.append((f'stack({x},{y})',{('holding',x),('clear',y)},{('on',x,y),('clear',x),('handempty',)},{('holding',x),('clear',y)}))
                A.append((f'unstack({x},{y})',{('on',x,y),('clear',x),('handempty',)},{('holding',x),('clear',y)},{('on',x,y),('clear',x),('handempty',)}))
    return [(nm,frozenset(p),frozenset(a),frozenset(d)) for nm,p,a,d in A]
def towers(n,r):
    B=[chr(65+i) for i in range(n)]; r.shuffle(B); stacks=[]
    for b in B:
        if stacks and r.random()<0.7: r.choice(stacks).append(b)
        else: stacks.append([b])
    return stacks
def state(stacks,goal=False):
    s=set()
    for st in stacks:
        s.add(('ontable',st[0]))
        for lo,hi in zip(st,st[1:]): s.add(('on',hi,lo))
        if not goal: s.add(('clear',st[-1]))
    if not goal: s.add(('handempty',))
    return frozenset(s)
def relaxed(s,goal,A,mode):
    cost={f:0 for f in s}
    changed=True
    while changed:
        changed=False
        for nm,p,a,d in A:
            if all(q in cost for q in p):
                c=1+(sum(cost[q] for q in p) if mode=='add' else max((cost[q] for q in p),default=0))
                for f in a:
                    if f not in cost or c<cost[f]: cost[f]=c; changed=True
    vals=[cost.get(g,10**6) for g in goal]
    return sum(vals) if mode=='add' else max(vals)
def search(init,goal,A,h,w_greedy=False,limit=300000):
    def H(s):
        if h=='blind': return 0
        if h=='goals': return len(goal-s)
        return relaxed(s,goal,A,h)
    g={init:0}; pq=[(H(init),0,0,init)]; c=0; exp=0; closed=set()
    while pq:
        f,_,gg,s=heapq.heappop(pq)
        if goal<=s: return gg,exp
        if s in closed: continue
        closed.add(s); exp+=1
        if exp>limit: return None,exp
        for nm,p,a,d in A:
            if p<=s:
                n=(s-d)|a; ng=gg+1
                if ng<g.get(n,1e9):
                    g[n]=ng; c+=1; hv=H(n); heapq.heappush(pq,((hv if w_greedy else ng+hv),c,ng,n))
    return None,exp
for n in [4,5,6,7]:
    A=actions(n); res={}
    inst=[]
    for s in range(8):
        r=random.Random(s*31+n); inst.append((state(towers(n,r)),state(towers(n,r),goal=True)))
    for name,h,gr in [('blind (breadth-first)','blind',False),('A* with unmet goals','goals',False),('A* with h_max (relaxed)','max',False),('greedy with h_add (relaxed)','add',True)]:
        if n==7 and name.startswith('A* with h_max'): pass
        t=time.time(); out=[search(i,g,A,h,gr) for i,g in inst]; dt=time.time()-t
        lens=[o[0] for o in out if o[0] is not None]; ex=[o[1] for o in out]
        print(f'n={n} {name:28s} median nodes expanded {statistics.median(ex):.0f}  median plan length {statistics.median(lens) if lens else None}  solved {len(lens)}/8  sec {dt:.1f}',flush=True)
