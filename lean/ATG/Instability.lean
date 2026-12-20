import ATG.VisibilityProgramme

namespace ATG.Instability

/-- One character coefficient per class, in cyclic order. -/
abbrev Row (R : Type) := R × R × R

variable {R : Type} [CommRing R]

/-- The linearized divided square at a class-constant state.
    a and b record the two shifts of the mixed product. -/
def linear (l : R) (a b x u : Row R) : Row R :=
  let (x₀,x₁,x₂) := x
  let (u₀,u₁,u₂) := u
  (l*x₀*u₀ + a.1*x₂*u₀ + b.1*x₀*u₂,
   l*x₁*u₁ + a.2.1*x₀*u₁ + b.2.1*x₁*u₀,
   l*x₂*u₂ + a.2.2*x₁*u₂ + b.2.2*x₂*u₁)

theorem single (l x d : R) (a b : Row R) :
    linear l a b (x,0,0) (d,0,0) = (l*x*d,0,0) := by
  simp [linear]

theorem switch (l x y d : R) (a b : Row R) :
    linear l a b (0,x*y,0) (linear l a b (x,y,0) (d,0,0)) =
      (0,l*b.2.1*x*y*d*(x+y),0) := by
  simp [linear]
  ring

theorem survives [IsDomain R] {l b x y d : R} (hl : l ≠ 0) (hb : b ≠ 0)
    (hx : x ≠ 0) (hy : y ≠ 0) (hd : d ≠ 0) (hs : x+y ≠ 0) :
    l*b*x*y*d*(x+y) ≠ 0 :=
  mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero hl hb) hx) hy) hd) hs

/-- Content accumulated by the normalized square up to a given depth. -/
def mass (s : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => 2 * mass s n + s n

def stop (s : ℕ → ℕ) (N n : ℕ) := if n < N then s n else 0

theorem commonPrefix (s : ℕ → ℕ) (N n : ℕ) (h : n ≤ N) :
    mass (stop s N) n = mass s n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [mass, mass, ih (by omega), stop, if_pos (by omega)]

theorem tail (s : ℕ → ℕ) (N k : ℕ) :
    mass (stop s N) (N+k) = 2^k * mass s N := by
  induction k with
  | zero => simp [commonPrefix]
  | succ k ih =>
    rw [← Nat.add_assoc, mass, stop, if_neg (by omega), ih, pow_succ]
    ring

theorem gap (s : ℕ → ℕ) (N : ℕ) (h : s N = 1) :
    mass s (N+1) = mass (stop s N) (N+1) + 1 := by
  rw [mass, h, mass, commonPrefix s N N (le_refl _), stop, if_neg (by omega), add_zero]

theorem cap (r h : ℕ) : min h r ≠ min h (r+1) ↔ r+1 ≤ h := by omega

#print axioms switch
#print axioms survives
#print axioms tail
#print axioms gap
end ATG.Instability
