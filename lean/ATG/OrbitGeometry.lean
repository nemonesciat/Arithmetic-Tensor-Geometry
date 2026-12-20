import ATG.ReversibleGate

namespace ATG.OrbitGeometry

variable {K : Type*} [Field K]

/-- Exact exceptional parameter for the two-wire extension. -/
theorem regularPair (two : (2:K) ≠ 0) (d x z u v : K)
    (ok : 1+4*d^6 ≠ 0)
    (a : x^2+u^2 = 0)
    (b : z^2+v^2+2*d*x*v = 0)
    (c : 2*x*u+d*v^2 = 0)
    (e : 2*z*v = 0) :
    x = 0 ∧ z = 0 ∧ u = 0 ∧ v = 0 := by
  by_cases hv : v = 0
  · subst v
    simp [two] at b c
    rcases c with hx | hu
    · subst x; simp_all
    · subst u; simp_all
  have hz : z = 0 := by simpa [two,hv] using e
  subst z
  have ev : v = -2*d*x := by
    apply mul_right_cancel₀ hv
    linear_combination b
  have xn : x ≠ 0 := by
    intro h
    apply hv
    rw [ev,h]
    ring
  have eu : u = -2*d^3*x := by
    apply mul_left_cancel₀ (mul_ne_zero two xn)
    rw [ev] at c
    linear_combination c
  rw [eu] at a
  exfalso
  apply mul_ne_zero ok (pow_ne_zero 2 xn)
  linear_combination a

theorem badPair (d : K) (h : 1+4*d^6 = 0) :
    let x : K := 1
    let z : K := 0
    let u := -2*d^3
    let v := -2*d
    x^2+u^2 = 0 ∧ z^2+v^2+2*d*x*v = 0 ∧
    2*x*u+d*v^2 = 0 ∧ 2*z*v = 0 := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩
  · linear_combination h
  all_goals ring

/-- The additional term in the paired trilinear form is symmetric. -/
theorem mixed (d x v a b t s : K) :
    (d*(x*b+a*v))*s + (d*v*b)*t =
    (d*(t*b+a*s))*v + (d*s*b)*x := by ring

theorem noChange (x z d : K) :
    (x^2+(0:K)^2,z^2+0^2+2*d*x*0,2*x*0+d*0^2,2*z*0) =
    (x^2,z^2,(0:K),(0:K)) := by simp

theorem extraColumn (d x t : K) :
    (0:K)^2+t^2+2*d*x*t = t*(2*d*x+t) := by ring

theorem periodParity (m n : ℕ) :
    ((2*m+1)*(2*n+1)) % 2 = 1 ∧ (2*((2*m+1)*(2*n+1))) % 2 = 0 := by
  simp [Nat.mul_mod, Nat.add_mod]

#print axioms regularPair
#print axioms badPair
#print axioms mixed
#print axioms noChange
#print axioms extraColumn
#print axioms periodParity
end ATG.OrbitGeometry
