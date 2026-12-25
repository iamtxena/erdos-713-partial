# Prior-Work Report — Erdős Problem #713
- Checked at: 2026-12-25T12:09:54+01:00
- OEIS IDs: none
- Blockers: 0 | Warnings: 1

## Warnings
- **WARNING:** formal-conjectures-ai-review has audits dir: ['Erdos713-erdos_713-parts-i.json', 'Erdos713-erdos_713-parts-ii.json']

## Sources
- **formal-conjectures file**: exists=True categories=['research open, question, AMS 5']
- **formal-conjectures PRs**: 2 matching
  - #11437 [open] Formalize the Kawaguchi-Silverman Conjecture (KSC) (https://github.com/google-deepmind/formal-conjectures/pull/11437)
  - #5229 [closed] feat(ErdosProblems): add 18 problems (https://github.com/google-deepmind/formal-conjectures/pull/5229)
- **ai-review PRs**: 0 matching
- **ai-review audits dir**: exists=True files=['Erdos713-erdos_713-parts-i.json', 'Erdos713-erdos_713-parts-ii.json']
- **erdosproblemaday.com**: ok=True badges=['OPEN']
- **Palomar registry**: ok=True hits=0 matches=0 abstract_only=0
- **arXiv**: 0 hit(s)
- **Zenodo**: 5 hit(s)
  - [2026-12-25] Cryptic Binding Pockets in Proteins: Integrating Artificial Intelligence, Molecular Dynamics, and Structure-Guided Drug Discovery (https://zenodo.org/records/25623769)
  - [2026-12-24] Erdős's 1974 distance-product volume problem resolved: the ball is always the unique maximizer in d ≥ 2 (https://zenodo.org/records/25610588)
  - [2026-12-24] Uniform Conditional Finiteness for Erdős Problem #931 (https://zenodo.org/records/25610228)
  - [2026-12-24] Exact Uniform Counterexamples to the Bunkbed Conjecture on 54 Vertices, 57 Planar Vertices, and 397 Vertices with Random Posts (https://zenodo.org/records/25601973)
  - [2026-12-24] Almost-linear upper bounds for halving lines and planar k-sets (https://zenodo.org/records/25601949)

## Round 6 reading, 25 December 2026

The lab search was repeated at 12:21:50 CET with the keywords “bipartite Turán”. All source records matched the saved JSON. The automated arXiv count above misses relevant work. The following direct checks supersede it for the submission.

- **Universal questions — claimed.** Kang, Wang and Zhao give 2-connected examples with oscillation in [Theorem 1.2](https://arxiv.org/pdf/2612.24129#page=3) and claim irrational exponents for $C_4$-free examples in [Hexagon 2612.04865v1](https://hexagonmath.org/2612.04865v1). The latter appeared on 20 December. Neither family meets the block hypotheses. These are source checks only.
- **Overlap — partial.** [The tracker, Theorem 4.1](https://erdosproblemaday.com/report/713), treats a single $K_{2,t}$ 2-core per cyclic component. [Füredi–Simonovits, Theorem 3.11](https://renyi.hu/~miki/FureSimSurvC.pdf#page=32), confirms the all-orders asymptotic used here, with their $t$ equal to our $t-1$. [Dong, Gao and Liu, Theorem 1.5](https://arxiv.org/pdf/2501.12953#page=2), gives order of magnitude for two copies glued in the same part. [Liu and Yang, Theorem 1.1](https://arxiv.org/pdf/2607.07157#page=1), gives an ordinary upper bound for graphs with feedback vertex number one. [Zhao et al.](https://arxiv.org/abs/2604.11366) share an edge between 4-cycles, a different block structure. Their bounds do not assert existence of a limiting constant for two pages.
- **Statement and submissions.** The [Lean source](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/713.lean) contains two statements with placeholders. Both [AI-review files](https://github.com/BoltonBailey/formal-conjectures-ai-review/tree/main/audits/FormalConjectures/ErdosProblems/713) concern fidelity. PR 5229 included the problem file, while 11437 concerns a different conjecture. Open PR path screening covered 2,125 Formal Conjectures PRs and both AI-review PRs, including paginated follow-up on large file lists. No open change to the problem file or its audit surfaced. No #713 entry appeared on the [reader submissions page](https://erdosproblemaday.com/submissions).

**Decision.** Retain only the positive block theorem. Its contribution is a sharp leading term for several cyclic blocks in the same connected component. Searches for one-vertex gluing, intersecting even cycles, $K_{2,t}$ and leading coefficients found no matching theorem in the sources checked.

**Limits.** The catalogue text was checked through its saved and refreshed snippets and the formal statement. The direct web viewer could not open the original page. No full citation crawl, review of all repository contents, or independent build of outside Lean projects was performed. This record cannot establish priority.
