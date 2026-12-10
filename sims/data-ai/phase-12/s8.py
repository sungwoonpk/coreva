exec(open('c4.py').read())
M=lambda it,C=1.4: (lambda s,r: mcts(s,it,r,C))
D=lambda d: (lambda s,r: mm_move(s,d,r))
def score(res,n): w,d,l=res; return f'{w}-{d}-{l} score {(w+0.5*d)/n:.2f}'
t=time.time()
for it,n in [(200,100),(800,100),(3200,60)]:
    for dd in [2,4]:
        print(f'MCTS {it} vs depth {dd}: {score(match(M(it),D(dd),n,5),n)}',round(time.time()-t),flush=True)
for C in [0.2,0.7,1.4,3.0]:
    print(f'C={C} MCTS 800 vs depth 4: {score(match(M(800,C),D(4),100,9),100)}',round(time.time()-t),flush=True)
# evaluate root statistics on an empty board
r=random.Random(1); s=S(); m,root=mcts(s,20000,r,return_root=True)
print('empty board 20000 iterations: visits by column',{k.move:k.N for k in sorted(root.kids,key=lambda k:k.move)})
print('nodes by depth for minimax (alpha-beta, empty board)')
for d in [2,4,6,8]:
    c=[0]; s=S(); t0=time.time(); mm_move(s,d,random.Random(0),c); print(d,c[0],'sec',round(time.time()-t0,2),'full tree ~',7**d)
