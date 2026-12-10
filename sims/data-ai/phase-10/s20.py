from lib10 import *
# feedback loop
def loop(a,seed=0,months=30,shock=12):
    rng=np.random.default_rng(seed)
    hist=[]  # list of (X, log sold/L) per month
    errs_true=[];errs_rec=[];sug_bias=[]
    model=None
    for m in range(months):
        d=gen(m,m+1,per_month=300,seed=1000*seed+m,drift=False)
        fair=d['fair']*(1.25 if m>=shock else 1.0)     # market jump at month 12 for everyone
        own=fair*np.exp(rng.normal(0,0.09,len(fair)))
        if model is None: sug=d['L']*0.5
        else: sug=d['L']*np.exp(model.predict(X(d,True)))
        accept=(rng.random(len(fair))<a)&(m>=6)
        sold=np.where(accept,sug,own)     # sellers who follow the suggestion post it, and it sells there
        errs_true.append(np.mean(np.abs(sug-fair))); errs_rec.append(np.mean(np.abs(sug-sold)))
        sug_bias.append(np.mean(sug/fair-1)*100)
        hist.append((X(d,True),np.log(sold/d['L'])))
        Xs=np.vstack([h[0] for h in hist[-3:]]); ys=np.concatenate([h[1] for h in hist[-3:]])
        model=Ridge(1).fit(Xs,ys)
    return np.array(errs_true),np.array(errs_rec),np.array(sug_bias)
for a in [0.0,0.5,0.8,0.95]:
    R=[loop(a,seed=s) for s in range(4)]; et=np.mean([r[0] for r in R],0); er=np.mean([r[1] for r in R],0); sb=np.mean([r[2] for r in R],0)
    print(f'accept {a}: mean true err months 12-29 {et[12:].mean():.2f} | err vs recorded sold {er[12:].mean():.2f} | bias vs fair month 12 {sb[12]:.0f}% month 15 {sb[15]:.0f}% month 20 {sb[20]:.0f}% month 29 {sb[29]:.0f}%')
