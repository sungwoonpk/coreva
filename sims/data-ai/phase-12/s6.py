import random, itertools, math, statistics
# Bayes net: Scam(S), NewAccount(N|S), Damaged(D), LowPrice(L|S,D), Reports(R|S), Photos(F|D)
P_S=0.05; P_D=0.15
def pN(s): return 0.6 if s else 0.2
def pL(s,d): return {(0,0):0.08,(1,0):0.75,(0,1):0.7,(1,1):0.9}[(s,d)]
def pR(s): return 0.4 if s else 0.02
def pF(d): return 0.8 if d else 0.05   # photos show damage
def bern(p,v): return p if v else 1-p
names=['S','D','N','L','R','F']
def joint(a): return bern(P_S,a['S'])*bern(P_D,a['D'])*bern(pN(a['S']),a['N'])*bern(pL(a['S'],a['D']),a['L'])*bern(pR(a['S']),a['R'])*bern(pF(a['D']),a['F'])
def query(var,ev):
    num=[0,0]
    for vals in itertools.product([0,1],repeat=6):
        a=dict(zip(names,vals))
        if all(a[k]==v for k,v in ev.items()): num[a[var]]+=joint(a)
    return num[1]/sum(num)
for ev in [{}, {'L':1}, {'L':1,'F':1}, {'L':1,'F':0}, {'L':1,'N':1}, {'L':1,'N':1,'R':1}, {'L':1,'N':1,'F':1}]:
    print(ev,'P(Scam)=',round(query('S',ev),3),' P(Damaged)=',round(query('D',ev),3))
print('S,D independent: P(D|S=1)=',round(query('D',{'S':1}),3),'P(D)=',round(query('D',{}),3),'| given L: P(D|L,S=1)',round(query('D',{'L':1,'S':1}),3),'P(D|L)',round(query('D',{'L':1}),3))
# sampling for P(S | R=1, L=1)
exact=query('S',{'R':1,'L':1}); ev={'R':1,'L':1}
def sample(r,fix=None):
    a={}; w=1.0
    def draw(k,p):
        nonlocal w
        if fix and k in fix: a[k]=fix[k]; w*=bern(p,fix[k])
        else: a[k]=int(r.random()<p)
    draw('S',P_S); draw('D',P_D); draw('N',pN(a['S'])); draw('L',pL(a['S'],a['D'])); draw('R',pR(a['S'])); draw('F',pF(a['D']))
    return a,w
print('exact P(S|R,L)',exact)
for n in [100,1000,10000]:
    rej=[];lw=[];kept=[]
    for t in range(300):
        r=random.Random(t*n+1)
        s=[sample(r)[0] for _ in range(n)]; k=[a for a in s if a['R']==1 and a['L']==1]
        kept.append(len(k)); rej.append(abs((sum(a['S'] for a in k)/len(k) if k else 0)-exact))
        tw=0;ts=0
        for _ in range(n):
            a,w=sample(r,ev); tw+=w; ts+=w*a['S']
        lw.append(abs(ts/tw-exact))
    print(n,'samples: rejection mean abs error',round(statistics.mean(rej),3),'(kept',round(statistics.mean(kept),1),') | likelihood weighting',round(statistics.mean(lw),3))
print('parameters: full joint',2**6-1,' network',1+1+2+4+2+2)
# --- HMM: demand state Quiet/Busy, observed daily sales bucket 0/1/2
T=[[0.9,0.1],[0.2,0.8]]; E=[[0.6,0.3,0.1],[0.1,0.35,0.55]]; PI=[2/3,1/3]
def gen(n,r):
    z=[0 if r.random()<PI[0] else 1]; 
    for _ in range(n-1): z.append(0 if r.random()<T[z[-1]][0] else 1)
    x=[]
    for s in z:
        u=r.random(); c=0
        for o in range(3):
            c+=E[s][o]
            if u<c: break
        x.append(o)
    return z,x
def fwd(x,T,E,PI):
    al=[];sc=[]
    for t,o in enumerate(x):
        a=[(PI[j] if t==0 else sum(al[-1][i]*T[i][j] for i in range(len(PI))))*E[j][o] for j in range(len(PI))]
        s=sum(a); sc.append(s); al.append([v/s for v in a])
    return al,sc
