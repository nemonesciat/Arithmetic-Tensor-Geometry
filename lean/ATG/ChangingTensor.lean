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

/- The Gaussian phase drives the vertical coefficient. -/
def phaseB (x y : V) : V :=
  (x.1*y.1-x.2.1*y.2.1, x.1*y.2.1+x.2.1*y.1,
    (2*x.2.1-x.1)*y.2.2+(2*y.2.1-y.1)*x.2.2)

def block (a b d : ℚ) (v : V) : V :=
  (a*v.1-b*v.2.1, b*v.1+a*v.2.1, d*v.2.2)

theorem phaseStep (a b d : ℚ) (v : V) :
    block a b d (phaseB (a,b,0) (block a b d v)) =
      block (a^3-3*a*b^2) (3*a^2*b-b^3) ((2*b-a)*d^2) v := by
  ext <;> simp [block, phaseB] <;> ring

theorem phaseNorm (a b : ℚ) :
    (a^3-3*a*b^2)^2+(3*a^2*b-b^3)^2 = (a^2+b^2)^3 := by ring

theorem clockRead (a b : ℚ) : 2*(a+2*b)-(2*a-b) = 5*b := by ring

theorem phaseBound (a b : ℝ) :
    5*(a^2+b^2)-(2*b-a)^2 = (2*a+b)^2 := by ring

theorem eighthPower :
    ((-7:ℤ)^2-24^2, 2*(-7:ℤ)*24) = (-527,-336) ∧
    (336:ℕ)%7 = 0 ∧ (336:ℕ)%49 ≠ 0 := by decide

theorem feedbackNorm (a b : ℝ) :
    (a^2-b^2)^2+(2*a*b)^2 = (a^2+b^2)^2 := by ring

theorem shadowConstant : ((2:ℚ)/16)*(4/3+4/3)/2 < 1 := by norm_num

#print axioms phaseStep
#print axioms phaseNorm
#print axioms clockRead
#print axioms phaseBound
#print axioms eighthPower
#print axioms feedbackNorm
#print axioms shadowConstant
end ATG.ChangingTensor
