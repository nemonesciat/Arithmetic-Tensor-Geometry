import ATG.Observation
import Mathlib.Tactic.FieldSimp

namespace ATG.Questions

/-- A question can combine arbitrarily many integral cylinder probes.
The cardinality of the sum does not enter the divisibility estimate. -/
theorem weighted_sum {X J : Type*} [Fintype X] [Fintype J]
    (w : X → ℤ) (f : X → ℤ) (g : J → X → ℤ) (c : J → ℤ)
    (D : ℤ) (expansion : ∀ x, f x = ∑ j, c j * g j x)
    (h : ∀ j, D ∣ ∑ x, w x * g j x) :
    D ∣ ∑ x, w x * f x := by
  simp_rw [expansion, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.dvd_sum fun j _ => ?_
  have e : (∑ x, w x * (c j * g j x)) = c j * ∑ x, w x * g j x := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e]
  exact dvd_mul_of_dvd_right (h j) _

/-- A scalar state-dependent cost whose increments repeat. -/
theorem repeat_cost (a : ℕ → ℤ) (d : ℤ) (k t : ℕ)
    (h : ∀ n, a (k+t+n+1)-d*a (k+t+n) = a (k+n+1)-d*a (k+n)) (n : ℕ) :
    a (k+t+n) - a (k+n) = d^n * (a (k+t) - a k) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [← Nat.add_assoc, ← Nat.add_assoc, pow_succ, mul_comm (d^n), mul_assoc, ← ih]
    linarith [h n]

/-- Averaging and taking a scalar minimum commute up to the slab bound. -/
theorem spread (base a b C : ℤ) (ha : base ≤ a) (ha' : a ≤ base+C)
    (hb : base ≤ b) (hb' : b ≤ base+C) : -C ≤ a-b ∧ a-b ≤ C := by omega

/-- Transient example: one child stops, two report all spins, one repeats. -/
theorem third (q : ℚ) (h : 4*q = 1+q) : q = 1/3 := by linarith

/-- A nonzero rational coefficient cannot be lost by adding a rational. -/
theorem irrational_part (x : ℝ) (q b : ℚ) (hq : q ≠ 0)
    (hx : ∀ r : ℚ, x ≠ (r:ℝ)) (r : ℚ) :
    (q:ℝ)*x + b ≠ (r:ℝ) := by
  intro h
  apply hx ((r-b)/q)
  push_cast
  have hn : (q:ℝ) ≠ 0 := by exact_mod_cast hq
  apply (eq_div_iff hn).2
  linarith

/-- Replacing both orders by their average keeps their sum. -/
theorem paired (a b x y : ℚ) :
    ((a+x)*y + (b-x)*y) = (a+b)*y := by ring

/-- The integral slope identity after elimination in a nonnilpotent chart. -/
theorem jet_step (s t u a b e d : ℤ)
    (hs : s = a + e*u) (ht : t = b + (d*e)*u) :
    t = d*s + (b-d*a) := by rw [hs,ht]; ring

/-- Iterating a constant affine valuation recurrence. -/
theorem affine (s : ℕ → ℤ) (d c : ℤ) (step : ∀ n, s (n+1) = d*s n+c)
    (n : ℕ) : (d-1)*s n+c = d^n*((d-1)*s 0+c) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [step, pow_succ, mul_comm (d^n), mul_assoc, ← ih]
    ring

#print axioms weighted_sum
#print axioms irrational_part
#print axioms affine
end ATG.Questions
