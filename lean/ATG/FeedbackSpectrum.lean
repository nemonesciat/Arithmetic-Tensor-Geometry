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

/-- Stabilizer of a simultaneous observation. -/
def fixes {H X : Type} (a : H → X → X) (h : H) : Prop := ∀ x, a h x = x

theorem jointKernel {H X Y : Type} [Nonempty X] [Nonempty Y]
    (a : H → X → X) (b : H → Y → Y) (h : H) :
    fixes (fun g (p : X × Y) => (a g p.1, b g p.2)) h ↔
      fixes a h ∧ fixes b h := by
  obtain ⟨x⟩ := ‹Nonempty X›
  obtain ⟨y⟩ := ‹Nonempty Y›
  constructor
  · intro k
    exact ⟨fun t => congrArg Prod.fst (k (t,y)), fun t => congrArg Prod.snd (k (x,t))⟩
  · rintro ⟨u,v⟩ ⟨r,s⟩
    exact Prod.ext (u r) (v s)

theorem testTransfer {H X Y : Type} (a : H → X → X) (b : H → Y → Y)
    (j : Y → X) (sur : Function.Surjective j)
    (eqv : ∀ g y, j (b g y) = a g (j y)) (h : H) (k : fixes b h) :
    fixes a h := by
  intro x
  obtain ⟨y,rfl⟩ := sur x
  rw [← eqv, k]

/-- One orbit can map to a requested point exactly under stabilizer inclusion.
    The conclusion encodes well-definedness on representatives. -/
theorem orbitLabels {H X Y : Type} [Group H] [MulAction H X] [MulAction H Y]
    (x : X) (y : Y) :
    (∀ g : H, g • y = y → g • x = x) ↔
    (∀ g h : H, g • y = h • y → g • x = h • x) := by
  constructor
  · intro sub g h eq
    have t := sub (h⁻¹*g) (by rw [mul_smul, eq, inv_smul_smul])
    rw [mul_smul] at t
    exact (inv_smul_eq_iff.mp t)
  · intro q g hg
    simpa using q g 1 (by simpa using hg)

theorem cyclicCost (p t q : ℕ) :
    p ∣ Nat.lcm t q ↔ Nat.lcm p t ∣ Nat.lcm t q := by
  constructor
  · exact fun h => Nat.lcm_dvd h (Nat.dvd_lcm_left _ _)
  · exact fun h => dvd_trans (Nat.dvd_lcm_left _ _) h

theorem noHalfDegree (d : ℕ) : d*d ≠ 2 := by
  by_cases h : d ≤ 1
  · interval_cases d <;> decide
  · have := Nat.mul_le_mul (show 2 ≤ d by omega) (show 2 ≤ d by omega)
    omega

theorem heightScale {X : Type} (f : X → X) (h : X → ℝ)
    (step : ∀ x, h (f x) = 2 * h x) (n : ℕ) (x : X) :
    h (f^[n] x) = 2^n * h x := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', step, ih, pow_succ]
    ring

/-- Exact preservation of a fixed labelled fibre under a shared injection. -/
theorem feedbackFibre {X : Type} (T : X → X → X) (x u v : X)
    (inj : Function.Injective (T x)) :
    T x (T u v) = T x x ↔ T u v = x := inj.eq_iff

theorem scalarUpdate (a x : ℝ) :
    (a^2*x)*x = (a*x^2)*a ∧ (a^2*x)*(a*x^2) = (a*x)^3 := by
  constructor <;> ring

#print axioms feedbackFibre
#print axioms scalarUpdate
#print axioms heightScale
#print axioms jointKernel
#print axioms testTransfer
#print axioms orbitLabels
#print axioms cyclicCost
#print axioms noHalfDegree
end ATG.FeedbackSpectrum
