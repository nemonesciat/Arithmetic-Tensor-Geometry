import ATG.Coupling

namespace ATG.Emergence

/-- Scale and prefix of a dyadic address. -/
def digit (i : ℤ) (s : ℤ × ℤ) : ℤ × ℤ :=
  (2*s.1 + i, 2*s.2)

theorem wordPair (a b i j : ℤ) :
    digit j (digit i (a,b)) = (4*a+2*i+j, 4*b) := by
  simp only [digit]
  apply Prod.ext <;> dsimp <;> ring

theorem intervalStep (a b t : ℝ) (lo : a ≤ t*b) (hi : t*b < a+1) :
    let i : ℝ := if 2*a+1 ≤ t*(2*b) then 1 else 0
    2*a+i ≤ t*(2*b) ∧ t*(2*b) < (2*a+i)+1 := by
  dsimp
  split <;> constructor <;> linarith

theorem sqrtGuard (a b s : ℝ) (ha : 0 ≤ a) (hb : 0 < b)
    (hs : 0 < s) (sq : s^2 = 2) :
    (2*a + 2*b + 1)^2 ≤ 8*b^2 ↔ 2*a+1 ≤ (s-1)*(2*b) := by
  have e : (s*(2*b))^2 = 8*b^2 := by rw [mul_pow, sq]; ring
  rw [← e, sq_le_sq₀ (by linarith) (by positivity)]
  constructor <;> intro h <;> linarith

theorem phaseSplit (a b : ℝ) (ha : 0 ≤ a) (hb : a < b)
    (i : ℝ) (hi : i = 0 ∨ i = 1) (gap : a+1 ≤ b) :
    0 ≤ 2*a+i ∧ 2*a+i < 2*b := by
  rcases hi with h|h <;> constructor <;> linarith

theorem stableSign (x y : ℝ) (h : |y-x| < |x|) :
    (0 < y ↔ 0 < x) ∧ (y < 0 ↔ x < 0) := by
  rcases le_total 0 x with hx|hx
  · rw [abs_of_nonneg hx, abs_lt] at h
    constructor <;> constructor <;> intro <;> linarith
  · rw [abs_of_nonpos hx, abs_lt] at h
    constructor <;> constructor <;> intro <;> linarith

#print axioms wordPair
#print axioms intervalStep
#print axioms sqrtGuard
#print axioms phaseSplit
#print axioms stableSign
/-- A shared label cannot serve two distinct forecast words. -/
theorem forecastBudget {S A : Type} [Fintype S] {n m : ℕ}
    (label : Fin n → S) (predict : S → Fin m → A)
    (words : Fin n → Fin m → A) (correct : ∀ i, predict (label i) = words i)
    (distinct : Function.Injective words) : n ≤ Fintype.card S := by
  have hinj : Function.Injective label := by
    intro i j h
    apply distinct
    rw [← correct i, ← correct j, h]
  simpa using Fintype.card_le_of_injective label hinj

/-- A common normalization by p^e spends at most e digits. -/
theorem dividePrecision (p u v : ℤ) (hp : p ≠ 0) (e k : ℕ)
    (h : p^(e+k) ∣ p^e*u - p^e*v) : p^k ∣ u-v := by
  rw [pow_add, ← mul_sub, mul_dvd_mul_iff_left (pow_ne_zero e hp)] at h
  exact h

/-- Once a normalized lift has sufficiently many digits, its pulse is forced. -/
theorem pulseForced (p u v : ℤ) (e : ℕ)
    (same : p^(e+1) ∣ u-v) (unit : ¬p^(e+1) ∣ u) : ¬p^(e+1) ∣ v := by
  intro h
  apply unit
  simpa using dvd_add same h

/-- A finite orbit of components forces periodic observations. -/
theorem repeatFuture {S A : Type} (step : S → S) (out : S → A)
    (s : S) (i j : ℕ) (same : step^[i] s = step^[j] s) (n : ℕ) :
    out (step^[n+i] s) = out (step^[n+j] s) := by
  rw [Function.iterate_add_apply, Function.iterate_add_apply, same]

#print axioms forecastBudget
#print axioms dividePrecision
#print axioms pulseForced
#print axioms repeatFuture
def fibStep (x y : ℤ) : ℤ × ℤ := (2*y*(x+2*y), x*(y-x))

theorem seedEscape :
    fibStep 1 2 = (20,1) ∧ fibStep 20 1 = (4*11,4*(-95)) ∧
    fibStep 11 (-95) = (2*17005,2*(-583)) := by decide

theorem regularPair {K : Type} [Field K] [CharZero K] (x y : K)
    (h : 2*y*(x+2*y) = 0) (g : x*(y-x) = 0) :
    x = 0 ∧ y = 0 := by
  rcases mul_eq_zero.mp g with hx|he
  · subst x
    simp at h
    exact ⟨rfl, h⟩
  · have hy := sub_eq_zero.mp he
    subst y
    have hz : x^2 = 0 := by linear_combination h / 6
    have hx : x = 0 := by simpa using hz
    exact ⟨hx, hx⟩

theorem heightEscape (M N g : ℝ) (big : 96 < M) (nonneg : 0 ≤ N)
    (bound : g ≤ 12) (height : M^2 ≤ 8*g*N) : M < N := by
  nlinarith [mul_le_mul_of_nonneg_right bound nonneg]

#print axioms seedEscape
#print axioms regularPair
#print axioms heightEscape
end ATG.Emergence
