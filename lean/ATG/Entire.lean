import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Logic.Function.Iterate

namespace ATG.Entire
variable {ι : Type} [Fintype ι] [DecidableEq ι]
abbrev Config (ι : Type) := Finset ι × Bool

def code (a : ι) : Config ι := ({a},false)
def clean (x : Config ι) := ∃ a, x = code a

-- Counts compare with n times the flag. These are integer halfspaces.
def next (f : ι → ι) (d : ι) (x : Config ι) : Config ι :=
  let gate := if x.2 then Fintype.card ι else 0
  (Finset.univ.filter (fun j =>
    if j = d then (x.1.filter fun i => f i ≠ d).card ≤ gate
    else gate < (x.1.filter fun i => f i = j).card),
    decide (gate + 1 < x.1.card))

theorem valid (f : ι → ι) (d a : ι) :
    next f d (code a) = code (f a) := by
  apply Prod.ext
  · ext j
    by_cases h : j = d
    · subst j
      by_cases e : d = f a <;> simp [next, code, Finset.filter_singleton, e, eq_comm]
    · by_cases e : j = f a <;> simp [next, code, Finset.filter_singleton, e, Ne.symm h, eq_comm]
      intro he
      simp [he]
  · simp [next, code]

theorem reset (f : ι → ι) (d : ι) (s : Finset ι) :
    next f d (s,true) = code d := by
  apply Prod.ext
  · ext j
    by_cases h : j = d
    · simp [next, code, h, Finset.card_le_univ]
    · simp [next, code, h, not_lt.mpr (Finset.card_le_univ (s.filter fun i => f i = j))]
  · have b := Finset.card_le_univ s
    simp [next, code]
    omega

theorem absorb (f : ι → ι) (d : ι) (x : Config ι) :
    clean (next f d (next f d x)) := by
  rcases x with ⟨s,flag⟩
  cases flag with
  | true => exact ⟨f d, by rw [reset,valid]⟩
  | false =>
    by_cases e : s.card = 0
    · have z : next f d (s,false) = code d := by
        rw [Finset.card_eq_zero.mp e]
        simp [next, code]
        ext i
        simp
      exact ⟨f d, by rw [z,valid]⟩
    by_cases h : s.card = 1
    · obtain ⟨a,ha⟩ := Finset.card_eq_one.mp h
      subst s
      change clean (next f d (next f d (code a)))
      exact ⟨f (f a), by rw [valid,valid]⟩
    · have b : 1 < s.card := by omega
      have marked : (next f d (s,false)).2 = true := by simp [next,b]
      have pair : next f d (s,false) = ((next f d (s,false)).1,true) :=
        Prod.ext rfl marked
      exact ⟨d, by rw [pair,reset]⟩

theorem noExtra (f : ι → ι) (d : ι) (x : Config ι) (k : ℕ) (hk : 0 < k)
    (period : (next f d)^[k] x = x) : clean x := by
  have twice : (next f d)^[k+k] x = x := by rw [Function.iterate_add_apply, period, period]
  obtain ⟨m,hm⟩ : ∃ m, k+k = 2+m := ⟨k+k-2, by omega⟩
  rw [hm, Function.iterate_add_apply] at twice
  exact twice ▸ (show clean ((next f d)^[2] ((next f d)^[m] x)) from absorb f d _)

end ATG.Entire
#print axioms ATG.Entire.valid
#print axioms ATG.Entire.noExtra
