import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.BigOperators.Group.List.Basic

namespace ATG.Revision

section Transport
variable {X Y Z : Type} [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]

/-- Two homotopic maps after projection modulo target coboundaries.
The vanished target boundary term is already removed in this hypothesis. -/
theorem offset (D : X →+ Y) (K : Y →+ Z) (F G : X →+ Z)
    (hom : ∀ x, F x - G x = K (D x)) (x y : X) (same : D x = D y) :
    F x - G x = F y - G y := by
  rw [hom, hom, same]

/-- The affine decomposition on a fibre, given a lift of the difference. -/
theorem affine_fibre (F : X →+ Z) (x a z : X) (h : x = a + z) :
    F x = F a + F z := by rw [h, map_add]

/-- A separating distance between two transported states forces
at least half the distance in one of the two corrections. -/
theorem separation (w : Z → ℕ) (tri : ∀ x y, w (x-y) ≤ w x + w y)
    (x y : Z) : w (x-y) ≤ 2 * max (w x) (w y) := by
  have := tri x y
  omega

end Transport

/-- Exact loss transfer from a binary choice to a family of lifts.
Each lift predicts a branch, and each prediction has a sharp witness. -/
def loss (base penalty : ℕ) (guess truth : Bool) :=
  base + if guess = truth then 0 else penalty

theorem causal_price {X : Type} (cost : X → Bool → ℕ) (predict : X → Bool)
    (base penalty : ℕ)
    (lower : ∀ x b, loss base penalty (predict x) b ≤ cost x b)
    (sharp : ∀ a, ∃ x, ∀ b, cost x b = loss base penalty a b) :
    (∀ x, ∃ b, base + penalty ≤ cost x b) ∧
    (∃ x, ∀ b, cost x b ≤ base + penalty) ∧
    (∀ b, ∃ x, cost x b = base) := by
  refine ⟨?_, ?_, ?_⟩
  · intro x
    refine ⟨!(predict x), ?_⟩
    simpa [loss] using lower x (!(predict x))
  · obtain ⟨x, hx⟩ := sharp false
    exact ⟨x, fun b => by cases b <;> simp [hx, loss]⟩
  · intro b
    obtain ⟨x, hx⟩ := sharp b
    exact ⟨x, by simp [hx, loss]⟩

theorem learning_bill (base penalty : ℕ) (trace : List (Bool × Bool)) :
    (trace.map (fun t => loss base penalty t.1 t.2)).sum =
    trace.length * base + (trace.filter (fun t => t.1 != t.2)).length * penalty := by
  induction trace with
  | nil => simp
  | cons head tail ih =>
    rcases head with ⟨a,b⟩
    cases a <;> cases b <;>
      simp only [List.map_cons, List.sum_cons, ih, List.length_cons] <;>
      simp [loss, Nat.add_mul] <;> omega

/-- Common overhead H at least as large as the correction bounds the ratio. -/
theorem overhead (base penalty H : ℕ) (h : penalty ≤ H) :
    H + base + penalty ≤ 2 * (H + base) := by omega

end ATG.Revision
