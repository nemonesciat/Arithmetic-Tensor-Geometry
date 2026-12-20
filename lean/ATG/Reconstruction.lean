import ATG.Consistency

namespace ATG.Reconstruction

variable {K R : Type*} [Field K] [Ring R] [Algebra K R]

/-- Action on one column of the calibrated matrix. -/
def column (a b c : R) (t : K) (v : R × R) : R × R :=
  (a * v.1 + (c + t • a) * v.2, v.1 + (b + t • (1:R)) * v.2)

def Full (a b c : R) (t l : K) : Prop :=
  ∀ y : R, ∃ x : R, column a b c t (x,y) = (l • x, l • y)

theorem attaining (a b : R) (t : K) : Full a b (a*b) t 0 := by
  intro y
  refine ⟨-((b + t • (1:R))*y), ?_⟩
  simp [column, ← mul_assoc, mul_add]

theorem schur (a b c : R) (t l : K) (h : Full a b c t l) :
    c - a*b = l • (l • (1:R) - b - t • (1:R) - a) := by
  obtain ⟨x,hx⟩ := h 1
  simp only [column, mul_one, Prod.mk.injEq] at hx
  have e := eq_sub_of_add_eq hx.2
  have k := hx.1
  rw [e, mul_sub, mul_add, mul_smul_comm, mul_smul_comm, mul_one, smul_sub, smul_add] at k
  rw [smul_sub, smul_sub, smul_sub]
  rw [show c = (l • l • (1:R) - (l • b + l • t • (1:R))) -
      (l • a - (a*b + t • a)) - t • a by
        rw [← k]; abel]
  abel

theorem recover [Finite K] [Nontrivial R] (a b c : R) :
    (∀ t : K, ∃ l : K, Full a b c t l) ↔ c = a*b := by
  constructor
  · intro h
    choose f hf using h
    by_contra ne
    have nz : ∀ t, f t ≠ 0 := by
      intro t e
      have z := schur a b c t (f t) (hf t)
      rw [e, zero_smul] at z
      exact ne (sub_eq_zero.mp z)
    have inj : Function.Injective f := by
      intro t u eq
      have e := (schur a b c t (f t) (hf t)).symm.trans (schur a b c u (f u) (hf u))
      rw [eq] at e
      have g := smul_right_injective R (nz u) e
      exact smul_left_injective K (one_ne_zero : (1:R) ≠ 0)
        (sub_right_inj.mp (sub_left_inj.mp g))
    obtain ⟨t,ht⟩ := Finite.surjective_of_injective inj 0
    exact nz t ht
  · rintro rfl t
    exact ⟨0, attaining a b t⟩

theorem uniqueFirst (a b c : R) (t l : K) (x x' y : R)
    (h : column a b c t (x,y) = (l • x,l • y))
    (g : column a b c t (x',y) = (l • x',l • y)) : x = x' := by
  exact add_right_cancel ((congrArg Prod.snd h).trans (congrArg Prod.snd g).symm :
    x + (b + t • (1:R))*y = x' + (b + t • (1:R))*y)

theorem scalarCheck (a b : R) :
    (∀ y : R, a*y = b*y) ↔ a = b := by
  constructor
  · intro h
    simpa using h 1
  · rintro rfl y
    rfl

/-- Triple-depth internal zero test, with one calibrated nonscalar d. -/
theorem scalarResidual (a b c d : R) (nd : ∀ u : K, d ≠ u • (1:R))
    (h : ∃ t : K, a*b-c = t • (1:R))
    (g : ∃ s : K, (a*b-c)*d = s • (1:R)) : a*b = c := by
  obtain ⟨t,ht⟩ := h
  obtain ⟨s,hs⟩ := g
  rw [ht, smul_mul_assoc, one_mul] at hs
  by_cases z : t = 0
  · rw [z, zero_smul] at ht
    exact sub_eq_zero.mp ht
  · apply False.elim
    apply nd (t⁻¹*s)
    rw [mul_smul, ← hs, inv_smul_smul₀ z]

#print axioms scalarResidual
#print axioms attaining
#print axioms schur
#print axioms recover
#print axioms uniqueFirst
#print axioms scalarCheck
end ATG.Reconstruction
