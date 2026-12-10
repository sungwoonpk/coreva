from lib10 import *
tr = gen(0, 24, seed=1); te = gen(24, 30, seed=2)
m = fit_hgb(tr, True); p = pred(m, te, True)
sig = lambda z: 1/(1+np.exp(z))
print('shift  mae   rmse  sellrate  rev/listing  rev_if_sold_avg')
for s in [0.80,0.85,0.90,0.95,1.0,1.05,1.10,1.15]:
    ask = s*p; ratio = ask/te['fair']; ps = sig(14*(ratio-1.08))
    mae_ = mae(ask, te['sold']); rm = np.sqrt(np.mean((ask-te['sold'])**2))
    print(f'{s:.2f} {mae_:.2f} {rm:.2f} {ps.mean()*100:.1f}% {np.mean(ask*ps):.2f} {np.sum(ask*ps)/np.sum(ps):.2f}')
# two models: A MSE-trained, B trained with underprediction bias? Compare with metric ranking: accuracy of error within $5 
print('mean sold', te['sold'].mean())
