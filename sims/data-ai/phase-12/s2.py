import random, math
from functools import lru_cache
W=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def win(b):
    for a,c,d in W:
        if b[a]!='.' and b[a]==b[c]==b[d]: return b[a]
    return None
def mm(b,p,cnt):
    cnt[0]+=1
    w=win(b)
    if w: return 1 if w=='X' else -1
    if '.' not in b: return 0
    vals=[mm(b[:i]+p+b[i+1:],'O' if p=='X' else 'X',cnt) for i in range(9) if b[i]=='.']
    return max(vals) if p=='X' else min(vals)
def ab(b,p,a,bt,cnt,order):
    cnt[0]+=1
    w=win(b)
    if w: return 1 if w=='X' else -1
    if '.' not in b: return 0
    v=-2 if p=='X' else 2
    for i in order(b,p):
        x=ab(b[:i]+p+b[i+1:],'O' if p=='X' else 'X',a,bt,cnt,order)
        if p=='X': v=max(v,x); a=max(a,v)
        else: v=min(v,x); bt=min(bt,v)
        if a>=bt: break
    return v
start='.'*9
c=[0]; print('minimax value',mm(start,'X',c),'nodes',c[0])
nat=lambda b,p:[i for i in range(9) if b[i]=='.']
centre=lambda b,p:[i for i in [4,0,2,6,8,1,3,5,7] if b[i]=='.']
@lru_cache(None)
def val(b,p):
    w=win(b)
    if w: return 1 if w=='X' else -1
    if '.' not in b: return 0
    vs=[val(b[:i]+p+b[i+1:],'O' if p=='X' else 'X') for i in range(9) if b[i]=='.']
    return max(vs) if p=='X' else min(vs)
q=lambda p:'O' if p=='X' else 'X'
best=lambda b,p: sorted(nat(b,p),key=lambda i: val(b[:i]+p+b[i+1:],q(p)),reverse=(p=='X'))
worst=lambda b,p: best(b,p)[::-1]
rnd=random.Random(0)
for name,o in [('natural',nat),('centre first',centre),('best move first',best),('worst move first',worst)]:
    c=[0]; v=ab(start,'X',-2,2,c,o); print('alpha-beta',name,v,c[0])
ords=[]
for s in range(30):
    r=random.Random(s); c=[0]
    ab(start,'X',-2,2,c,lambda b,p:r.sample(nat(b,p),len(nat(b,p)))); ords.append(c[0])
print('alpha-beta random order mean',sum(ords)/len(ords),min(ords),max(ords))
# transposition
@lru_cache(None)
def pos(b,p):
    if win(b) or '.' not in b: return 1
    return 1
seen=set()
def explore(b,p):
    if b in seen: return
    seen.add(b)
    if win(b) or '.' not in b: return
    for i in range(9):
        if b[i]=='.': explore(b[:i]+p+b[i+1:],q(p))
explore(start,'X'); print('distinct positions',len(seen))
# expectimax vs minimax against a random O
@lru_cache(None)
def emax(b,p):
    w=win(b)
    if w: return 1.0 if w=='X' else -1.0
    if '.' not in b: return 0.0
    vs=[emax(b[:i]+p+b[i+1:],q(p)) for i in range(9) if b[i]=='.']
    return max(vs) if p=='X' else sum(vs)/len(vs)
def play(xpol,seed):
    r=random.Random(seed); b=start; p='X'
    while True:
        if win(b): return win(b)
        if '.' not in b: return 'D'
        if p=='X': m=xpol(b,r)
        else: m=r.choice(nat(b,p))
        b=b[:m]+p+b[m+1:]; p=q(p)
def minimax_x(b,r):
    ms=nat(b,'X'); vs=[val(b[:i]+'X'+b[i+1:],'O') for i in ms]; mx=max(vs); return r.choice([m for m,v in zip(ms,vs) if v==mx])
def emax_x(b,r):
    ms=nat(b,'X'); vs=[emax(b[:i]+'X'+b[i+1:],'O') for i in ms]; mx=max(vs); return r.choice([m for m,v in zip(ms,vs) if v==mx])
def rand_x(b,r): return r.choice(nat(b,'X'))
for n,pol in [('random X',rand_x),('minimax X',minimax_x),('expectimax X',emax_x)]:
    res=[play(pol,s) for s in range(20000)]
    print(n,'vs random O: win',res.count('X')/len(res),'draw',res.count('D')/len(res),'loss',res.count('O')/len(res))
