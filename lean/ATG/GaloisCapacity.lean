import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ATG.GaloisCapacity

/-- Two types of symbol with multiplicities a,b and at most r paid symbols. -/
def words (a b : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 1
  | n+1, 0 => a * words a b n 0
  | n+1, r+1 => a * words a b n (r+1) + b * words a b n r

/-- Partition sum with weights u (free) and v (paid). -/
def mass (a b u v : ℕ) : ℕ → ℕ
  | 0 => 1
  | n+1 => a*u * mass a b u v n + b*v * mass a b u v n

theorem factor (a b u v n : ℕ) : mass a b u v n = (a*u+b*v)^n := by
  induction n with
  | zero => simp [mass]
  | succ n ih => rw [mass, ih, pow_succ]; ring

/-- Clearing denominators gives the exponential tilt bound for v/u ≤ 1. -/
theorem tilt (a b u v n r : ℕ) (hv : v ≤ u) :
    words a b n r * u^n * v^r ≤ (a*u+b*v)^n * u^r := by
  induction n generalizing r with
  | zero =>
    simp only [words, pow_zero, one_mul]
    exact Nat.pow_le_pow_left hv r
  | succ n ih =>
    cases r with
    | zero =>
      have h := Nat.mul_le_mul_left (a*u) (ih 0)
      rw [words, pow_succ, pow_succ (a*u+b*v)]
      calc
        _ = a*u * (words a b n 0 * u^n * v^0) := by ring
        _ ≤ (a*u+b*v) * ((a*u+b*v)^n * u^0) :=
          le_trans h (Nat.mul_le_mul_right _ (Nat.le_add_right _ _))
        _ = _ := by ring
    | succ r =>
      have l := Nat.mul_le_mul_left (a*u) (ih (r+1))
      have h := Nat.mul_le_mul_left (b*v*u) (ih r)
      rw [words]
      calc
        _ = a*u * (words a b n (r+1) * u^n * v^(r+1)) +
            b*v*u * (words a b n r * u^n * v^r) := by ring
        _ ≤ _ := Nat.add_le_add l h
        _ = _ := by ring

theorem example_four : words 2 2 4 1 = 80 ∧ words 4 6 4 1 = 1792 := by decide

end ATG.GaloisCapacity
