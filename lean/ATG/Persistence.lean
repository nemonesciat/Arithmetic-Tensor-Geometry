-- Proof by Claude (Opus 5.6), from the ATG wiki, commit cdae8dd.
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith

/-! A record that survives uniform group moves is nearly a coset space.
Worst-state version. `bad x` counts the moves whose table lookup misses the true new record. -/
namespace ATG.Persistence
open Finset
variable {G M : Type*} [Group G] [Fintype G] [DecidableEq G] [DecidableEq M]

/-- States `x` whose record agrees with that of `x * z`. -/
def agree (E : G → M) (z : G) : Finset G := univ.filter fun x => E x = E (x * z)

/-- Moves on which the update table fails at state `x`. -/
def bad (E : G → M) (U : G → M → M) (x : G) : Finset G :=
  univ.filter fun g => U g (E x) ≠ E (g * x)

/-- One collision forces agreement almost everywhere along the same quotient. -/
theorem spread (E : G → M) (U : G → M → M) (d : ℕ) (hd : ∀ x, (bad E U x).card ≤ d)
    {x z : G} (h : E x = E (x * z)) : Fintype.card G ≤ (agree E z).card + 2 * d := by
  have cover : (univ : Finset G) ⊆
      ((agree E z).image fun y => y * x⁻¹) ∪ (bad E U x ∪ bad E U (x * z)) := by
    intro g _
    by_cases h1 : g ∈ bad E U x
    · simp [h1]
    by_cases h2 : g ∈ bad E U (x * z)
    · simp [h2]
    have a1 : U g (E x) = E (g * x) := by simpa [bad] using h1
    have a2 : U g (E (x * z)) = E (g * (x * z)) := by simpa [bad] using h2
    refine mem_union_left _ (mem_image.mpr ⟨g * x, ?_, by simp⟩)
    simp only [agree, mem_filter, mem_univ, true_and]
    rw [← a1, h, a2, mul_assoc]
  calc Fintype.card G = (univ : Finset G).card := (card_univ).symm
    _ ≤ _ := card_le_card cover
    _ ≤ ((agree E z).image fun y => y * x⁻¹).card + (bad E U x ∪ bad E U (x * z)).card :=
        card_union_le _ _
    _ ≤ (agree E z).card + ((bad E U x).card + (bad E U (x * z)).card) :=
        Nat.add_le_add card_image_le (card_union_le _ _)
    _ ≤ _ := by have := hd x; have := hd (x * z); omega

/-- With fewer than a quarter of the moves failing at each state, quotients that ever
collide form a subgroup. -/
def geometry (E : G → M) (U : G → M → M) (d : ℕ) (hd : ∀ x, (bad E U x).card ≤ d)
    (small : 4 * d < Fintype.card G) : Subgroup G where
  carrier := {z | ∃ x, E x = E (x * z)}
  one_mem' := ⟨1, by simp⟩
  inv_mem' := by
    rintro z ⟨x, h⟩
    exact ⟨x * z, by simpa [mul_assoc] using h.symm⟩
  mul_mem' := by
    rintro a b ⟨x, ha⟩ ⟨y, hb⟩
    have ca := spread E U d hd ha
    have cb := spread E U d hd hb
    let B' := (agree E b).image fun y => y * a⁻¹
    have cB : B'.card = (agree E b).card :=
      card_image_of_injective _ (mul_left_injective a⁻¹)
    have meet : (agree E a ∩ B').Nonempty := by
      rw [← card_pos]
      have h1 := card_union_add_card_inter (agree E a) B'
      have h2 : (agree E a ∪ B').card ≤ Fintype.card G := card_le_univ _
      omega
    obtain ⟨w, hw⟩ := meet
    rw [mem_inter] at hw
    obtain ⟨v, hv, rfl⟩ := mem_image.mp hw.2
    have e1 : E (v * a⁻¹) = E (v * a⁻¹ * a) := by simpa [agree] using hw.1
    have e2 : E v = E (v * b) := by simpa [agree] using hv
    refine ⟨v * a⁻¹, ?_⟩
    rw [e1, inv_mul_cancel_right, e2]
    simp [mul_assoc]

/-- Equal records never leave a coset of the forced subgroup. -/
theorem refines (E : G → M) (U : G → M → M) (d : ℕ) (hd : ∀ x, (bad E U x).card ≤ d)
    (small : 4 * d < Fintype.card G) {x y : G} (h : E x = E y) :
    x⁻¹ * y ∈ geometry E U d hd small :=
  ⟨x, by simpa using h⟩

/-- Along the forced subgroup the record is constant except on `2 * d` states. -/
theorem nearly_constant (E : G → M) (U : G → M → M) (d : ℕ) (hd : ∀ x, (bad E U x).card ≤ d)
    (small : 4 * d < Fintype.card G) {z : G} (hz : z ∈ geometry E U d hd small) :
    Fintype.card G ≤ (agree E z).card + 2 * d := by
  obtain ⟨x, h⟩ := hz
  exact spread E U d hd h

#print axioms geometry
#print axioms refines
#print axioms nearly_constant
end ATG.Persistence
