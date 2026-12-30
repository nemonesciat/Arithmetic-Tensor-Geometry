import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Group.Pi.Basic

namespace ATG.EditPrice

variable {X B I H : Type} [AddCommGroup X] [AddCommGroup B]
  [Fintype I] [DecidableEq I] [AddCommGroup H]

-- H is the attainable difference alphabet at each edit.
theorem realize (base : X →+ B) (δ : X →+ (I → H))
    (reset : B → X) (hb : ∀ b, base (reset b) = b) (hd : ∀ b, δ (reset b) = 0)
    (localize : I → H → X)
    (iso : ∀ i h j, δ (localize i h) j = if i = j then h else 0) :
    ∀ v : I → H, ∃ x, base x = 0 ∧ δ x = v := by
  intro v
  let y := ∑ i, localize i (v i)
  refine ⟨y - reset (base y), by rw [map_sub, hb, sub_self], ?_⟩
  rw [map_sub, hd, sub_zero]
  unfold y
  rw [map_sum]
  funext j
  simp [Finset.sum_apply, iso]

-- A rotation witness may disturb swaps. Remove the disturbance in one pass.
theorem triangular {S R : Type} [AddCommGroup S] [AddCommGroup R]
    (base : X →+ B) (swap : X →+ S) (rot : X →+ R)
    (first : ∀ s, ∃ x, base x = 0 ∧ swap x = s ∧ rot x = 0)
    (second : ∀ r, ∃ y, base y = 0 ∧ rot y = r) :
    ∀ s r, ∃ z, base z = 0 ∧ swap z = s ∧ rot z = r := by
  intro s r
  obtain ⟨y, by0, ry⟩ := second r
  obtain ⟨x, bx, sx, rx⟩ := first (s - swap y)
  exact ⟨x+y, by rw [map_add,bx,by0,zero_add], by rw [map_add,sx,sub_add_cancel],
    by rw [map_add,rx,ry,zero_add]⟩

omit [AddCommGroup X] [AddCommGroup H] in
theorem price {M : Type} [Fintype M] [Fintype H]
    (base : X → B) (δ : X → (I → H))
    (full : ∀ v : I → H, ∃ x, base x = 0 ∧ δ x = v)
    (msg : X → M) (read : B → M → I → H)
    (ok : ∀ x, read (base x) (msg x) = δ x) :
    Fintype.card (I → H) ≤ Fintype.card M := by
  apply Fintype.card_le_of_surjective (read 0)
  intro v
  obtain ⟨x, hx, hv⟩ := full v
  exact ⟨msg x, by rw [← hx, ok, hv]⟩

omit [AddCommGroup X] [AddCommGroup B] [Fintype I] [DecidableEq I] [AddCommGroup H] in
theorem attain (base : X → B) (δ : X → (I → H)) :
    ∃ (msg : X → I → H) (read : B → (I → H) → I → H),
      ∀ x, read (base x) (msg x) = δ x :=
  ⟨δ, fun _ v => v, fun _ => rfl⟩

#print axioms realize
#print axioms triangular
#print axioms price
#print axioms attain
end ATG.EditPrice
