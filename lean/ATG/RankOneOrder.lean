import Mathlib.Tactic.Ring
import Mathlib.Logic.Function.Iterate

namespace ATG.RankOneOrder

-- Coordinate i (zero based) is active just when i < j.
def barCode (j i : ℕ) : ℤ := if i < j then 1 else 0

def readout (f : ℕ → ℕ) (x : ℕ → ℤ) : ℕ → ℤ
  | 0 => f 0
  | n+1 => readout f x n + ((f (n+1) : ℤ) - f n)*x n

theorem telescope (f : ℕ → ℕ) (j n : ℕ) :
    readout f (barCode j) n = f (min j n) := by
  induction n with
  | zero => simp [readout]
  | succ n ih =>
    rw [readout, ih]
    by_cases h : n < j
    · rw [min_eq_right (by omega : n ≤ j), min_eq_right (by omega : n+1 ≤ j)]
      simp [barCode,h]
    · rw [min_eq_left (by omega : j ≤ n), min_eq_left (by omega : j ≤ n+1)]
      simp [barCode,h]

def tick (p : ℕ) (f : ℕ → ℕ) (x : ℕ → ℤ) (i : ℕ) : ℤ :=
  if (i : ℤ) < readout f x p then 1 else 0

theorem coded (p : ℕ) (f : ℕ → ℕ) (j : ℕ) (h : j ≤ p) :
    tick p f (barCode j) = barCode (f j) := by
  funext i
  simp [tick, telescope, min_eq_left h, barCode]

theorem simulate (p : ℕ) (f : ℕ → ℕ) (stable : ∀ j, j ≤ p → f j ≤ p)
    (j : ℕ) (h : j ≤ p) (k : ℕ) :
    (tick p f)^[k] (barCode j) = barCode (f^[k] j) := by
  induction k generalizing j with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, coded p f j h]
    exact ih (f j) (stable j h)

-- For integer numerator t, the pre-rounded value is 1/2 + t/(2D).
theorem roundBit (D t : ℤ) (hd : 0 < D) (lo : -D ≤ t) (hi : t ≤ D) :
    (2*D+t)/(2*D) = if 0 ≤ t then 1 else 0 := by
  split <;> rw [Int.ediv_eq_iff_of_pos (by omega : 0 < 2*D)] <;> omega

theorem threshold (u r i : ℤ) (hu : 0 < u) :
    0 ≤ u*(2*r-2*i-1) ↔ i < r := by
  constructor
  · intro h
    by_contra hle
    have b := Int.mul_neg_of_pos_of_neg hu (show 2*r-2*i-1 < 0 by omega)
    omega
  · intro h
    exact Int.mul_nonneg (by omega) (by omega)

-- On a cycle, the next state factors through the projected error.
theorem errorInjective {X Y : Type} (next : X → X) (err : X → Y) (g : Y → X)
    (fac : ∀ x, next (next x) = g (err x)) (inj : Function.Injective next) :
    Function.Injective err := by
  intro x y h
  apply inj
  apply inj
  rw [fac, fac, h]

end ATG.RankOneOrder
#print axioms ATG.RankOneOrder.simulate
#print axioms ATG.RankOneOrder.roundBit
#print axioms ATG.RankOneOrder.threshold
#print axioms ATG.RankOneOrder.errorInjective
