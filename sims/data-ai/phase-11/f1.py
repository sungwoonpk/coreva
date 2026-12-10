import numpy as np
from sklearn.linear_model import LogisticRegression
def world(n,seed,pB=0.3,baseA=0.08,baseB=0.16,reportB=1.0,reportA=1.0,offB=0.5):
    r=np.random.default_rng(seed); g=(r.random(n)<pB).astype(int)  # 1 = campus B
    base=np.where(g==1,baseB,baseA); y=(r.random(n)<base).astype(int)
    mu=np.array([1.2,0.8,0.6])
    x=r.normal(0,1,(n,3))+y[:,None]*mu
    x[:,0]+=g*offB   # B accounts are newer on average
    rep=np.where(g==1,reportB,reportA); label=(y==1)&(r.random(n)<rep)
    return x,g,y,label.astype(int)
def metrics(pred,y,g,score=None):
    out={}
    for k,name in [(0,'A'),(1,'B')]:
        m=g==k; yy=y[m]; pp=pred[m]
        out[name]=dict(flag=pp.mean(),tpr=pp[yy==1].mean(),fpr=pp[yy==0].mean(),ppv=yy[pp==1].mean(),base=yy.mean())
    return out
def show(tag,o): print(f"{tag:34s} flag A {o['A']['flag']:.3f} B {o['B']['flag']:.3f} | TPR A {o['A']['tpr']:.3f} B {o['B']['tpr']:.3f} | FPR A {o['A']['fpr']:.3f} B {o['B']['fpr']:.3f} | PPV A {o['A']['ppv']:.3f} B {o['B']['ppv']:.3f}")
x,g,y,l=world(40000,1); xt,gt,yt,lt=world(40000,2)
m=LogisticRegression().fit(x,y); s=m.predict_proba(xt)[:,1]
print('base rates',yt[gt==0].mean(),yt[gt==1].mean(),'AUC-ish acc',np.mean((s>.5)==yt))
from sklearn.metrics import roc_auc_score
print('AUC A',roc_auc_score(yt[gt==0],s[gt==0]),'AUC B',roc_auc_score(yt[gt==1],s[gt==1]))
t=0.25
o=metrics((s>t).astype(int),yt,gt); show('one threshold 0.25',o)
# calibration by group
for k in [0,1]:
    mk=gt==k; bins=[0,.1,.2,.4,1.0]; row=[]
    for a,b in zip(bins[:-1],bins[1:]):
        q=mk&(s>=a)&(s<b); row.append((round(s[q].mean(),3),round(yt[q].mean(),3),int(q.sum())))
    print('calibration group',k,row)
# per-group thresholds to equalize TPR at target 0.70
def thr_for(metric,target,k,kind):
    mk=gt==k
    best=None
    for t in np.linspace(0.01,0.9,300):
        p=(s>t)
        if kind=='tpr': v=p[mk&(yt==1)].mean()
        elif kind=='fpr': v=p[mk&(yt==0)].mean()
        elif kind=='flag': v=p[mk].mean()
        if best is None or abs(v-target)<abs(best[1]-target): best=(t,v)
    return best[0]
for kind,target in [('tpr',0.70),('fpr',0.10),('flag',0.15)]:
    tA=thr_for(None,target,0,kind); tB=thr_for(None,target,1,kind)
    p=np.where(gt==0,s>tA,s>tB).astype(int); show(f'equalize {kind}={target} (thr A {tA:.2f}, B {tB:.2f})',metrics(p,yt,gt))
# bias sources: representation
print('--- representation: group B share in training')
for pB in [0.02,0.1,0.3]:
    x2,g2,y2,l2=world(40000,3,pB=pB,offB=0.0)
    # make B's relationship different: B signals weaker on x[:,1]
    r=np.random.default_rng(4); x2[:,1]=np.where(g2==1,r.normal(0,1,len(y2))+y2*(-0.6),x2[:,1])  # reversed direction for B on feature 1
    m2=LogisticRegression().fit(x2,y2)
    xt2,gt2,yt2,_=world(40000,5,pB=0.3,offB=0.0); r=np.random.default_rng(6); xt2[:,1]=np.where(gt2==1,r.normal(0,1,len(yt2))+yt2*(-0.6),xt2[:,1])
    s2=m2.predict_proba(xt2)[:,1]; 
    print('B share',pB,'AUC A',round(roc_auc_score(yt2[gt2==0],s2[gt2==0]),3),'AUC B',round(roc_auc_score(yt2[gt2==1],s2[gt2==1]),3))
# measurement bias: label under-reporting for B
print('--- measurement: scam only recorded if reported (A 90%, B 50%)')
x3,g3,y3,l3=world(40000,7,reportA=0.9,reportB=0.5)
m3=LogisticRegression().fit(x3,l3); s3=m3.predict_proba(xt)[:,1]
for tag,lab in [('measured (reported) labels',None),('true labels',yt)]:
    pass
t=0.12
p=(s3>t).astype(int); o=metrics(p,yt,gt); show('trained on reported labels, true eval',o)
# reported-label eval
lt3=np.where(gt==1,(yt==1)&(np.random.default_rng(8).random(len(yt))<0.5),(yt==1)&(np.random.default_rng(9).random(len(yt))<0.9)).astype(int)
o2=metrics(p,lt3,gt); show('same model, reported-label eval',o2)
print('flag rate group A',p[gt==0].mean(),'B',p[gt==1].mean())
