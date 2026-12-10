import numpy as np, warnings; warnings.filterwarnings('ignore')
from statsmodels.tsa.holtwinters import ExponentialSmoothing, SimpleExpSmoothing, Holt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.seasonal import STL
MONTH=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
SEAS=np.array([1.6,0.9,0.7,0.65,0.6,0.55,0.8,1.9,1.6,0.8,0.7,0.8]); SEAS=SEAS/SEAS.mean()
def series(seed=0,n=96,spike=None):
    r=np.random.default_rng(seed); t=np.arange(n)
    level=200+2.0*t
    ar=np.zeros(n)
    for i in range(1,n): ar[i]=0.5*ar[i-1]+r.normal(0,0.06)
    y=level*SEAS[t%12]*np.exp(ar)
    if spike is not None: y[spike]*=1.6
    return y
