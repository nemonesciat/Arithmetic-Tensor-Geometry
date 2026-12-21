import ATG.SupportCost
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace ATG.CarrierScale

-- Count residual holes after adding a choice between shift zero and shift s.
theorem holePairs {G : Type} [Fintype G] [AddCommGroup G] (h : G → ℕ) :
    (∑ s : G, ∑ x : G, h x * h (x - s)) = (∑ x : G, h x)^2 := by
  rw [Finset.sum_comm, sq, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro x _
  rw [← Finset.mul_sum]
  congr 1
  exact Fintype.sum_equiv (Equiv.subLeft x) _ _ (fun _ => rfl)

theorem sharedShift {G : Type} [Fintype G] [AddCommGroup G]
    {I : Type} [Fintype I] (h : I → G → ℕ) :
    ∃ s : G, Fintype.card G * (∑ i, ∑ x, h i x * h i (x - s)) ≤
      ∑ i, (∑ x, h i x)^2 := by
  classical
  by_contra! bad
  have hlt := Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty : (Finset.univ : Finset G).Nonempty)
    (fun s _ => bad s)
  have aux (a b : ℕ) : a • b = a * b := by
    induction a with
    | zero => simp
    | succ a ih => rw [succ_nsmul, ih, Nat.succ_mul]
  rw [Finset.sum_const, Finset.card_univ, aux, ← Finset.mul_sum,
    Finset.sum_comm] at hlt
  simp_rw [holePairs] at hlt
  exact (lt_irrefl _ hlt)

theorem radiusGap (a b r : ℚ) (hr : 0 < r) :
    (a*r + b/r)^2 - 4*a*b = (a*r - b/r)^2 := by
  field_simp
  ring

theorem optimum (a b r : ℚ) (hr : 0 < r) :
    4*a*b ≤ (a*r + b/r)^2 := by
  exact sub_nonneg.mp ((radiusGap a b r hr).symm ▸ sq_nonneg (a*r-b/r) :
    0 ≤ (a*r+b/r)^2 - 4*a*b)

theorem balance (a b r : ℚ) (hr : 0 < r) :
    (a*r+b/r)^2 = 4*a*b ↔ a*r*r = b := by
  rw [← sub_eq_zero, radiusGap a b r hr, sq_eq_zero_iff, sub_eq_zero]
  exact (eq_div_iff hr.ne')

theorem pointerGap (m n p q : ℚ) :
    (m+p)*(n+q) - (m*n+p*q) = m*q+p*n := by ring

theorem dilate (b r : ℚ) (hb : 0 < b) (hr : 0 < r) :
    b/(2*r) < b/r := by
  exact div_lt_div_of_pos_left hb hr (by linarith)

theorem compactness (g a b r : ℚ) (hr : 0 < r) (h : a*r*r = b) :
    2*g*(a*r+b/r)/r = 4*g*a := by
  rw [← h]
  field_simp
  ring

#print axioms sharedShift
#print axioms balance
end ATG.CarrierScale
