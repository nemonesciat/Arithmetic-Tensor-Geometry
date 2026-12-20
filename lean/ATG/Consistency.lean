import ATG.DiagramCost

namespace ATG.Consistency
open ATG.DiagramCost

variable {X Y M : Type*} {h : X → Y} {m : X → M}

theorem compose {f g : X → X} (a : Stable f h m) (b : Stable g h m) :
    Stable (g ∘ f) h m := by
  intro x y e l
  exact b _ _ (a x y e l).1 (a x y e l).2

theorem transport {Z : Type*} (e : Z ≃ X) (f : X → X) :
    Stable (e.symm ∘ f ∘ e) (h ∘ e) (m ∘ e) ↔ Stable f h m := by
  constructor
  · intro s x y a b
    simpa using s (e.symm x) (e.symm y) (by simpa) (by simpa)
  · intro s x y a b
    simpa using s (e x) (e y) a b

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- A quotient by a scalar subspace works for every scalar camera. -/
theorem quotientStable (A : V →ₗ[K] V) (c : K) (r : V → M)
    (ker : ∀ x y, r x = r y ↔ A (x-y) = c • (x-y))
    (l : V →ₗ[K] K) : Stable A l r := by
  intro x y e t
  have a := (ker x y).mp t
  constructor
  · apply sub_eq_zero.mp
    rw [← map_sub, ← map_sub, a, map_smul, map_sub, e, sub_self, smul_zero]
  · apply (ker _ _).mpr
    rw [← map_sub, a, map_smul, a]

/-- Distinct scalar actions on two nonzero vectors cannot agree on
their difference up to another scalar unless one vector vanishes. -/
theorem sameScalar (A : V →ₗ[K] V) {x y : V} {a b c : K}
    (hx : x ≠ 0) (hy : y ≠ 0) (ex : A x = a • x)
    (ey : A y = b • y) (ed : A (x-y) = c • (x-y)) : a = b := by
  have eq : (a-c) • x = (b-c) • y := by
    rw [map_sub, ex, ey, smul_sub] at ed
    rw [sub_smul, sub_smul]
    rw [sub_eq_iff_eq_add.mp ed]
    abel
  have ha : A ((a-c) • x) = a • ((a-c) • x) := by
    rw [map_smul, ex, smul_comm]
  rw [eq, map_smul, ey, smul_comm (b-c)] at ha
  by_cases e : b = c
  · rw [e, sub_self, zero_smul] at eq
    exact (sub_eq_zero.mp ((smul_eq_zero.mp eq).resolve_right hx)).trans e.symm
  · exact (smul_left_injective K (smul_ne_zero (sub_ne_zero.mpr e) hy) ha).symm

theorem scalarProduct (A B : V →ₗ[K] V) {x : V} {a b : K}
    (u : A x = a • x) (v : B x = b • x) :
    B (A x) = (a*b) • x := by rw [u, map_smul, v, mul_smul]

theorem commutingZero (T : V → V → V) (sym : ∀ x y, T x y = T y x)
    (c : V → K) {x y : V} (indep : ∀ a b : K, a • x = b • y → a = 0)
    (hx : ∀ z, T z x = c z • x) (hy : ∀ z, T z y = c z • y) :
    T y x = 0 := by
  have e : c y • x = c x • y := by rw [← hx, ← hy, sym]
  rw [hx, indep _ _ e, zero_smul]

theorem errorPair {a b : Y} (d : Y → M → Y) {x y : X}
    (s : h x = h y) (l : m x = m y) (ne : a ≠ b) :
    d (h x) (m x) ≠ a ∨ d (h y) (m y) ≠ b := by
  rw [s,l]
  by_contra! e
  exact ne (e.1.symm.trans e.2)

#print axioms compose
#print axioms transport
#print axioms quotientStable
#print axioms sameScalar
#print axioms scalarProduct
#print axioms commutingZero
#print axioms errorPair
end ATG.Consistency
