import numpy as np, math
r=np.random.default_rng(0)
print('== benchmark noise: 95% interval half-width of accuracy p=0.8')
for n in (100,500,1000,14000): print(' n',n,round(1.96*math.sqrt(0.8*0.2/n)*100,2),'points')
# two models, truth 80 vs 81
for n in (500,2000,14000):
    a=r.binomial(n,0.80,200000)/n; b=r.binomial(n,0.81,200000)/n
    print(' true 80 vs 81 on',n,'questions: worse model scores higher or ties in',round(float((a>=b).mean()),3))
print('== position bias: a model that, when unsure, picks A; knows 60% of questions, 4 options')
def score(shuffle_answers,share_A,T=1000000,know=0.6):
    pos=np.where(r.random(T)<share_A,0,r.integers(1,4,T)) if not shuffle_answers else r.integers(0,4,T)
    knows=r.random(T)<know; guess=0
    return float(np.where(knows,True,pos==guess).mean())
for share in (0.25,0.1,0.55): print(' correct answer is A in',share,'of items: measured accuracy',round(score(False,share),3),'| with answer positions shuffled',round(score(True,share),3))
print('== contamination: model skill 50%, but has memorized a share of test items')
for c in (0.0,0.1,0.3): print(' contaminated share',c,'measured',round(c+(1-c)*0.5,3))
print('== ratings from pairwise votes (Bradley-Terry)')
skill=np.array([1.2,1.0,0.5,0.0,-0.8]); n=len(skill)
def fit(votes):
    th=np.zeros(n)
    for _ in range(400):
        g=np.zeros(n)
        for i,j,w in votes:
            p=1/(1+math.exp(-(th[i]-th[j]))); g[i]+=w-p; g[j]-=w-p
        th+=4*g/len(votes); th-=th.mean()
    return th
for N in (100,500,2000):
    right_top=0; order=0; T=100
    for t in range(T):
        rr=np.random.default_rng(t); votes=[]
        for _ in range(N):
            i,j=rr.choice(n,2,replace=False); votes.append((i,j,float(rr.random()<1/(1+math.exp(-(skill[i]-skill[j]))))))
        th=fit(votes); right_top+= int(th.argmax()==0); order+= int((np.argsort(-th)==np.arange(n)).all())
    print(' votes',N,'best model ranked first',right_top/T,'full order correct',order/T)
