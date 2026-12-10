from lib10 import *
tr=gen(0,24,seed=1); te=gen(24,30,seed=2)
m=fit_hgb(tr,False); p=pred(m,te,False); e=np.abs(p-te['sold']); tot=e.sum()
print('draft mae',e.mean(),'n',len(e))
def seg(name,mask):
    print(f'{name:28s} share of listings {mask.mean()*100:5.1f}%  mae {e[mask].mean():6.2f}  share of total error {e[mask].sum()/tot*100:5.1f}%  bias {np.mean((p-te["sold"])[mask]):6.2f}')
for s in range(6): seg(f'subject {s}',te['subj']==s)
for c in [1,2,3,4]: seg(f'condition {c}',te['cond']==c)
for lo,hi in [(0,2),(2,4),(4,6),(6,9)]: seg(f'age {lo}-{hi}',(te['age']>=lo)&(te['age']<hi))
for lo,hi in [(0,50),(50,100),(100,260)]: seg(f'list price {lo}-{hi}',(te['L']>=lo)&(te['L']<hi))
seg('newed=1',te['newed']==1); seg('newed=0',te['newed']==0)
top=np.argsort(-e)[:50]; print('top50 errors: newed share',te['newed'][top].mean(),'mean age',te['age'][top].mean(),'bias mean',np.mean((p-te['sold'])[top]))
# upper bound
rest=e[te['newed']==0].mean(); ub=np.where(te['newed']==1,rest,e).mean(); print('if newed segment as good as the rest',ub)
# the fix
m2=fit_hgb(tr,True); p2=pred(m2,te,True); e2=np.abs(p2-te['sold']); print('fixed mae',e2.mean(),'newed seg',e2[te['newed']==1].mean(),'rest',e2[te['newed']==0].mean())
# after fix residual analysis by subject
for s in range(6): print('after fix subject',s,round(e2[te['subj']==s].mean(),2),'bias',round(np.mean((p2-te['sold'])[te['subj']==s]),2))
# older-segment: age>=4 draft error
print('age>=4 newed share',te['newed'][te['age']>=4].mean())
