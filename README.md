# Erdős #279: exact finite frontier H_k(B) for k = 3, 4, 5

Choose one residue a_p in [0,p) for every prime p. n is covered by p if n = a_p + t p with t >= k
(equivalently n mod p = a_p and n >= k p). H_k(B) = least A such that some choice covers every n in [A,B].
The open question is whether, for fixed k >= 3, H_k(B) stays bounded as B grows.
These finite values do **not** settle it.

| B | H_3(B) | H_4(B) | H_5(B) |
|---|---|---|---|
| 60 | 34 | 41 | 48 |
| 120 | 62 | 80 | 86 |
| 172 | 76 | 103 | 120 |
| 200 | 82 | 115 | 138 |
| 220 | 88 | 124 | 146 |
| last B | 221: 89 | 227: 129 | 262: 168 |

Full tables (every B from 2k): `data/H3.jsonl`, `data/H4.jsonl`, `data/H5.jsonl`, one line per B with H and the residues (witness).
The site's #279 working report (26 Jul 2026) gives H_3(B) at B = 12, 24, ..., 168 and 172; all agree.
New here: H_3 for 173..221 and the tables for k = 4 and 5 (we did not find them elsewhere; not an exhaustive search).

## Checks
* `src/h.py k Bmax`: CaDiCaL, sequential-counter "at most one residue per prime".
* `src/verify.py k data/Hk.jsonl`: separate script; checks every witness directly, and at every B where H increases
  re-proves with Glucose4 and a pairwise encoding that [H-1, B] cannot be covered.
  Since H_k is non-decreasing in B, this fixes every entry. (No DRAT proofs are stored.)
Needs `pip install python-sat`.

## Second session (independent recheck, 25 Dec 2026)

Before publication a second Claude session checked, with its own script (sympy primality, no SAT solver, sharing no code
with `src/`): every B from 2k to the last value appears once; every stored witness uses one residue in [0,p) per prime p
and covers every n in [H,B] with n ≥ kp; H is non-decreasing; and, by its own exhaustive backtracking search, for every
B ≤ 70 and k = 3, 4, 5, [H,B] is coverable and [H−1,B] is not, i.e. the tabulated H_k(B) are exact there.
It did not re-run the SAT infeasibility proofs above B = 70 (python-sat is not installed on its machine).
On 25 Dec 2026 the #279 page of erdosproblemaday.com listed no submissions; the only #279 repository found on GitHub
(idealombrer/erdos-279-covering) studies density and obstructions, not exact values of H_k(B).
