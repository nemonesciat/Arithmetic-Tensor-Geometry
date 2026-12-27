import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.ByContra

namespace ATG.InstrumentCost

/-- An XOR of two independently variable bits cannot be read from either side alone. -/
theorem split_impossible {X Y : Type} (a : X → Bool) (b : Y → Bool)
    (x x' : X) (y y' : Y) (ha : a x ≠ a x') (hb : b y ≠ b y') :
    ¬ ((∃ f : X → Bool, ∀ u v, xor (a u) (b v) = f u) ∨
       (∃ g : Y → Bool, ∀ u v, xor (a u) (b v) = g v)) := by
  rintro (⟨f, h⟩ | ⟨g, h⟩)
  · have e := (h x y).trans (h x y').symm
    revert e hb
    cases a x <;> cases b y <;> cases b y' <;> decide
  · have e := (h x y).trans (h x' y).symm
    revert e ha
    cases b y <;> cases a x <;> cases a x' <;> decide

/-- Within each component of the remaining demand graph the block label
is constant. Every untested block has at least one surviving vertex. -/
theorem component_bound {V U C B : Type} [Fintype U] [Fintype C]
    (block : V → B) (comp : V → C) (label : U → B) (w : U → V)
    (inj : Function.Injective label) (hw : ∀ u, block (w u) = label u)
    (same : ∀ x y, comp x = comp y → block x = block y) :
    Fintype.card U ≤ Fintype.card C := by
  apply Fintype.card_le_of_injective (fun u => comp (w u))
  intro x y e
  apply inj
  rw [← hw x, ← hw y]
  exact same _ _ e

/-- A largest terminal has at least the average fibre size. -/
theorem large_leaf {L : Type} [Fintype L] (n b : ℕ) (size : L → ℕ)
    (cover : ∑ l, size l = 2^n) (cap : Fintype.card L ≤ b) :
    ∃ l, 2^n ≤ b * size l := by
  classical
  have pos : 0 < (2:ℕ)^n := by positivity
  have ne : Nonempty L := by
    by_contra h
    haveI : IsEmpty L := not_nonempty_iff.mp h
    simp at cover
    omega
  by_contra! h
  have strict := Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty (α := L))
    (fun l _ => h l)
  rw [← Finset.mul_sum, cover, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Nat.cast_id] at strict
  exact (Nat.not_lt_of_ge (Nat.mul_le_mul_right _ cap)) strict

end ATG.InstrumentCost
