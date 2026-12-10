import math, random, time
H=6; W=7; H1=H+1
BOT=[1<<(c*H1) for c in range(W)]
def won(b):
    for s in (1,H1,H1-1,H1+1):
        m=b&(b>>s)
        if m&(m>>(2*s)): return True
    return False
class S:
    __slots__=('bb','h','p','n')
    def __init__(s): s.bb=[0,0]; s.h=[c*H1 for c in range(W)]; s.p=0; s.n=0
    def copy(s):
        t=S.__new__(S); t.bb=s.bb[:]; t.h=s.h[:]; t.p=s.p; t.n=s.n; return t
    def moves(s): return [c for c in range(W) if s.h[c]<c*H1+H]
    def play(s,c):
        s.bb[s.p]|=1<<s.h[c]; s.h[c]+=1; w=won(s.bb[s.p]); s.p^=1; s.n+=1; return w
def rollout(s,r):
    while True:
        ms=s.moves()
        if not ms: return -1
        mover=s.p
        if s.play(r.choice(ms)): return mover
class Node:
    __slots__=('kids','untried','N','U','mover','winner','move')
    def __init__(s,state,mover,winner,move):
        s.kids=[]; s.untried=[] if winner is not None else state.moves(); s.N=0; s.U=0.0; s.mover=mover; s.winner=winner; s.move=move
def mcts(root_state,iters,r,C=1.4,return_root=False):
    root=Node(root_state,1-root_state.p,None,None)
    for it in range(iters):
        st=root_state.copy(); node=root; path=[node]
        while not node.untried and node.kids:
            lg=math.log(node.N)
            node=max(node.kids,key=lambda k:k.U/k.N+C*math.sqrt(lg/k.N)); st.play(node.move); path.append(node)
        if node.untried:
            m=node.untried.pop(r.randrange(len(node.untried))); mover=st.p; w=st.play(m)
            child=Node(st,mover,mover if w else (-1 if not st.moves() else None),m); node.kids.append(child); node=child; path.append(node)
        res=node.winner if node.winner is not None else rollout(st,r)
        for nd in path:
            nd.N+=1; nd.U+= 1.0 if res==nd.mover else (0.5 if res==-1 else 0.0)
    best=max(root.kids,key=lambda k:k.N)
    return (best.move,root) if return_root else best.move
# depth-limited minimax with alpha-beta and a simple window heuristic
LINES=[]
for c in range(W):
    for rw in range(H):
        for dc,dr in ((1,0),(0,1),(1,1),(1,-1)):
            cells=[(c+i*dc,rw+i*dr) for i in range(4)]
            if all(0<=x<W and 0<=y<H for x,y in cells): LINES.append(sum(1<<(x*H1+y) for x,y in cells))
def evalf(s,me):
    a=s.bb[me]; b=s.bb[1-me]; sc=0
    for l in LINES:
        x=a&l; y=b&l
        if x and not y: sc+=(0,1,5,25,0)[bin(x).count('1')]
        elif y and not x: sc-=(0,1,5,25,0)[bin(y).count('1')]
    return sc
ORDER=[3,2,4,1,5,0,6]
def negamax(s,d,a,b,cnt):
    cnt[0]+=1
    ms=[c for c in ORDER if s.h[c]<c*H1+H]
    if not ms: return 0
    if d==0: return evalf(s,s.p)
    best=-10**9
    for c in ms:
        t=s.copy(); w=t.play(c)
        v=100000+d if w else -negamax(t,d-1,-b,-a,cnt)
        best=max(best,v); a=max(a,v)
        if a>=b: break
    return best
def mm_move(s,d,r,cnt=None):
    cnt=cnt if cnt is not None else [0]
    best=None; bv=-10**9
    ms=[c for c in ORDER if s.h[c]<c*H1+H]
    for c in ms:
        t=s.copy(); w=t.play(c)
        v=100000+d if w else -negamax(t,d-1,-10**9,10**9,cnt)
        v+=r.random()*0.5
        if v>bv: bv=v;best=c
    return best
def game(a,b,r,opening=2):
    s=S()
    for _ in range(opening): s.play(r.choice(s.moves()))
    pl=[a,b]
    while True:
        if not s.moves(): return -1
        mover=s.p; m=pl[mover](s,r)
        if s.play(m): return mover
def match(a,b,n,seed=0):
    w=d=l=0
    for g in range(n):
        r=random.Random(seed*1000+g)
        if g%2==0: res=game(a,b,r); ap=0
        else: res=game(b,a,r); ap=1
        if res==-1: d+=1
        elif res==ap: w+=1
        else: l+=1
    return w,d,l
