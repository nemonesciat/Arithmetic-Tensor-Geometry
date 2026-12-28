import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Union
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ATG.FrobeniusFlags
variable {P L E : Type*} [DecidableEq E]

/-- Rows and columns are sets of incident flags. -/
structure Plane (P L E : Type*) (q : ℕ) where
  row : P → Finset E
  col : L → Finset E
  rows : ∀ p, (row p).card = q+1
  cols : ∀ l, (col l).card = q+1
  uniqueFlag : ∀ p l e, e ∈ row p → e ∈ col l →
    ∀ f, f ∈ row p → f ∈ col l → f = e

/-- Exactly 2q partners of an incident flag share just one endpoint. -/
theorem partners {q : ℕ} (A : Plane P L E q) (p : P) (l : L) (e : E)
    (hp : e ∈ A.row p) (hl : e ∈ A.col l) :
    (((A.row p ∪ A.col l).erase e).card) = 2*q := by
  have hi : A.row p ∩ A.col l = {e} := by
    ext f
    simp only [Finset.mem_inter, Finset.mem_singleton]
    exact ⟨fun h => A.uniqueFlag p l e hp hl f h.1 h.2, by rintro rfl; exact ⟨hp,hl⟩⟩
  have h := Finset.card_union_add_card_inter (A.row p) (A.col l)
  rw [hi, Finset.card_singleton, A.rows, A.cols] at h
  rw [Finset.card_erase_of_mem (Finset.mem_union_left _ hp)]
  omega

/-- Given the projective intersection numbers, an informative pair
is exactly an exclusive endpoint collision. -/
theorem separates [DecidableEq P] [DecidableEq L] {q : ℕ} (hq : 0 < q)
    (p p' : P) (l l' : L) :
    (if l = l' then q+1 else 1) ≠ (if p = p' then q+1 else 1) ↔
    (l = l' ∧ p ≠ p') ∨ (p = p' ∧ l ≠ l') := by
  by_cases a : p = p' <;> by_cases b : l = l' <;> simp [a,b,hq.ne']

/-- A common change of coordinates also conjugates every iterate. -/
theorem transport {X Y : Type*} (A : X → X) (B : Y → Y) (u : X → Y)
    (h : ∀ x, u (A x) = B (u x)) (n : ℕ) (x : X) :
    u (A^[n] x) = B^[n] (u x) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', h, ih]

/-- No repeated fixed-count probe distinguishes conjugate permutations.
The conjugator may be chosen separately for each element. -/
theorem fixed_power {X Y : Type*} (A : X → X) (B : Y → Y) (u : X ≃ Y)
    (h : ∀ x, u (A x) = B (u x)) (n : ℕ) :
    Nonempty ({x // A^[n] x = x} ≃ {y // B^[n] y = y}) := by
  refine ⟨Equiv.subtypeEquiv u ?_⟩
  intro x
  change A^[n] x = x ↔ B^[n] (u x) = u x
  rw [← transport A B u h n x, u.injective.eq_iff]

/-- Accumulate the deletion errors for a prescribed order.
The probabilistic one-edge estimate is an explicit premise. -/
theorem deletion_bound (u : ℕ → ℝ) (r b : ℝ) (hr : 0 ≤ r) (hs : r ≤ 1)
    (base : u 0 = 1)
    (step : ∀ i, |u (i+1) - r * u i| ≤ b) (n : ℕ) :
    |u n - r^n| ≤ n*b := by
  induction n with
  | zero => simp [base]
  | succ n ih =>
    have h := mul_le_mul_of_nonneg_right hs (abs_nonneg (u n - r^n))
    have t := abs_add_le (u (n+1) - r*u n) (r*(u n - r^n))
    rw [abs_mul, abs_of_nonneg hr] at t
    rw [show u (n+1) - r^(n+1) = (u (n+1) - r*u n) + r*(u n - r^n) by ring]
    push_cast
    linarith [step n]

end ATG.FrobeniusFlags
