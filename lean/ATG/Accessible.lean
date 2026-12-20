import ATG.RotationViews

namespace ATG.Accessible

def EventuallyZero {X : Type*} (F : X → X) (P : X → Prop) (x : X) :=
  ∃ n : ℕ, ∀ t : ℕ, n ≤ t → P (F^[t] x)

theorem invariant {X : Type*} (F : X → X) (P : X → Prop) (x : X) :
    EventuallyZero F P (F x) ↔ EventuallyZero F P x := by
  constructor
  · rintro ⟨n,h⟩
    refine ⟨n+1, ?_⟩
    intro t ht
    cases t with
    | zero => omega
    | succ t => exact h t (by omega)
  · rintro ⟨n,h⟩
    exact ⟨n, fun t ht => h (t+1) (by omega)⟩

theorem factor {X Y : Type*} (F : X → X) (G : Y → Y) (L : X → Y)
    (h : ∀ x, L (F x) = G (L x)) (n : ℕ) (x : X) :
    L (F^[n] x) = G^[n] (L x) := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, ih, h, Function.iterate_succ_apply]

/-- A symmetric cross term contributes an extra factor of two. -/
theorem gain (a b : ℤ) (k : ℕ) (hk : 1 ≤ k) :
    (2:ℤ)^(k+1) ∣ 2*2^k*a + (2^k)^2*b := by
  apply dvd_add
  · exact ⟨a, by ring⟩
  · rw [← pow_mul]
    exact dvd_mul_of_dvd_left (pow_dvd_pow _ (by omega)) _

theorem scaledAnd (s a b : ℤ) :
    2*(s*a)*(s*b) = (2*s^2)*(a*b) := by ring

theorem scaledNot (s a : ℤ) :
    2*s^2 - 2*s*(s*a) = (2*s^2)*(1-a) := by ring

theorem sensorStep (p u g : ℤ) (r : ℕ) (hr : 1 ≤ r) :
    p^(r+1) ∣ ((p^r*u)^2+p^r*g)-p^r*g := by
  rw [add_sub_cancel_right, mul_pow, ← pow_mul]
  exact dvd_mul_of_dvd_left (pow_dvd_pow _ (by omega)) _

theorem memory (x y a b s : ℤ)
    (hx : x = x^2 + s*a) (hy : y = y^2 + s*b) :
    (x-y)*(1-x-y) = s*(a-b) := by
  linear_combination hx - hy

/-- Testing translations on the two coordinate axes detects both shifts. -/
theorem noShift {R : Type*} [CommRing R] (a b c : R)
    (h : ∀ x y : R, x*y = 0 → (x+a)*(y+b)+c = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have e := h 0 0 (by ring)
  have f := h 1 0 (by ring)
  have g := h 0 1 (by ring)
  have ha : a = 0 := by linear_combination g - e
  have hb : b = 0 := by linear_combination f - e
  exact ⟨ha,hb,by simpa [ha,hb] using e⟩

/-- The gain on one step implies finite memory after a parity lift. -/
theorem window {X : Type*} (F : X → X) (agree : ℕ → X → X → Prop)
    (step : ∀ j x y, agree (j+1) x y → agree (j+2) (F x) (F y))
    (x y : X) (h : agree 1 x y) (n : ℕ) :
    agree (n+1) (F^[n] x) (F^[n] y) := by
  induction n with
  | zero => exact h
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact step n _ _ ih

theorem descend {X : Type*} [AddCommGroup X] (F : X → X) (K : AddSubgroup X)
    (h : ∀ x v, v ∈ K → F (x+v) - F x ∈ K)
    (x y : X) (hxy : y - x ∈ K) (t : ℕ) :
    F^[t] y - F^[t] x ∈ K := by
  induction t with
  | zero => exact hxy
  | succ t ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    have e := h (F^[t] x) _ ih
    rw [add_comm (F^[t] x), sub_add_cancel] at e
    exact e

#print axioms window
#print axioms descend
#print axioms invariant
#print axioms factor
#print axioms gain
#print axioms scaledAnd
#print axioms scaledNot
#print axioms sensorStep
#print axioms memory
#print axioms noShift
end ATG.Accessible
