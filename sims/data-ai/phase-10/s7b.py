import numpy as np
rng=np.random.default_rng(1)
runs,N,G=500,100,100
sd=np.zeros((runs,G+1)); mx=np.zeros((runs,G+1)); p99=np.zeros((runs,G+1))
for r in range(runs):
    x=rng.standard_t(4,N)
    for g in range(G+1):
        sd[r,g]=x.std(); mx[r,g]=np.abs(x).max(); p99[r,g]=np.quantile(np.abs(x),.98)
        x=rng.normal(x.mean(),x.std(),N)
for g in [0,1,10,25,50,100]:
    print(g,'median sd',round(np.median(sd[:,g]),2),'median max|x|',round(np.median(mx[:,g]),2),'median 98pct',round(np.median(p99[:,g]),2),'share sd<0.5',round(np.mean(sd[:,g]<.5),2))
