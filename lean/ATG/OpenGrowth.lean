import ATG.Instability

namespace ATG.OpenGrowth

/-- k = degree - 1. The two summands in each row always have distinct orders. -/
theorem separated (k a b : ℕ) (hk : 2 ≤ k) : 1 + k*a ≠ k*b := by
  rcases le_or_gt b a with h | h
  · have := Nat.mul_le_mul_left k h
    omega
  · have := Nat.mul_le_mul_left k (show a+1 ≤ b by omega)
    rw [Nat.mul_add, Nat.mul_one] at this
    omega

def update (k : ℕ) (v : ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ :=
  let (x,y,z) := v
  (x + min (1+k*x) (k*z), y + min (1+k*y) (k*x), z + min (1+k*z) (k*y))

theorem ordinary (k m h c : ℕ) (hk : 2 ≤ k) (hh : 0 < h) (hc : 0 < c) :
    update k (m,m+h,m+c) =
    ((k+1)*m+1, (k+1)*m+1+(h-1), (k+1)*m+1+(c+min (k*c) (k*h-1))) := by
  have := Nat.mul_le_mul_left k hh
  have := Nat.mul_le_mul_left k hc
  simp only [update, Prod.mk.injEq, Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one] at *
  omega

theorem change (k m c : ℕ) (hk : 2 ≤ k) (hc : 0 < c) :
    update k (m,m,m+c) = ((k+1)*m+1, (k+1)*m, (k+1)*m+c) := by
  have := Nat.mul_le_mul_left k hc
  simp only [update, Prod.mk.injEq, Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one] at *
  omega

/-- The third gap after counting down h steps. -/
def finish (k : ℕ) : ℕ → ℕ → ℕ
  | 0, c => c
  | h+1, c => finish k h (c+min (k*c) (k*(h+1)-1))

theorem grows (k h c : ℕ) (hk : 2 ≤ k) (hc : 0 < c) :
    c+h ≤ finish k h c := by
  induction h generalizing c with
  | zero => simp [finish]
  | succ h ih =>
    rw [finish]
    have h1 := Nat.mul_le_mul_left k hc
    have h2 := Nat.mul_le_mul_left k (show 1 ≤ h+1 by omega)
    simp only [Nat.mul_one] at h1 h2
    specialize ih (c+min (k*c) (k*(h+1)-1)) (by omega)
    omega

theorem lower (k h c : ℕ) (hk : 2 ≤ k) (hc : h ≤ c) :
    2*c+h*h ≤ 2*finish k h c := by
  induction h generalizing c with
  | zero => simp [finish]
  | succ h ih =>
    rw [finish]
    have h1 := Nat.mul_le_mul_right c hk
    have h2 := Nat.mul_le_mul_right (h+1) hk
    specialize ih (c+min (k*c) (k*(h+1)-1)) (by omega)
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega

theorem quadratic (k h t c : ℕ) (hk : 2 ≤ k) (hc : 0 < c) (ht : t ≤ c+h) :
    t*t ≤ 2*finish k (t+h) c := by
  induction h generalizing c with
  | zero =>
    simp only [Nat.add_zero] at *
    have := lower k t c hk ht
    omega
  | succ h ih =>
    rw [← Nat.add_assoc, finish]
    have h1 := Nat.mul_le_mul_left k hc
    have h2 := Nat.mul_le_mul_left k (show 1 ≤ t+h+1 by omega)
    simp only [Nat.mul_one] at h1 h2
    exact ih _ (by omega) (by omega)

variable {R : Type} [CommRing R]

def first (x : R × R × R) :=
  let (a,b,c) := x
  ((a^2,b^2,c^2),(a*c,b*a,c*b))

def second (p : R) (z : (R × R × R) × (R × R × R)) :=
  let ((a,b,c),(u,v,w)) := z
  (p*a^2+u*c,p*b^2+v*a,p*c^2+w*b)

theorem factor (p a b c : R) :
    second p (first (a,b,c)) =
    (a*(p*a^3+c^3),b*(p*b^3+a^3),c*(p*c^3+b^3)) := by
  simp only [first, second, Prod.mk.injEq]
  exact ⟨by ring, by ring, by ring⟩

def liftStep (p : R) (z : (R × R × R) × ((R × R × R) × (R × R × R))) :=
  (second p z.2, first z.1)

theorem twoSteps (p : R) (x : R × R × R) (y : (R × R × R) × (R × R × R)) :
    liftStep p (liftStep p (x,y)) = (second p (first x),first (second p y)) := rfl

/-- Difference numerator for the binary map on the unit chart. -/
theorem difference (x y : R) :
    x*(x-1)*(y+2) - y*(y-1)*(x+2) = (x-y)*(x*y+2*(x+y)-2) := by ring

theorem oddFactor (a b : ℤ) :
    let x := 1+2*a
    let y := 1+2*b
    x*y+2*(x+y)-2 = 1+2*(1+3*a+3*b+2*a*b) := by dsimp; ring

theorem evenFactor (a b : ℤ) :
    let x := 4*a
    let y := 4*b
    x*y+2*(x+y)-2 = 2*(2*(4*a*b+2*a+2*b)-1) := by dsimp; ring

#print axioms twoSteps
#print axioms difference
#print axioms oddFactor
#print axioms evenFactor
#print axioms separated
#print axioms ordinary
#print axioms change
#print axioms grows
#print axioms quadratic
#print axioms factor
end ATG.OpenGrowth
