# Independent check of H_k(B) tables (Erdos #279). Own encoding (pairwise AMO) and a different SAT solver.
# usage: python3 verify.py k table.jsonl [seconds]
import sys,json,time
from pysat.solvers import Solver
k=int(sys.argv[1]); rows=[json.loads(l) for l in open(sys.argv[2])]
def isp(p): return p>1 and all(p%q for q in range(2,int(p**.5)+1))
t0=time.time(); last=None
# 1) every witness covers [H,B]
for r in rows:
    a={int(p):v for p,v in r['a'].items()}
    for n in range(r['H'],r['B']+1):
        assert any(isp(p) and 0<=v<p and n%p==v and (n-v)//p>=k for p,v in a.items()),(r['B'],n)
print('witnesses ok',len(rows),flush=True)
# 2) at every jump of H, [H-1,B] is unsatisfiable
def unsat(A,B):
    V={}; s=Solver(name='glucose4')
    ps=[p for p in range(2,B//k+1) if isp(p)]
    for p in ps:
        for a in range(p): V[p,a]=len(V)+1
    for p in ps:
        for a in range(p):
            for b in range(a+1,p): s.add_clause([-V[p,a],-V[p,b]])
    for n in range(B,A-1,-1):
        c=[V[p,n%p] for p in ps if n//p>=k]
        if not c: return True
        s.add_clause(c)
    r=not s.solve(); s.delete(); return r
prev=2*k; n=0
for r in rows:
    if r['H']>prev:
        assert unsat(r['H']-1,r['B']),('SAT at',r['B'])
        n+=1; prev=r['H']; print('jump ok B=%d H=%d t=%.0f'%(r['B'],r['H'],time.time()-t0),flush=True)
print('ALL JUMPS VERIFIED',n)
