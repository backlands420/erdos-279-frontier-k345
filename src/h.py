import sys,time,json
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
def primerange(a,b): return [p for p in range(a,b) if p>1 and all(p%q for q in range(2,int(p**0.5)+1))]
def solve(k,A,B):
    ps=list(primerange(2,B//k+1)); vid={}; top=0
    for p in ps:
        for a in range(p): top+=1; vid[p,a]=top
    s=Cadical153()
    for p in ps:
        am=CardEnc.atmost([vid[p,a] for a in range(p)],1,top_id=top,encoding=EncType.seqcounter); top=max(top,am.nv); s.append_formula(am.clauses)
    for n in range(A,B+1):
        c=[vid[p,n%p] for p in ps if p*k<=n]
        if not c: s.delete(); return None
        s.add_clause(c)
    r=s.solve()
    m=None
    if r:
        md=set(x for x in s.get_model() if x>0); m={p:next((a for a in range(p) if vid[p,a] in md),0) for p in ps}
    s.delete(); return m
if __name__=='__main__':
    k=int(sys.argv[1]); A=2*k; B=A; out=open(f'H{k}.jsonl','w'); t0=time.time(); prev=None; lastm=None
    while B<=int(sys.argv[2]):
        # keep last model if it still covers B
        if lastm is None or not any(B%p==a and p*k<=B for p,a in lastm.items()):
            while True:
                m=solve(k,A,B)
                if m is not None: break
                A+=1
            lastm=m
        out.write(json.dumps({'B':B,'H':A,'t':round(time.time()-t0,1),'a':lastm})+'\n'); out.flush()
        B+=1
