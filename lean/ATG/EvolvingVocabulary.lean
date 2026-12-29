import Mathlib.Data.ZMod.Basic

namespace ATG.EvolvingVocabulary

variable {X I K : Type}

/-- The observer compares the outputs of two pointwise contexts on each probe. -/
def Separates (P : I → X → K) : Prop :=
  ∀ a b : X → K → K, (∀ i x, a x (P i x) = b x (P i x)) → a = b

theorem separates_iff [Nontrivial K] (P : I → X → K) :
    Separates P ↔ ∀ x, Function.Surjective (fun i => P i x) := by
  classical
  constructor
  · intro h x z
    by_contra miss
    obtain ⟨u, v, huv⟩ := exists_pair_ne K
    let a : X → K → K := fun y w => if y = x ∧ w = z then u else v
    have eq : a = fun _ _ => v := by
      apply h
      intro i y
      have no : ¬ (y = x ∧ P i y = z) := by
        rintro ⟨rfl, hi⟩
        exact miss ⟨i, hi⟩
      simp [a, no]
    exact huv (by simpa [a] using congrFun (congrFun eq x) z)
  · intro sur a b hag
    funext x z
    obtain ⟨i, hi⟩ := sur x z
    change P i x = z at hi
    rw [← hi]
    exact hag i x

theorem constants : Separates (fun (z : K) (_ : X) => z) := by
  intro a b h
  funext x z
  exact h z x

theorem minimum [Nonempty X] [Fintype I] [Fintype K] [Nontrivial K]
    (P : I → X → K) (h : Separates P) :
    Fintype.card K ≤ Fintype.card I := by
  obtain ⟨x⟩ := ‹Nonempty X›
  exact Fintype.card_le_of_surjective _ ((separates_iff P).mp h x)

theorem five (P : I → ZMod 5 × ZMod 5 → ZMod 5) [Fintype I] (h : Separates P) :
    5 ≤ Fintype.card I := by
  letI : Nontrivial (ZMod 5) := ⟨⟨0, 1, by decide⟩⟩
  simpa only [ZMod.card] using minimum P h

/-- S,A,M,SS,SA,SM,AS,AA,AM,MS,MA,MM with constant input 2. -/
def responses (x y : Nat) : List Nat :=
  let s := fun z : Nat => z * z
  let a := fun z : Nat => z + x
  let m := fun z : Nat => z * y
  [s 2, a 2, m 2, s (s 2), a (s 2), m (s 2),
   s (a 2), a (a 2), m (a 2), s (m 2), a (m 2), m (m 2)].map (· % 5)

theorem two_cells :
    let keys := (responses 1 2).zip (responses 3 1)
    keys.length = 12 ∧ keys.Nodup := by decide

#print axioms two_cells
#print axioms separates_iff
#print axioms constants
#print axioms five
end ATG.EvolvingVocabulary
