import Std

namespace ATG.ThinkingCost

def Solves {P X Y : Type} (aff : P → Prop) (beh : P → X → Y → Prop)
    (goal : X → Y → Prop) : Prop :=
  ∃ p, aff p ∧ ∀ x y, beh p x y → goal x y

theorem dominates {P Q X Y : Type} (a : P → Prop) (b : Q → Prop)
    (f : P → X → Y → Prop) (g : Q → X → Y → Prop) :
    (∀ target, Solves a f target → Solves b g target) ↔
    (∀ p, a p → ∃ q, b q ∧ ∀ x y, g q x y → f p x y) := by
  constructor
  · intro h p hp
    exact h (f p) ⟨p, hp, fun _ _ e => e⟩
  · rintro h target ⟨p, hp, ok⟩
    obtain ⟨q, hq, sub⟩ := h p hp
    exact ⟨q, hq, fun x y e => ok x y (sub x y e)⟩

/-- All possible source values reside in initial registers. -/
inductive Plan (R : Type) where
  | done (out : List Nat)
  | gate (dst i j : Nat) (f : R → R → R) (rest : Plan R)
  | test (i : Nat) (next : R → Plan R)

variable {R : Type}
abbrev File (R : Type) := Nat → R
def upd (x : File R) (d : Nat) (v : R) : File R := fun k => if k = d then v else x k

def run : Plan R → File R → List R
  | .done l, x => l.map x
  | .gate d i j f t, x => run t (upd x d (f (x i) (x j)))
  | .test i next, x => run (next (x i)) x

def work : Plan R → File R → Nat
  | .done _, _ => 0
  | .gate d i j f t, x => work t (upd x d (f (x i) (x j))) + 1
  | .test i next, x => work (next (x i)) x + 1

private theorem shorter (l : List Nat) (d : Nat) (h : d ∈ l) :
    (l.filter (· != d)).length < l.length := by
  induction l with
  | nil => simp at h
  | cons a l ih =>
    by_cases e : a = d
    · subst a
      simpa using Nat.lt_succ_of_le (List.length_filter_le (fun k => k != d) l)
    · have s := ih (by simpa [Ne.symm e] using h)
      simpa [e] using s

/-- Fix at most one source per returned wire and per charged instruction. -/
theorem certificate (t : Plan R) (x : File R) :
    ∃ l : List Nat, l.length ≤ (run t x).length + work t x ∧
      ∀ y : File R, (∀ i ∈ l, x i = y i) → run t x = run t y := by
  induction t generalizing x with
  | done out =>
    refine ⟨out, by simp [run, work], fun y h => ?_⟩
    exact List.map_congr_left h
  | test i next ih =>
    obtain ⟨l, b, ok⟩ := ih (x i) x
    refine ⟨i :: l, by simp only [run, work, List.length_cons]; omega, fun y h => ?_⟩
    simp only [run, ← h i (by simp)]
    exact ok y (fun j hj => h j (by simp [hj]))
  | gate d i j f t ih =>
    obtain ⟨l, b, ok⟩ := ih (upd x d (f (x i) (x j)))
    by_cases hd : d ∈ l
    · have s := shorter l d hd
      refine ⟨i :: j :: l.filter (· != d), by simp only [run, work, List.length_cons]; omega,
        fun y h => ?_⟩
      apply ok
      intro k hk
      by_cases e : k = d
      · simp [upd, e, h i (by simp), h j (by simp)]
      · simpa [upd, e] using h k (by simp [hk, e])
    · refine ⟨l, by simp only [run, work]; omega, fun y h => ?_⟩
      apply ok
      intro k hk
      have e : k ≠ d := fun eq => hd (eq ▸ hk)
      simpa [upd, e] using h k hk

end ATG.ThinkingCost
