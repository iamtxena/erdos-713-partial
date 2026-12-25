/-
Erdős Problem #713 partial result — proofs of the exact integer checks.
Zero Mathlib, zero sorry, zero native_decide.

Scope: these theorems check arithmetic recorded in SUBMISSION_DRAFT.md
(tables, Lemma 3 comparisons, threshold cutoff and probes). They do not
prove Theorem 1 and do not recompute the Füredi graphs.
-/
import Challenge
set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace Erdos713Partial

/-- The six lower-bound rows satisfy the order identity, codegree record,
    recorded R, R < 1000 and 4e^2 < (t-1) n^3. -/
theorem lower_rows_ok : lowerRows.all lowerRowOk = true := by decide

/-- The recorded R values are exactly 994, 998, 983, 996, 994, 995. -/
theorem lower_rows_R :
    lowerRows.map (fun r => ratioR r.2.1 r.2.2.1 r.2.2.2.1) = [994, 998, 983, 996, 994, 995] := by
  decide

/-- The three embedding hosts satisfy 4e^2 > (t-1) n^3. -/
theorem embedding_hosts_dense : embeddingRows.all embeddingRowOk = true := by decide

/-- Explicit margins 4e^2 - (t-1)n^3 for the embedding hosts. -/
theorem embedding_hosts_margins :
    4 * 7424 * 7424 - 1 * 480 * 480 * 480 = 109871104
      ∧ 4 * 4944 * 4944 - 2 * 320 * 320 * 320 = 32236544 := by
  decide

/-- The three Lemma 3 instances satisfy the hub and spoke hypotheses. -/
theorem lemma3_instances_ok : lemma3Rows.all lemma3RowOk = true := by decide

/-- The hub comparisons quoted in the draft: 650 > 320, 756 > 640, 1260 > 840. -/
theorem lemma3_hub_comparisons :
    26 * 25 = 650 ∧ 28 * 27 = 756 ∧ 36 * 35 = 1260
      ∧ 650 > 1 * 320 ∧ 756 > 2 * 320 ∧ 1260 > 2 * 420 := by
  decide

/-- Cutoff examples: at t = 17, K_{2,10} is not large and K_{2,11} is large. -/
theorem cutoff_t17 : isLarge 17 10 = false ∧ isLarge 17 11 = true ∧ cutoffS 17 = 10 := by
  decide

/-- At t = 3 every K_{2,3} block is large and every C_4 block is not. -/
theorem cutoff_t3 : isLarge 3 3 = true ∧ isLarge 3 2 = false := by decide

/-- At t = 2 every C_4 block is large. -/
theorem cutoff_t2 : isLarge 2 2 = true := by decide

/-- A block of parameter t is always large, for 2 ≤ t ≤ 2000. -/
theorem top_block_large : (List.range 1999).all (fun i => isLarge (i + 2) (i + 2)) = true := by
  decide

/-- beta = 3 sqrt(t-1)/4 ≤ t - 1, in squared form 9(t-1) ≤ 16(t-1)^2, for 2 ≤ t ≤ 2000. -/
theorem beta_le : (List.range 1999).all (fun i => 9 * (i + 1) ≤ 16 * (i + 1) * (i + 1)) = true := by
  decide

/-- Threshold probes for 3 ≤ t ≤ 1999 and the eight values of n: 15976 cases. -/
theorem threshold_probes : probesFrom 3 1997 = true := by decide

theorem threshold_case_count : 1997 * 8 = 15976 := by decide

#print axioms lower_rows_ok
#print axioms lower_rows_R
#print axioms embedding_hosts_dense
#print axioms embedding_hosts_margins
#print axioms lemma3_instances_ok
#print axioms lemma3_hub_comparisons
#print axioms cutoff_t17
#print axioms cutoff_t3
#print axioms cutoff_t2
#print axioms top_block_large
#print axioms beta_le
#print axioms threshold_probes
#print axioms threshold_case_count

/-- The Newton square root satisfies g^2 ≤ m < (g+1)^2 on every probed argument
    (the defining property of floor(sqrt m)), 3 ≤ t ≤ 1999. -/
theorem sqrtNewton_spec :
    (List.range 1997).all (fun i => (probeNs (i + 3)).all
      (fun n =>
        let m := 9 * (i + 2) * n
        let g := sqrtNewton m
        (g * g ≤ m) && (m < (g + 1) * (g + 1)))) = true := by
  decide

#print axioms sqrtNewton_spec

end Erdos713Partial
