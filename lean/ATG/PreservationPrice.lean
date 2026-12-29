import Mathlib.Data.Finset.Lattice.Union
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ATG.PreservationPrice

-- Support of a composite row lies in the union of the rows it reads.
theorem width {α β : Type} [DecidableEq β] (s : Finset α) (t : α → Finset β)
    (u : Finset β) (a b : ℕ) (ha : s.card ≤ a) (hb : ∀ i ∈ s, (t i).card ≤ b)
    (sub : u ⊆ s.biUnion t) : u.card ≤ a*b := by
  calc
    _ ≤ (s.biUnion t).card := Finset.card_le_card sub
    _ ≤ ∑ i ∈ s, (t i).card := Finset.card_biUnion_le
    _ ≤ ∑ _i ∈ s, b := Finset.sum_le_sum hb
    _ = s.card * b := by simp
    _ ≤ _ := Nat.mul_le_mul_right b ha

theorem dense_bound (k n f g : ℕ) (hf : k ≤ f) (hg : k ≤ g)
    (dense : f = n ∨ g = n) : n*k ≤ f*g := by
  rcases dense with rfl | rfl
  · exact Nat.mul_le_mul_left _ hg
  · rw [Nat.mul_comm g]; exact Nat.mul_le_mul_right _ hf

variable {R : Type} [CommRing R]
def diag (l m d u v x y : R) := (l+d)*u*x + (m+d)*v*y
def off (l m d u v x y : R) := l*u*x + d*(u*y+v*x) + m*v*y

theorem contrast (l m d u v x y : R) :
    diag l m d u v x y - off l m d u v x y = d*(u-v)*(x-y) := by
  unfold diag off
  ring

theorem obstruction (l m d u v x y : R) (a : diag l m d u v x y = 1)
    (b : off l m d u v x y = 0) : d*(u-v)*(x-y) = 1 := by
  rw [← contrast, a, b, sub_zero]

theorem dense_side [NoZeroDivisors R] [Nontrivial R] (l m d u v x y : R)
    (hl : l ≠ 0) (hm : m ≠ 0) (a : diag l m d u v x y = 1)
    (b : off l m d u v x y = 0) :
    (u ≠ 0 ∧ v ≠ 0) ∨ (x ≠ 0 ∧ y ≠ 0) := by
  by_contra h
  unfold diag at a
  unfold off at b
  by_cases hu : u = 0 <;> by_cases hv : v = 0 <;>
    by_cases hx : x = 0 <;> by_cases hy : y = 0 <;>
    simp_all [mul_eq_zero]

end ATG.PreservationPrice
