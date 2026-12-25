#!/usr/bin/env python3
"""Exact checks for SUBMISSION_DRAFT.md (Erdos #713). Integers only, stdlib only.
verify.py            re-check witnesses.json and the finite lemmas
verify.py --make     regenerate witnesses.json, then check it
verify.py --stdin    check the same certificate format on standard input
verify.py --self-test  planted bad inputs must be rejected"""
import sys, json, random, os, subprocess
from itertools import combinations
from math import comb, isqrt
PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "witnesses.json")

class Bad(Exception): pass
def need(c, msg):
    if not c: raise Bad(msg)

def load_certificate(source):
    def reject_number(token):
        raise Bad("noninteger number: " + token)
    return json.load(source, parse_float=reject_number, parse_constant=reject_number)

def graph(n, edges):
    A = [set() for _ in range(n)]
    for u, v in edges:
        need(type(u) is int and type(v) is int and 0 <= u < n and 0 <= v < n and u != v, "bad edge")
        need(v not in A[u], "repeated edge")
        A[u].add(v); A[v].add(u)
    return A
def edges_of(A): return [(u, v) for u in range(len(A)) for v in sorted(A[u]) if u < v]

# ---------- Fueredi graphs: (F_q^2\0)/H, |H|=r, x~y iff <x,y> in H ----------
def furedi(q, r):
    need(q > 2 and all(q % d for d in range(2, q)) and (q-1) % r == 0, "bad q,r")
    H = [x for x in range(1, q) if pow(x, r, q) == 1]
    need(len(H) == r, "subgroup")
    seen, reps = set(), []
    for x in range(q):
        for y in range(q):
            if (x, y) != (0, 0) and (x, y) not in seen:
                reps.append((x, y)); seen.update((h*x % q, h*y % q) for h in H)
    HS = set(H); n = len(reps); need(n*r == q*q-1, "order")
    return graph(n, [(i, j) for i in range(n) for j in range(i+1, n)
                     if (reps[i][0]*reps[j][0]+reps[i][1]*reps[j][1]) % q in HS])
def check_codeg(A, bound):
    maximum = 0
    for u, v in combinations(range(len(A)), 2):
        d = len(A[u] & A[v])
        need(d <= bound, "codegree exceeds %d" % bound)
        if d > maximum: maximum = d
    return maximum

# ---------- Theorem class ----------
def blocks(A):
    """vertex sets of biconnected components of a connected graph (Tarjan)."""
    num, low, st, out = {}, {}, [], []
    def go(u, p):
        num[u] = low[u] = len(num)
        for w in A[u]:
            if w == p: continue
            if w not in num:
                st.append((u, w)); go(w, u); low[u] = min(low[u], low[w])
                if low[w] >= num[u]:
                    b = set()
                    while True:
                        e = st.pop(); b.update(e)
                        if e == (u, w): break
                    out.append(b)
            elif num[w] < num[u]:
                st.append((u, w)); low[u] = min(low[u], num[w])
    go(0, -1); need(len(num) == len(A), "H not connected")
    return out
def classify(A):
    """Return t if connected H is in the class of Theorem 1, otherwise raise Bad."""
    rec = []
    for b in blocks(A):
        if len(b) == 2: continue
        s = len(b)-2; D = {v: A[v] & b for v in b}
        hubs = [(x, y) for x, y in combinations(sorted(b), 2)
                if D[x] == b-{x, y} == D[y] and all(D[z] == {x, y} for z in b-{x, y})]
        need(s >= 2 and hubs, "block is not K_{2,s}")
        H = set().union(*map(set, hubs)); S = b if s == 2 else b-H
        rec.append((s, H, S))
    need(rec, "H is a tree"); t = max(s for s, _, _ in rec)
    large = [(H, S) for s, H, S in rec if 16*(s-1) > 9*(t-1)]
    need(set.intersection(*[set(H) for H, _ in large]) or
         set.intersection(*[set(S) for _, S in large]), "large blocks do not share a vertex in one role")
    return t
