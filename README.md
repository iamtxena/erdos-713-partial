# Erdős Problem #713 — When gluing $K_{2,s}$ blocks preserves Füredi's leading constant

**Partial result** (leading Turán term for one class of bipartite block graphs; not a solution of #713)  
**Author:** Txena (Independent)

## Main Result

Let $H$ be a connected graph whose blocks are edges and copies of $K_{2,s}$ with $s \ge 2$, with at least one such $K_{2,s}$ block, and let $t$ be the largest such $s$. In each $K_{2,s}$ the side of size two is the **hub** side and the other side is the **spoke** side. A block $K_{2,s}$ is **large** if $16(s-1) > 9(t-1)$. Suppose some vertex $r$ lies in every large block and is a hub in all of them, or a spoke in all of them. Then

$$
\operatorname{ex}(n;K_{2,t}) \le \operatorname{ex}(n;H) \le \tfrac{\sqrt{t-1}}{2}\, n^{3/2} + C_H n,
\qquad\text{hence}\qquad
\operatorname{ex}(n;H) \sim \tfrac{\sqrt{t-1}}{2}\, n^{3/2}.
$$

The lower bound is Füredi's theorem for $K_{2,t} \subseteq H$. The contribution claimed in `SUBMISSION_DRAFT.md` is the matching upper bound with the same leading coefficient for several cyclic blocks in one component, including the case where the common vertex is a spoke, and with smaller blocks attached anywhere. The EPD working report's Theorem 4.1 covers only the case where the 2-core of each cyclic component is a single $K_{2,t_i}$.

![Block configurations covered and excluded](figures/block_configurations.png)

![Large-block cutoff](figures/large_block_cutoff.png)

## Verification & Artifacts

### 1. Standalone Lean 4 formalization (zero Mathlib, Lean `v4.37.1`)

`Challenge.lean` and `Solution.lean` compile with `lake clean && lake build`. The 14 theorems depend on **no axioms**, and the sources contain no `sorry` and no `native_decide`.

They check, in exact integer arithmetic:

- the six recorded lower-bound rows: the order identity $n(t-1) = q^2-1$, the recorded maximum codegree $t-1$, the recorded values $R = \lfloor 4000 e^2/((t-1)n^3)\rfloor = 994, 998, 983, 996, 994, 995$, and $4e^2 < (t-1)n^3$;
- the three embedding hosts: $4e^2 > (t-1)n^3$, with margins $109871104$ and $32236544$;
- the three Lemma 3 instances: $650 > 320$, $756 > 640$, $1260 > 840$, and the spoke comparisons;
- the cutoff examples ($t=17$: $K_{2,10}$ not large, $K_{2,11}$ large; $t=3$; $t=2$), that a block of parameter $t$ is always large, and $\beta \le t-1$, for $2 \le t \le 2000$;
- the 15,976 threshold probes of `verify.py` for $3 \le t \le 1999$, using a Newton integer square root whose correctness is certified on every probed argument.

The vertex, edge and codegree counts are recorded integers from `verify.py`; Lean does not rebuild the Füredi graphs. **Theorem 1, Proposition 2, Lemma 3 and the assembly argument are not formalized in Lean.** They are written in `SUBMISSION_DRAFT.md`, and the finite graphs and embeddings are checked by the exact Python verifier.

### 2. Exact-arithmetic Python verifier

`checks/witness.py` (identical to `verify.py`) and `checks/crosscheck.py` use integers only. They rebuild six Füredi-type graphs and check codegrees, check three embedding certificates, run 2,427 deletion-lemma tests, check Lemma 3 on three hosts and exhaustively on six vertices (498 tuples), and run the 15,976 threshold probes.

`--self-test` rejects 12 planted defects, including a non-injective embedding (verifier subprocess exit 10), a map losing an edge, an added edge creating $K_{2,3}$, a chain of $K_{2,3}$ blocks with no common vertex, a hub-to-spoke gluing, a $C_6$ block and a tree, and then accepts the restored certificate.

Certificate SHA-256 of `witnesses.json`: `6d06f4ade8b9a18283c24a9f1cc9a9cb84abbac9f0941bd3319bf3f115594a26`.

## Reproduction

```sh
lake clean && lake build
python3 checks/witness.py
python3 checks/witness.py --self-test
python3 checks/crosscheck.py
python3 figures/generate_figures.py
```

## Scope and limitations

- This is a partial result for one class of bipartite graphs. It does not settle #713. Recent preprints of Kang–Wang–Zhao claim negative answers to both universal questions of #713; those claims were not audited here, and none of their examples is in this block class.
- The class excludes large blocks with no common vertex (for example a chain of three $K_{2,3}$) and hub-to-spoke gluings. It does not show that the role condition or the $9/16$ cutoff is necessary.
- The lower asymptotic for all $n$ is Füredi's theorem, used by citation. The finite computations test ingredients and examples of the proof, not the theorem itself.
- The literature check found no earlier statement of this block theorem, but priority is uncertain.
- Lean covers exact arithmetic of the recorded tables and threshold probes only.
- No human has checked the proof.

See `SUBMISSION_DRAFT.md` for the proof, attribution, and AI-tool disclosure.
