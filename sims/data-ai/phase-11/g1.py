import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np
from scipy.stats import norm
print('--- detect at least one harmful output in n tests')
for p in [0.01,0.001,0.0001]:
    print(p,[ (n,round(1-(1-p)**n,3)) for n in [100,1000,10000]], 'tests for 95% chance:',int(np.ceil(np.log(0.05)/np.log(1-p))), 'incidents per 1M outputs:',int(p*1e6))
print('--- guard threshold, harmful 0.5% of 1M requests, score N(2.2,1) harmful vs N(0,1) benign')
N=1_000_000; base=0.005
for thr in [0.5,1.0,1.5,2.0,2.5,3.0]:
    tpr=1-norm.cdf(thr-2.2); fpr=1-norm.cdf(thr)
    tp=base*N*tpr; fp=(1-base)*N*fpr; fn=base*N*(1-tpr)
    print(f'thr {thr}: caught {tpr:.3f} ({int(tp)}), missed {int(fn)}, wrongly blocked {int(fp)}, precision {tp/(tp+fp):.3f}')
print('--- attempts: chance an attacker gets through at least once')
for p in [0.001,0.01,0.05]:
    print(p,[(k,round(1-(1-p)**k,3)) for k in [10,100,1000]])
print('--- training energy arithmetic')
def run(N,D,peak=989e12,mfu=0.4,w_gpu=700,overhead=1.5,pue=1.2,ci=0.4):
    flops=6*N*D; gpu_s=flops/(peak*mfu); gpu_h=gpu_s/3600; kwh=gpu_h*w_gpu/1000*overhead*pue; t=kwh*ci/1000
    return flops,gpu_h,kwh,t
for name,N,D in [('1B params, 20B tokens',1e9,20e9),('7B params, 2T tokens',7e9,2e12),('70B params, 15T tokens',70e9,15e12)]:
    f,h,k,t=run(N,D); print(f'{name}: FLOPs {f:.2e}, GPU-hours {h:,.0f}, energy {k/1000:,.0f} MWh, CO2e at 0.4 kg/kWh {t:,.0f} t')
for ci in [0.05,0.4,0.8]:
    f,h,k,t=run(7e9,2e12,ci=ci); print('7B at grid intensity',ci,'kg/kWh ->',round(t,1),'t')
# our price model: wall time
import sys; sys.path.insert(0, os.path.join(HERE, '..', 'phase-10')); from lib10 import *; import time
tr=gen(0,24,seed=1); t0=time.perf_counter(); fit_hgb(tr,True); dt=time.perf_counter()-t0
print('our boosted trees training seconds',round(dt,2),'-> at an assumed 30 W laptop:',round(dt*30/3600,5),'Wh')
