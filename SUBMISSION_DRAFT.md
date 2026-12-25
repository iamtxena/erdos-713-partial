# When gluing $K_{2,s}$ blocks preserves Füredi’s leading constant

verdict: ready_to_submit

**Erdős problem** [#713](https://www.erdosproblems.com/713)  
**Submission type** Partial result  
**Public name** Txena

## Summary

Fix $t\ge2$ and $k\ge1$. For $k$ copies of $K_{2,t}$ meeting at one vertex and otherwise disjoint, the Turán number has leading term $\frac12\sqrt{t-1}\,n^{3/2}$ if the common vertex has the same role in every copy. The leading term survives attaching edges and $K_{2,s}$ blocks with $s-1\le 9(t-1)/16$ at arbitrary vertices. The key step is to bound the total excess of codegrees when the common vertex is on the side of size $t$.

We address the [nondegenerate formulation of #713](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/713.lean). It asks whether every bipartite graph $H$ with at least two edges satisfies $\operatorname{ex}(n;H)\sim cn^\alpha$ for some $c>0$ and $\alpha\in[1,2)$, and whether any such exponent must be rational. In our class $\alpha=3/2$, uniquely since two different powers cannot have a finite positive limiting ratio.

## Theorem 1

All graphs are finite, simple and undirected. Write $\operatorname{ex}(n;H)$ for the maximum number of edges in an $n$-vertex graph containing no copy of $H$ as a subgraph. Extra edges between the vertices of a copy are allowed. A block is a maximal 2-connected subgraph or a bridge with its endpoints.

Fix a connected graph $H$ whose blocks are edges and graphs $K_{2,s}$ with $s\ge2$. Require at least one $K_{2,s}$ block. Let $t$ be the largest such $s$. In each $K_{2,s}$ call the side of size two the **hubs** and the other side the **spokes**. In $C_4$ either choice of sides is allowed. Call a block $K_{2,s}$ **large** if
$$
16(s-1)>9(t-1).
$$
Suppose there is a vertex $r$ in every large block that can serve as a hub in all of them or as a spoke in all of them. There is no restriction on the attachment vertices of the other blocks.

Then, with $c=\sqrt{t-1}/2$, there is a constant $C_H$ such that for every $n\ge1$,
$$
\operatorname{ex}(n;K_{2,t})\le\operatorname{ex}(n;H)\le c n^{3/2}+C_H n.
$$
In particular,
$$
\boxed{\displaystyle \operatorname{ex}(n;H)\sim \frac{\sqrt{t-1}}2\,n^{3/2}.}
$$

The block structure makes $H$ bipartite, since the two colours on a new block can be interchanged to match the vertex where it attaches. For $t=2$ this covers 4-cycles sharing one vertex with arbitrary trees attached. For $t=3$ it covers $K_{2,3}$ blocks sharing a hub or sharing a spoke, with edges and 4-cycles attached successively anywhere. At $t=17$ a $K_{2,10}$ block may attach anywhere, since $16\cdot9=9\cdot16$.

## Prior work and contribution

- [Füredi’s theorem](https://doi.org/10.1006/jcta.1996.0067), also stated as [Füredi–Simonovits, Theorem 3.11](https://renyi.hu/~miki/FureSimSurvC.pdf#page=32), supplies the asymptotic for $K_{2,t}$ for every fixed $t\ge2$. [Theorem 4.1 of the tracker’s working report](https://erdosproblemaday.com/report/713) covers graphs whose cyclic components each have a single $K_{2,t_i}$ as their 2-core. Two $C_4$ blocks meeting at one vertex already lie beyond that reduction. Their entire union survives leaf removal and has a cut vertex.
- [Dong, Gao and Liu (Theorem 1.5)](https://arxiv.org/pdf/2501.12953#page=2) give an order-of-magnitude result for two copies of a connected bipartite graph glued at vertices from the same colour class. [Liu and Yang (Theorem 1.1)](https://arxiv.org/pdf/2607.07157#page=1) give an ordinary Turán upper bound of order $n^{3/2}$ for girth four and feedback vertex number one, including copies sharing a hub. Our contribution is the matching leading coefficient for the stated block class, including the spoke case and further cyclic attachments.
- Kang, Wang and Zhao claim negative answers to both universal questions. [Theorem 1.2 of their first preprint](https://arxiv.org/pdf/2612.24129#page=3) describes 2-connected examples with oscillating normalized Turán numbers. For even $\ell\ge58$ each has $7\ell+1$ vertices and $12\ell$ edges, incompatible with the $2(7\ell-1)$ edges of a single $K_{2,s}$ of that order. Their [second preprint](https://hexagonmath.org/2612.04865v1) gives $C_4$-free examples with irrational exponents. Every graph in Theorem 1 contains a $C_4$. Neither claim is used here.

## Proof

Since $H$ contains $K_{2,t}$, every $K_{2,t}$-free host is $H$-free. This proves the first inequality. Füredi’s theorem gives $\operatorname{ex}(n;K_{2,t})\sim c n^{3/2}$. We prove the upper bound in three steps.

### Proposition 2. Copies meeting at a common vertex

Fix integers $k\ge1$ and $t\ge2$, put $c=\sqrt{t-1}/2$, and fix **one** role, hub or spoke. Suppose an $n$-vertex graph $G$, $n\ge1$, contains no vertex at which $k$ copies of $K_{2,t}$ are rooted in that role with their remaining vertices pairwise disjoint. Then
$$
e(G)\le c n^{3/2}+C_0(k,t)n.
$$

**Proof.** At each vertex $v$ choose a maximal family of such copies rooted at $v$ in the fixed role. Let $S_v$ be their union of vertices excluding $v$. Each copy uses $t+1$ other vertices, so
$$
|S_v|\le K:=(k-1)(t+1).
$$
Delete all edges $vz$ with $z\in S_v$, simultaneously for all $v$. This costs at most $Kn$ edges. In the remaining graph $G'$ write $E=e(G')$, let $d_v$ be the degrees, and write $d(u,w)$ for codegree. Every neighbour of $v$ in $G'$ avoids $S_v$. Any new rooted copy in $G'$ avoiding $S_v$ would extend the chosen family in the **original** graph.

**Hub.** If $u\notin S_v\cup\{v\}$ then $d(v,u)\le t-1$, since $t$ common neighbours would give such an extension. For $u\in S_v$ use $d(v,u)\le d_v$. Summing codegrees over ordered pairs of distinct vertices and using Cauchy–Schwarz gives
$$
\frac{4E^2}{n}-2E\le \sum_v d_v(d_v-1)
\le (t-1)n(n-1)+2KE.
$$

**Spoke.** For an unordered pair of distinct vertices $\{u,w\}$ let $T=N_{G'}(u)\cap N_{G'}(w)$. Suppose $x=|T|-(t-1)>0$. For every $v\in T$, both $u$ and $w$ avoid $S_v$. At most $t-2$ members of $T\setminus\{v\}$ can avoid $S_v$, since $t-1$ would complete a fresh copy. Thus
$$
|S_v\cap T|\ge |T|-1-(t-2)=x.
$$
In particular $x\le K$, so every pair in $G'$ has codegree at most $t-1+K$.

Each pair with positive excess contributes at least $|T|x\ge tx$ ordered incidences $(v,z)$ with $v,z\in T$ and $z\in S_v$. There are at most $Kn$ possible ordered pairs $(v,z)$, always with $v\ne z$. For such a pair to occur, $u,w$ must both be common neighbours of $v,z$ in $G'$. Hence it occurs for at most $\binom{t-1+K}{2}$ choices of $\{u,w\}$. Summing the excess and counting paths of length two gives
$$
E\left(\frac{2E}{n}-1\right)
\le\sum_v\binom{d_v}{2}
=\sum_{\{u,w\}}d(u,w)
\le(t-1)\binom n2+\frac{Kn}{t}\binom{t-1+K}{2}.
$$

In either role, put $b=(K+1)/2$ and $D=\frac{K}{2t}\binom{t-1+K}{2}$. The resulting inequality
$$
E^2\le c^2n^3+bnE+Dn^2
$$
implies $E\le bn+\sqrt{c^2n^3+Dn^2}$, since $(E-bn)^2\le E(E-bn)$ when $E\ge bn$. Using $\sqrt{c^2n^3+Dn^2}\le cn^{3/2}+\sqrt D\,n$ and restoring the deleted edges proves the proposition with $C_0=K+b+\sqrt D$. This includes $k=1$, when the families are empty. $\square$

### Lemma 3. Attaching a block in either role

Let $G$ have $m\ge1$ vertices and minimum degree $\delta$. For integers $h\ge0$, $s\ge2$ set $x=\delta-h$. Suppose $x\ge2$ and $x(x-1)>(s-1)m$. For each vertex $v$ and each $S\subseteq V(G)\setminus\{v\}$ of size at most $h$, there is a $K_{2,s}$ avoiding $S$ with $v$ as a hub, and one with $v$ as a spoke.

**Proof.** Choose $A\subseteq N(v)\setminus S$ of size $x$. Each vertex of $A$ has at least $x-1$ neighbours outside $S\cup\{v\}$. For $w$ outside that set put $a_w=|N(w)\cap A|$, and put $a_w=0$ on $S\cup\{v\}$. Then
$$
L:=\sum_w a_w\ge P:=x(x-1)>(s-1)m.
$$
Some $a_w\ge s$, giving hubs $v,w$ and $s$ spokes in $A$. Even if $w\in A$, it is outside its own neighbourhood.

For the other role, Cauchy–Schwarz and $L\ge P>m$ give
$$
\sum_w\binom{a_w}{2}\ge\frac{L(L-m)}{2m}
\ge\frac{P(P-m)}{2m}>(s-2)\binom x2.
$$
The sum counts pairs in $A$ with a common neighbour outside $S\cup\{v\}$, once for each such neighbour. Some pair has at least $s-1$ such neighbours. Use this pair as hubs and add $v$ to these spokes. $\square$

### Assembly and the threshold

Let $k$ count the large blocks. Since a block of size parameter $t$ is large, $k\ge1$. Set
$$
h=|V(H)|,\qquad \beta=\tfrac32 c,\qquad
C_H=\max\{C_0(k,t),h+t\}.
$$
If the upper bound fails, take an $H$-free graph $G$ with $e(G)>cn^{3/2}+C_Hn$ of smallest possible order $n$. Necessarily $n\ge2$. Every $G-v$ satisfies the bound, so
$$
\begin{aligned}
\delta(G)&> c\big(n^{3/2}-(n-1)^{3/2}\big)+C_H\\
&\ge\beta\sqrt{n-1}+C_H
\ge \beta\sqrt n+h+1.
\end{aligned}
$$
The first weak inequality follows by convexity. The last uses $\sqrt n-\sqrt{n-1}\le1$ and $\beta=3\sqrt{t-1}/4\le t-1$.

Proposition 2 forces $k$ copies of $K_{2,t}$ in $G$ sharing a vertex in the prescribed role and otherwise disjoint. Map $r$ to that vertex. In each copy retain the two hubs and the required number $s$ of spokes, retaining the root when it is a spoke. This embeds all the large blocks, since distinct blocks of $H$ sharing $r$ intersect only there.

The incidence graph of blocks and cut vertices of a connected graph is a tree. The large blocks form a connected starting subtree with their common cut vertex when $k>1$, or a single block when $k=1$. Proceed outwards, so each new block meets the embedded part in just one vertex $v$. Let $S$ consist of all previously used images other than the image of $v$. We have $|S|\le h$. For a bridge, an unused neighbour exists by the degree bound. For every remaining $K_{2,s}$, putting $x=\delta(G)-h$ gives $x\ge2$ and
$$
x(x-1)>\beta^2 n=\tfrac9{16}(t-1)n\ge(s-1)n.
$$
Lemma 3 extends the embedding in the required role, even at equality in the last inequality. This embeds $H$, a contradiction. $\square$

## Exact finite checks

Take a prime $q$ with $t-1\mid q-1$ and the subgroup $\Lambda$ of $\mathbb F_q^\times$ of order $t-1$. The test graph has vertices $(\mathbb F_q^2\setminus\{0\})/\Lambda$ under scalar multiplication. Distinct orbits are adjacent when the dot product of representatives belongs to $\Lambda$. Changing representatives multiplies this product by an element of $\Lambda$, so adjacency is well defined. Maximum codegree $t-1$ excludes $K_{2,t}$. The final column is the integer $R=\lfloor 4000e^2/((t-1)n^3)\rfloor$.

| $q$ | $t$ | $n$ | $e$ | Max codegree | $R$ |
|---:|---:|---:|---:|---:|---:|
| 13 | 2 | 168 | 1086 | 1 | 994 |
| 31 | 2 | 960 | 14864 | 1 | 998 |
| 13 | 3 | 84 | 540 | 2 | 983 |
| 31 | 3 | 480 | 7424 | 2 | 996 |
| 31 | 4 | 320 | 4944 | 3 | 994 |
| 41 | 5 | 420 | 8590 | 4 | 995 |

The three embedding hosts use subgroup order **$t$** for the target parameter $t$. All satisfy $4e^2>(t-1)n^3$. The certificates give injections preserving every target edge.

| Target with attachments | $t$ | Vertices | Edges | Host $(n,e)$ |
|---|---:|---:|---:|---:|
| Three $C_4$ blocks at one vertex | 2 | 13 | 15 | $(480,7424)$ |
| Two $K_{2,3}$ blocks at a hub | 3 | 19 | 25 | $(320,4944)$ |
| Two $K_{2,3}$ blocks at a spoke | 3 | 18 | 24 | $(320,4944)$ |

- **Proposition 2.** The 2,427 tests comprise both roles on all $2^{10}$ labelled five-vertex graphs for $t=2$, 360 seeded graph tests, 18 finite-field graph tests and one 19-vertex graph with positive spoke excess. The tests use the actual maximum of $|S_v|$ for $K$. In the last graph 36 edges reduce to six, with excess one and six ordered incidences.
- **Lemma 3.** For $(q,|\Lambda|,s,h)=(31,3,2,4),(31,3,3,2),(41,4,3,4)$ the comparisons are $650>320$, $756>640$ and $1260>840$. Both roles are checked with two seeded choices of $S$ per vertex. A separate exhaustive scan of all $2^{15}$ labelled six-vertex graphs checks both roles for all 498 qualifying tuples $(G,h,s,v,S)$ with $h\in\{0,1\}$, $s\in\{2,3\}$ and $|S|\le h$.
- **Threshold.** There are 15,976 arithmetic tests of the induction increment and rounding at the smallest integer $x>1+\beta\sqrt n$, for $3\le t\le1999$ and eight values of $n$ per $t$. The classifier accepts two $K_{2,17}$ blocks meeting at a hub with a $K_{2,10}$ attached at a different vertex. Replacing the latter by $K_{2,11}$ fails the common-root condition.

## Reproduction

Use Python 3.10 or later with `verify.py`, `crosscheck.py` and `witnesses.json` in the same directory. Only the standard library is needed. All numerical checks use integers.

```sh
python3 verify.py
python3 verify.py --self-test
python3 crosscheck.py
lake clean && lake build
```

Expect `PASS`, `SELF-TEST PASS` and `CROSSCHECK PASS` with exit status 0. The self-test requires 12 specific rejections. A duplicate image in an embedding must make the verifier subprocess exit 10 with `VIOLATION: not injective`. The restored certificate must pass with exit 0. The cross-check uses bit masks, counts the removed loops independently, and checks the images against explicitly labelled blocks. To regenerate the certificate from scratch, run `python3 verify.py --make` in a fresh directory containing a copy of `verify.py` and compare the resulting `witnesses.json` byte for byte with the supplied file.

## Scope and limitations

- The result determines the leading term for this class. It gives a one-sided linear error in the upper bound. The lower asymptotic for all $n$ uses Füredi’s theorem. The finite computations test the proof’s ingredients and examples.
- The proof leaves out a chain of three $K_{2,3}$ blocks with no common vertex and two $K_{2,3}$ blocks meeting hub to spoke. It does not establish that the role condition or the $9/16$ threshold is necessary.
- Neither proposed disproof of the universal statements was audited here. A targeted search through 25 December 2026 found no earlier proof of this block theorem in the sources checked. Priority is uncertain. No human verification is claimed. A standalone Lean 4 formalization (zero Mathlib, Challenge.lean and Solution.lean) checks exact integer arithmetic only: the recorded lower-bound table rows, the density of the three embedding hosts, the three Lemma 3 comparisons, the cutoff examples, and the 15,976 threshold probes. It does not formalize Theorem 1, Proposition 2, Lemma 3 or the assembly argument.

## AI tools used

Claude Code (Claude Opus 5.6) wrote the initial proof and scripts, reviewed them four times, and did a fifth review after the Codex revision. OpenAI Codex (gpt-6.3-astra) audited the argument and sources, supplied the induction giving the linear upper error and the threshold equality case, and strengthened the tests. No human checks are claimed.
