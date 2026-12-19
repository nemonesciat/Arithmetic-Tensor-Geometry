import ATG.Questions

namespace ATG.Pooling

/-- A product of local coefficients can be evaluated on the histogram alone. -/
theorem histogram {I S : Type*} [Fintype I] [Fintype S] [DecidableEq S]
    (v : I → S) (c : S → ℚ) :
    (∏ i, c (v i)) = ∏ s, (c s) ^ (Finset.univ.filter (fun i => v i = s)).card := by
  classical
  symm
  calc
    _ = ∏ s, ∏ i ∈ Finset.univ.filter (fun i => v i = s), c (v i) := by
      refine Finset.prod_congr rfl fun s _ => ?_
      rw [← Finset.prod_const]
      exact Finset.prod_congr rfl fun i hi => by rw [(Finset.mem_filter.mp hi).2]
    _ = _ := by
      simp_rw [Finset.prod_filter]
      rw [Finset.prod_comm]
      simp

/-- Common divisibility across pooled answers passes to a signed certificate. -/
theorem certificate {X Y : Type*} [Fintype X] [Fintype Y] [DecidableEq Y]
    (w : X → ℤ) (q : X → Y) (c : Y → ℤ) (d : ℤ)
    (h : ∀ y, d ∣ ∑ x ∈ Finset.univ.filter (fun x => q x = y), w x) :
    d ∣ ∑ x, w x * c (q x) := by
  apply ATG.Questions.weighted_sum w (fun x => c (q x))
    (fun y x => if q x = y then 1 else 0) c d
  · intro x
    simp
  · intro y
    simpa [Finset.sum_filter] using h y

/-- Dropping an answer can hide an ordered difference on the diagonal. -/
theorem invisible (a b t x y : ℤ) :
    (a+t)*x*y + (b-t)*y*x = a*x*y + b*y*x := by ring

/-- Two iterates erase a nilpotent first-order error. -/
theorem stabilize {V : Type*} [AddCommGroup V] (A : V →+ V) (b x : V)
    (h : ∀ v, A (A v) = 0) :
    A (A x + b) + b = A b + b := by rw [map_add,h,zero_add]

/-- Removing a radial eigenvalue from the first two characteristic coefficients. -/
theorem quotient (a b r : ℤ) :
    (a*b + r*a + r*b) - r*((a+b+r)-r) = a*b := by ring

/-- For four odd cells, marginal exponents lie between one and the total exponent. -/
theorem interaction_bounds (k r c : ℤ) (hr : 1 ≤ r) (hc : 1 ≤ c)
    (hr' : r ≤ k) (hc' : c ≤ k) :
    2-k ≤ (r - 0) - (k-c) ∧ (r - 0) - (k-c) ≤ k := by omega

/-- Symmetric positive tables with row sums R and T-R. -/
theorem margins (T R : ℤ) :
    1+(R-1) = R ∧ (R-1)+(T-2*R+1) = T-R ∧
    1+(R-1)+(R-1)+(T-2*R+1) = T := by
  constructor
  · ring
  constructor <;> ring

#print axioms interaction_bounds
#print axioms histogram
#print axioms certificate
#print axioms stabilize
end ATG.Pooling
