import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Ring.Basic

namespace ATG.ExchangeSpectrum

variable {I R : Type} [Fintype I] [DecidableEq I] [CommRing R]

def diagMap (a : I → R) (i j : I) : R := if i = j then a i else 0

/-- Entry (k,j) of A P_i = P_i A, where P_i has just row i of w. -/
def Tests (w A : I → I → R) : Prop :=
  ∀ i k j, A k i * w i j = if k = i then ∑ l, w i l * A l j else 0

def Compatible (w : I → I → R) (a : I → R) : Prop :=
  ∀ i j, w i j * (a i - a j) = 0

theorem classify (w A : I → I → R) (unit : ∀ i, w i i = 1) :
    Tests w A ↔ ∃ a, A = diagMap a ∧ Compatible w a := by
  have entry (a : I → R) (i j : I) :
      (∑ l, w i l * diagMap a l j) = w i j * a j := by
    simp [diagMap, mul_ite]
  constructor
  · intro h
    let a := fun i => A i i
    have eq : A = diagMap a := by
      funext k i
      by_cases e : k = i
      · subst k; simp [diagMap, a]
      · simpa [unit, e, diagMap] using h i k i
    refine ⟨a, eq, ?_⟩
    intro i j
    have v := h i i j
    rw [eq, entry] at v
    rw [mul_sub, sub_eq_zero, mul_comm (w i j) (a i)]
    simpa [diagMap] using v
  · rintro ⟨a, rfl, h⟩ i k j
    rw [entry]
    by_cases e : k = i
    · subst k
      have v := h i j
      rw [mul_sub, sub_eq_zero, mul_comm (w i j) (a i)] at v
      simpa [diagMap] using v
    · simp [diagMap, e]

/-- No nontrivial cut has a nonzero common annihilator on its crossing weights. -/
def Cut (w : I → I → R) : Prop :=
  ∀ (side : I → Prop) (x y : I), side x → ¬ side y →
    ∀ r : R, (∀ i j, ¬ (side i ↔ side j) → w i j * r = 0) → r = 0

omit [Fintype I] [DecidableEq I] in
theorem necessary (w : I → I → R)
    (rigid : ∀ a, Compatible w a → ∀ i j, a i = a j) : Cut w := by
  classical
  intro side x y hx hy r hr
  let a := fun i => if side i then r else 0
  have ha : Compatible w a := by
    intro i j
    by_cases hi : side i <;> by_cases hj : side j
    · simp [a,hi,hj]
    · simp [a,hi,hj,hr i j (by simp [hi,hj])]
    · simp [a,hi,hj,hr i j (by simp [hi,hj])]
    · simp [a,hi,hj]
  simpa [a,hx,hy] using rigid a ha x y

omit [DecidableEq I] in
theorem cutCriterion (w : I → I → R) :
    (∀ a, Compatible w a → ∀ i j, a i = a j) ↔ Cut w := by
  classical
  refine ⟨necessary w, ?_⟩
  intro h a ha x y
  let supp := fun r : R => Finset.univ.filter (fun i => r * (a i - a x) ≠ 0)
  have mem (r : R) (i : I) : i ∈ supp r ↔ r * (a i - a x) ≠ 0 := by simp [supp]
  have aux (s : Finset I) : ∀ r, supp r = s → r * (a y - a x) = 0 := by
    induction s using Finset.strongInductionOn with
    | _ s ih =>
      rintro r rfl
      by_contra hy
      have hx : x ∉ supp r := by simp [mem]
      have cross (i j : I) (hij : ¬ (i ∈ supp r ↔ j ∈ supp r)) :
          w i j * (r * (a y - a x)) = 0 := by
        rw [← mul_assoc]
        apply ih (supp (w i j * r)) _ _ rfl
        refine ⟨?_, ?_⟩
        · intro k hk
          rw [mem, mul_assoc] at hk
          exact (mem r k).mpr (fun z => hk (by rw [z, mul_zero]))
        · intro sub
          have e : w i j * r * (a i - a x) = w i j * r * (a j - a x) := by
            rw [mul_comm (w i j), mul_assoc, mul_assoc, mul_sub (w i j), mul_sub (w i j)]
            have v := ha i j
            rw [mul_sub, sub_eq_zero] at v
            rw [v]
          have back (k : I) (hk : k ∈ supp (w i j * r)) : k ∈ supp r := by
            rw [mem, mul_assoc] at hk
            exact (mem r k).mpr (fun z => hk (by rw [z, mul_zero]))
          exact hij ⟨fun hi => back j ((mem _ j).mpr (e ▸ (mem _ i).mp (sub hi))),
            fun hj => back i ((mem _ i).mpr (e.symm ▸ (mem _ j).mp (sub hj)))⟩
      exact hy (h (fun i => i ∈ supp r) y x ((mem r y).mpr hy) hx _ cross)
  exact (sub_eq_zero.mp (by simpa using aux (supp 1) 1 rfl : a y - a x = 0)).symm

#print axioms classify
#print axioms cutCriterion
end ATG.ExchangeSpectrum
