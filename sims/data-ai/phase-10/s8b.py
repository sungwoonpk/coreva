from lib10 import *
al = gen(0, 24, seed=11)
def sub(d,mask): return {k:v[mask] for k,v in d.items()}
def fp(tr,te,s=0):
    m=HGB(max_iter=200,learning_rate=.08,max_leaf_nodes=15,random_state=s).fit(X(tr,True),np.log(tr['sold']/tr['L']))
    return te['L']*np.exp(m.predict(X(te,True)))
r=[]
for s in range(8):
    idx=np.random.default_rng(s).permutation(len(al['sold'])); k=int(.75*len(idx)); sel=np.zeros(len(idx),bool); sel[idx[:k]]=True
    tr=sub(al,sel); te=sub(al,~sel); r.append(mae(fp(tr,te,s),te['sold']))
print('random 75/25 over 24 months',np.mean(r),np.std(r))
tr=sub(al,al['month']<18); te=sub(al,al['month']>=18)
print('time split 0-17 -> 18-23',mae(fp(tr,te),te['sold']), 'n',len(tr['sold']),len(te['sold']))
# error by month after shift
m=HGB(max_iter=200,learning_rate=.08,max_leaf_nodes=15,random_state=0).fit(X(tr,True),np.log(tr['sold']/tr['L']))
p=te['L']*np.exp(m.predict(X(te,True)))
for s in range(6):
    print('subject',s,'mae',round(mae(p[te['subj']==s],te['sold'][te['subj']==s]),2), 'bias', round(np.mean(p[te['subj']==s]-te['sold'][te['subj']==s]),2))
# train size matched: random split train size = 3600 vs 4800? note
print(len(al['sold']))
# time split using only last K train months before test
for K in [3,6,12,18]:
    tr2=sub(al,(al['month']<18)&(al['month']>=18-K)); print('train last',K,'months',round(mae(fp(tr2,te),te['sold']),2))
