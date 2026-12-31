import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ATG.SpectralContact

-- A sharp potential certificate with a witness for the maximum.
theorem potential {X : Type} (c : X → X → ℝ) (zero : ∀ x, c x x = 0)
    (tri : ∀ x y z, c x z ≤ c x y + c y z) (x y : X) :
    (∀ z, c x z - c y z ≤ c x y) ∧ (∃ z, c x z - c y z = c x y) := by
  constructor
  · intro z
    exact sub_le_iff_le_add.mpr (tri x y z)
  · exact ⟨y, by rw [zero, sub_zero]⟩

-- A subset of tests can give only a lower bound. Equality holds if it contains y.
theorem probes {X : Type} (c : X → X → ℝ) (zero : ∀ x, c x x = 0)
    (tri : ∀ x y z, c x z ≤ c x y + c y z) (x y : X) (S : Set X)
    (hy : y ∈ S) (b : ℝ) :
    (∀ z ∈ S, c x z - c y z ≤ b) ↔ c x y ≤ b := by
  constructor
  · intro h
    simpa [zero] using h y hy
  · intro h z _
    exact ((potential c zero tri x y).1 z).trans h

-- d is the nonnegative diagonal, m is the bit width.
theorem contact (d t m : ℝ) (hd : 0 ≤ d) (eq : d^2 = 1 + t^2)
    (ht : t^2 ≤ 1) (hm : 0 ≤ m) :
    2 * ((d - 1) * m) ≤ m * t^2 ∧ m * t^2 ≤ 3 * ((d - 1) * m) := by
  have lo : 1 ≤ d := by nlinarith
  have hi : d ≤ 2 := by nlinarith
  constructor
  · rw [← mul_assoc 2, mul_comm m]
    exact mul_le_mul_of_nonneg_right (by nlinarith [sq_nonneg (d-1)]) hm
  · rw [← mul_assoc 3, mul_comm m]
    exact mul_le_mul_of_nonneg_right (by nlinarith) hm

theorem crossing (d t m : ℝ) (hd : 0 ≤ d) (eq : d^2 = 1 + t^2)
    (hm : 0 < m) :
    1 ≤ (d - 1) * m ↔ 2 * m + 1 ≤ m^2 * t^2 := by
  have h : 0 ≤ d*m := mul_nonneg hd hm.le
  have e : (d*m)^2 = m^2 + m^2*t^2 := by rw [mul_pow, eq]; ring
  constructor
  · intro a
    have b : m+1 ≤ d*m := by linarith
    nlinarith [sq_le_sq' (by linarith : -(d*m) ≤ m+1) b]
  · intro a
    by_contra bad
    have b : d*m < m+1 := by linarith
    nlinarith [mul_pos (sub_pos.mpr b) (show 0 < m+1+d*m by linarith)]

-- Elementary shears preserve every prescribed modular reading at once.
theorem shear (x y q k : ℤ) :
    q ∣ (x + q*k*y) - x ∧ (x + q*k*y) - q*k*y = x := by
  exact ⟨⟨k*y, by ring⟩, by ring⟩

-- A scalar claimed to predict both costs must pay their ratio in distortion.
theorem distortion (a b f K : ℝ) (hk : 0 ≤ K)
    (h₁ : f ≤ K*a) (h₂ : b ≤ K*f) : b ≤ K^2*a := by
  calc
    b ≤ K*f := h₂
    _ ≤ K*(K*a) := mul_le_mul_of_nonneg_left h₁ hk
    _ = K^2*a := by ring

-- For a round-trip cover, each target admits one near-sharp probe.
theorem cover {X : Type} (c : X → X → ℝ)
    (tri : ∀ x y z, c x z ≤ c x y + c y z) (S : Set X) (e : ℝ)
    (net : ∀ y, ∃ z ∈ S, c y z + c z y ≤ e) (x y : X) :
    ∃ z ∈ S, c x y - e ≤ c x z - c y z ∧ c x z - c y z ≤ c x y := by
  obtain ⟨z, hz, h⟩ := net y
  exact ⟨z, hz, by linarith [tri x z y], by linarith [tri x y z]⟩

-- Uniform approximation from a finite grid once a common modulus is known.
theorem mesh {X : Type} (u p : X → ℝ) (S : Set X) (e : ℝ)
    (grid : ∀ y ∈ S, u y - p y < e / 2)
    (near : ∀ x, ∃ y ∈ S, u x - u y ≤ e / 4 ∧ p y - p x ≤ e / 4)
    (x : X) : u x - p x < e := by
  obtain ⟨y, hy, hu, hp⟩ := near x
  linarith [grid y hy]

#print axioms cover
#print axioms mesh
#print axioms potential
#print axioms probes
#print axioms contact
#print axioms crossing
#print axioms shear
#print axioms distortion
end ATG.SpectralContact
