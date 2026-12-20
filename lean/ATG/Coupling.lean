import ATG.MemoryLearning

namespace ATG.Coupling

def step (a : ℤ) (P : ℤ → ℤ) (z : ℤ × ℤ) : ℤ × ℤ :=
  (a*z.1, z.2 + P z.1)

theorem telescope (a : ℤ) (P g : ℤ → ℤ)
    (h : ∀ x, P x = g (a*x) - g x) (x y : ℤ) (n : ℕ) :
    (step a P)^[n] (x,y) = (a^n*x, y + g (a^n*x) - g x) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [step, h, pow_succ', mul_assoc, Prod.mk.injEq]
    exact ⟨trivial, by ring⟩

theorem fixedObstruction (a m x : ℤ) (P g : ℤ → ℤ)
    (compat : ∀ u v, m ∣ u-v → m ∣ g u - g v)
    (base : m ∣ a*x-x) (move : ¬m ∣ P x) :
    ¬ (∀ t, P t = g (a*t) - g t) := by
  intro h
  apply move
  rw [h]
  exact compat _ _ base

theorem oneMark (x y : ℤ) (n : ℕ) :
    (step 4 (fun _ => 0))^[n] (step 4 (fun t => 3*t) (x,y)) =
      (4^(n+1)*x, y+3*x) := by
  change (step 4 (fun _ => 0))^[n] (4*x,y+3*x) = _
  rw [telescope 4 (fun _ => 0) (fun _ => 0) (by simp)]
  simp [pow_succ, mul_assoc]

theorem period (m n : ℤ) (k : ℕ) :
    (3:ℤ)^(k+1) ∣ 3*m - 3*n ↔ (3:ℤ)^k ∣ m-n := by
  rw [pow_succ', ← mul_sub, mul_dvd_mul_iff_left (by decide : (3:ℤ) ≠ 0)]

theorem pairBound (m u v : ℤ) (gap : ¬m ∣ u-v) :
    ¬m ∣ u ∨ ¬m ∣ v := by
  by_cases h : m ∣ u
  · exact Or.inr (fun hv => gap (dvd_sub h hv))
  · exact Or.inl h

#print axioms telescope
#print axioms fixedObstruction
#print axioms oneMark
#print axioms period
#print axioms pairBound
/-- A radial update and an additive clock in a homogeneous chart. -/
def clock (u : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ :=
  (u.1*u.2.1, u.2.1*(u.2.1+u.1), u.2.2^2)

def readPhase (u : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ :=
  (u.1*u.2.1, u.2.1^2, u.2.2^2)

def advance (u : ℤ × ℤ × ℤ) : ℤ × ℤ × ℤ :=
  (u.1^2, u.1*(u.2.1+u.1), u.2.2^2)

def radial (b : ℕ) : ℕ → ℤ
  | 0 => 1
  | n+1 => ((n : ℤ)+1)^b * (radial b n)^2^b

theorem clockOrbit (p : ℤ) (n : ℕ) :
    clock^[n] (1,1,p) =
      (radial 1 n, ((n : ℤ)+1)*radial 1 n, p^(2^n)) := by
  induction n with
  | zero => simp [radial]
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [clock, radial, Nat.cast_succ, pow_succ 2 n, pow_mul]
    apply Prod.ext
    · ring
    exact Prod.ext (by ring) (by ring)

theorem mixedOrbit (p : ℤ) (n : ℕ) :
    (advance ∘ readPhase)^[n] (1,1,p) =
      (radial 2 n, ((n : ℤ)+1)*radial 2 n, p^(4^n)) := by
  induction n with
  | zero => simp [radial]
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [Function.comp_apply, advance, readPhase, radial, Nat.cast_succ,
      pow_succ 4 n, pow_mul]
    apply Prod.ext
    · ring
    exact Prod.ext (by ring) (by ring)

theorem separatePhases (m u v : ℤ) (h : ¬m ∣ u-v) :
    ∃ t : ℤ, m ∣ u+t ∧ ¬m ∣ v+t := by
  refine ⟨-u, by simp, fun e => h ?_⟩
  convert dvd_neg.mpr e using 1
  ring

#print axioms clockOrbit
#print axioms mixedOrbit
#print axioms separatePhases
end ATG.Coupling