def bwd(x,T,E,sc):
    n=len(x); K=len(T); be=[[1]*K for _ in range(n)]
    for t in range(n-2,-1,-1):
        be[t]=[sum(T[i][j]*E[j][x[t+1]]*be[t+1][j] for j in range(K))/sc[t+1] for i in range(K)]
    return be
def viterbi(x,T,E,PI):
    K=len(PI); V=[[math.log(PI[j]*E[j][x[0]]) for j in range(K)]]; bp=[]
    for o in x[1:]:
        row=[];b=[]
        for j in range(K):
            i=max(range(K),key=lambda i:V[-1][i]+math.log(T[i][j])); b.append(i); row.append(V[-1][i]+math.log(T[i][j]*E[j][o]))
        V.append(row); bp.append(b)
    s=max(range(K),key=lambda j:V[-1][j]); path=[s]
    for b in reversed(bp): s=b[s]; path.append(s)
    return path[::-1]
acc={k:[] for k in ['majority','emission only','filtering','smoothing','viterbi']}; switches={'truth':[],'smoothing':[],'viterbi':[],'emission':[]}
sw=lambda p: sum(a!=b for a,b in zip(p,p[1:]))
for s in range(200):
    r=random.Random(s); z,x=gen(365,r)
    al,sc=fwd(x,T,E,PI); be=bwd(x,T,E,sc)
    filt=[int(a[1]>a[0]) for a in al]; sm=[int(al[t][1]*be[t][1]>al[t][0]*be[t][0]) for t in range(len(x))]
    em=[int(PI[1]*E[1][o]>PI[0]*E[0][o]) for o in x]; vi=viterbi(x,T,E,PI)
    for k,p in [('majority',[0]*len(z)),('emission only',em),('filtering',filt),('smoothing',sm),('viterbi',vi)]:
        acc[k].append(sum(a==b for a,b in zip(p,z))/len(z))
    for k,p in [('truth',z),('smoothing',sm),('viterbi',vi),('emission',em)]: switches[k].append(sw(p))
print({k:round(statistics.mean(v),3) for k,v in acc.items()})
print('switches per year',{k:round(statistics.mean(v),1) for k,v in switches.items()})
print('paths for 365 days with 2 states: 2^365 ~ 1e',round(365*math.log10(2)),'| forward ops N^2 T =',4*365)
# example day-by-day filtering
al,_=fwd([0,1,2,2,0],T,E,PI); print('filter P(busy) for obs 0,1,2,2,0',[round(a[1],3) for a in al])
# Baum-Welch from one year and from five years
def bw(x,K=2,iters=60,seed=0):
    r=random.Random(seed)
    def row(n): v=[r.random()+0.5 for _ in range(n)]; s=sum(v); return [a/s for a in v]
    T_=[row(K) for _ in range(K)]; E_=[row(3) for _ in range(K)]; P_=row(K); ll=[]
    for it in range(iters):
        al,sc=fwd(x,T_,E_,P_); be=bwd(x,T_,E_,sc); ll.append(sum(math.log(s) for s in sc))
        gam=[[al[t][i]*be[t][i] for i in range(K)] for t in range(len(x))]
        xi=[[0]*K for _ in range(K)]
        for t in range(len(x)-1):
            for i in range(K):
                for j in range(K): xi[i][j]+=al[t][i]*T_[i][j]*E_[j][x[t+1]]*be[t+1][j]/sc[t+1]
        P_=gam[0]; T_=[[xi[i][j]/sum(xi[i]) for j in range(K)] for i in range(K)]
        E_=[[sum(gam[t][i] for t in range(len(x)) if x[t]==o)/sum(g[i] for g in gam) for o in range(3)] for i in range(K)]
    if E_[0][2]>E_[1][2]: T_=[[T_[1][1],T_[1][0]],[T_[0][1],T_[0][0]]]; E_=[E_[1],E_[0]]
    return T_,E_,ll
for n in [365,3650]:
    z,x=gen(n,random.Random(7)); T_,E_,ll=bw(x,iters=150)
    print('Baum-Welch on',n,'days: stay quiet',round(T_[0][0],2),'stay busy',round(T_[1][1],2),'E quiet',[round(v,2) for v in E_[0]],'E busy',[round(v,2) for v in E_[1]],'loglik rose',round(ll[0]),'->',round(ll[-1]),'monotone',all(b>=a-1e-6 for a,b in zip(ll,ll[1:])))
