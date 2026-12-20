import ATG.Origins

namespace ATG.OutputGrowth

/-- A prefix decomposes into an initial word and a word from the shifted state. -/
theorem splitPrefix (d n m : ℕ) (word : ℕ → ℕ → ℕ) (x : ℕ)
    (step : ∀ i k, word i (k+1) = d * word i k + word (i+k) 1)
    (start : ∀ i, word i 0 = 0) :
    word x (n+m) = d^m * word x n + word (x+n) m := by
  induction m with
  | zero => simp [start]
  | succ m ih =>
    rw [← Nat.add_assoc, step, ih, step (x+n) m, pow_succ]
    ring

/-- Twice the final third gap in the linear part of the countdown. -/
theorem highGap (k h c : ℕ) (hk : 2 ≤ k) (hc : h ≤ c) :
    2 * OpenGrowth.finish k h c + 2*h = 2*c + k*h*(h+1) := by
  induction h generalizing c with
  | zero => simp [OpenGrowth.finish]
  | succ h ih =>
    have hb := Nat.mul_le_mul_left k hc
    have hp := Nat.mul_le_mul_right (h+1) hk
    rw [OpenGrowth.finish, min_eq_right (by omega)]
    specialize ih (c+(k*(h+1)-1)) (by omega)
    have eqn : 2*(c+(k*(h+1)-1))+2 = 2*c + 2*(k*(h+1)) := by omega
    have alg : k*(h+1)*(h+1+1) = k*h*(h+1)+2*(k*(h+1)) := by ring
    omega

variable {R : Type} [CommRing R]

theorem secondChart (u v : R) :
    Origins.cyclic (1,16*u,2*v) =
      (2*(1+v),16*(u*(1+32*u)),8*v*(v+4*u)) := by
  simp only [Origins.cyclic, Prod.mk.injEq]
  exact ⟨by ring,by ring,by ring⟩

theorem chartTwo (u v a b t : R)
    (hx : 1+v = 4*b*(u*(1+8*u)))
    (hz : v*(v+u) = t*a*(u*(1+8*u))) :
    let D := u*(1+8*u)
    Origins.cyclic (1,4*u,2*v) = (4*D*(2*b),4*D,4*D*(2*t*a)) := by
  rw [Origins.shell]
  simp only [Prod.mk.injEq]
  exact ⟨by rw [hx]; ring, trivial, by rw [show 8*v*(v+u) = 8*(v*(v+u)) by ring, hz]; ring⟩

theorem chartFour (u v a b t : R)
    (hx : 1+v = 4*t*a*(v*(v+4*u)))
    (hy : u*(1+32*u) = b*(v*(v+4*u))) :
    let E := v*(v+4*u)
    Origins.cyclic (1,16*u,2*v) = (8*E*(t*a),8*E*(2*b),8*E) := by
  rw [secondChart]
  simp only [Prod.mk.injEq]
  exact ⟨by rw [hx]; ring, by rw [hy]; ring, by ring⟩

/-- If total gaps are at most the reserve, that bound persists. -/
theorem reserve (s g s' g' : ℕ) (hs : s ≤ g) (hu : 2*s' ≤ 5*s+6)
    (hg : 3*g+9 ≤ g') : s' ≤ g' := by omega

theorem mixedHigher (m r w g : ℕ) (hr : r ≤ m+g) (hw : m+g ≤ w)
    : 4*r+1 < 3*r+w+10 := by omega

/-- All projective residue directions at two are units for this multiplier. -/
theorem primitiveFactor (x y : ZMod 2) (h : x ≠ 0 ∨ y ≠ 0) :
    x^2 + x*y + y^2 = 1 := by
  revert h
  revert y
  revert x
  decide

def exitBins : ℕ → ℕ
  | 0 => 1
  | n+1 => exitBins n + 2^n

theorem exitCount (n : ℕ) : exitBins n = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [exitBins, ih, pow_succ]; ring

theorem intermediate (n : ℕ) : 2^(n+1) + exitBins n = 3*2^n := by
  rw [exitCount, pow_succ]
  ring

theorem strictGap (k h a b : ℕ) (hab : a < b) :
    OpenGrowth.finish k h a < OpenGrowth.finish k h b := by
  induction h generalizing a b with
  | zero => simpa [OpenGrowth.finish] using hab
  | succ h ih =>
    rw [OpenGrowth.finish, OpenGrowth.finish]
    apply ih
    have := Nat.mul_le_mul_left k (Nat.le_of_lt hab)
    omega

theorem laterFirst (k h c : ℕ) :
    OpenGrowth.finish k h c ≤ OpenGrowth.finish k (h+1) c := by
  rw [OpenGrowth.finish]
  rcases Nat.eq_or_lt_of_le (Nat.le_add_right c (min (k*c) (k*(h+1)-1))) with he | ht
  · exact le_of_eq (congrArg (OpenGrowth.finish k h) he)
  · exact le_of_lt (strictGap k h _ _ ht)

#print axioms strictGap
#print axioms laterFirst
#print axioms primitiveFactor
#print axioms intermediate
#print axioms splitPrefix
#print axioms highGap
#print axioms chartTwo
#print axioms chartFour
#print axioms reserve
#print axioms mixedHigher
end ATG.OutputGrowth
