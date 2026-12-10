exec(open('a1.py').read().split("lr=LogisticRegression")[0])
import time
def advtrain(make,gradf,rounds,eps,per_round=True):
    m=make().fit(Xt,yt); XA=[Xt]; YA=[yt]
    for rnd in range(rounds):
        XA.append(fgsm(m,gradf,Xt,yt,eps)); YA.append(yt)
        m=make().fit(np.vstack(XA),np.concatenate(YA))
    return m
t=time.time()
for name,make,gf in [('LR',lambda: LogisticRegression(max_iter=3000),grad_lr),('MLP',lambda: MLPClassifier((64,),max_iter=400,random_state=0),grad_mlp)]:
    m=advtrain(make,gf,10,0.15)
    print(name,'adv-trained: clean',round(m.score(Xe,ye),3),'FGSM own',[(e,round(m.score(fgsm(m,gf,Xe,ye,e),ye),3)) for e in [0.05,0.1,0.15,0.2]],round(time.time()-t))
