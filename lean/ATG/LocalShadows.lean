import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators

namespace ATG.LocalShadows

variable {I : Type} [Fintype I]
abbrev State (I : Type) := ℤ × (I → ℤ)
def cone (x : State I) : Prop := 0 < x.1 ∧ ∀ i, 0 < x.2 i ∧ x.2 i < x.1
def twist (s : I → Bool) (x : State I) : State I :=
  (x.1, fun i => if s i then x.2 i else -x.2 i)
def mix (x : State I) : State I :=
  let t := fun i => x.1 + x.2 i
  (x.1 + ∑ i, t i, t)
def unmix (y : State I) : State I :=
  let a := y.1 - ∑ i, y.2 i
  (a, fun i => y.2 i - a)

theorem inverse (x : State I) : unmix (mix x) = x := by
  simp [unmix, mix]

theorem stable (s : I → Bool) (x : State I) (h : cone x) :
    cone (mix (twist s x)) := by
  let t := fun i => x.1 + (if s i then x.2 i else -x.2 i)
  have pos : ∀ i, 0 < t i := by
    intro i
    have := h.2 i
    unfold t
    split <;> omega
  have sum : 0 ≤ ∑ i, t i := Finset.sum_nonneg (fun i _ => (pos i).le)
  have a := h.1
  change 0 < x.1 + ∑ i, t i ∧ ∀ i, 0 < t i ∧ t i < x.1 + ∑ j, t j
  refine ⟨by omega, fun i => ⟨pos i, ?_⟩⟩
  have le : t i ≤ ∑ j, t j :=
    Finset.single_le_sum (f := t) (fun j _ => (pos j).le) (Finset.mem_univ i)
  omega

theorem peel {x y : State I} (hx : cone x) (hy : cone y) {s t : I → Bool}
    (eq : mix (twist s x) = mix (twist t y)) : s = t ∧ x = y := by
  have e := congrArg unmix eq
  rw [inverse, inverse] at e
  have pts (i : I) := congrFun (congrArg Prod.snd e) i
  have signs : s = t := by
    funext i
    have a := (hx.2 i).1
    have b := (hy.2 i).1
    have z := pts i
    cases hs : s i <;> cases ht : t i <;> simp [twist,hs,ht] at z ⊢ <;> omega
  subst t
  have eqhead := congrArg Prod.fst e
  refine ⟨rfl, Prod.ext eqhead ?_⟩
  funext i
  have z := pts i
  cases hs : s i <;> simpa [twist,hs] using z

/-- The most recent interface comes first. The initial column is M e₁. -/
def column : List (I → Bool) → State I
  | [] => mix (1, fun _ => 0)
  | s :: w => mix (twist s (column w))

theorem positive (w : List (I → Bool)) : cone (column w) := by
  induction w with
  | nil =>
    simp [column, mix, cone]
    refine ⟨by omega, ?_⟩
    intro i
    letI : Nonempty I := ⟨i⟩
    exact Fintype.card_pos
  | cons s w ih => exact stable s _ ih

theorem recover {u v : List (I → Bool)} (len : u.length = v.length)
    (eq : column u = column v) : u = v := by
  induction u generalizing v with
  | nil => cases v <;> simp_all
  | cons s u ih =>
    cases v with
    | nil => simp at len
    | cons t v =>
      obtain ⟨rfl,h⟩ := peel (positive u) (positive v) (s := s) (t := t) eq
      rw [ih (by simpa using len : u.length = v.length) h]

theorem interference (a b c d : ℤ) :
    (a*d+b*c)^2 - (a*d-b*c)^2 = 4*a*b*c*d := by ring

theorem squareRecover {u v : List (I → Bool)} (len : u.length = v.length)
    (a : (column u).1 ^ 2 = (column v).1 ^ 2)
    (b : ∀ i, ((column u).2 i) ^ 2 = ((column v).2 i) ^ 2) : u = v := by
  apply recover len
  have eqpos (x y : ℤ) (hx : 0 < x) (hy : 0 < y) (h : x^2 = y^2) : x = y := by
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp h with e | e <;> omega
  exact Prod.ext (eqpos _ _ (positive u).1 (positive v).1 a)
    (funext fun i => eqpos _ _ ((positive u).2 i).1 ((positive v).2 i).1 (b i))

/-- Any fixed-length binary report with exact decoder needs at least
    one bit per independent interface coordinate. -/
theorem reportBound (n d b : ℕ)
    (send : (Fin d → Fin n → Bool) → Fin b → Bool)
    (dist : Function.Injective send) : d*n ≤ b := by
  have h := Fintype.card_le_of_injective send dist
  simp only [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at h
  rw [← pow_mul, Nat.mul_comm] at h
  exact (pow_le_pow_iff_right₀ (by decide : (1:ℕ) < 2)).mp h

/-- Discrete charge and first moment for a list of signed bar endpoints. -/
theorem barMoment (bars : List (ℤ × ℤ)) :
    ((bars.map (fun p => p.1 - p.2)).sum) =
      -((bars.map (fun p => p.2 - p.1)).sum) := by
  induction bars with
  | nil => simp
  | cons p l ih => simp only [List.map_cons, List.sum_cons]; omega

#print axioms reportBound
#print axioms recover
#print axioms squareRecover
#print axioms interference
end ATG.LocalShadows
