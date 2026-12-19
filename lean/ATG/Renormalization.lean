import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ATG.Renormalization

/-- With midpoint coordinates u,v measured from the mean of the two
terminals, a cell has a boundary term and a separate interior form. -/
theorem cell (x y u v a b c : ℚ) :
    a*(x-y)^2 + b*(u-v)^2 +
      c*((x-((x+y)/2+u))^2 + (y-((x+y)/2+u))^2 +
         (x-((x+y)/2+v))^2 + (y-((x+y)/2+v))^2) =
    (a+c)*(x-y)^2 + (b+2*c)*(u^2+v^2) - 2*b*u*v := by ring

def response (a b c : ℕ) := (a+c,(b+2*c)^2-b^2)

theorem equal_response : response 1 1 3 = (4,48) ∧
    response 2 4 2 = (4,48) := by decide

/-- The two reflected tests suffice. The network interpretation of the
pairings is the gluing argument in the accompanying wiki proof. -/
theorem reflected_tests {α : Type*} [Fintype α] (f g : α → ℤ)
    (hf : ∑ i, f i * f i = ∑ i, g i * f i)
    (hg : ∑ i, f i * g i = ∑ i, g i * g i) : f = g := by
  have h : ∑ i, (f i - g i)^2 = 0 := by
    calc
      _ = ∑ i, (f i*f i - g i*f i - f i*g i + g i*g i) := by
        apply Finset.sum_congr rfl
        intros
        ring
      _ = 0 := by simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, hf, hg]; ring
  funext i
  have hz := (Finset.sum_eq_zero_iff_of_nonneg
    (fun j (_ : j ∈ Finset.univ) => sq_nonneg (f j-g j))).mp h i (Finset.mem_univ i)
  nlinarith [sq_nonneg (f i-g i-1), sq_nonneg (f i-g i+1)]

/-- Equal corrections a period apart imply the normalized limit
identity as soon as the two shifted normalized limits agree. -/
theorem repeated_scale (a : ℕ → ℤ) (d : ℤ) (i j : ℕ)
    (step : ∀ n, a (j+n+1)-d*a (j+n) = a (i+n+1)-d*a (i+n)) (n : ℕ) :
    a (j+n)-a (i+n) = d^n * (a j-a i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [← Nat.add_assoc, ← Nat.add_assoc, pow_succ, mul_comm (d^n), mul_assoc, ← ih]
    linarith [step n]

#print axioms cell
#print axioms equal_response
#print axioms reflected_tests
#print axioms repeated_scale
end ATG.Renormalization
