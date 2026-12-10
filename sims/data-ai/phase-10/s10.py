from lib10 import *
import itertools, time
tr=gen(0,8,seed=1); va=gen(18,24,seed=4); te=gen(24,30,seed=2)
Xtr=X(tr,True); ytr=np.log(tr['sold']/tr['L']); Xva=X(va,True); Xte=X(te,True)
def fit(lr,leaves,msl,l2,iters=90,seed=0):
    return HGB(learning_rate=lr,max_leaf_nodes=int(leaves),min_samples_leaf=int(msl),l2_regularization=l2,max_iter=int(iters),random_state=seed).fit(Xtr,ytr)
def score(m,d,Xd): return mae(d['L']*np.exp(m.predict(Xd)),d['sold'])
def evalcfg(c,iters=90):
    m=fit(*c,iters=iters); return score(m,va,Xva),score(m,te,Xte)
def rand(rng):
    return (10**rng.uniform(-2.5,-0.3), rng.integers(3,61), rng.integers(5,120), 10**rng.uniform(-3,2))
# grid 3^4
g=[ (lr,lv,ms,l2) for lr in [0.01,0.07,0.4] for lv in [4,15,50] for ms in [10,40,100] for l2 in [0.01,1,50] ]
t=time.time(); G=[evalcfg(c) for c in g]; print('grid time',time.time()-t)
G=np.array(G); b=G[:,0].argmin(); print('grid 81: best val',G[b,0],'its test',G[b,1],'| best test anywhere',G[:,1].min(),'| median cfg test',np.median(G[:,1]))
# distinct values of lr tested: 3
R={}
for budget in [9,27,81]:
    vs=[];ts=[]
    for rep in range(12):
        rng=np.random.default_rng(100+rep); cs=[rand(rng) for _ in range(budget)]
        E=np.array([evalcfg(c) for c in cs]); b=E[:,0].argmin(); vs.append(E[b,0]); ts.append(E[b,1])
    R[budget]=(np.mean(vs),np.mean(ts),np.std(ts)); print('random',budget,'val',round(np.mean(vs),3),'test',round(np.mean(ts),3),'sd',round(np.std(ts),3))
# successive halving: 27 configs
sv=[];cost=[]
for rep in range(12):
    rng=np.random.default_rng(100+rep); cs=[rand(rng) for _ in range(27)]
    it=10; pool=cs; tot=0
    while True:
        E=np.array([evalcfg(c,it) for c in pool]); tot+=it*len(pool)
        if len(pool)==1 or it>=90: break
        keep=np.argsort(E[:,0])[:max(1,len(pool)//3)]; pool=[pool[i] for i in keep]; it*=3
    b=E[:,0].argmin(); sv.append(E[b,1]); cost.append(tot)
print('succ halving test',np.mean(sv),'cost trees',np.mean(cost),'vs random27 cost',27*90)
# sensitivity: how much does each hyperparam matter in grid (range of mean test by value)
names=['lr','leaves','min_leaf','l2']
for i,n in enumerate(names):
    vals=sorted(set(c[i] for c in g)); print(n,[round(np.mean([G[j,1] for j,c in enumerate(g) if c[i]==v]),2) for v in vals])