def build(spec):
    """spec: list of [anchor, 'edge'|'hub'|'spoke', s]; new block glued at an existing vertex."""
    E, n = [], 1
    for v, kind, s in spec:
        need(type(v) is int and 0 <= v < n, "anchor")
        need(type(s) is int and (kind == 'edge' and s == 1 or
             kind in ('hub', 'spoke') and s >= 2), "bad block")
        if kind == 'edge': E.append((v, n)); n += 1; continue
        if kind == 'hub': hubs = (v, n); sp = list(range(n+1, n+1+s)); n += s+1
        else: hubs = (n, n+1); sp = [v]+list(range(n+2, n+1+s)); n += s+1
        E += [(h, x) for h in hubs for x in sp]
    return graph(n, E)
def check_embed(H, G, f):
    need(len(f) == len(H) and len(set(f)) == len(f) and all(type(x) is int and 0 <= x < len(G) for x in f), "not injective")
    for u, v in edges_of(H): need(f[v] in G[f[u]], "edge not preserved")

# ---------- copies of K_{2,s} at a vertex, avoiding a set ----------
def hub_copy(A, v, s, avoid):
    N = A[v]-avoid
    for u in range(len(A)):
        if u != v and u not in avoid:
            T = N & A[u]
            if len(T) >= s: return [u]+sorted(T)[:s]
def spoke_copy(A, v, s, avoid):
    for u, w in combinations(sorted(A[v]-avoid), 2):
        T = (A[u] & A[w])-avoid-{v}
        if len(T) >= s-1: return [u, w]+sorted(T)[:s-1]
COPY = {'hub': hub_copy, 'spoke': spoke_copy}
def embed(spec, G, root):
    f = [root]
    for v, kind, s in spec:
        if kind == 'edge': c = sorted(G[f[v]]-set(f))[:1]
        else: c = COPY[kind](G, f[v], s, set(f)-{f[v]})
        if not c: return None
        f += c
    return f

# ---------- Proposition 2 (deletion lemma), checked for arbitrary G ----------
def deletion_check(A, t, role, delete=True):
    n = len(A); S = []
    for v in range(n):
        U = set()
        while True:
            c = COPY[role](A, v, t, U)
            if not c: break
            need(len(set(c)) == t+1 and not (set(c) & (U | {v})), "family overlap")
            hubs, spokes = ([v,c[0]], c[1:]) if role == 'hub' else (c[:2], [v]+c[2:])
            need(all(a in A[b] for a in hubs for b in spokes), "bad rooted copy")
            U |= set(c)
        S.append(U)
    B = [set(x) for x in A]
    if delete:
        for v in range(n):
            for s in S[v]: B[v].discard(s); B[s].discard(v)
    K = max(map(len, S)); e1 = sum(map(len, A))//2; e2 = sum(map(len, B))//2
    need(e1-e2 <= sum(map(len, S)), "too many deletions")
    ch = sum(comb(len(x), 2) for x in B)
    need(4*e2*e2 <= n*(2*ch+2*e2), "degree lower bound")
    excess = charges = 0
    if role == 'hub':
        for v in range(n):
            for u in range(n):
                if u != v and u not in S[v]: need(len(B[u] & B[v]) <= t-1, "hub codegree")
        need(2*ch <= (t-1)*n*(n-1)+2*K*e2, "hub cherry bound")
        need(4*e2*e2 <= n*((t-1)*n*(n-1)+(2*K+2)*e2), "hub edge bound")
    else:
        for u, w in combinations(range(n), 2):
            T = B[u] & B[w]; x = len(T)-(t-1)
            if x > 0:
                excess += x
                need(x <= K, "spoke codegree")
                for v in T:
                    hits = len(S[v] & T)
                    need(hits >= x, "spoke excess")
                    charges += hits
        upper = sum(comb(len(B[v] & B[z]), 2) for v in range(n) for z in S[v])
        need(t*excess <= charges <= upper <= K*n*comb(t-1+K, 2), "spoke double count")
        need(ch <= (t-1)*comb(n, 2)+excess, "spoke sum")
        need(t*ch <= t*(t-1)*comb(n, 2)+K*n*comb(t-1+K, 2), "spoke cherry bound")
    need(all(not B[v] & S[v] for v in range(n)), "deletion incomplete")
    # Multiply the combined quadratic in Proposition 2 by 4t.
    need(4*t*e2**2 <= t*(t-1)*n**3 + 2*t*(K+1)*n*e2 +
         2*K*comb(t-1+K, 2)*n**2, "combined quadratic")
    return K, e1, e2, excess, charges

