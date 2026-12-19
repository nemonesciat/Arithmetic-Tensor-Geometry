import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Critical locus of the normalized ternary quadratic map. The parameter
of the critical cubic is t = 2p. All gradients here are explicit formulas. -/

namespace ATG.Critical
section
variable {R : Type} [CommRing R]

def row (p x z : R) := x * (p*x + z)

theorem row_increment (p x z u w s : R) :
    row p (x+s*u) (z+s*w) = row p x z +
      s*((2*p*x+z)*u+x*w) + s^2*row p u w := by
  unfold row
  ring

def jac (p x y z : R) : Matrix (Fin 3) (Fin 3) R :=
  !![2*p*x+z, 0, x; y, 2*p*y+x, 0; 0, z, 2*p*z+y]

def cubic (t x y z : R) := (t*x+z)*(t*y+x)*(t*z+y)+x*y*z

def half (p x y z : R) :=
  x*y*z + p*(x*x*y + y*y*z + z*z*x) +
  2*p^2*(x*y*y + y*z*z + z*x*x) + 4*p^3*x*y*z

theorem determinant (p x y z : R) :
    (jac p x y z).det = cubic (2*p) x y z := by
  rw [Matrix.det_fin_three]
  simp [jac, cubic]

theorem twice_half (p x y z : R) :
    (jac p x y z).det = 2*half p x y z := by
  rw [determinant]
  unfold cubic half
  ring

theorem reduction (x y z : R) : half 0 x y z = x*y*z := by
  simp [half]

def partialX (t x y z : R) := (t*(t*y+x)+(t*x+z))*(t*z+y)+y*z

theorem cubic_increment (t x y z s : R) :
    cubic t (x+s) y z = cubic t x y z +
      s * partialX t x y z + s^2*t*(t*z+y) := by
  unfold cubic partialX
  ring

theorem gradient_identity (t x y z : R) :
    x * partialX t x y z - cubic t x y z = t * (x^2-y*z) * (t*z+y) := by
  unfold cubic partialX
  ring

def Singular (t x y z : R) : Prop :=
  cubic t x y z = 0 ∧ partialX t x y z = 0 ∧
  partialX t y z x = 0 ∧ partialX t z x y = 0

lemma Singular.rot {t x y z : R} (h : Singular t x y z) : Singular t y z x :=
  ⟨(show cubic t y z x = cubic t x y z by unfold cubic; ring).trans h.1,
    h.2.2.1,h.2.2.2,h.2.1⟩

theorem projection (t x y : R) :
    (2*t*(t+y)*x + (t+y)*(t^2*y+1) + y)^2 - 4*t*(t+y)*cubic t x y 1 =
      t^4*y^4 + 2*t^5*y^3 + ((t^3)^2-2*t^3+4)*y^2 + 2*t*(2-t^3)*y + t^2 := by
  unfold cubic
  ring

def quarticI (a b c d e : R) := 12*a*e - 3*b*d + c^2

def quarticJ (a b c d e : R) := 72*a*c*e + 9*b*c*d - 27*a*d^2 - 27*e*b^2 - 2*c^3

def invI (t : R) :=
  let q := t^3
  quarticI (t^4) (2*t^5) (q^2-2*q+4) (2*t*(2-q)) (t^2)

def invJ (t : R) :=
  let q := t^3
  quarticJ (t^4) (2*t^5) (q^2-2*q+4) (2*t*(2-q)) (t^2)

theorem invariant_I (t : R) :
    invI t = (t^3)^4 + 8*(t^3)^3 - 16*t^3 + 16 := by
  unfold invI quarticI
  ring

theorem discriminant_identity (t : R) :
    4*(invI t)^3 - (invJ t)^2 = 27*256*(t^3)^3*(t^3-1)^2*(t^3+8) := by
  unfold invI invJ quarticI quarticJ
  ring

#print axioms discriminant_identity
end

variable {K : Type} [Field K] {t x y z : K}

