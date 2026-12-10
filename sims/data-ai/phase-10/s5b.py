import numpy as np
rng=np.random.default_rng(5)
n=3000
z=np.clip(rng.normal(2.7,0.85,n),0.5,4.5)
true=np.clip(np.round(z),1,4).astype(int)
def kappa(a,b):
    po=np.mean(a==b); pe=sum(np.mean(a==c)*np.mean(b==c) for c in range(1,5)); return (po-pe)/(1-pe)
for sd in [0.5,0.25]:
    L=np.clip(np.round(z[:,None]+rng.normal(0,sd,(n,5))),1,4).astype(int)
    print('sd',sd,'single',round(np.mean(L[:,0]==true),3),'kappa',round(kappa(L[:,0],L[:,1]),3),'within1',round(np.mean(np.abs(L[:,0]-true)<=1),3))
    for k in [3,5]:
        mode=np.array([np.bincount(r,minlength=5).argmax() for r in L[:,:k]])
        print(' k',k,'acc',round(np.mean(mode==true),3),'all agree',round(np.mean((L[:,:k]==L[:,[0]]).all(axis=1)),3))
    # disagreement share between first two
    print(' pair disagree',round(np.mean(L[:,0]!=L[:,1]),3))
# where do the errors sit: distance of z to nearest boundary
L=np.clip(np.round(z+rng.normal(0,0.25,n)),1,4).astype(int)
d=np.abs((z%1)-0.5); near=d<0.15
print('items within 0.15 of boundary',near.mean(),'err share near',np.mean(L[near]!=true[near]),'far',np.mean(L[~near]!=true[~near]))
