/-
Erdős Problem #713 — partial result.
Standalone Lean 4 (zero Mathlib) definitions for the exact integer checks
behind the finite tables and the threshold arithmetic in SUBMISSION_DRAFT.md.

The graph-theoretic theorem (Theorem 1: the leading Turán term
(1/2) sqrt(t-1) n^(3/2) for the stated block class) is NOT formalized here.
Neither are the Füredi graphs themselves: the vertex, edge and codegree
counts quoted from verify.py enter only as recorded integers, and Lean
checks the arithmetic relations between those recorded integers.
-/

namespace Erdos713Partial

/-- floor(4000 * e^2 / ((t-1) * n^3)), the column R of the lower-bound table. -/
def ratioR (t n e : Nat) : Nat := 4000 * e * e / ((t - 1) * n * n * n)

/-- Recorded lower-bound rows (q, t, n, e, maxCodegree, R).
    The subgroup order is t - 1, so the host is K_{2,t}-free. -/
def lowerRows : List (Nat × Nat × Nat × Nat × Nat × Nat) :=
  [(13, 2, 168, 1086, 1, 994),
   (31, 2, 960, 14864, 1, 998),
   (13, 3, 84, 540, 2, 983),
   (31, 3, 480, 7424, 2, 996),
   (31, 4, 320, 4944, 3, 994),
   (41, 5, 420, 8590, 4, 995)]

/-- One lower-bound row: order identity n*(t-1) = q^2 - 1, recorded maximum
    codegree t - 1, the recorded R, R < 1000 (finite ratio below 1/4) and
    4 e^2 < (t-1) n^3. -/
def lowerRowOk (row : Nat × Nat × Nat × Nat × Nat × Nat) : Bool :=
  let (q, t, n, e, mc, r) := row
  (n * (t - 1) == q * q - 1) && (mc == t - 1) && (ratioR t n e == r) && (r < 1000)
    && (4 * e * e < (t - 1) * n * n * n)

/-- Embedding rows (t, |V(H)|, |E(H)|, host n, host e).
    The hosts use subgroup order t, so they are denser than the K_{2,t} threshold. -/
def embeddingRows : List (Nat × Nat × Nat × Nat × Nat) :=
  [(2, 13, 15, 480, 7424),
   (3, 19, 25, 320, 4944),
   (3, 18, 24, 320, 4944)]

def embeddingRowOk (row : Nat × Nat × Nat × Nat × Nat) : Bool :=
  let (t, _, _, n, e) := row
  4 * e * e > (t - 1) * n * n * n

/-- Lemma 3 instances (m, delta, h, s). -/
def lemma3Rows : List (Nat × Nat × Nat × Nat) :=
  [(320, 30, 4, 2), (320, 30, 2, 3), (420, 40, 4, 3)]

/-- Hub hypothesis x(x-1) > (s-1) m and spoke comparison
    P (P - m) > (s-2) P m, with x = delta - h and P = x(x-1), plus x >= 2. -/
def lemma3RowOk (row : Nat × Nat × Nat × Nat) : Bool :=
  let (m, d, h, s) := row
  let x := d - h
  let P := x * (x - 1)
  (x ≥ 2) && (P > (s - 1) * m) && (P ≥ m) && (P * (P - m) > (s - 2) * P * m)

/-- A block K_{2,s} is large when 16 (s-1) > 9 (t-1). -/
def isLarge (t s : Nat) : Bool := 16 * (s - 1) > 9 * (t - 1)

/-- Largest s for which K_{2,s} is not large: s - 1 = floor(9(t-1)/16). -/
def cutoffS (t : Nat) : Nat := 1 + 9 * (t - 1) / 16

/-- One step of integer square root by Newton's method. -/
def sqrtStep (m g : Nat) : Nat := (g + m / g) / 2

/-- 80 Newton steps starting from 0. For the arguments used below this returns
    floor(sqrt m); theorem sqrtNewton_spec certifies g^2 ≤ m < (g+1)^2 on every probe. -/
def sqrtNewton (m : Nat) : Nat :=
  let g := (List.range 80).foldl (fun g _ => sqrtStep m g) (m + 1)
  let g := if g * g > m then g - 1 else g
  if (g + 1) * (g + 1) ≤ m then g + 1 else g

/-- Smallest integer x with x > 1 + beta sqrt n, beta = 3 sqrt(t-1) / 4,
    computed as 2 + floor(sqrt(9 (t-1) n) / 4). -/
def probeX (t n : Nat) : Nat := 2 + sqrtNewton (9 * (t - 1) * n) / 4

/-- The threshold probe conditions of verify.py at (t, n). -/
def probeOk (t n : Nat) : Bool :=
  let scale := 9 * (t - 1)
  let s := cutoffS t
  let x := probeX t n
  (4 * n * n * n ≥ (2 * n + 1) * (2 * n + 1) * (n - 1))
    && (16 * (x - 2) * (x - 2) ≤ scale * n) && (scale * n < 16 * (x - 1) * (x - 1))
    && (x ≥ 2) && (x * (x - 1) > (s - 1) * n)

def probeNs (t : Nat) : List Nat :=
  [1, 2, t, 16 * (t - 1) - 1, 16 * (t - 1), 16 * (t - 1) + 1, 10 ^ 6, 10 ^ 18]

/-- All probes for 3 ≤ t < 3 + count. -/
def probesFrom (t count : Nat) : Bool :=
  match count with
  | 0 => true
  | count + 1 => (probeNs t).all (probeOk t) && probesFrom (t + 1) count

end Erdos713Partial