def positive_excess_check():
    # The greedy families at 12,13,14 use hubs 8,9. At 10 and 11 they
    # use auxiliary hub pairs, leaving the six edges from {10,11} to {12,13,14}.
    edges = [(x,y) for x in range(8,12) for y in range(12,15)]
    for i in range(4):
        edges += [(x,y) for x in (2*i,2*i+1) for y in (8+i%2,10+i//2,15+i)]
    result = deletion_check(graph(19, edges), 3, 'spoke')
    need(result == (8,36,6,1,6), "positive spoke excess")
    print("spoke stress test K,e,e',excess,charges =", result)

# ---------- Lemma 3 (small blocks at every vertex), finite form ----------
def lemma3_hyp(m, d, h, s):
    """x = d-h; hub: x(x-1) > (s-1)m.  spoke: with P = x(x-1), the convexity bound
    P(P-m)/(2m) for sum of C(c(w),2) exceeds (s-2)C(x,2)."""
    x = d-h; P = x*(x-1)
    return x >= 2 and P > (s-1)*m, x >= 2 and P >= m and P-m > (s-2)*m
def lemma3_check(A, s, h, rng, trials):
    m = len(A); d = min(map(len, A)); hy = lemma3_hyp(m, d, h, s)
    need(all(hy), "hypothesis fails")
    for v in range(m):
        for _ in range(trials):
            av = set()
            while len(av) < h:
                u = rng.randrange(m-1)
                av.add(u + (u >= v))
            for r in COPY:
                need(COPY[r](A, v, s, av), "no %s copy" % r)

def rand_graph(n, a, b, rng):
    return graph(n, [e for e in combinations(range(n), 2) if rng.randrange(b) < a])

SPECS = {
 "t2_three_C4_at_a_vertex_plus_paths": [[0,'hub',2]]*3+[[1,'edge',1],[10,'edge',1],[4,'edge',1]],
 "t3_hub_star_with_C4_cactus": [[0,'hub',3],[0,'hub',3],[1,'hub',2],[2,'spoke',2],[10,'hub',2],[5,'edge',1]],
 "t3_spoke_star_with_C4_cactus": [[0,'spoke',3],[0,'spoke',3],[1,'hub',2],[3,'hub',2],[11,'hub',2]],
}
HOST = {2: (31, 2), 3: (31, 3)}   # host r = t, so 4e^2/n^3 is about t, above t-1
# (q, subgroup order) -> (vertices, edges, floor of the scaled squared ratio)
LOWER = {(13,1): (168,1086,994), (31,1): (960,14864,998),
         (13,2): (84,540,983), (31,2): (480,7424,996),
         (31,3): (320,4944,994), (41,4): (420,8590,995)}
def make():
    out = {"lower": [list(key) for key in LOWER], "embeddings": []}
    for name, spec in SPECS.items():
        t = classify(build(spec)); q, r = HOST[t]; G = furedi(q, r)
        for root in range(len(G)):
            f = embed(spec, G, root)
            if f: break
        need(f, "no embedding found")
        out["embeddings"].append({"name": name, "t": t, "spec": spec, "host": [q, r], "map": f})
    with open(PATH, "w") as dest:
        json.dump(out, dest, indent=1)

def check_lower(q, r):
    G = furedi(q, r); n = len(G); e = len(edges_of(G))
    need(check_codeg(G, r) == r, "maximum codegree")
    need(all(len(N) in (q-1, q) for N in G), "degree")
    ratio = 4000*e*e//(r*n**3)
    need((n,e,ratio) == LOWER[q,r], "lower table mismatch")
    return n, e, ratio
def check_embedding(w):
    need(w["name"] in SPECS and w["spec"] == SPECS[w["name"]], "unexpected spec")
    H = build(w["spec"]); need(type(w["t"]) is int and classify(H) == w["t"], "t")
    need(w["host"] == list(HOST[w["t"]]), "unexpected host")
    G = furedi(*w["host"]); n = len(G); e = len(edges_of(G))
    need(4*e*e > (w["t"]-1)*n**3, "host not above the asymptotic density")
    check_embed(H, G, w["map"]); return len(H), n, e

def check_manifest(W):
    need(len(W["lower"]) == len(LOWER) and len(W["embeddings"]) == len(SPECS), "missing data")
    need(all(type(x) is int for row in W["lower"] for x in row) and
         {tuple(row) for row in W["lower"]} == set(LOWER), "wrong lower cases")
    need({w["name"] for w in W["embeddings"]} == set(SPECS), "wrong embeddings")

def boundary_graph(s):
    return build([[0,'hub',17],[0,'hub',17],[1,'spoke',s]])

def check_threshold():
    # beta = 3 sqrt(t-1)/4.  Probe the smallest integer x > 1+beta sqrt(n)
    # and the largest permitted small s, including equality and square boundaries.
    cases = 0
    for t in range(2, 2000):
        scale = 9*(t-1)
        need((16 <= scale) == (t >= 3), "C4 threshold")
        need(scale <= 16*(t-1)**2, "beta exceeds t-1")
        s = 1 + scale//16
        if s < 2: continue
        for n in (1, 2, t, 16*(t-1)-1, 16*(t-1), 16*(t-1)+1, 10**6, 10**18):
            # Squared form of 2(n^(3/2)-(n-1)^(3/2)) >= 3 sqrt(n-1).
            need(4*n**3 >= (2*n+1)**2*(n-1), "induction increment")
            x = 2 + isqrt(scale*n)//4
            need(16*(x-2)**2 <= scale*n < 16*(x-1)**2, "rounding")
            need(all(lemma3_hyp(n, x, 0, s)), "small block threshold")
            cases += 1
    need(classify(build([[0,'spoke',3]])) == 3, "one large block")
    need(classify(boundary_graph(10)) == 17, "equality case")
    print("threshold arithmetic cases:", cases)

def main(W):
    check_manifest(W)
    for q, r in W["lower"]:
        n, e, ratio = check_lower(q, r)
        print(f"K_2,{r+1}-free Fueredi graph q={q}: n={n} e={e} max codegree={r} floor(4000*e^2/((t-1)n^3))={ratio}")
    for w in W["embeddings"]: print("embedding", w["name"], "|H|,n,e =", check_embedding(w))
    rng = random.Random(713); cnt = 0
    for t in (2, 3, 4):
        for role in COPY:
            for i in range(60):
                deletion_check(rand_graph(rng.randrange(6, 27), rng.randrange(1, 10), 12, rng), t, role); cnt += 1
            for q, r in ((13, 1), (13, 2), (13, 3)): deletion_check(furedi(q, r), t, role); cnt += 1
    # exhaustive: all labelled graphs on 5 vertices, t=2, both roles
    P = list(combinations(range(5), 2))
    for mask in range(1 << 10):
        A = graph(5, [P[i] for i in range(10) if mask >> i & 1])
        for role in COPY: deletion_check(A, 2, role); cnt += 1
    positive_excess_check(); cnt += 1
    need(cnt == 2427, "deletion coverage")
    print("deletion lemma instances:", cnt)
    for (q, r), s, h in (((31, 3), 2, 4), ((31, 3), 3, 2), ((41, 4), 3, 4)):
        lemma3_check(furedi(q, r), s, h, rng, 2); print("Lemma 3 instance q,r,s,h =", q, r, s, h)
    check_threshold()
    print("PASS")

def self_test(W):
    check_manifest(W)
    w = next(w for w in W["embeddings"] if w["name"] == "t3_hub_star_with_C4_cactus")
    def rejects(label, fn, msg):
        try: fn()
        except Bad as ex:
            if msg == str(ex): print("rejected:", label, "->", ex); return
            sys.exit(f"SELF-TEST FAIL (wrong reason) {label}: {ex}")
        sys.exit("SELF-TEST FAIL accepted: "+label)
    # Run the actual certificate verifier on a mutated map and its restored control.
    def replay(data):
        return subprocess.run([sys.executable, os.path.abspath(__file__), "--stdin"],
                              input=json.dumps(data), text=True, capture_output=True)
    m = list(w["map"]); m[1] = m[0]
    mutated = [{**entry, "map": m} if entry is w else entry for entry in W["embeddings"]]
    failed = replay({**W, "embeddings": mutated})
    need(failed.returncode == 10 and failed.stderr.strip() == "VIOLATION: not injective",
         "wrong planted failure: "+failed.stderr)
    print(failed.stderr.strip(), "(planted duplicate image, exit 10)")
    control = replay(W)
    need(control.returncode == 0 and control.stdout.endswith("PASS\n"),
         "restored control failed: "+control.stderr)
    print("CONTROL_OK (restored certificate, exit 0)")
    for key, reason in (("lower", "wrong lower cases"), ("embeddings", "wrong embeddings")):
        rows = list(W[key]); rows[1] = rows[0]
        rejects("duplicated "+key, lambda: check_manifest({**W, key: rows}), reason)
    G = furedi(*w["host"]); m = list(w["map"])
    m[-1] = next(x for x in range(len(G)) if x not in m and x not in G[m[5]])
    rejects("map losing an edge", lambda: check_embedding({**w, "map": m}), "edge not preserved")
    G = furedi(13, 2); x, y = next((a, b) for a, b in combinations(range(len(G)), 2) if len(G[a] & G[b]) == 2 and b not in G[a])
    z = next(c for c in G[x] if c not in G[y] and c != y); G[y].add(z); G[z].add(y)
    rejects("added edge creating K_{2,3}", lambda: check_codeg(G, 2), "codegree exceeds 2")
    role_error = "large blocks do not share a vertex in one role"
    rejects("chain of K_{2,3}, large blocks with no common vertex",
            lambda: classify(build([[0,'hub',3],[1,'hub',3],[5,'hub',3]])), role_error)
    rejects("two K_{2,3} glued hub-to-spoke", lambda: classify(build([[0,'hub',3],[0,'spoke',3]])), role_error)
    rejects("t=17, s=11 above cutoff", lambda: classify(boundary_graph(11)), role_error)
    rejects("C6 block", lambda: classify(graph(6, [(i, (i+1) % 6) for i in range(6)])), "block is not K_{2,s}")
    rejects("tree", lambda: classify(build([[0,'edge',1]])), "H is a tree")
    K = graph(12, list(combinations(range(12), 2)))
    rejects("deletion lemma without deletions", lambda: deletion_check(K, 2, 'hub', delete=False), "hub codegree")
    rejects("Lemma 3 on a sparse host", lambda: lemma3_check(furedi(13, 1), 3, 2, random.Random(1), 1), "hypothesis fails")
    print("SELF-TEST PASS")

if __name__ == "__main__":
    try:
        if sys.argv[1:] not in ([], ["--make"], ["--self-test"], ["--stdin"]):
            sys.exit("usage: verify.py [--make | --self-test | --stdin]")
        if "--make" in sys.argv: make()
        if "--stdin" in sys.argv: data = load_certificate(sys.stdin)
        else:
            with open(PATH) as source: data = load_certificate(source)
        if "--self-test" in sys.argv: self_test(data)
        else: main(data)
    except Bad as ex:
        print("VIOLATION:", ex, file=sys.stderr)
        sys.exit(10)