lemma Singular.eqn (h : Singular t x y z) (ht : t ≠ 0) :
    x^2 = y*z ∨ t*z+y = 0 := by
  have e := gradient_identity t x y z
  rw [h.1,h.2.1,mul_zero,sub_zero] at e
  simpa [ht, sub_eq_zero] using (mul_eq_zero.mp e.symm)

lemma Singular.edge (h : Singular t 0 y z) (ht : t ≠ 0) : y = 0 ∧ z = 0 := by
  rcases h.rot.eqn ht with e | e
  · have hy : y = 0 := by simpa using e
    subst y
    have hz := h.2.1
    simp [partialX,ht] at hz
    exact ⟨rfl,by tauto⟩
  · have hz : z = 0 := by simpa using e
    subst z
    have hy := h.2.2.2
    simp [partialX,ht] at hy
    exact ⟨by tauto,rfl⟩

lemma Singular.torus (h : Singular t x y z) (ht : t ≠ 0)
    (hx : x ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) : x^2 = y*z := by
  rcases h.eqn ht with e | e
  · exact e
  · have hF := h.1
    simp [cubic,e,hx,hy,hz] at hF

theorem singular_parameter (h : Singular t x y z) (ht : t ≠ 0)
    (hx : x ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) :
    (t^3-1)^2*(t^3+8) = 0 := by
  have ex := h.torus ht hx hy hz
  have ez := h.rot.rot.torus ht hz hx hy
  have hz3 : z^3 = x^3 := by linear_combination z * ez - x * ex
  have ha : (t*x+z)^3 = -x^3 := by
    apply mul_right_cancel₀ (mul_ne_zero hy hz)
    calc
      (t*x+z)^3*(y*z) = (t*x+z)*((t*x+z)*y)*((t*x+z)*z) := by ring
      _ = (t*x+z)*((t*y+x)*x)*((t*z+y)*x) := by
        rw [show (t*x+z)*y = (t*y+x)*x by linear_combination -ex,
          show (t*x+z)*z = (t*z+y)*x by linear_combination ez]
      _ = -x^3*(y*z) := by
        have e := h.1
        unfold cubic at e
        linear_combination x^2 * e
  have e1 : (t^3+2) * x^3 = -3*t*x*z*(t*x+z) := by
    linear_combination ha - hz3
  have e2 := congrArg (fun a : K => a^3) e1
  dsimp at e2
  simp only [mul_pow,hz3,ha] at e2
  apply mul_right_cancel₀ (pow_ne_zero 9 hx)
  rw [zero_mul]
  linear_combination e2

theorem no_singularity (ht : t ≠ 0) (hc : (t^3-1)^2*(t^3+8) ≠ 0)
    (h : Singular t x y z) : x = 0 ∧ y = 0 ∧ z = 0 := by
  by_cases hx : x = 0
  · subst x
    exact ⟨rfl,h.edge ht⟩
  by_cases hy : y = 0
  · subst y
    exact (hx (h.rot.edge ht).2).elim
  by_cases hz : z = 0
  · subst z
    exact (hx (h.rot.rot.edge ht).1).elim
  exact (hc (singular_parameter h ht hx hy hz)).elim

theorem smooth_normalized [CharZero K] (p : ℕ) (hp : 2 ≤ p)
    (h : Singular (2*(p:K)) x y z) : x = 0 ∧ y = 0 ∧ z = 0 := by
  have h1 : 2*p ≠ 0 := by omega
  have h2 : (2*p)^3 ≠ 1 := by
    have h4 := Nat.pow_le_pow_left (show 4 ≤ 2*p by omega) 3
    omega
  have h3 : (2*p)^3+8 ≠ 0 := by omega
  exact no_singularity (by exact_mod_cast h1)
    (mul_ne_zero (pow_ne_zero _ (sub_ne_zero.mpr (by exact_mod_cast h2)))
      (by exact_mod_cast h3)) h

#print axioms determinant
#print axioms smooth_normalized
end ATG.Critical
