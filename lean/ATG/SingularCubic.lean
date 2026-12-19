import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
A ternary quadratic net at a marked ramification point in characteristic zero.
The input/output changes putting the point at [1:0:0] and the rows into the
following chart are justified separately in the paper. The three rows are

  x² + u y² + v yz + w z²,   k xy + a y² + b yz + c z²,   d y² + e yz + f z².

Here k=0 is the rank-one case and k=1 gives the rank-two case.
-/

namespace ATG.SingularCubic
section
variable {R : Type} [CommRing R]

def row (p q u v w x y z : R) := p*x^2 + q*x*y + u*y^2 + v*y*z + w*z^2

theorem row_increment (p q u v w x y z l m n s : R) :
    row p q u v w (x+s*l) (y+s*m) (z+s*n) = row p q u v w x y z +
      s*((2*p*x+q*y)*l + (q*x+2*u*y+v*z)*m + (v*y+2*w*z)*n) +
      s^2*row p q u v w l m n := by
  unfold row
  ring

def jac (u v w k a b c d e f x y z : R) : Matrix (Fin 3) (Fin 3) R :=
  !![2*x, 2*u*y+v*z, v*y+2*w*z;
     k*y, k*x+2*a*y+b*z, b*y+2*c*z;
     0, 2*d*y+e*z, e*y+2*f*z]

def linear (k e f y z : R) := 2*k*(e*y+2*f*z)

def binary (a b c d e f y z : R) :=
  (2*a*y+b*z)*(e*y+2*f*z) - (b*y+2*c*z)*(2*d*y+e*z)

def tailTerm (u v w k d e f y z : R) :=
  k*y*((v*y+2*w*z)*(2*d*y+e*z) - (2*u*y+v*z)*(e*y+2*f*z))

/-- The coefficient of s is the directional derivative on the chart x=1. -/
theorem expansion (u v w k a b c d e f s y z : R) :
    (jac u v w k a b c d e f 1 (s*y) (s*z)).det =
      s*linear k e f y z + 2*s^2*binary a b c d e f y z +
        s^3*tailTerm u v w k d e f y z := by
  rw [Matrix.det_fin_three]
  simp [jac, linear, binary, tailTerm]
  ring

theorem rank_one (u v w a b c d e f x y z : R) :
    (jac u v w 0 a b c d e f x y z).det =
      2*x*binary a b c d e f y z := by
  rw [Matrix.det_fin_three]
  simp [jac, binary]
  ring

theorem rank_two (u v w k a b c d x y z : R) :
    (jac u v w k a b c d 0 0 x y z).det =
      2*d*y*(k*y*(v*y+2*w*z)-2*x*(b*y+2*c*z)) := by
  rw [Matrix.det_fin_three]
  simp [jac]
  ring

end

variable {K : Type} [Field K] [CharZero K]

/-- Both affine partial derivatives of the Jacobian determinant vanish. -/
def Singular (k e f : K) : Prop := linear k e f 1 0 = 0 ∧ linear k e f 0 1 = 0

theorem singular_cases {k e f : K} (h : Singular k e f) :
    k = 0 ∨ (e = 0 ∧ f = 0) := by
  by_cases hk : k = 0
  · exact Or.inl hk
  right
  have h2 : (2:K) ≠ 0 := by norm_num
  simpa [Singular, linear, mul_eq_zero, hk, h2] using h

/-- An explicit linear factor times a quadratic in each singular case. -/
theorem singular_factor (u v w k a b c d e f : K) (h : Singular k e f) :
    (k = 0 ∧ ∀ x y z, (jac u v w k a b c d e f x y z).det =
      2*x*binary a b c d e f y z) ∨
    (k ≠ 0 ∧ e = 0 ∧ f = 0 ∧ ∀ x y z,
      (jac u v w k a b c d e f x y z).det =
        2*d*y*(k*y*(v*y+2*w*z)-2*x*(b*y+2*c*z))) := by
  by_cases hk : k = 0
  · subst k
    exact Or.inl ⟨rfl,rank_one u v w a b c d e f⟩
  obtain ⟨rfl,rfl⟩ := (singular_cases h).resolve_left hk
  exact Or.inr ⟨hk,rfl,rfl,rank_two u v w k a b c d⟩

#print axioms singular_factor

/-- The coefficients of a second line are constrained by the missing YZ
term and the two mixed coefficients in the net. This works in any characteristic. -/
theorem line_locus {R : Type*} [CommRing R] (a b c u v : R) :
    (Matrix.det !![(0:R), c, b; c, -u*b, a; b, a, -v*c]) =
      u*b^3 + v*c^3 + 2*a*b*c := by
  rw [Matrix.det_fin_three]
  simp
  ring

#print axioms line_locus

section Return
variable {R : Type*} [CommRing R]

/-- Coordinates are x, y and s = y + z. The signs lift the reduced
maps in the lattice cycle of trial 133. -/
def firstStep (x y s : R) := (x*(x+y), x*s, x^2)
def middleStep (x y s : R) := (x*y, x*s, x^2)
def lastStep (x y s : R) := (x*y, x*s-y^2, x^2)
def shortY (x y s : R) := s*(x+y)-x^2

theorem cycle_factor (x y s : R) :
    let u := firstStep x y s
    let v := middleStep u.1 u.2.1 u.2.2
    let a := (x^2*(x+y))^2
    lastStep v.1 v.2.1 v.2.2 = (a*(x*s), a*shortY x y s, a*s^2) := by
  simp only [firstStep, middleStep, lastStep, shortY, Prod.mk.injEq]
  exact ⟨by ring, by ring, by ring⟩

theorem conic_seed (a b : R) :
    (a*b)^2 + (-b^2)*a^2 = 0 := by ring

theorem two_cycles (x y s : R) (h : x^2+y*s = 0) (hc : (3:R) = 0) :
    (x*s)*s^2 + shortY (x*s) (shortY x y s) (s^2) = 0 := by
  unfold shortY
  calc
    _ = s^2 * (x^2+y*s+3*(x*s-x^2)) := by ring
    _ = 0 := by rw [h,hc]; ring

#print axioms cycle_factor
#print axioms two_cycles
end Return

/-- The integral split model with a non-unimodular marked input. -/
theorem square_transport {R : Type*} [CommRing R] (p x y z : R) :
    p*x^2+p*y^2+p*(2*x*y+2*p*(x+y)*z+p^2*z^2) =
      p*(x+y+p*z)^2 := by ring

/-- If a normalizing relation forces one extra division, the
composition rule transports that scalar with the next degree. -/
theorem scalar_transport {R : Type*} [CommRing R] (p x : R) (a b d : ℕ) :
    p^b * (p^a*x)^d = p^(a*d+b)*x^d := by
  rw [mul_pow, pow_add, pow_mul]
  ring

#print axioms square_transport
#print axioms scalar_transport
end ATG.SingularCubic
