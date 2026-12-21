import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace ATG.Schedule

/-- A finite sequence of scalar contraction bounds with additive disturbances. -/
def radius (q noise : ℕ → ℝ) (initial : ℝ) : ℕ → ℝ
  | 0 => initial
  | k+1 => q k * radius q noise initial k + noise k

theorem propagate {e q noise : ℕ → ℝ} {initial : ℝ}
    (start : e 0 ≤ initial) (pos : ∀ k, 0 ≤ q k)
    (step : ∀ k, e (k+1) ≤ q k * e k + noise k) (n : ℕ) :
    e n ≤ radius q noise initial n := by
  induction n with
  | zero => exact start
  | succ n ih =>
    rw [radius]
    exact (step n).trans (add_le_add_right (mul_le_mul_of_nonneg_left ih (pos n)) _)

/-- Candidates may have different radii. Strict separation gives a unique
winner within the declared family, conditional on valid enclosures. -/
theorem certify {S : Type} (score actual err : S → ℝ) (pick : S)
    (lo : ∀ s, score s - err s ≤ actual s)
    (hi : ∀ s, actual s ≤ score s + err s)
    (sep : ∀ s, s ≠ pick → score pick + err pick < score s - err s)
    (s : S) (other : s ≠ pick) : actual pick < actual s :=
  lt_of_le_of_lt (hi pick) (lt_of_lt_of_le (sep s other) (lo s))

theorem regret {S : Type} (score actual err : S → ℝ) (pick : S)
    (lo : ∀ s, score s - err s ≤ actual s)
    (hi : ∀ s, actual s ≤ score s + err s)
    (best : ∀ s, score pick ≤ score s) (s : S) :
    actual pick - actual s ≤ err pick + err s := by
  linarith [hi pick, lo s, best s]

end ATG.Schedule
#print axioms ATG.Schedule.propagate
#print axioms ATG.Schedule.certify
#print axioms ATG.Schedule.regret
