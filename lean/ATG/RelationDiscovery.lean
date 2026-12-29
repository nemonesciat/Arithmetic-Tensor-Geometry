import Mathlib.Tactic.NoncommRing
import Mathlib.Algebra.Group.Hom.Basic

namespace ATG.RelationDiscovery

/-- D records all formal deletions. H is a family of invisible residuals
and L lifts such residuals into the original expression space. -/
theorem uniqueRepair {V W : Type} [AddCommGroup V] [AddCommGroup W]
    (D : V →+ W) (H : W → Prop) (L : W → V)
    (lift : ∀ e, H e → D (L e) = e) (x : V) (hx : H (D x)) :
    ∃! e, H e ∧ D (x - L e) = 0 := by
  refine ⟨D x, ⟨hx, ?_⟩, ?_⟩
  · rw [map_sub, lift _ hx, sub_self]
  · rintro e ⟨he, h⟩
    rw [map_sub, lift _ he, sub_eq_zero] at h
    exact h.symm

variable {R : Type} [Ring R]
def bracket (x y : R) := x*y-y*x

theorem binary (a b : R) :
    (∀ x y : R, a*((x+1)*y) + b*(y*(x+1)) = a*(x*y) + b*(y*x)) ↔ b = -a := by
  constructor
  · intro h
    have e : a + b = 0 := by simpa using h 0 1
    exact eq_neg_of_add_eq_zero_left ((add_comm b a).trans e)
  · rintro rfl x y
    noncomm_ring

theorem shift (x y : R) : bracket (x+1) (y+1) = bracket x y := by
  unfold bracket
  noncomm_ring

theorem jacobi (x y z : R) :
    bracket x (bracket y z) + bracket y (bracket z x) + bracket z (bracket x y) = 0 := by
  unfold bracket
  noncomm_ring

theorem productBridge (a b c d : R) :
    bracket a b * bracket c d - bracket c d * bracket a b =
    bracket (bracket a b) (bracket c d) := rfl

#print axioms uniqueRepair
#print axioms binary
#print axioms shift
#print axioms jacobi
end ATG.RelationDiscovery
