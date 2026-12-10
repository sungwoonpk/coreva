import math, random, re, hashlib
from collections import Counter, defaultdict
from corpus import *
D=docs(); r=random.Random(0); idx=list(range(len(D))); r.shuffle(idx); cut=int(0.9*len(D))
test=[words(D[i][2]) for i in idx[cut:]]
def run(frac):
    train=[words(D[i][2]) for i in idx[:int(frac*cut)]]
    cnt=Counter(w for s in train for w in s)
    allv=set(w for i in idx[:cut] for w in words(D[i][2]))
    V=8658
    big=defaultdict(Counter); tri=defaultdict(Counter); uni=Counter()
    for s in train:
        s=['<s>','<s>']+s
        for i in range(2,len(s)): uni[s[i]]+=1; big[s[i-1]][s[i]]+=1; tri[(s[i-2],s[i-1])][s[i]]+=1
    T=sum(uni.values()); ll=0;n=0
    for s in test:
        s=['<s>','<s>']+s
        for i in range(2,len(s)):
            p=(uni[s[i]]+0.1)/(T+0.1*V)
            for tab,k in ((big,s[i-1]),(tri,(s[i-2],s[i-1]))):
                c=tab.get(k)
                if c:
                    t=sum(c.values()); lam=t/(t+len(c)*2.5+1); p=lam*c[s[i]]/t+(1-lam)*p
            ll+=math.log(p); n+=1
    return T, ll/n
print('data scaling: interpolated trigram, held-out cross-entropy (nats) and perplexity')
res=[]
for f in (0.03,0.1,0.3,1.0):
    T,l=run(f); res.append((T,-l)); print(' tokens',T,'cross-entropy',round(-l,3),'perplexity',round(math.exp(-l),1))
print('== chinchilla fit L=1.69+406.4/N^.34+410.7/D^.28 with C=6ND')
def L(N,Dt): return 1.69+406.4/N**0.34+410.7/Dt**0.28
for name,C in (('small',6*1e9*20e9),('Gopher budget 280B x 300B tokens',6*280e9*300e9),('10x Gopher',60*280e9*300e9)):
    best=min((L(N,C/(6*N)),N) for N in [10**(7+i/500) for i in range(0,3001)])
    N=best[1]; Dt=C/(6*N); print(' ',name,'C=%.2e'%C,'optimal N %.3g'%N,'tokens %.3g'%Dt,'tokens per param %.1f'%(Dt/N),'loss',round(best[0],3))
print(' Gopher choice loss',round(L(280e9,300e9),3),'; same budget as 70B x 1.2T',round(L(70e9,1.2e12),3))
print('== compute and memory for a hypothetical 7B model (4096 width, 32 layers, 32 heads)')
N=7e9
for name,b in (('fp32',4),('fp16 / bf16',2),('int8',1),('int4',0.5)): print(' weights',name,N*b/1e9,'GB')
kv=2*32*4096*2; print(' KV cache per token bytes',kv,'for 8k tokens',round(kv*8192/1e9,2),'GB; for 128k',round(kv*131072/1e9,1),'GB')
tokens=1e12; flops=6*N*tokens; print(' training FLOPs 6ND = %.2e'%flops,'; on 1000 accelerators at 4e14 effective FLOP/s: hours',round(flops/(1000*4e14)/3600,1))
print(' training memory per param: weights+grad+adam m,v in fp32',4*4,'bytes ->',N*16/1e9,'GB')
print(' inference FLOPs per token ~2N %.1e'%(2*N),'; at 4e14 FLOP/s ideal tokens/s',round(4e14/(2*N)),)
print(' decode bound by memory bandwidth 2e12 B/s reading 14GB per token: tokens/s',round(2e12/14e9))
print('== duplicates (corpus paragraphs)')
paras=[]
for s,n,t in D:
    for p in t.split('\n\n'):
        w=re.findall(r"[a-z]+",p.lower())
        if len(w)>=30: paras.append(w)
print(' paragraphs',len(paras),'exact duplicates',len(paras)-len(set(tuple(p) for p in paras)))
rr=random.Random(3); base=rr.sample(range(len(paras)),300); inj=[]
voc=[w for w,_ in Counter(w for p in paras for w in p).most_common(2000)]
for k,i in enumerate(base):
    frac=[0.0,0.02,0.1][k%3]; q=[rr.choice(voc) if rr.random()<frac else w for w in paras[i]]; inj.append((i,frac,q))
def sh(w,k=3): return {' '.join(w[i:i+k]) for i in range(len(w)-k+1)}
H=128
seeds=[rr.getrandbits(32) for _ in range(H)]
cache={}
def hv(s):
    if s not in cache: cache[s]=int.from_bytes(hashlib.blake2b(s.encode(),digest_size=4).digest(),'big')
    return cache[s]
def sig(S):
    hs=[hv(s) for s in S]; return tuple(min(h^sd for h in hs) for sd in seeds)
allS=[sh(p) for p in paras]; sigs=[sig(S) for S in allS]
buckets=defaultdict(list)
bands,rows=32,4
for i,s in enumerate(sigs):
    for b in range(bands): buckets[(b,s[b*rows:(b+1)*rows])].append(i)
exact=set(tuple(p) for p in paras)
res=defaultdict(lambda:[0,0,0])
for i,frac,q in inj:
    S=sh(q); s=sig(S); res[frac][0]+=1
    res[frac][1]+= tuple(q) in exact
    cand=set(j for b in range(bands) for j in buckets.get((b,s[b*rows:(b+1)*rows]),[]))
    res[frac][2]+= any(len(S&allS[j])/len(S|allS[j])>=0.5 for j in cand)
for f,v in sorted(res.items()): print(' words changed',f,'injected',v[0],'caught by exact match',v[1],'caught by MinHash (Jaccard>=0.5)',v[2])
