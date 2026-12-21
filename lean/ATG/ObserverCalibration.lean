import ATG.PersistentGeometry

namespace ATG.ObserverCalibration

open Finset
variable {K : Type} [Field K]

-- With n-1 = d, r is a vector of edge resistances, not measurements.
def update {I : Type} [Fintype I] (d : K) (r : I → K) (i : I) : K :=
  ((∑ j, r j) - r i) / d

theorem preserves {I : Type} [Fintype I] (d : K) (hd : d ≠ 0)
    (hn : (Fintype.card I : K) = d+1) (r : I → K) :
    (∑ i, update d r i) = ∑ i, r i := by
  unfold update
  simp only [div_eq_mul_inv]
  rw [← Finset.sum_mul, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul, hn, ← div_eq_mul_inv, div_eq_iff hd]
  ring

theorem contrast {I : Type} [Fintype I] (d : K) (r : I → K)
    (i j : I) (k : ℕ) :
    (update d)^[k] r i - (update d)^[k] r j = (-1/d)^k * (r i-r j) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', pow_succ]
    unfold update at *
    rw [show ∀ a b s : K, (s-a)/d - (s-b)/d = (-1/d)*(a-b) from
      fun a b s => by ring, ih]
    ring

-- For oriented cycle samples, the alternate-path estimate is minus the sum of others.
def reuse {I : Type} [Fintype I] (x : I → K) (i : I) := x i - ∑ j, x j

theorem residual {I : Type} [Fintype I] (x : I → K) (k : ℕ) :
    (∑ i, (reuse)^[k] x i) = (1-(Fintype.card I : K))^k * ∑ i, x i := by
  induction k with
  | zero => simp
  | succ k ih =>
    simp only [Function.iterate_succ_apply', reuse, Finset.sum_sub_distrib,
      Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at *
    rw [ih, pow_succ]
    ring

theorem marginal (p w c : K) (h : w+c ≠ 0) (hp : 1-p ≠ 0) :
    w/(w+c) = p ↔ w = (p/(1-p))*c := by
  rw [div_eq_iff h, div_mul_eq_mul_div, eq_div_iff hp]
  rw [← sub_eq_zero, ← sub_eq_zero (a := w * (1-p))]
  ring

theorem arcSplit (a b : K) (h : a+b ≠ 0) :
    a*b/(a+b) = a-a^2/(a+b) := by
  field_simp
  ring

theorem refinement (a b t : K) :
    (a+b)*(t-(a+b)) = a*(t-a)+b*(t-b)-2*a*b := by ring

variable [LinearOrder K] [IsStrictOrderedRing K]

theorem envelope (x y : K) (hx : 0 < x) (hy : 0 < y) :
    2/(x⁻¹+y⁻¹) ≤ (x+y)/2 := by
  have h : 0 < x+y := by linarith
  have e : x⁻¹+y⁻¹ = (x+y)/(x*y) := by field_simp; ring
  rw [e, div_div_eq_mul_div]
  field_simp
  nlinarith [sq_nonneg (x-y)]

-- A stochastic row dominates the minimum coordinate with weight at least a.
theorem mixBound {I : Type} [Fintype I] (p x : I → K) (a lo hi : K) (i : I)
    (hp : ∀ j, 0 ≤ p j) (hs : ∑ j, p j = 1)
    (hx : ∀ j, x j ≤ hi) (hlo : x i = lo) (ha : a ≤ p i) :
    ∑ j, p j * x j ≤ hi - a * (hi-lo) := by
  have hli : lo ≤ hi := hlo ▸ hx i
  have h1 : a*(hi-lo) ≤ p i*(hi-x i) := by
    rw [hlo]
    exact mul_le_mul_of_nonneg_right ha (sub_nonneg.mpr hli)
  have h2 := Finset.single_le_sum
    (f := fun j => p j * (hi - x j))
    (fun j _ => mul_nonneg (hp j) (sub_nonneg.mpr (hx j)))
    (Finset.mem_univ i)
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hs, one_mul] at h2
  linarith

#print axioms mixBound
#print axioms contrast
#print axioms residual
end ATG.ObserverCalibration
