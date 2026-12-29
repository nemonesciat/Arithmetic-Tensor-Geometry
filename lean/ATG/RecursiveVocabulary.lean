import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring

namespace ATG.RecursiveVocabulary

variable {A M : Type} [Monoid M]

/-- A stored expansion has a binary derivation of depth at most d. -/
inductive Fits (A : Type) : Nat → List A → Prop
  | atom (a : A) : Fits A 0 [a]
  | keep {d w} : Fits A d w → Fits A (d+1) w
  | join {d u v} : Fits A d u → Fits A d v → Fits A (d+1) (u ++ v)

theorem span {d : Nat} {w : List A} (h : Fits A d w) :
    w.length ≤ 2^d := by
  induction h with
  | atom => simp
  | keep h ih => rw [pow_succ]; omega
  | join h g ih ig => rw [List.length_append, pow_succ]; omega

theorem budget (d : Nat) (ws : List (List A)) (h : ∀ w ∈ ws, Fits A d w) :
    ws.flatten.length ≤ ws.length * 2^d := by
  induction ws with
  | nil => simp
  | cons a l ih =>
    have ha := span (h a (by simp))
    have hl := ih (fun w hw => h w (by simp [hw]))
    rw [List.flatten_cons, List.length_append, List.length_cons, Nat.add_mul, one_mul]
    omega

theorem attained (a : A) (d : Nat) :
    ∃ w, Fits A d w ∧ w.length = 2^d := by
  induction d with
  | zero => exact ⟨[a], .atom a, by simp⟩
  | succ d ih =>
    obtain ⟨w, hw, he⟩ := ih
    exact ⟨w ++ w, .join hw hw, by rw [List.length_append, he, pow_succ]; omega⟩

theorem replay (f : A → M) (ws : List (List A)) :
    (ws.map (fun w => (w.map f).prod)).prod = (ws.flatten.map f).prod := by
  induction ws with
  | nil => simp
  | cons w ws ih => simp only [List.map_cons, List.prod_cons, List.flatten_cons,
      List.map_append, List.prod_append, ih]

/-- Any suffix potential obeying the one-token inequalities bounds every parse. -/
theorem lower (legal : List A → Prop) (p : List A → Nat) (base : p [] = 0)
    (step : ∀ u v, legal u → p (u ++ v) ≤ 1 + p v)
    (ws : List (List A)) (h : ∀ w ∈ ws, legal w) :
    p ws.flatten ≤ ws.length := by
  induction ws with
  | nil => simp [base]
  | cons w ws ih =>
    have h1 := step w ws.flatten (h w (by simp))
    have h2 := ih (fun u hu => h u (by simp [hu]))
    rw [List.flatten_cons, List.length_cons]
    omega

#print axioms budget
#print axioms attained
#print axioms replay
#print axioms lower
end ATG.RecursiveVocabulary
