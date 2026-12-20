import ATG.OutputGrowth

namespace ATG.Feedback

variable {R : Type} [CommRing R]

def rotate (w : R × R) := (w.2,-w.1)
def shear (w : R × R) := (w.1-w.2,w.1)

theorem undoRotate (w : R × R) : (-(rotate w).2,(rotate w).1) = w := by
  simp [rotate]

theorem undoShear (w : R × R) : ((shear w).2,(shear w).2-(shear w).1) = w := by
  simp [shear]

def pair (x y : R) := (x*(x-y),2*y*(x+2*y))

theorem oddReturn (t : R) :
    rotate (pair 1 (1+2*t)) = (2*((1+2*t)*(3+4*t)),2*t) := by
  simp only [rotate, pair, Prod.mk.injEq]
  constructor <;> ring

theorem evenFirst (t : R) :
    rotate (pair 1 (2*t)) = (4*(t*(1+4*t)),2*t-1) := by
  simp only [rotate, pair, Prod.mk.injEq]
  constructor <;> ring

theorem evenSecond (a : R) :
    rotate (pair (4*a) 1) = (4*(1+2*a),4*(a*(1-4*a))) := by
  simp only [rotate, pair, Prod.mk.injEq]
  constructor <;> ring

theorem pencil (s t : R) :
    4*s*(4*t)-(-s+2*t)^2 = -s^2+20*s*t-4*t^2 := by ring

/-- Two copies of the odd return have odd difference multiplier. -/
theorem oddDiff (x y : R) :
    x*((1+2*y)*(3+4*y))-y*((1+2*x)*(3+4*x)) =
      (x-y)*(3-8*x*y) := by ring

theorem innerDiff (x y : R) :
    x*(1+4*x)*(2*y-1)-y*(1+4*y)*(2*x-1) =
      (x-y)*(-1-4*(x+y)+8*x*y) := by ring

theorem outerDiff (x y : R) :
    x*(1-4*x)*(1+2*y)-y*(1-4*y)*(1+2*x) =
      (x-y)*(1-4*(x+y)-8*x*y) := by ring

/-- Weight of the second return is the same as the binary word 10. -/
theorem carry (r : ℚ) : (0+(2+r)/2)/2 = (1+r/2)/2 := by ring

/-- Cached precision from the two non-leading rows. -/
theorem cached (n h : ℕ) (hn : 2 ≤ n) (hh : h ≤ n) :
    1 + min n (h+1) + max 1 (n-1-h) ≤ n+2 := by omega

/-- With fresh payment, one more skipped bucket is paid for by a lower cap. -/
theorem bucket (n k l j : ℕ) (h : n ≤ k*l) (hj : j*k ≤ n) :
    j*n + (n-j*k)*l ≤ n*l := by
  have h1 := Nat.mul_le_mul_left j h
  rw [← Nat.mul_assoc] at h1
  rw [Nat.sub_mul]
  have := Nat.mul_le_mul_right l hj
  omega

/-- The two child intervals of [a,a+l] still cover its sum with [b,b+m]
    when m is at least the gap l/4. -/
theorem coverSum (a b l m z : ℚ) (gap : l/4 ≤ m)
    (lo : a+b ≤ z) (hi : z ≤ a+l+(b+m)) :
    (a+b ≤ z ∧ z ≤ a+l/4+(b+m)) ∨
    (a+l/2+b ≤ z ∧ z ≤ a+l+(b+m)) := by
  by_cases h : z ≤ a+l/4+(b+m)
  · exact Or.inl ⟨lo,h⟩
  · exact Or.inr ⟨by linarith,hi⟩

theorem compareChildren (l m : ℚ) (h : m ≤ l) (g : l/4 ≤ m)
    (s : ℚ) (hs : s = l/4 ∨ s = l/2) : s/4 ≤ m ∧ m/4 ≤ s := by
  rcases hs with h' | h' <;> constructor <;> linarith

theorem numerator (a b c d : R) : (a*b)*(c*d) = (a*c)*(b*d) := by ring

#print axioms coverSum
#print axioms compareChildren
#print axioms pencil
#print axioms undoRotate
#print axioms undoShear
#print axioms oddReturn
#print axioms evenFirst
#print axioms evenSecond
#print axioms oddDiff
#print axioms innerDiff
#print axioms outerDiff
#print axioms carry
#print axioms cached
#print axioms bucket
end ATG.Feedback
