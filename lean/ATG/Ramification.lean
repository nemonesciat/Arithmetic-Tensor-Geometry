import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith

namespace ATG.Ramification

inductive Plan where
  | stop
  | two (a b : Plan)
  | three (a b c : Plan)

def count : Plan → ℕ
  | .stop => 1
  | .two a b => count a + count b
  | .three a b c => count a + count b + count c

def cap : ℕ → ℕ → ℕ
  | 0, _ => 1
  | k+1, 0 => 2 * cap k 0
  | k+1, r+1 => 2 * cap k (r+1) + cap k r

inductive Fits : ℕ → ℕ → Plan → Prop where
  | stop (k r) : Fits k r .stop
  | two {a b k r} : Fits k r a → Fits k r b → Fits (k+1) r (.two a b)
  | three {a b c k r} : Fits k (r+1) a → Fits k (r+1) b → Fits k r c →
      Fits (k+1) (r+1) (.three a b c)

theorem cap_pos (k r : ℕ) : 1 ≤ cap k r := by
  induction k generalizing r with
  | zero => simp [cap]
  | succ k ih =>
    cases r with
    | zero => simp only [cap]; have := ih 0; omega
    | succ r => simp only [cap]; have := ih r; omega

theorem capacity {k r : ℕ} {t : Plan} (h : Fits k r t) : count t ≤ cap k r := by
  induction h with
  | stop k r => exact cap_pos k r
  | @two a b k r ha hb ia ib =>
    cases r <;> simp only [cap, count] <;> omega
  | three _ _ _ ia ib ic => simp only [cap, count]; omega

theorem attainable (k r : ℕ) : ∃ t, Fits k r t ∧ count t = cap k r := by
  induction k generalizing r with
  | zero => exact ⟨.stop, .stop _ _, rfl⟩
  | succ k ih =>
    cases r with
    | zero =>
      obtain ⟨t, ht, e⟩ := ih 0
      exact ⟨.two t t, .two ht ht, by simp [cap, count, e, two_mul]⟩
    | succ r =>
      obtain ⟨t, ht, e⟩ := ih (r+1)
      obtain ⟨u, hu, f⟩ := ih r
      exact ⟨.three t t u, .three ht ht hu, by simp [cap, count, e, f, two_mul]⟩

theorem binary (k : ℕ) : cap k 0 = 2^k := by
  induction k <;> simp_all [cap, pow_succ, Nat.mul_comm]

theorem ternary (k r : ℕ) (h : k ≤ r) : cap k r = 3^k := by
  induction k generalizing r with
  | zero => simp [cap]
  | succ k ih =>
    cases r with
    | zero => omega
    | succ r =>
      rw [cap, ih (r+1) (by omega), ih r (by omega), pow_succ]
      omega

/-- Each edge contributes a nonnegative rational weight. At a node
the outgoing weights sum to at most one. The input x is a lower
bound on each leaf's path product from the current node. -/
inductive Mass : Plan → ℚ → Prop where
  | stop {x : ℚ} (hx : x ≤ 1) : Mass .stop x
  | two {a b : Plan} {x u v y z : ℚ}
      (hu : 0 ≤ u) (hv : 0 ≤ v) (h : u+v ≤ 1)
      (hy : x ≤ u*y) (hz : x ≤ v*z)
      (ha : Mass a y) (hb : Mass b z) : Mass (.two a b) x
  | three {a b c : Plan} {x u v w y z t : ℚ}
      (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w) (h : u+v+w ≤ 1)
      (hy : x ≤ u*y) (hz : x ≤ v*z) (ht : x ≤ w*t)
      (ha : Mass a y) (hb : Mass b z) (hc : Mass c t) : Mass (.three a b c) x

theorem conservation {a : Plan} {x : ℚ} (h : Mass a x) :
    (count a : ℚ) * x ≤ 1 := by
  induction h with
  | stop hx => simpa [count] using hx
  | @two a b x u v y z hu hv h hy hz _ _ ia ib =>
    have e := mul_le_mul_of_nonneg_left hy (Nat.cast_nonneg (α := ℚ) (count a))
    have f := mul_le_mul_of_nonneg_left hz (Nat.cast_nonneg (α := ℚ) (count b))
    simp only [count, Nat.cast_add]
    linarith [mul_le_mul_of_nonneg_left ia hu, mul_le_mul_of_nonneg_left ib hv]
  | @three a b c x u v w y z t hu hv hw h hy hz ht _ _ _ ia ib ic =>
    have e := mul_le_mul_of_nonneg_left hy (Nat.cast_nonneg (α := ℚ) (count a))
    have f := mul_le_mul_of_nonneg_left hz (Nat.cast_nonneg (α := ℚ) (count b))
    have g := mul_le_mul_of_nonneg_left ht (Nat.cast_nonneg (α := ℚ) (count c))
    simp only [count, Nat.cast_add]
    linarith [mul_le_mul_of_nonneg_left ia hu, mul_le_mul_of_nonneg_left ib hv,
      mul_le_mul_of_nonneg_left ic hw]

end ATG.Ramification
