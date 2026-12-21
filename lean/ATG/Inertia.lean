import ATG.Transport

namespace ATG.Inertia

-- Polynomial certificates only. The fields and variational arguments are analytic.
theorem squareGap (u f : ℚ) :
    (u^2 + f^2)/2 = u*f + (u-f)^2/2 := by ring

theorem massShell (e p m v : ℚ) (hp : p = e*v)
    (he : e^2*(1-v^2) = m^2) : e^2-p^2 = m^2 := by
  rw [hp]
  linarith

theorem movingSquare (a b v : ℚ) :
    a^2+b^2-2*v*a*b = (a-v*b)^2+(1-v^2)*b^2 := by ring

theorem widthDual (mu w t l : ℚ) (h : mu*w = 2*t) :
    mu*(l*w/2) = l*t := by
  rw [show mu*(l*w/2) = l*(mu*w)/2 by ring, h]
  ring

theorem tiltContact (z c j a : ℚ) (h : a*(3*c+j)=3*c) :
    z*((3*c*(1-z)+j)*(1+a*z)-(3*c+j)) = -3*c*a*z^3 := by
  have ht := ATG.Transport.thresholdExpansion z c j a
  rw [h] at ht
  linarith [congrArg (fun t : ℚ => z*t) ht]

theorem radiusReserve (z c A d : ℚ) (hz : 0 ≤ z)
    (hs : 52*c*z ≤ A) (hd : 4*d ≤ A*z) :
    A*z^2/4 ≤ A*z^2-26*c*z^3-d*z := by
  linarith [mul_le_mul_of_nonneg_right hs (sq_nonneg z),
            mul_le_mul_of_nonneg_right hd hz]

theorem probePair (f t : ℚ) :
    (1+t)*f-(1-t)*f=2*t*f := by ring

theorem polarization (a b c : ℚ) :
    (a+2*b+c)-(a-2*b+c)=4*b := by ring

#print axioms tiltContact
#print axioms radiusReserve
-- An equivariant singleton cannot select a positive length on fixed data.
theorem fixedScale (r s : ℚ) (h : r = s*r) (hs : s ≠ 1) : r = 0 := by
  have h0 : (s-1)*r = 0 := by linarith
  exact (mul_eq_zero.mp h0).resolve_left (sub_ne_zero.mpr hs)

theorem pairThreshold (m e gap : ℚ) (h : 2*(m-gap) ≤ e) :
    2*m ≤ e+2*gap := by linarith

theorem recoverMetric (a g : ℚ) (ha : a ≠ 0) :
    a*(g/a) = g := by field_simp

theorem inverseGauge (r a g : ℚ) (ha : a ≠ 0) :
    (r*a)*(r*g/a) = r^2*g := by
  field_simp

#print axioms fixedScale
end ATG.Inertia
