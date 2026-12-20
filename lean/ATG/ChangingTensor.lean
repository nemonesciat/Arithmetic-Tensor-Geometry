import ATG.FeedbackSpectrum

namespace ATG.ChangingTensor

abbrev V := ℚ × ℚ × ℚ

def base (x y : V) : V :=
  (x.1*y.1, x.1*y.1+x.1*y.2.1+x.2.1*y.1, x.2.1*y.2.2+x.2.2*y.2.1)

def shear (s d : ℚ) (v : V) : V := (v.1, s*v.1+v.2.1, d*v.2.2)

def start (b : ℚ) : V := (1,b,0)

/-- The update on an arbitrary output vector includes both state and product columns. -/
theorem update (b s d : ℚ) (v : V) :
    shear s d (base (shear s d (start b)) (shear s d v)) =
      shear (3*s+1+b) ((s+b)*d^2) v := by
  ext <;> simp [shear, base, start] <;> ring

def clock (b : ℚ) (n : ℕ) := ((1+b)*3^n+b-1)/2
def delay (n : ℕ) : ℚ := (1-3^n)/(1+3^n)

theorem initial (b : ℚ) : clock b 0 = b := by unfold clock; ring

theorem tick (b : ℚ) (n : ℕ) : clock b (n+1) = 3*clock b n+1-b := by
  unfold clock
  rw [pow_succ]
  ring

theorem atDelay (m n : ℕ) :
    clock (delay n) m = ((3:ℚ)^m-3^n)/(1+3^n) := by
  unfold clock delay
  have h : (1:ℚ)+3^n ≠ 0 := by positivity
  field_simp
  <;> ring

theorem firstZero (m n : ℕ) : clock (delay n) m = 0 ↔ m = n := by
  rw [atDelay, div_eq_zero_iff, or_iff_left (by positivity : (1:ℚ)+3^n ≠ 0),
    sub_eq_zero]
  exact (pow_right_strictMono₀ (by norm_num : (1:ℚ) < 3)).injective.eq_iff

theorem halved (m : ℕ) : clock (1/2) m = ((3:ℚ)^(m+1)-1)/4 := by
  unfold clock
  rw [pow_succ]
  ring

def factor (b : ℚ) : ℕ → ℚ
  | 0 => 1
  | n+1 => clock b n * (factor b n)^2

theorem survives (n m : ℕ) (h : m ≤ n) : factor (delay n) m ≠ 0 := by
  induction m with
  | zero => simp [factor]
  | succ m ih =>
    rw [factor]
    exact mul_ne_zero (mt (firstZero m n).mp (by omega)) (pow_ne_zero _ (ih (by omega)))

theorem drops (n : ℕ) : factor (delay n) (n+1) = 0 := by
  rw [factor, (firstZero n n).mpr rfl, zero_mul]

theorem weights (v k : ℚ) (n : ℕ) :
    (2*v+k)/2^(n+1) = v/2^n+k/2^(n+1) := by
  rw [pow_succ]
  field_simp
  <;> ring

theorem radial (r μ : ℝ) :
    μ*r^3/(1+r^4)-r = r*((μ-2)*r^2-(r^2-1)^2)/(1+r^4) := by
  have h : 1+r^4 ≠ 0 := by positivity
  field_simp
  <;> ring

#print axioms update
#print axioms firstZero
#print axioms survives
#print axioms drops
#print axioms halved
#print axioms weights
#print axioms radial
end ATG.ChangingTensor
