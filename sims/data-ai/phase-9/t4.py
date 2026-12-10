import math, random, re
from collections import Counter, defaultdict
from corpus import *
D=docs(); r=random.Random(0); idx=list(range(len(D))); r.shuffle(idx); cut=int(0.9*len(D))
def toks(i): return words(D[i][2])
train=[toks(i) for i in idx[:cut]]; test=[toks(i) for i in idx[cut:]]
cnt=Counter(w for s in train for w in s); vocab={w for w,c in cnt.items() if c>=2}|{'<unk>','<s>'}
def mp(s): return [w if w in vocab else '<unk>' for w in s]
train=[mp(s) for s in train]; test=[mp(s) for s in test]
V=len(vocab); N=5
C=[defaultdict(Counter) for _ in range(N)]
for s in train:
    s=['<s>']*(N-1)+s
    for i in range(N-1,len(s)):
        for n in range(N): C[n][tuple(s[i-n:i])][s[i]]+=1
tot={n:{k:sum(v.values()) for k,v in C[n].items()} for n in range(N)}
ntest=sum(len(s) for s in test)
print('train tokens',sum(len(s) for s in train),'test tokens',ntest,'vocab',V)
def ppl(prob):
    ll=0; zero=0
    for s in test:
        s=['<s>']*(N-1)+s
        for i in range(N-1,len(s)):
            p=prob(s[i-N+1:i],s[i])
            if p<=0: zero+=1; continue
            ll+=math.log(p)
    return ('infinite (%d zero-probability tokens)'%zero) if zero else round(math.exp(-ll/ntest),1)
def mle(n):
    def f(h,w):
        k=tuple(h[len(h)-n+1:]) if n>1 else ()
        t=tot[n-1].get(k,0); return C[n-1][k][w]/t if t else 0
    return f
def addk(n,a):
    def f(h,w):
        k=tuple(h[len(h)-n+1:]) if n>1 else ()
        t=tot[n-1].get(k,0); return (C[n-1].get(k,{}).get(w,0)+a)/(t+a*V)
    return f
def interp(n,K=5.0):
    uni=addk(1,0.1)
    def f(h,w):
        p=uni(h,w)
        for m in range(2,n+1):
            k=tuple(h[len(h)-m+1:]); t=tot[m-1].get(k,0)
            if t:
                u=len(C[m-1][k]); lam=t/(t+u*K/ 2 + 1)
                p=lam*C[m-1][k][w]/t+(1-lam)*p
        return p
    return f
print(' uniform perplexity',V)
for n in (1,2,3,4,5):
    print(' n',n,'no smoothing',ppl(mle(n)),'| add-0.1',ppl(addk(n,0.1)),'| interpolated',ppl(interp(n)))
# decoding with the 3-gram interpolated model
f=interp(3)
def cands(h):
    k=tuple(h[-2:]); pool=set(C[2].get(k,{}))|set(w for w,_ in C[1].get(tuple(h[-1:]),Counter()).most_common(200))|set(w for w,_ in cnt.most_common(100) if w in vocab)
    pool.discard('<unk>'); pool.discard('<s>')
    return [(w,f(['<s>','<s>']+h,w)) for w in sorted(pool)]
def gen(mode,seed,L=200,start=('the','model'),T=1.0,k=0,p=1.0):
    rr=random.Random(seed); h=list(start)
    for _ in range(L):
        c=cands(h); s=sum(x for _,x in c); c=[(w,x/s) for w,x in c]
        if mode=='greedy': h.append(max(c,key=lambda z:z[1])[0]); continue
        c=[(w,x**(1/T)) for w,x in c]; s=sum(x for _,x in c); c=sorted(((w,x/s) for w,x in c),key=lambda z:-z[1])
        if k: c=c[:k]
        if p<1:
            a=0; out=[]
            for w,x in c:
                out.append((w,x)); a+=x
                if a>=p: break
            c=out
        u=rr.random()*sum(x for _,x in c); a=0
        for w,x in c:
            a+=x
            if a>=u: h.append(w); break
    return h
def stats(h):
    g=[tuple(h[i:i+4]) for i in range(len(h)-3)]; return 1-len(set(g))/len(g), len(set(h))/len(h)
print('decoding: share of repeated 4-grams, distinct-word ratio (200 words, mean of 10)')
for name,kw in (('greedy',dict(mode='greedy')),('temperature 0.5',dict(mode='s',T=0.5)),('temperature 1.0',dict(mode='s')),('temperature 2.0',dict(mode='s',T=2.0)),('top-k 10',dict(mode='s',k=10)),('top-p 0.9',dict(mode='s',p=0.9))):
    res=[stats(gen(seed=i,**kw)) for i in range(10)]
    print(' ',name,round(sum(a for a,b in res)/10,3),round(sum(b for a,b in res)/10,3))
    print('    sample:',' '.join(gen(seed=1,**kw)[:30]))
