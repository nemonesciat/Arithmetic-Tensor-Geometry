import ATG.Accessible

namespace ATG.ReversibleGate

variable {K : Type*} [Field K]

/-- The control-one chart of the regularity proof. -/
theorem chart (two : (2 : K) ≠ 0) (a b u v w : K)
    (hu : 1 - 2*u^2 = 0)
    (ha : a^2 + b - a + v^2 = 0) (hb : b^2 + a - b + w^2 = 0)
    (hc : 2*u + (b-a)*(v-w) = 0)
    (hv : (2*a-1)*v+w = 0) (hw : (2*b-1)*w+v = 0) : False := by
  have nz : 2*u ≠ 0 := by
    intro h
    apply one_ne_zero (α := K)
    linear_combination hu + u*h
  let t := 1-2*a
  let s := 1-2*b
  have wt : w = t*v := by unfold t; linear_combination hv
  have vn : v ≠ 0 := by
    intro h
    apply nz
    simpa [wt,h] using hc
  have ts : t*s = 1 := by
    apply mul_right_cancel₀ vn
    rw [wt] at hw
    unfold s
    linear_combination -hw
  have A : 4*v^2+t^2+1-2*s = 0 := by
    unfold s t
    linear_combination 4*ha
  have B : 4*(t*v)^2+s^2+1-2*t = 0 := by
    rw [wt] at hb
    unfold s t at *
    linear_combination 4*hb
  have poly : (1-t^2)*(1+t^2)^2 = 0 := by
    linear_combination t^2*B - t^4*A - (t*s+1+2*t^3)*ts
  rcases mul_eq_zero.mp poly with h | h
  · have eq : t = s := by linear_combination -s*h - t*ts
    have ba : b-a = 0 := by
      apply mul_left_cancel₀ two
      unfold t s at eq
      linear_combination eq
    apply nz
    simpa [ba] using hc
  · have h2 : 1+t^2 = 0 := by simpa using h
    have st : s = -t := by linear_combination s*h2 - t*ts
    have ba : b-a = t := by
      apply mul_left_cancel₀ two
      unfold t s at *
      linear_combination -st
    have tv : 2*v^2 = -t := by
      apply mul_left_cancel₀ two
      linear_combination A - h2 + 2*st
    have hU : 2*u = -(t*(1-t)*v) := by
      rw [ba,wt] at hc
      linear_combination hc
    have e : (2*u)^2 = 1 := by
      rw [hU, neg_sq, mul_pow, mul_pow, show (1-t)^2 = -2*t by linear_combination h2,
        show t^2 = -1 by linear_combination h2]
      linear_combination t*tv - h2
    apply one_ne_zero (α := K)
    linear_combination 2*hu + e

/-- No projective base point over any field of characteristic other than two. -/
theorem regular (two : (2 : K) ≠ 0) (c a b u v w : K)
    (hu : c^2 - 2*u^2 = 0)
    (ha : a^2 + c*(b-a) + v^2 = 0) (hb : b^2 + c*(a-b) + w^2 = 0)
    (hc : 2*c*u + (b-a)*(v-w) = 0)
    (hv : (2*a-c)*v+c*w = 0) (hw : (2*b-c)*w+c*v = 0) :
    c = 0 ∧ a = 0 ∧ b = 0 ∧ u = 0 ∧ v = 0 ∧ w = 0 := by
  by_cases h : c = 0
  · subst c
    simp [two] at hu ha hb hv hw
    have kill (x y : K) (e : x^2 + y^2 = 0) (k : x = 0 ∨ y = 0) :
        x = 0 ∧ y = 0 := by
      rcases k with h' | h' <;> subst_vars <;> simp_all
    obtain ⟨h₁,h₂⟩ := kill a v ha hv
    obtain ⟨h₃,h₄⟩ := kill b w hb hw
    exact ⟨rfl,h₁,h₃,hu,h₂,h₄⟩
  · exfalso
    apply chart two (a/c) (b/c) (u/c) (v/c) (w/c)
    · field_simp; linear_combination hu
    · field_simp; linear_combination ha
    · field_simp; linear_combination hb
    · field_simp; linear_combination hc
    · field_simp; linear_combination hv
    · field_simp; linear_combination hw

theorem swapOnBits [DecidableEq K] (c a b : K) (ha : a^2 = a) (hb : b^2 = b)
    (hc : c = 0 ∨ c = 1) :
    (c^2, a^2+c*(b-a), b^2+c*(a-b)) =
      if c = 0 then (c,a,b) else (c,b,a) := by
  rcases hc with h|h <;> subst c <;> simp [ha,hb]

theorem pairMetric (a b c d : K) :
    (a+b)*(c+d) - (a-b)*(c-d) = 2*(a*d+b*c) := by ring

theorem mix {R : Type*} [CommRing R] (p x y a b : R) (hp : p^2 = 0) :
    (x+p*y)*(a+p*b) + (y-p*x)*(b-p*a) = x*a+y*b := by
  linear_combination (x*a + y*b)*hp

#print axioms swapOnBits
#print axioms pairMetric
#print axioms mix
#print axioms regular
end ATG.ReversibleGate
