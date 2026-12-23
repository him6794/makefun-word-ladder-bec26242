import os
I=os.getenv('MAKEFUN_INPUT_DIR') or os.getenv('INPUT_DIR') or '/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR') or os.getenv('OUTPUT_DIR') or '/output'
def solve(words, start, target):
    if start==target: return 0
    L=len(start)
    buckets={}
    for w in set(words):
        for i in range(L):
            buckets.setdefault(w[:i]+'*'+w[i+1:], []).append(w)
    def expand(frontier, seen):
        nxt=[]
        for w in frontier:
            d=seen[w]+1
            for i in range(L):
                for nb in buckets.get(w[:i]+'*'+w[i+1:], ()):
                    if nb not in seen:
                        seen[nb]=d; nxt.append(nb)
        return nxt
    sf={start:0}; tf={target:0}
    ff=[start]; tf_=[target]
    df=db=0; best=None
    while ff and tf_:
        if len(ff)<=len(tf_):
            ff=expand(ff,sf); df+=1
            for w in ff:
                if w in tf and (best is None or sf[w]+tf[w]<best): best=sf[w]+tf[w]
        else:
            tf_=expand(tf_,tf); db+=1
            for w in tf_:
                if w in sf and (best is None or tf[w]+sf[w]<best): best=tf[w]+sf[w]
        if best is not None and df+db>=best: break
    return -1 if best is None else best
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
    if not f.endswith('.in'): continue
    lines=open(I+'/'+f).read().splitlines()
    out=[]; idx=1; T=int(lines[0].split()[0])
    for _ in range(T):
        hdr=lines[idx].split(); idx+=1
        D=int(hdr[1])
        st, tg=lines[idx].split(); idx+=1
        words=lines[idx:idx+D]; idx+=D
        out.append(str(solve(words, st, tg)))
    open(O+'/'+f[:-3]+'.out','w').write('\n'.join(out)+'\n')
