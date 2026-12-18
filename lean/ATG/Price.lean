import ATG.Quadratic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace ATG

noncomputable section

def r : ℝ := Real.sqrt 2 - 1
def rate : ℝ := (1 + Real.sqrt 2) / 2

theorem sqrtTwoSq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
theorem r_pos : 0 < r := by
  unfold r
  nlinarith [sqrtTwoSq, Real.sqrt_nonneg 2]

theorem r_lt : r < 1 := by
  unfold r
  nlinarith [sqrtTwoSq]

theorem r_eq : r^2 + 2*r = 1 := by
  unfold r
  nlinarith [sqrtTwoSq]

/-- A sum-of-squares certificate for the peak, valid on the entire real line. -/
theorem price_gap (x : ℝ) :
    rate * (1 + x^2) - (1+x) = rate * (x-r)^2 := by
  unfold rate r
  have h := sqrtTwoSq
  linear_combination (x - (Real.sqrt 2 - 1) / 2) * h

theorem price_le (x : ℝ) : (1+x)/(1+x^2) ≤ rate := by
  apply (div_le_iff₀ (by positivity : 0 < 1+x^2)).2
  exact sub_nonneg.mp ((price_gap x).symm ▸
    mul_nonneg (by unfold rate; positivity : 0 ≤ rate) (sq_nonneg (x-r)))

theorem price_eq (x : ℝ) : (1+x)/(1+x^2) = rate ↔ x = r := by
  rw [div_eq_iff (by positivity : (1+x^2) ≠ 0), eq_comm, ← sub_eq_zero, price_gap]
  have hp : 0 < rate := by unfold rate; positivity
  simp [hp.ne', sub_eq_zero]

def evalH (x : ℝ) : List Nat → ℝ
  | [] => 0
  | c :: cs => c + x * evalH x cs

theorem horner_correct (cs : List Nat) :
    evalH (-r) cs = (hornerPair cs).1 - (hornerPair cs).2 * Real.sqrt 2 := by
  induction cs with
  | nil => simp [evalH, hornerPair]
  | cons c cs ih =>
    rw [evalH, ih, hornerPair]
    generalize hornerPair cs = p
    rcases p with ⟨a,b⟩
    simp only [r, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat]
    linear_combination (b : ℝ) * sqrtTwoSq

/-- H(1-√2) cannot vanish for nonnegative integer coefficients with H(0)>0. -/
theorem fixed_obstruction (c : Nat) (cs : List Nat) (hc : 0 < c) :
    evalH (-r) (c :: cs) ≠ 0 := by
  rw [horner_correct]
  have hn := obstruction c cs hc
  generalize hornerPair (c :: cs) = p at *
  rcases p with ⟨a,b⟩
  change a*a ≠ 2*b*b at hn
  intro hz
  have he : (a : ℝ) = (b : ℝ) * Real.sqrt 2 := sub_eq_zero.mp hz
  have hs : (a : ℝ)*a = 2*b*b := by
    rw [he]
    linear_combination (b : ℝ)^2 * sqrtTwoSq
  exact hn (by exact_mod_cast hs)

end
end ATG
