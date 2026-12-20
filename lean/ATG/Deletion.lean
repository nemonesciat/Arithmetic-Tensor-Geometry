import ATG.Projected

namespace ATG.Deletion

def orbit (j : ℕ) : List ℕ :=
  (List.range 57).map fun k => 3634^(3*k+j) % 4447

/-- Number of ordered pairs adding to 1 in the two indicated orbits. -/
def hits (i j : ℕ) : ℕ :=
  ((orbit i).filter fun x => (4448-x)%4447 ∈ orbit j).length

set_option maxHeartbeats 4000000 in
theorem period :
    3634^171 % 4447 = 1 ∧ 3634^57 % 4447 = 115 ∧
    3634^9 % 4447 = 1436 := by decide

set_option maxHeartbeats 8000000 in
theorem counts :
    hits 0 0 = 4 ∧ hits 0 1 = 0 ∧ hits 0 2 = 1 ∧
    hits 1 1 = 0 ∧ hits 1 2 = 0 ∧ hits 2 2 = 0 := by
  decide +kernel

open ATG.Projected

theorem cyclic {R : Type} [CommRing R] (x y z : R) :
    (4*x^2 + 2*x*z, 4*y^2 + 2*y*x, 4*z^2 + 2*z*y) = step (x,y,z) := by
  simp [step]
  exact ⟨by ring, by ring, by ring⟩

/-- Any split linear readout is idempotent after re-encoding. -/
theorem retract {A B : Type} (e : A → B) (r : B → A)
    (h : Function.LeftInverse r e) (x : B) :
    e (r (e (r x))) = e (r x) := congrArg e (h _)

#print axioms counts
#print axioms cyclic
end ATG.Deletion
