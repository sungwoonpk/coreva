from lib10 import *
tr = gen(0, 24, seed=1); te = gen(24, 30, seed=2)
m = fit_hgb(tr); print('mae hidden=False', mae(pred(m, te), te['sold']))
m2 = fit_hgb(tr, hidden=True); print('mae hidden=True', mae(pred(m2, te, True), te['sold']))
print('mean sold', te['sold'].mean(), 'n', len(tr['sold']))
print('baseline 0.5L', mae(0.5*te['L'], te['sold']))
