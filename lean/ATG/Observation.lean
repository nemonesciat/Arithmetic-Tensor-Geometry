import ATG.Visibility

namespace ATG.Observation

/-- Coarsening merges disjoint sectors by ordinary addition. -/
theorem merged {ι : Type*} (s : Finset ι) (f : ι → ℤ) (p e : ℕ)
    (h : ∀ i ∈ s, (p : ℤ)^e ∣ f i) : (p : ℤ)^e ∣ ∑ i ∈ s, f i :=
  Finset.dvd_sum h

/-- An integral weighted probe cannot have smaller common divisibility
than the input family. This justifies testing with signed combinations. -/
theorem probe {ι : Type*} (s : Finset ι) (f w : ι → ℤ) (p e : ℕ)
    (h : ∀ i ∈ s, (p : ℤ)^e ∣ f i) : (p : ℤ)^e ∣ ∑ i ∈ s, w i * f i :=
  Finset.dvd_sum fun i hi => dvd_mul_of_dvd_right (h i hi) _

/-- An alternating perturbation vanishes on the diagonal at every depth. -/
theorem unchanged {V : Type*} [AddCommGroup V] (G B : V → V → V)
    (x : V) (n : ℕ) :
    (fun y => G y y + (B y y - B y y))^[n] x =
    (fun y => G y y)^[n] x := by simp

/-- Counts for the scattered half-level observation.
The two initial costs are 0 and 44, the two-edge minimum is 15. -/
theorem alternating (a : ℕ → ℤ) (h0 : a 0 = 0) (h1 : a 1 = 44)
    (step : ∀ n, a (n+2) = 4*a n + 15) (j : ℕ) :
    a (2*j) = 5*4^j-5 ∧ a (2*j+1) = 49*4^j-5 := by
  induction j with
  | zero => norm_num [h0, h1]
  | succ j ih =>
    rw [show 2*(j+1) = 2*j+2 by omega,
        show 2*j+2+1 = 2*j+1+2 by omega, step (2*j), step (2*j+1),
        ih.1, ih.2, pow_succ]
    constructor <;> ring

theorem half_rate : ((5:ℚ) + 49/2)/2 = 59/4 := by norm_num

/-- Both ordered realizations follow from a uniform slab minimum.
The factor three keeps the identity integral for arbitrary slab costs. -/
theorem slab (a : ℕ → ℤ) (c : ℤ)
    (step : ∀ n, a (n+2) = 4*a n + c) (r j : ℕ) :
    3*a (r+2*j)+c = 4^j*(3*a r+c) := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [show r+2*(j+1) = r+2*j+2 by omega, step, pow_succ]
    linarith

theorem original_rate : ((93/3:ℚ) + (44+93/3)/2)/2 = 137/4 := by norm_num

/-- For disjoint subtrees, a lower bound on the
number of untouched blocks gives the normalized divisibility bound. -/
theorem untouched (N B k m v : ℝ) (hN : 0 < N)
    (hv : 0 ≤ v) (bound : (B-k)*m ≤ v) :
    max 0 (B/N-k/N)*m ≤ v/N := by
  rw [← sub_div]
  rcases le_total ((B-k)/N) 0 with h|h
  · rw [max_eq_left h, zero_mul]
    exact div_nonneg hv hN.le
  · rw [max_eq_right h, div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_right bound hN.le

/-- A fixed number of sparse unary levels pays the cost of introducing
a signal, merging it and reading it out. -/
theorem saving (a b r D k u : ℤ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hr : 0 ≤ r) (hk : 1 ≤ k) (hu : D*k ≤ u)
    (hd : a+b+r+1 ≤ D) :
    a*k + b*(k-1) + r - u ≤ -k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (show 0 ≤ k by omega),
             mul_nonneg hr (show 0 ≤ k-1 by omega)]

/-- Scalar recurrence forced in the three-cycle case. -/
theorem scalar (s : ℕ → ℤ) (c : ℤ) (h : ∀ i, s (i+1) = 2*s i + c)
    (n : ℕ) : s n + c = 2^n * (s 0 + c) := by
  induction n with
  | zero => simp
  | succ n ih => rw [h, pow_succ]; linarith

#print axioms alternating
#print axioms saving
#print axioms scalar
#print axioms slab
#print axioms untouched
end ATG.Observation
