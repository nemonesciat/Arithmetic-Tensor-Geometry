import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace ATG.OperationInvention
open Finset

abbrev K := ZMod 5
variable {X I : Type}

inductive Can (s : I → X → K) : (X → K) → Prop where
  | scalar (a : K) : Can s (fun _ => a)
  | input (i : I) : Can s (s i)
  | add {f g} : Can s f → Can s g → Can s (fun x => f x + g x)
  | sub {f g} : Can s f → Can s g → Can s (fun x => f x - g x)
  | mul {f g} : Can s f → Can s g → Can s (fun x => f x * g x)

variable {s : I → X → K}

theorem invariant {f} (hf : Can s f) (x y : X) (h : ∀ i, s i x = s i y) :
    f x = f y := by
  induction hf with
  | scalar => rfl
  | input i => exact h i
  | add _ _ a b => simp only [a,b]
  | sub _ _ a b => simp only [a,b]
  | mul _ _ a b => simp only [a,b]

theorem delta (a b : K) : 1 - ((a-b)*(a-b))*((a-b)*(a-b)) =
    if a=b then 1 else 0 := by
  revert a b
  decide

theorem point (i : I) (b : K) : Can s (fun x => if s i x=b then 1 else 0) := by
  have h : Can s (fun x => s i x - b) := .sub (.input i) (.scalar b)
  simp_rw [← delta]
  exact .sub (.scalar 1) (.mul (.mul h h) (.mul h h))

theorem product (t : Finset I) (u : I → K) :
    Can s (fun x => ∏ i ∈ t, if s i x=u i then (1:K) else 0) := by
  classical
  induction t using Finset.induction_on with
  | empty => simp only [prod_empty]; exact .scalar 1
  | @insert a t ha ih =>
    simp only [prod_insert ha]
    exact .mul (point a (u a)) ih

theorem lookup [Fintype I] (g : (I → K) → K) :
    Can s (fun x => g (fun i => s i x)) := by
  classical
  have aux (t : Finset (I → K)) :
      Can s (fun x => ∑ u ∈ t, g u * ∏ i, if s i x=u i then (1:K) else 0) := by
    induction t using Finset.induction_on with
    | empty => simp only [sum_empty]; exact .scalar 0
    | @insert a t ha ih =>
      simp only [sum_insert ha]
      exact .add (.mul (.scalar _) (product univ a)) ih
  have heq : (fun x => ∑ u : I → K, g u * ∏ i, if s i x=u i then (1:K) else 0)
      = (fun x => g (fun i => s i x)) := by
    funext x
    rw [Finset.sum_eq_single (fun i => s i x)]
    · simp
    · intro b _ hb
      obtain ⟨i,hi⟩ := Function.ne_iff.mp hb
      have h0 : (∏ j, if s j x=b j then (1:K) else 0) = 0 :=
        Finset.prod_eq_zero (mem_univ i) (if_neg (Ne.symm hi))
      exact mul_eq_zero_of_right _ h0
    · simp
  exact heq ▸ aux univ

theorem complete [Fintype I] (f : X → K) :
    Can s f ↔ ∀ x y, (∀ i, s i x = s i y) → f x = f y := by
  classical
  refine ⟨fun hf => invariant hf, fun h => ?_⟩
  let g (u : I → K) : K :=
    if hu : ∃ x, ∀ i, s i x = u i then f hu.choose else 0
  have heq : (fun x => g (fun i => s i x)) = f := by
    funext x
    have hx : ∃ y, ∀ i, s i y = s i x := ⟨x, fun _ => rfl⟩
    simp only [g, dif_pos hx]
    exact h _ _ hx.choose_spec
  exact heq ▸ lookup (s:=s) g

theorem payback (n startup old new : ℕ) (h : new ≤ old) :
    startup + n*new ≤ n*old ↔ startup ≤ n*(old-new) := by
  rw [Nat.mul_sub]
  have := Nat.mul_le_mul_left n h
  omega

#print axioms complete
#print axioms payback
end ATG.OperationInvention
