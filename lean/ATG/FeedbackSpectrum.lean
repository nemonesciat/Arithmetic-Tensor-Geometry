import ATG.Feedback

namespace ATG.FeedbackSpectrum

/-- A scalar monotone on one cycle must be its length. -/
theorem cycleValue (x d : ℝ) (h : 1 ≤ x) (he : x*x = d*x) : x = d := by
  exact mul_right_cancel₀ (show x ≠ 0 by linarith) he

/-- Equivariance propagates through all iterates. -/
theorem commuteIter {X Y : Type} (f : X → X) (g : Y → Y) (j : X → Y)
    (hj : ∀ x, j (f x) = g (j x)) (n : ℕ) (x : X) :
    j (f^[n] x) = g^[n] (j x) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hj, ih]

theorem periodTransfer {X Y : Type} (f : X → X) (g : Y → Y) (j : X → Y)
    (hj : ∀ x, j (f x) = g (j x)) (hs : Function.Surjective j)
    (n : ℕ) (hn : ∀ x, f^[n] x = x) (y : Y) : g^[n] y = y := by
  obtain ⟨x,rfl⟩ := hs y
  rw [← commuteIter f g j hj, hn]

theorem disjointRows {R : Type} [CommRing R] [IsDomain R] (a b : R)
    (hz : a*b = 0) (ha : a ≠ 0) : b = 0 := (mul_eq_zero.mp hz).resolve_left ha

/-- One fixed cyclic factor suffices after matching dimensions. -/
theorem copies (a b k n : ℕ) (hab : a ≤ b) :
    k*a^n ≤ k*b^n := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hab n)

/-- A product return of type 201 contributes 1 + 1/8 and passes on 1/8. -/
theorem word201 (r : ℚ) : (2+(0+(1+r)/2)/2)/2 = 9/8+r/8 := by ring

theorem word11 (r : ℚ) : (1+(1+r)/2)/2 = 3/4+r/4 := by ring

theorem triIntervals (x : ℚ) (lo : 1 ≤ x) (hi : x ≤ 2) :
    (1 ≤ 3/4+x/4 ∧ 3/4+x/4 ≤ 5/4) ∧
    (5/4 ≤ 9/8+x/8 ∧ 9/8+x/8 ≤ 11/8) ∧
    (3/2 ≤ 1+x/2 ∧ 1+x/2 ≤ 2) := by
  constructor
  · constructor <;> linarith
  · constructor <;> constructor <;> linarith

/- The norm obstruction from Q₂(sqrt 6), after primitive normalization. -/
/-- Input representatives 0,1,2,3 give all four square residues mod 16. -/
def residue (x : ℕ) := x*x % 16

def good (a b c d : ℕ) : Bool :=
  (a%2 == 0 && b%2 == 0 && c%2 == 0 && d%2 == 0) ||
  ((residue a + residue b) % 16 != (6*(residue c + residue d)) % 16)

set_option maxHeartbeats 10000000 in
theorem normSixteen : (List.range 4).all (fun a =>
    (List.range 4).all (fun b =>
      (List.range 4).all (fun c =>
        (List.range 4).all (fun d => good a b c d)))) = true := by
  decide +kernel

theorem determinant (a b c d : ℚ) :
    a^2*d^2-b^2*c^2 = (a*d-b*c)*(a*d+b*c) := by ring

theorem tree {X Y : Type} (m : X → X → X) (q : Y → Y → Y) (j : X → Y)
    (hj : ∀ x y, j (m x y) = q (j x) (j y)) (a b c d : X) :
    j (m (m a b) (m c d)) = q (q (j a) (j b)) (q (j c) (j d)) := by
  simp only [hj]

theorem zeroTwice (x : ℚ) : 1+(x/2) = (2+x)/2 := by ring

/-- Integer numerators for the two conjugate products at the critical axes. -/
def axisNorm (a b c d s : ℤ) :=
  (-5*a+2*b+2*(-5*c+2*d)-12*s*c)^2 - 6*(2*a+4*c-s*(-5*c+2*d))^2

theorem threePairs :
    (axisNorm 1 0 0 1 (-1), axisNorm 1 0 0 1 1) = (-95,1) ∧
    (axisNorm 1 (-1) 1 0 (-1), axisNorm 1 (-1) 1 0 1) = (19,115) ∧
    (axisNorm 0 1 (-1) 0 (-1), axisNorm 0 1 (-1) 0 1) = (-6,90) := by
  decide

theorem shearFamily (k : ℤ) :
    axisNorm 1 k 0 1 (-1) = (2*k-1)^2-96 ∧
    axisNorm 1 k 0 1 1 = (2*k-1)^2 := by
  unfold axisNorm
  constructor <;> ring

theorem ratioProduct (a b c d e f g h : ℝ) :
    ((a*e)*(d*h))/((b*f)*(c*g)) = (a*d/(b*c))*(e*h/(f*g)) := by
  rw [div_mul_div_comm]
  congr 1 <;> ring

#print axioms threePairs
#print axioms shearFamily
#print axioms ratioProduct
#print axioms tree
#print axioms cycleValue
#print axioms periodTransfer
#print axioms copies
#print axioms disjointRows
#print axioms triIntervals
#print axioms normSixteen
#print axioms determinant
end ATG.FeedbackSpectrum
