import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Fintype.BigOperators

namespace ATG.LocalGap

variable {A B : Type} [AddCommGroup B]

/-- Local pairs whose residual coordinate belongs to the allowed set. -/
def Data (M : A → B) (S : Set B) :=
  {z : A × B // z.2 - M z.1 ∈ S}

def split (M : A → B) (S : Set B) : A × S ≃ Data M S where
  toFun z := ⟨(z.1, (z.2 : B) + M z.1), by simp [z.2.property]⟩
  invFun z := (z.val.1, ⟨z.val.2 - M z.val.1, z.property⟩)
  left_inv z := by simp
  right_inv z := by cases z; simp

theorem cardinal (M : A → B) (S : Set B) [Fintype A] [Fintype S]
    [Fintype (Data M S)] :
    Fintype.card (Data M S) = Fintype.card A * Fintype.card S := by
  rw [← Fintype.card_congr (split M S), Fintype.card_prod]

/-- Two systems must agree on the same external contribution. -/
def coupled (M N : A → B) :
    (A × A) × B ≃ {z : (A × B) × (A × B) //
      z.1.2 - M z.1.1 = z.2.2 - N z.2.1} where
  toFun x := ⟨((x.1.1, x.2 + M x.1.1), (x.1.2, x.2 + N x.1.2)), by simp⟩
  invFun z := ((z.val.1.1, z.val.2.1), z.val.1.2 - M z.val.1.1)
  left_inv x := by simp
  right_inv z := by
    apply Subtype.ext
    simp only [sub_add_cancel]
    rw [z.property, sub_add_cancel]

theorem joint_card (M N : A → B) [Fintype A] [Fintype B]
    [Fintype {z : (A × B) × (A × B) // z.1.2 - M z.1.1 = z.2.2 - N z.2.1}] :
    Fintype.card {z : (A × B) × (A × B) // z.1.2 - M z.1.1 = z.2.2 - N z.2.1} =
      Fintype.card A * Fintype.card A * Fintype.card B := by
  rw [← Fintype.card_congr (coupled M N), Fintype.card_prod, Fintype.card_prod]

end ATG.LocalGap
