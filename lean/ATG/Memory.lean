import Mathlib.LinearAlgebra.BilinearMap
import ATG.Essential

/- Reconstruction over any commutative ring in a unit chart.
The three probes below are decomposable, even over rings with zero divisors. -/
namespace ATG.Memory
variable {R X Y : Type} [CommRing R] [AddCommGroup X] [Module R X]
  [AddCommGroup Y] [Module R Y]

theorem axis (A B : X →ₗ[R] R) (e : X) (ha : A e = 1) (hb : B e = 1)
    (kernel : ∀ v, A v = 0 → B v = 0) (x : X) : B x = A x := by
  have h := kernel (x - A x • e) (by simp [ha])
  simpa [hb, sub_eq_zero] using h

theorem recover_entry (A B : X →ₗ[R] Y →ₗ[R] R) (e : X) (f : Y)
    (ha : A e f = 1) (hb : B e f = 1)
    (kernel : ∀ x y, A x y = 0 → B x y = 0) (x : X) (y : Y) :
    B x y = A x y := by
  have hx : B x f = A x f := by
    have h := kernel (x - A x f • e) f (by simp [ha])
    simpa [hb, sub_eq_zero] using h
  have hy : B e y = A e y := axis (A e) (B e) f ha hb (kernel e) y
  let u := x + (1 - A x f) • e
  have au : A u f = 1 := by simp [u,ha]
  have bu : B u f = 1 := by simp [u,hb,hx]
  have h := axis (A u) (B u) f au bu (kernel u) y
  simpa [u,hy] using h

theorem chart (A B : X →ₗ[R] Y →ₗ[R] R) (e : X) (f : Y)
    (ha : A e f = 1) (hb : B e f = 1) :
    (∀ x y, A x y = 0 → B x y = 0) ↔ A = B := by
  constructor
  · intro h
    exact LinearMap.ext fun x => LinearMap.ext fun y =>
      (recover_entry A B e f ha hb h x y).symm
  · rintro rfl x y h
    exact h

/-- A squared bilinear measurement at cap H sees precisely ceil(H/2) levels. -/
theorem squared (a b H : ℕ) :
    min H (2*a) = min H (2*b) ↔
      min ((H+1)/2) a = min ((H+1)/2) b := by omega

/-- The arithmetic behind the visibility threshold for a perturbation. -/
theorem precision (h d : ℕ) :
    min h d = h ↔ h ≤ d := by omega

/-- A unit close to 1 commutes with adding a permitted reference modulo p^h. -/
theorem reference (p u x z : ℤ) (h s : ℕ) (hs : s ≤ h)
    (hu : p^(h-s) ∣ u-1) :
    p^h ∣ u*(x+p^s*z) - (u*x+p^s*z) := by
  obtain ⟨k,hk⟩ := hu
  refine ⟨k*z, ?_⟩
  calc
    _ = (u-1)*p^s*z := by ring
    _ = p^(h-s)*p^s*(k*z) := by rw [hk]; ring
    _ = _ := by rw [← pow_add, Nat.sub_add_cancel hs]

/-- Compare a pivot of valuation t with a reference after scaling to max(s,t). -/
theorem pivot_test (p u : ℤ) (hp : p ≠ 0) (h s t : ℕ) (hs : s ≤ h) (ht : t ≤ h) :
    p^h ∣ p^(max s t)*u - p^(max s t) ↔ p^(h-max s t) ∣ u-1 := by
  have e : p^h = p^(max s t)*p^(h-max s t) := by
    rw [← pow_add, Nat.add_sub_of_le (max_le hs ht)]
  rw [e, ← mul_sub_one, mul_dvd_mul_iff_left (pow_ne_zero _ hp)]

/-- Two representatives differing by the same even offset at a parity
    class keep equal two-level readings under arbitrary lifts. -/
def dyadic (z : ℤ) : ℕ := if 2 ∣ z then (if 4 ∣ z then 2 else 1) else 0

theorem lifts (a b s t : ℤ) (h : dyadic a = dyadic b)
    (same : 4 ∣ s-t) (even : 2 ∣ s) :
    dyadic (a+s) = dyadic (b+t) := by
  unfold dyadic at *
  split_ifs at * <;> omega

theorem interpolate (a b c : ℤ) (x y : ℤ) :
    a*x^2 + b*x*y + c*y^2 =
      a*(x^2-x*y) + c*(y^2-x*y) + (a+b+c)*(x*y) := by ring

#print axioms interpolate
#print axioms lifts
#print axioms reference
#print axioms pivot_test
#print axioms recover_entry
#print axioms chart
#print axioms squared
end ATG.Memory
