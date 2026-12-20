import ATG.Learning
import Mathlib.Data.Fintype.Prod
import Mathlib.GroupTheory.OrderOfElement

/- The multiplication table is a based tensor. On basis vectors
   preservation of the output is precisely the multiplication law. -/
namespace ATG.GroupSurvey

variable {G H : Type} [Group G] [Group H]

/-- A product-preserving map of group bases induces a homomorphism. -/
def fromBasis (f : G → H) (mul : ∀ x y, f (x*y) = f x * f y) : G →* H where
  toFun := f
  map_mul' := mul
  map_one' := by
    apply mul_left_cancel (a := f 1)
    rw [← mul, one_mul, mul_one]

/-- The regular actions intertwine along any homomorphism. -/
theorem intertwine (f : G →* H) (g x : G) : f (g*x) = f g * f x := map_mul f g x

/-- The power test on a product separates into power tests on each factor. -/
def powerEquiv (G H : Type) [Group G] [Group H] (m : ℕ) :
    {z : G × H // z^m = 1} ≃ {x : G // x^m = 1} × {y : H // y^m = 1} where
  toFun z := (⟨z.val.1, by simpa using congrArg Prod.fst z.property⟩,
              ⟨z.val.2, by simpa using congrArg Prod.snd z.property⟩)
  invFun z := ⟨(z.1.val,z.2.val), by apply Prod.ext <;> simp [z.1.property,z.2.property]⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem counts (m : ℕ) [Fintype G] [Fintype H] [DecidableEq G] [DecidableEq H] :
    Fintype.card {z : G × H // z^m = 1} =
    Fintype.card {x : G // x^m = 1} * Fintype.card {y : H // y^m = 1} := by
  rw [Fintype.card_congr (powerEquiv G H m), Fintype.card_prod]

/-- The coupled probe detects commuting pairs, even before taking a limit. -/
theorem commutator (x y : G) : x*y*x⁻¹*y⁻¹ = 1 ↔ x*y = y*x := by
  rw [mul_inv_eq_one, mul_inv_eq_iff_eq_mul]

#print axioms fromBasis
#print axioms counts
#print axioms commutator
end ATG.GroupSurvey
