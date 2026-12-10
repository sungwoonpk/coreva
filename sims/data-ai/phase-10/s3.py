from lib10 import *
tr = gen(0, 24, seed=1); te = gen(24, 30, seed=2)
r = tr['sold']/tr['L']
print('1 median ratio', mae(te['L']*np.median(r), te['sold']))
# by condition
tab = {c: np.median(r[tr['cond']==c]) for c in [1,2,3,4]}
print('2 by cond', mae(te['L']*np.array([tab[c] for c in te['cond']]), te['sold']))
# age bucket x cond
ab = lambda d: np.minimum(d['age']//2, 3).astype(int)
tab2 = {}
for a in range(4):
    for c in [1,2,3,4]:
        mk=(ab(tr)==a)&(tr['cond']==c); tab2[(a,c)] = np.median(r[mk])
print('3 age x cond table', mae(te['L']*np.array([tab2[(a,c)] for a,c in zip(ab(te), te['cond'])]), te['sold']))
# last month's mean sold ratio per subject (naive)
for hid in [False, True]:
    lr = Ridge(1.0).fit(X(tr,hid), np.log(r)); p = te['L']*np.exp(lr.predict(X(te,hid)))
    print('ridge hidden', hid, mae(p, te['sold']))
    m = fit_hgb(tr, hid); print('hgb hidden', hid, mae(pred(m,te,hid), te['sold']))
# seasonal naive: previous month's mean ratio per subject
