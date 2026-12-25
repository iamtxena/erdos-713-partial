#!/usr/bin/env python3
"""Second implementation of the witness checks; does not import verify.py. Exact integers, stdlib only.
Adjacency is stored as integer bitmasks and codegrees are popcounts. Also checks that Lemma 3's
hypothesis implies its conclusion on every labelled graph with 6 vertices
(h = 0, 1; s = 2, 3; both roles; every v and every S with |S| <= h)."""
import json, os
from itertools import combinations

def require(condition, reason):
    if not condition:
        raise SystemExit("CROSSCHECK FAIL: " + reason)

def invalid_number(value):
    raise SystemExit("CROSSCHECK FAIL: noninteger " + value)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "witnesses.json")) as source:
    W = json.load(source, parse_float=invalid_number, parse_constant=invalid_number)

def furedi(q, r):
    L = {x for x in range(1, q) if pow(x, r, q) == 1}
    require(len(L) == r, "subgroup size")
    key = lambda p: min((l*p[0] % q, l*p[1] % q) for l in L)
    V = sorted({key((x, y)) for x in range(q) for y in range(q) if x or y})
    M = [0]*len(V)
    for i, a in enumerate(V):
        for j, b in enumerate(V):
            if i != j and (a[0]*b[0]+a[1]*b[1]) % q in L: M[i] |= 1 << j
    require(len(V)*r == q*q-1, "orbit count")
    require(all((M[i] >> j & 1) == (M[j] >> i & 1) for i in range(len(V)) for j in range(i)),
            "asymmetric adjacency")
    # Each nonzero vector has q solutions to each prescribed nonzero dot
    # product. Passing to orbits gives q neighbours before removing loops.
    loops = sum((x*x+y*y) % q in L for x in range(q) for y in range(q))
    require(r*sum(row.bit_count() for row in M) == q*(q*q-1)-loops, "edge count via loops")
    return V, M

cases = [(13,1), (31,1), (13,2), (31,2), (31,3), (41,4)]
require(all(type(x) is int for row in W["lower"] for x in row) and
        sorted(map(tuple, W["lower"])) == sorted(cases), "lower cases")
for q, r in W["lower"]:
    V, M = furedi(q, r); n = len(V); e = sum(m.bit_count() for m in M)//2
    mx = max((M[i] & M[j]).bit_count() for i, j in combinations(range(n), 2))
    require(mx == r, "maximum codegree")
    print("q,t,n,e,max codegree,ratio =", q, r+1, n, e, mx, 4000*e*e//(r*n**3))

# Explicit labelled blocks, independent of the attachment-list decoder.
def biclique(a, b, *spokes):
    return {(u,v) for u in (a,b) for v in spokes}

examples = {
    "t2_three_C4_at_a_vertex_plus_paths": (2, 13,
        biclique(0,1,2,3) | biclique(0,4,5,6) | biclique(0,7,8,9) | {(1,10),(10,11),(4,12)}),
    "t3_hub_star_with_C4_cactus": (3, 19,
        biclique(0,1,2,3,4) | biclique(0,5,6,7,8) | biclique(1,9,10,11) |
        biclique(12,13,2,14) | biclique(10,15,16,17) | {(5,18)}),
    "t3_spoke_star_with_C4_cactus": (3, 18,
        biclique(1,2,0,3,4) | biclique(5,6,0,7,8) | biclique(1,9,10,11) |
        biclique(3,12,13,14) | biclique(11,15,16,17))
}
require(sorted(w["name"] for w in W["embeddings"]) == sorted(examples), "embedding cases")
# Embedding maps use verify.py's vertex order: first representative met in lexicographic order,
# which is the lexicographic minimum of the class, i.e. exactly V above.
for w in W["embeddings"]:
    t, order, expected = examples[w["name"]]
    require(w["t"] == t and w["host"] == [31,t], "embedding parameters")
    E, n = set(), 1
    for v, kind, s in w["spec"]:
        require(type(v) is int and 0 <= v < n and type(s) is int and
                (kind == "edge" and s == 1 or kind in ("hub", "spoke") and s >= 2), "block")
        if kind == "edge": E.add((v, n)); n += 1; continue
        new = list(range(n, n+s+1)); n += s+1
        A, B = ([v, new[0]], new[1:]) if kind == "hub" else (new[:2], [v]+new[2:])
        require(len(A) == 2 and len(B) == s, "block sizes")
        E |= {(a, b) for a in A for b in B}
    require(n == order and E == expected, "wrong target graph")
    V, M = furedi(*w["host"]); f = w["map"]
    require(sum(row.bit_count() for row in M)**2 > (t-1)*len(V)**3, "host density")
    require(len(f) == n == len(set(f)) and all(type(i) is int and 0 <= i < len(V) for i in f),
            "invalid injection")
    require(all(M[f[a]] >> f[b] & 1 for a, b in E), "lost edge")
    print("embedding ok:", w["name"], "|V(H)|,|E(H)| =", n, len(E))
P = list(combinations(range(6), 2)); inst = 0
for mask in range(1 << 15):
    N = [0]*6
    for i, (a, b) in enumerate(P):
        if mask >> i & 1: N[a] |= 1 << b; N[b] |= 1 << a
    d = min(x.bit_count() for x in N)
    for h in (0, 1):
        for s in (2, 3):
            x = d-h
            if x < 2 or x*(x-1) <= (s-1)*6: continue
            for v in range(6):
                for S in ([0] if h == 0 else [0]+[1 << u for u in range(6) if u != v]):
                    ok = 63 & ~S & ~(1 << v); O = [u for u in range(6) if ok >> u & 1]
                    require(any((N[v] & N[u] & ok).bit_count() >= s for u in O), "hub")
                    require(any((N[a] & N[b] & ok).bit_count() >= s-1 for a, b in combinations(O, 2)
                                if N[v] >> a & 1 and N[v] >> b & 1), "spoke")
                    inst += 1
# Minimum degree >=4 means the complement is a matching. Only K6 qualifies
# for (h,s)=(0,3) or (1,2), and nothing qualifies for (1,3).
require(inst == 6*(1+15+45+15) + 6 + 6*6, "Lemma 3 coverage")
print("Lemma 3 exhaustive instances on 6 vertices:", inst)
print("CROSSCHECK PASS")
