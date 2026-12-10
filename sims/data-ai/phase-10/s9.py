from lib10 import *
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
import hashlib, warnings; warnings.filterwarnings('ignore')
tr=gen(0,5,seed=1); te=gen(24,30,seed=2)   # 1000 train listings
sc=StandardScaler().fit(X(tr,True)); Xtr=sc.transform(X(tr,True)); Xte=sc.transform(X(te,True)); y=np.log(tr['sold']/tr['L'])
def run(h,seed,lr=0.01):
    m=MLPRegressor(hidden_layer_sizes=(h,),learning_rate_init=lr,max_iter=300,random_state=seed,early_stopping=False).fit(Xtr,y)
    return mae(te['L']*np.exp(m.predict(Xte)),te['sold'])
A=[run(8,s) for s in range(20)]; B=[run(16,s) for s in range(20)]
print('A h=8 mean',np.mean(A),'sd',np.std(A),'min',min(A),'max',max(A))
print('B h=16 mean',np.mean(B),'sd',np.std(B),'min',min(B),'max',max(B))
print('B better than A when paired by seed',np.mean(np.array(B)<np.array(A)), 'diff mean',np.mean(np.array(A)-np.array(B)))
# single-seed verdicts: how often does seed s pick the right winner
print('diff of means sign', np.mean(A)>np.mean(B))
wrong=0
for s in range(20):
    for t in range(20):
        if (A[s]<B[t])!=(np.mean(A)<np.mean(B)): wrong+=1
print('one run each, wrong winner share',wrong/400)
# determinism
a=run(8,0); b=run(8,0); print('same seed twice',a,b,a==b)
# data version effect: hashing
h=lambda d: hashlib.sha256(np.ascontiguousarray(d['sold']).tobytes()).hexdigest()[:8]
print('data hash',h(tr),h(gen(0,5,seed=1)),h(gen(0,5,seed=3)))
# 5 reruns sd of simple ridge (deterministic)
