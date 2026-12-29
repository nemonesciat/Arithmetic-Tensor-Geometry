import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! Paper CII. Integer character oracles for the two finite candidates. -/
namespace ATG.TensorTariff

def order (k : ℤ) := (2*k+1)^2
def large (k : ℤ) := order k - 2*k
def separates (k w : ℤ) : Prop := order k ∣ w ∧ ¬ (order k)^2 ∣ w

private theorem smallMultiple {N z : ℤ} (h : N ∣ z) (l : -N < z) (u : z < N) :
    z = 0 := by
  obtain ⟨q,rfl⟩ := h
  have hn : 0 < N := by omega
  rcases lt_trichotomy q 0 with a|a|a
  · have := mul_le_mul_of_nonneg_left (show q ≤ -1 by omega) hn.le
    nlinarith
  · simp [a]
  · have := mul_le_mul_of_nonneg_left (show 1 ≤ q by omega) hn.le
    nlinarith

theorem witness (k : ℤ) (hk : 2 ≤ k) : separates k (2*k+large k) := by
  have eq : 2*k+large k = order k := by unfold large; ring
  rw [eq]
  have hn : 1 < order k := by unfold order; nlinarith
  refine ⟨dvd_refl _, fun h => ?_⟩
  have := smallMultiple h (by nlinarith) (by nlinarith)
  omega

/-- The contribution s of all small slots is bounded by twice their
number. a is the signed number of large slots. -/
theorem obstruction (k s a : ℤ) (hk : 2 ≤ k)
    (budget : |s| + 2*|a| ≤ 2*k) : ¬ separates k (s + a*large k) := by
  rintro ⟨div,miss⟩
  have ha := le_abs_self a
  have hb := neg_le_abs a
  have hs := le_abs_self s
  have ht := neg_le_abs s
  have au : a ≤ k := by omega
  have al : -k ≤ a := by omega
  have su : s ≤ 2*k := by omega
  have sl : -2*k ≤ s := by omega
  have eq : s + a*large k = (s - a*(2*k)) + order k*a := by unfold large; ring
  rw [eq] at div
  have dv : order k ∣ s - a*(2*k) := by
    obtain ⟨j,h⟩ := div
    exact ⟨j-a, by rw [mul_sub]; linarith⟩
  have e : s - a*(2*k) = 0 := by
    apply smallMultiple dv
    · unfold order
      nlinarith [mul_le_mul_of_nonneg_right au (show 0 ≤ k by omega)]
    · unfold order
      nlinarith [mul_le_mul_of_nonneg_right al (show 0 ≤ k by omega)]
  have az : a = 0 := by
    rcases lt_trichotomy a 0 with h|h|h
    · have s' : s ≤ -2*k := by
        nlinarith [mul_le_mul_of_nonneg_right (show a ≤ -1 by omega) (show 0 ≤ k by omega)]
      omega
    · exact h
    · have s' : 2*k ≤ s := by
        nlinarith [mul_le_mul_of_nonneg_right (show 1 ≤ a by omega) (show 0 ≤ k by omega)]
      omega
  subst a
  simp at e
  exact miss (by simp [e])

theorem slow (k : ℤ) (hk : 2 ≤ k) (b : ℤ) :
    (∃ x y a : ℤ, |x| + |y| + |a| ≤ b ∧ separates k (x+2*y+a*large k)) ↔ k+1 ≤ b := by
  constructor
  · rintro ⟨x,y,a,cost,sep⟩
    by_contra h
    have hx := abs_le.mp (le_refl |x|)
    have hy := abs_le.mp (le_refl |y|)
    apply obstruction k (x+2*y) a hk _ sep
    rw [← le_sub_iff_add_le, abs_le]
    constructor <;> omega
  · intro h
    refine ⟨0,k,1,by rw [abs_of_pos (show 0 < k by omega)]; norm_num; omega, ?_⟩
    simpa using witness k hk

theorem fast (k : ℤ) (hk : 2 ≤ k) (b : ℤ) :
    (∃ x y a : ℤ, |x| + |y| + |a| ≤ b ∧ separates k (x+2*k*y+a*large k)) ↔ 2 ≤ b := by
  constructor
  · rintro ⟨x,y,a,cost,sep⟩
    by_contra h
    have hx := abs_le.mp (le_refl |x|)
    have hy := abs_le.mp (le_refl |y|)
    have ha := abs_le.mp (le_refl |a|)
    have alt : y = 0 ∨ (x = 0 ∧ a = 0 ∧ (y = 1 ∨ y = -1)) := by omega
    apply obstruction k (x+2*k*y) a hk _ sep
    rcases alt with e|⟨rfl,rfl,e|e⟩
    · rw [e,mul_zero,add_zero]
      omega
    · rw [e, mul_one, zero_add, abs_of_nonneg (show 0 ≤ 2*k by omega), abs_zero]
      omega
    · rw [e, mul_neg_one, zero_add, abs_neg, abs_of_nonneg (show 0 ≤ 2*k by omega), abs_zero]
      omega
  · intro h
    refine ⟨0,1,1,by norm_num; omega, ?_⟩
    simpa using witness k hk

theorem rate (k : ℕ) : k^5 ≤ 4^(k+1) := by
  induction k with
  | zero => decide
  | succ k ih =>
    by_cases h : k < 4
    · have alt : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 := by omega
      rcases alt with rfl|rfl|rfl|rfl <;> decide
    have le := Nat.pow_le_pow_left (show 4*(k+1) ≤ 5*k by omega) 5
    rw [mul_pow,mul_pow] at le
    rw [pow_succ 4 (k+1)]
    omega

/-- The jet test, once the vanishing index of e is known. -/
theorem jet {R : Type} [CommRing R] (e : R) (p a r : ℕ) [ExpChar R p]
    (nil : ∀ j : ℕ, e^j = 0 ↔ r ≤ j) :
    (1+e)^(p^a) = 1 ↔ r ≤ p^a := by
  rw [add_pow_expChar_pow, one_pow, ← nil]
  simp

private theorem posList (xs : List ℕ) (h : ∀ x ∈ xs, 0 < x) : 0 < xs.prod := by
  induction xs with
  | nil => simp
  | cons y ys ih =>
    rw [List.prod_cons]
    exact Nat.mul_pos (h y (by simp)) (ih (fun z hz => h z (by simp [hz])))

theorem divisorLength (xs : List ℕ) (pos : ∀ x ∈ xs, 0 < x) :
    Real.log (xs.prod : ℝ) = (xs.map (fun x => Real.log x)).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx : 0 < x := pos x (by simp)
    have hxs : ∀ y ∈ xs, 0 < y := fun y hy => pos y (by simp [hy])
    have hprod : 0 < xs.prod := posList xs hxs
    rw [List.prod_cons, Nat.cast_mul, Real.log_mul (by positivity) (by positivity), ih hxs]
    simp

theorem totalRate (ks : List ℕ) :
    ks.prod^5 ≤ 4^((ks.map (fun k => k+1)).sum) := by
  induction ks with
  | nil => simp
  | cons k ks ih =>
    rw [List.prod_cons, mul_pow, List.map_cons, List.sum_cons, pow_add]
    exact Nat.mul_le_mul (rate k) ih

#print axioms jet
#print axioms divisorLength
#print axioms totalRate
#print axioms rate
#print axioms obstruction
#print axioms slow
#print axioms fast
end ATG.TensorTariff
