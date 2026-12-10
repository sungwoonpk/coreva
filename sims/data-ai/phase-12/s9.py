exec(open('c4.py').read())
M=lambda it,C=0.9: (lambda s,r: mcts(s,it,r,C))
def score(res,n): w,d,l=res; return f'{w}-{d}-{l} score {(w+0.5*d)/n:.2f}'
t=time.time()
for a,b,n in [(200,50,100),(800,200,100),(3200,800,60)]:
    print(f'MCTS {a} vs MCTS {b}: {score(match(M(a),M(b),n,11),n)}',round(time.time()-t),flush=True)
# tactical check: does MCTS block an immediate threat?
def threat_test(it,trials=200):
    ok=0; got=0
    r=random.Random(5)
    while got<trials:
        s=S(); over=False
        for _ in range(r.randrange(5,16)):
            if s.play(r.choice(s.moves())): over=True; break
        if over: continue
        me=s.p
        def wins(p):
            out=[]
            for c in s.moves():
                if won(s.bb[p]|1<<s.h[c]): out.append(c)
            return out
        if wins(me) or len(wins(1-me))!=1: continue
        got+=1; ok+= mcts(s,it,r,0.9)==wins(1-me)[0]
    return ok/trials
for it in [50,200,800,3200]:
    print('block an immediate threat, iterations',it,threat_test(it, 200 if it<3200 else 80),round(time.time()-t),flush=True)
