import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import ATG.Exchange

namespace ATG.Predictive

variable {X Q C : Type}

-- A sufficient record maps onto the response profiles actually realized.
theorem factor (E : X → C) (f : X → Q → Bool) (read : C → Q → Bool)
    (exactRead : ∀ x, read (E x) = f x) :
    ∀ x y, E x = E y → f x = f y := by
  intro x y h
  rw [← exactRead x, ← exactRead y, h]

-- A predicted gap survives two bounded errors.
theorem gap (u v s t e : ℤ) (hu : -e ≤ u - s ∧ u - s ≤ e)
    (hv : -e ≤ v - t ∧ v - t ≤ e) (h : 2 * e < s - t) : v < u := by omega

-- For translations a code collision is the same as a hidden difference.
theorem translate [AddCommGroup X] (E : X → C) (step : X → C → C)
    (law : ∀ a x, step a (E x) = E (a + x)) (x y : X) :
    E x = E y ↔ E (x-y) = E 0 := by
  constructor
  · intro h
    have z := congrArg (step (-y)) h
    rw [law, law, neg_add_cancel, add_comm, ← sub_eq_add_neg] at z
    exact z
  · intro h
    have z := congrArg (step y) h
    rw [law, law, add_zero, add_comm y, sub_add_cancel] at z
    exact z

-- If two answers require opposite signs, one shared output costs at least
-- their gap in total absolute discrepancy. Here distances are supplied bounds.
theorem pair_gap (a b c u v g : ℤ)
    (hi : g ≤ a) (lo : b ≤ -g) (hu : a - c ≤ 2*u)
    (hv : c - b ≤ 2*v) : g ≤ u + v := by omega

-- Sum the matched-pair lower bounds after clearing denominators.
theorem defect_sum {I : Type} [Fintype I] (err pairs : I → ℕ) (bias : ℕ)
    (h : ∀ i, bias * pairs i ≤ err i) :
    bias * (∑ i, pairs i) ≤ ∑ i, err i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => h i

-- Exact transitivity obstruction, conditional on an action taking each
-- nonzero hidden difference to a flip at the requested coordinate.
theorem hidden_flip [AddCommGroup X] (E : X → C) (bit : X → Bool)
    (step : X → C → C) (law : ∀ a x, step a (E x) = E (a+x))
    (x y : X) (collision : E x = E y) (r : X → X) (r0 : r 0 = 0)
    (act : C → C) (eqv : ∀ z, act (E z) = E (r z))
    (flips : ∀ z, bit (z + r (x-y)) = !(bit z)) (read : C → Bool) (z : X) :
    (read (E z) = bit z) ↔ (read (E (z+r (x-y))) ≠ bit (z+r (x-y))) := by
  have h := congrArg act ((translate E step law x y).mp collision)
  rw [eqv, eqv, r0] at h
  rw [flips, ← law, h, law, add_zero]
  cases bit z <;> cases read (E z) <;> decide

-- In a matched pair the true signs differ and the simulated read is shared.
-- Sum over all masks. Each side gets at least (N + bias)/2 successes.
def yes (p : Bool) : ℕ := if p then 1 else 0

theorem paired_masks {I : Type} [Fintype I] (a b target sim : I → Bool)
    (bias : ℕ)
    (adv : Fintype.card I + bias ≤
      ∑ i, (yes (a i == target i) + yes (b i == !(target i)))) :
    bias ≤ ∑ i, (yes (a i != sim i) + yes (b i != sim i)) := by
  have point (x y z w : Bool) :
      yes (x == z) + yes (y == !z) ≤ 1 + (yes (x != w) + yes (y != w)) := by
    cases x <;> cases y <;> cases z <;> cases w <;> decide
  have h := le_trans adv (Finset.sum_le_sum fun i _ =>
    point (a i) (b i) (target i) (sim i))
  rw [Finset.sum_add_distrib] at h
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at h
  exact Nat.le_of_add_le_add_left h

#print axioms paired_masks
#print axioms hidden_flip
#print axioms defect_sum
end ATG.Predictive
