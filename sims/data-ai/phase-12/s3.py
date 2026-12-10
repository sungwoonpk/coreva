exec(open('c4.py').read())
import sys
rand=lambda s,r: r.choice(s.moves())
M=lambda it,C=1.4: (lambda s,r: mcts(s,it,r,C))
D=lambda d: (lambda s,r: mm_move(s,d,r))
t=time.time()
for it in [50,200,800,3200]:
    n=40 if it<3200 else 20
    print('MCTS',it,'vs random (w,d,l)',match(M(it),rand,40) if it<800 else '-', '| vs minimax depth 2',match(M(it),D(2),n,1),'| vs depth 4',match(M(it),D(4),n,2),round(time.time()-t),flush=True)
