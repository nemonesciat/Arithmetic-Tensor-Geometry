import ATG.GroupSurvey

namespace ATG.WordProfiles

/-- Words without constants, with product and formal inverse. -/
inductive Word (I : Type) where
  | var (i : I)
  | one
  | mul (x y : Word I)
  | inv (x : Word I)

variable {I G H : Type} [Group G] [Group H]

def eval (x : I → G) : Word I → G
  | .var i => x i
  | .one => 1
  | .mul u v => eval x u * eval x v
  | .inv u => (eval x u)⁻¹

/-- A change of central coordinates may depend on the tuple.
    Multiplicativity is required only inside its local carrier. -/
theorem local_word (x : I → G) (f : G ≃ H) (s : G → Prop)
    (hx : ∀ i, s (x i)) (ho : s 1) (hm : ∀ a b, s a → s b → s (a*b))
    (hi : ∀ a, s a → s a⁻¹) (fo : f 1 = 1)
    (fm : ∀ a b, s a → s b → f (a*b) = f a * f b)
    (w : Word I) : s (eval x w) ∧ f (eval x w) = eval (f ∘ x) w := by
  induction w with
  | var i => exact ⟨hx i, rfl⟩
  | one => exact ⟨ho, fo⟩
  | mul u v hu hv =>
    refine ⟨hm _ _ hu.1 hv.1, ?_⟩
    rw [eval, eval, fm _ _ hu.1 hv.1, hu.2, hv.2]
  | inv u hu =>
    refine ⟨hi _ hu.1, ?_⟩
    rw [eval, eval, ← hu.2]
    apply mul_left_cancel (a := f (eval x u))
    rw [← fm _ _ hu.1 (hi _ hu.1), mul_inv_cancel, fo, mul_inv_cancel]

/-- Reindexing all tuples by a type-preserving bijection preserves
    counts for every predicate on the complete identity profile. -/
theorem histogram [Fintype I] [Fintype G] [Fintype H] [DecidableEq I]
    (e : (I → G) ≃ (I → H))
    (h : ∀ x w, eval x w = 1 ↔ eval (e x) w = 1)
    (P : (Word I → Prop) → Prop)
    [DecidablePred fun x : I → G => P (fun w => eval x w = 1)]
    [DecidablePred fun y : I → H => P (fun w => eval y w = 1)] :
    Fintype.card {x : I → G // P (fun w => eval x w = 1)} =
    Fintype.card {y : I → H // P (fun w => eval y w = 1)} := by
  apply Fintype.card_congr
  apply Equiv.subtypeEquiv e
  intro x
  have he : (fun w => eval x w = 1) = (fun w => eval (e x) w = 1) :=
    funext fun w => propext (h x w)
  rw [he]

#print axioms local_word
#print axioms histogram
end ATG.WordProfiles
