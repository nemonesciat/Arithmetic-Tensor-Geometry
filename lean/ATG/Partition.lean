import ATG.TernaryGrowth

namespace ATG.Partition

def quad (x y : ℕ) := x^2 + x*y + y^2
def cube (x y : ℕ) := x^3 + x^2*y + y^3
def Exact (x e : ℕ) := ∃ u, x = 2^e * u ∧ u % 2 = 1

/-- The two integer gates are simultaneously exact, including tied inputs. -/
theorem gates (x y e : ℕ) (h : x % 2 = 1 ∨ y % 2 = 1) :
    Exact (quad (2^e*x) (2^e*y)) (2*e) ∧
    Exact (cube (2^e*x) (2^e*y)) (3*e) := by
  have units : quad x y % 2 = 1 ∧ cube x y % 2 = 1 := by
    have hx : x % 2 = 0 ∨ x % 2 = 1 := by omega
    have hy : y % 2 = 0 ∨ y % 2 = 1 := by omega
    rcases hx with hx|hx <;> rcases hy with hy|hy
    · omega
    all_goals norm_num [quad, cube, Nat.add_mod, Nat.mul_mod, Nat.pow_mod, hx, hy]
  refine ⟨⟨quad x y, ?_, units.1⟩, ⟨cube x y, ?_, units.2⟩⟩
  · rw [mul_comm 2 e, pow_mul]; unfold quad; ring
  · rw [mul_comm 3 e, pow_mul]; unfold cube; ring

theorem row (h x a b c : ℤ) :
    (h+3*x)+3*(h+3*a)+2*(h+3*b)+2*(h+3*c) =
      (8*h+21+6*(a+b+c-3))+3*(x+a-1) := by ring

def H (x y z : ℤ) := 133*x + 112*y + 98*z - 30
def defect (x y z : ℤ) :=
  8 * H x y z - 686*(x+y+z) -
    H (x+min x (z-1)) (y+min y (x-1)) (z+min z (y-1))

theorem certificate (x y z : ℤ) :
    defect x y z =
      133 * max 0 (x-z+1) + 112 * max 0 (x-1-y) + 98 * max 0 (y-1-z) := by
  unfold defect H
  omega

theorem exact_run (x y z : ℤ) (a : x < z) (b : x ≤ y+1) (c : y ≤ z+1) :
    defect x y z = 0 := by rw [certificate]; omega

theorem strict_after (x y z : ℤ) (h : y+2 ≤ x) : 0 < defect x y z := by
  rw [certificate]; omega

/-- Finite summation of the error identity for any fixed cyclic ordering. -/
theorem telescope (h s r : ℕ → ℚ)
    (step : ∀ i, 8*h i = 686*s i + h (i+1) + r i) (n : ℕ) :
    h 0 = h n / 8^n + ∑ i ∈ Finset.range n, (686*s i + r i) / 8^(i+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ← add_assoc, add_right_comm]
    rw [ih, pow_succ]
    apply congrArg (fun q : ℚ => q + ∑ i ∈ Finset.range n, (686*s i + r i) / 8^(i+1))
    field_simp
    linarith [step n]

theorem variance (z : ℚ) :
    59/144 + 2*(7/6)*((2*z-1)/24) = (45+28*z)/144 := by ring

/-- The first stage, quartic stage and return all preserve the scaled
interval. x is a coordinate and a,b,c are the three pair minima. -/
theorem stage_bounds (l u x y a b c : ℕ)
    (hx : l ≤ x ∧ x ≤ u) (hy : l ≤ y ∧ y ≤ u)
    (ha : l ≤ a ∧ a ≤ u) (hb : l ≤ b ∧ b ≤ u) (hc : l ≤ c ∧ c ≤ u) :
    (2*l ≤ x+y ∧ x+y ≤ 2*u) ∧
    (4*l ≤ x+3*a ∧ x+3*a ≤ 4*u) ∧
    (4*l ≤ 2*b+2*c ∧ 2*b+2*c ≤ 4*u) ∧
    (8*l ≤ x+3*a+2*b+2*c ∧ x+3*a+2*b+2*c ≤ 8*u) := by omega

theorem distinct_offsets (a b i j : ℕ) (hi : i < 6) (hj : j < 6)
    (hne : i ≠ j) : 6*a+i ≠ 6*b+j := by omega

theorem separated (B r x y i : ℕ) (hi : i < 6)
    (hx : x ≤ 6*B*2^r) (hy : (6*B+10)*2^r ≤ y) : x+i < y := by
  rw [add_mul] at hy
  have hp : 0 < 2^r := by positivity
  omega

theorem common_shift (K : ℕ) (e : ℕ → ℕ) (init : e 0 = 0)
    (rec : ∀ n, e (n+1) = K + 2*e n) (n : ℕ) :
    e n = K*(2^n-1) := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    have h : 2^(n+1)-1 = 1+2*(2^n-1) := by
      have hp : 0 < 2^n := by positivity
      rw [pow_succ]
      omega
    rw [rec, ih, h]
    ring

#print axioms stage_bounds
#print axioms common_shift
#print axioms gates
#print axioms certificate
#print axioms telescope
#print axioms variance
end ATG.Partition
