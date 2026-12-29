import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace ATG.ReciprocityPrice

variable {X Q P Y Z : Type}

/-- Hidden input X. A read of q costs price q. Postprocessing is free. -/
structure Menu (X Q : Type) where
  read : Q → X → Bool
  price : Q → ℕ

/-- The index is a worst-case upper bound. Branches may spend different amounts. -/
inductive Can (A : Menu X Q) (f : X → Y) : (X → Prop) → ℕ → Prop
| leaf {S n} (y : Y) (h : ∀ x, S x → f x = y) : Can A f S n
| ask {S n m} (q : Q) (h : A.price q + m ≤ n)
    (next : ∀ b, Can A f (fun x => S x ∧ A.read q x = b) m) : Can A f S n

variable {A : Menu X Q} {B : Menu X P} {f : X → Y} {S : X → Prop} {n m : ℕ}

theorem restrictCost (h : Can A f S n) {T : X → Prop} (sub : ∀ x, T x → S x)
    (le : n ≤ m) : Can A f T m := by
  induction h generalizing T m with
  | leaf y h => exact .leaf y (fun x hx => h x (sub x hx))
  | ask q bound _ ih =>
    exact .ask q (bound.trans le) (fun b => ih b (fun x hx => ⟨sub x hx.1, hx.2⟩) le_rfl)

/-- Graft a continuation on each possible output of the first tree. -/
theorem graft (h : Can A f S n) {g : X → Z}
    (next : ∀ y, Can A g (fun x => S x ∧ f x = y) m) :
    Can A g S (n+m) := by
  induction h with
  | leaf y h =>
    exact restrictCost (next y) (fun x hx => ⟨hx,h x hx⟩) (by omega)
  | ask q bound _ ih =>
    refine .ask q (by rw [← Nat.add_assoc]; exact Nat.add_le_add_right bound m) ?_
    intro b
    exact ih b (fun y => restrictCost (next y)
      (fun x hx => ⟨hx.1.1,hx.2⟩) le_rfl)

def Sim (A : Menu X Q) (B : Menu X P) (k : ℕ) : Prop :=
  ∀ q, Can B (A.read q) (fun _ => True) (k * A.price q)

theorem compile {k : ℕ} (sim : Sim A B k) (h : Can A f S n) :
    Can B f S (k*n) := by
  induction h with
  | leaf y h => exact .leaf y h
  | @ask U _ _ q bound _ ih =>
    have test := restrictCost (sim q) (T := U) (fun _ _ => trivial) le_rfl
    exact restrictCost (graft test ih) (fun _ h => h)
      (by rw [← Nat.mul_add]; exact Nat.mul_le_mul_left k bound)

theorem direct (A : Menu X Q) (q : Q) :
    Can A (A.read q) (fun _ => True) (A.price q) := by
  exact .ask (m := 0) q (by omega) (fun b => .leaf b (fun _ h => h.2))

theorem universal (A : Menu X Q) (B : Menu X P) (k : ℕ) :
    Sim A B k ↔ ∀ (g : X → Bool) (b : ℕ),
      Can A g (fun _ => True) b → Can B g (fun _ => True) (k*b) := by
  exact ⟨fun h _ _ t => compile h t, fun h q => h _ _ (direct A q)⟩

theorem invariant (ab : Sim A B 1) (ba : Sim B A 1) :
    Can A f S n ↔ Can B f S n := by
  constructor
  · intro h; simpa using compile ab h
  · intro h; simpa using compile ba h

/-- Each specified probe has its own rival indistinguishable by every other probe. -/
theorem forced [DecidableEq Q] (h : Can A f S n) (x : X) (hx : S x)
    (need : Finset Q)
    (rival : ∀ q ∈ need, ∃ y, S y ∧ f x ≠ f y ∧
      ∀ r, r ≠ q → A.read r x = A.read r y) :
    ∑ q ∈ need, A.price q ≤ n := by
  induction h generalizing need with
  | leaf y h =>
    have e : need = ∅ := by
      apply Finset.eq_empty_of_forall_notMem
      intro q hq
      obtain ⟨z,hz,ne,_⟩ := rival q hq
      exact ne ((h x hx).trans (h z hz).symm)
    simp [e]
  | ask q bound _ ih =>
    have rest := ih (A.read q x) ⟨hx,rfl⟩ (need.erase q) (by
      intro p hp
      obtain ⟨ne,mem⟩ := Finset.mem_erase.mp hp
      obtain ⟨y,hy,diff,eq⟩ := rival p mem
      exact ⟨y,⟨hy,(eq q (Ne.symm ne)).symm⟩,diff,eq⟩)
    by_cases hq : q ∈ need
    · rw [← Finset.add_sum_erase need A.price hq]
      exact (Nat.add_le_add_left rest _).trans bound
    · rw [Finset.erase_eq_of_notMem hq] at rest
      exact rest.trans ((Nat.le_add_left _ _).trans bound)

#print axioms forced
#print axioms graft
#print axioms universal
#print axioms invariant
end ATG.ReciprocityPrice
