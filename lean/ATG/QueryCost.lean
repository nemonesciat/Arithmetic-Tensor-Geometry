import ATG.Pooling

namespace ATG.QueryCost

/-- A Lagrange certificate for a mixture of finite blocks. -/
theorem lower {I : Type*} [Fintype I] (a k : I → ℚ) (r g : ℚ)
    (h : ∀ i, g ≤ a i + r*k i) :
    (Fintype.card I : ℚ)*g ≤ (∑ i, a i) + r*(∑ i, k i) := by
  simpa [Finset.sum_add_distrib, Finset.mul_sum] using
    (Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i))

/-- Turning each local condition into one global cylinder. -/
theorem overhead (b s : ℚ) (hb : 0 < b) (hs : 0 < s) :
    (2*b-1)/(b*s) < 2/s := by
  apply (div_lt_div_iff₀ (mul_pos hb hs) hs).2
  nlinarith

/-- Separate the discounts from reading leaves and internal sites. -/
theorem symmetric (N i l a : ℤ) (hi : i ≤ N)
    (h : 59*N - 37*i - 22*l - 74 ≤ a) :
    44*N - 22*(i+l) - 74 ≤ a := by omega

/-- Full symmetry with a fixed read set forces the whole leaf level
once any leaf matters. -/
theorem transitive {X G : Type*} (act : G → X → X) (f : X → Prop)
    (h : ∀ g x, f x → f (act g x))
    (tr : ∀ x y, ∃ g, act g x = y) (x : X) (hx : f x) : ∀ y, f y := by
  intro y
  obtain ⟨g,hg⟩ := tr x y
  rw [← hg]
  exact h g x hx

/-- Product trace in the two-cycle chart, after the singular substitution. -/
theorem trace_pair (d x y u v z w t : ℤ) (h : u*z=x*v) :
    u*(x*y+z*(w+d*u)+v*t) =
    x*(u*y+v*(w+d*u))+u*v*t := by
  linear_combination (w+d*u)*h

/-- A two-height certificate propagates a bilinear scaling. -/
theorem scale_cycle (g : ℕ → ℚ) (d : ℚ)
    (cycle : ∀ n, g (n+2) = g n + 2^n*d) (n : ℕ) :
    g (n+2) - 2^(n+2)*(d/3) = g n - 2^n*(d/3) := by
  rw [cycle, pow_add]
  ring

/-- An affine supporting cost forces the limiting read density. -/
theorem squeeze_reads (a k slope b r ε : ℚ)
    (lo : b + (r-1/4)*slope ≤ a + (r-1/4)*k)
    (hi : b + (r+1/4)*slope ≤ a + (r+1/4)*k)
    (mid : a + r*k ≤ b + r*slope + ε) :
    -4*ε ≤ k-slope ∧ k-slope ≤ 4*ε := by constructor <;> linarith

theorem price_segment (t : ℚ) :
    (t*(49/3)+(1-t)*(107/4)) + (125/2)*(t/2+(1-t)/3) = 571/12 := by ring

theorem strict_gap (a : ℚ) (ha : 22053/1024 < a) (hb : a < 22) :
    (571/12-a)/(125/2) < 1 ∧ 1 < (44-a)/22 ∧
    (44-a)/22 < 3/2 := by refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem flags (M j : ℚ) (h : M ≠ 0) :
    1 + 4*j/(4*M) = 2 - (88*(M-j)/(4*M))/22 := by
  field_simp
  <;> ring

theorem fixed_bound : ((41:ℚ) + 1061/512)/2 = 22053/1024 := by norm_num

#print axioms flags
#print axioms strict_gap

#print axioms scale_cycle
#print axioms price_segment
#print axioms squeeze_reads
#print axioms lower
#print axioms symmetric
#print axioms trace_pair
end ATG.QueryCost
