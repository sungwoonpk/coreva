exec(open('s6.py').read().split("# --- HMM")[0].replace("print(","(lambda *a:None)("))
src=open('s6.py').read()
hm=src[src.index("T=[[0.9,0.1]"):src.index("acc={k:[]")]
bwsrc=src[src.index("def bw("):src.index("for n in [365,3650]:\n    z,x=gen")]
exec(hm+bwsrc)
for n in [365,3650]:
    z,x=gen(n,random.Random(7))
    _,sc=fwd(x,T,E,PI); truell=sum(math.log(s) for s in sc)
    runs=[bw(x,iters=200,seed=s) for s in range(10)]
    lls=[r[2][-1] for r in runs]; best=max(range(10),key=lambda i:lls[i])
    T_,E_,ll=runs[best]
    print(n,'true-params loglik',round(truell,1),'| restarts final loglik min',round(min(lls),1),'max',round(max(lls),1),'| best: stay quiet',round(T_[0][0],2),'stay busy',round(T_[1][1],2),'E quiet',[round(v,2) for v in E_[0]],'busy',[round(v,2) for v in E_[1]], '| runs within 2 of best', sum(l>max(lls)-2 for l in lls))
