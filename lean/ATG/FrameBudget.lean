import ATG.RankOneOrder
import Mathlib.Data.Fintype.BigOperators

namespace ATG.FrameBudget

-- The encoder and one-step decoder are shared across all programs.
theorem program_count {P X : Type} [Fintype P] {n : ℕ}
    (code : Fin n → X) (decode : X → Fin n) (step : P → X → X)
    (compile : (Fin n → Fin n) → P)
    (correct : ∀ f i, decode (step (compile f) (code i)) = f i) :
    n ^ n ≤ Fintype.card P := by
  have h : Function.Injective compile := by
    intro f g e
    funext i
    rw [← correct f i, e, correct g i]
  simpa using Fintype.card_le_of_injective compile h

theorem bit_bound {X : Type} {n k : ℕ}
    (code : Fin n → X) (decode : X → Fin n) (step : (Fin k → Bool) → X → X)
    (compile : (Fin n → Fin n) → Fin k → Bool)
    (correct : ∀ f i, decode (step (compile f) (code i)) = f i) :
    n ^ n ≤ 2 ^ k := by
  simpa using program_count code decode step compile correct

theorem pivot_zero (a b c : ℤ) :
    4 * (a+b+c) + (-(4 * (a+b+c))) = 0 := by ring

-- A cell cannot support two different outputs at the same coded input.
theorem separated {P X Y : Type} (step : P → X → X) (decode : X → Y)
    {p q : P} {x : X} (h : decode (step p x) ≠ decode (step q x)) :
    step p x ≠ step q x := fun e => h (congrArg decode e)

#print axioms program_count
#print axioms bit_bound
-- Q(1/2 + (z + 1/2)/512) with half-up rounding.
def rounded (z : ℤ) : ℤ := (1025 + 2*z) / 1024

def next (x : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ :=
  let a := x.1
  let b := x.2.1
  let c := x.2.2
  let u := -5*a + 2*b + 6*c
  let v := -a - 6*b + 6*c
  (rounded (2*u-6*v+3), rounded (4*u-v-3), rounded (-3*u-4*v-3))

theorem seven_transitions :
    next (0,0,0) = (1,0,0) ∧ next (1,0,0) = (0,0,1) ∧
    next (0,0,1) = (0,1,0) ∧ next (0,1,0) = (1,1,1) ∧
    next (1,1,1) = (1,1,0) ∧ next (1,1,0) = (1,0,1) ∧
    next (1,0,1) = (0,0,0) := by decide

#print axioms seven_transitions
end ATG.FrameBudget
