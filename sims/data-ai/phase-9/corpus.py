import os, sys; HERE = os.path.dirname(os.path.abspath(__file__))
import glob,re,random
ROOT=os.path.join(HERE, '..', '..', '..', 'src', 'content', 'articles')
def clean(t):
    t=re.sub(r'```.*?```',' ',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t)
    t=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',t); t=re.sub(r'[#>*`|_]',' ',t); t=re.sub(r'-{3,}',' ',t)
    return t
def docs():
    out=[]
    for f in sorted(glob.glob(ROOT+'/*/*.md')):
        out.append((f.split('/')[-2],f.split('/')[-1][:-3],clean(open(f).read())))
    return out
def words(t): return re.findall(r"[a-z]+(?:['’][a-z]+)?|\d+|[.,;:!?]",t.lower())
