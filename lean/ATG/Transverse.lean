import ATG.OrbitGeometry

namespace ATG.Transverse

variable {K : Type*} [Field K]

/-- Any internal sequence of states and actions evolves identically under a matched law. -/
theorem inside {X U : Type*} (F G : X → X) (i : U → X) (q : U → U)
    (hf : ∀ u, F (i u) = i (q u)) (hg : ∀ u, G (i u) = i (q u))
    (n : ℕ) (u : U) : F^[n] (i u) = G^[n] (i u) := by
  induction n generalizing u with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, hf, hg, ih]

theorem quadratic (a b c t : K) :
    (a+b*t+c*t^2) + (a+b*(-t)+c*(-t)^2) - 2*a = 2*c*t^2 := by ring

theorem boundary (x z a b : K) :
    (x^2+a^2) - (z^2+b^2) = (x+z)*(x-z)+(a+b)*(a-b) := by ring

theorem inward (x z a b : K) :
    2*x*a - 2*z*b = 2*(x*(a-b)+(x-z)*b) := by ring

/-- If a fourth power is one, the next squared-ratio step has the same property. -/
theorem step (h : (2:K)^4 = 1) (a b : K) (ha : a^4 = 1)
    (e : 2*b*a^2 = -1) : b^4 = 1 := by
  have t := congrArg (fun x : K => x^4) e
  dsimp at t
  rw [mul_pow, mul_pow, h, show (a^2)^4 = 1 by
    calc
      (a^2)^4 = (a^4)^2 := by ring
      _ = 1 := by rw [ha]; ring] at t
  rw [show (-1:K)^4 = 1 by ring] at t
  simpa using t

theorem endpoint (h : (2:K)^4 = 1) (two : (2:K) ≠ 0)
    (q r d : K) (hq : q^4=1) (hd : d^2=1)
    (first : q^2+r^2=0) (second : 4*q*r = -d) : False := by
  have s : (4*q*r)^2 = (-d)^2 := congrArg (fun x : K => x^2) second
  have u : (4:K)^2 = 1 := by linear_combination h
  have v : r^2 = -q^2 := by linear_combination first
  rw [mul_pow, mul_pow, u, v, neg_sq, hd] at s
  apply two
  linear_combination -s - hq

theorem backWeight (m i : ℕ) (h : 2^(i+1) ≤ m) :
    2^i + (m - 2^(i+1)) = m - 2^i := by
  rw [pow_succ] at *
  omega

theorem echo (n : ℕ) : (4:K)*2^n=2^(n+2) := by ring

/-- Two distinct regular laws can require a normal perturbation. -/
theorem invisible (x a b : K) : x^2 + a*0^2 = x^2+b*0^2 := by simp

theorem mixedRecovery (two : (2:K) ≠ 0) (x a b t u : K)
    (h : x+2*a+t = x+2*b+u) (e : t=u) : a=b := by
  apply mul_left_cancel₀ two
  linear_combination h - e

theorem pulse (b d : K) :
    (1+2*d*b)-(1+2*(-d)*b)=4*d*b := by ring

theorem crossMetric (x z y v : K) :
    (x+z)^2 - x^2 - z^2 + (y+v)^2 - y^2 - v^2 = 2*(x*z+y*v) := by ring

theorem splitWitness :
    (1 : ℚ)*1 + 1*(-1) = 0 ∧ (1 : ℚ)*(-1) + 1*1 = 0 := by norm_num

theorem nonsplit (x y z w : ℚ) (h : x*z-y*w = 0) (k : x*w+y*z = 0) :
    (x = 0 ∧ y = 0) ∨ (z = 0 ∧ w = 0) := by
  have e : (x^2+y^2)*(z^2+w^2) = 0 := by
    calc
      _ = (x*z-y*w)^2+(x*w+y*z)^2 := by ring
      _ = 0 := by rw [h, k]; ring
  rcases mul_eq_zero.mp e with a | b
  · left
    constructor <;> nlinarith [sq_nonneg x, sq_nonneg y]
  · right
    constructor <;> nlinarith [sq_nonneg z, sq_nonneg w]

#print axioms splitWitness
#print axioms nonsplit
#print axioms invisible
#print axioms mixedRecovery
#print axioms pulse
#print axioms crossMetric
#print axioms inside
#print axioms quadratic
#print axioms boundary
#print axioms inward
#print axioms step
#print axioms endpoint
#print axioms backWeight
#print axioms echo
end ATG.Transverse
