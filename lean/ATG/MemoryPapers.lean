import ATG.Memory

namespace ATG.Memory
variable {R X Y : Type} [CommRing R] [AddCommGroup X] [Module R X]
  [AddCommGroup Y] [Module R Y]

/-- Paper V. One-sided containment, with no unit assumption on B. -/
theorem proportional (A B : X →ₗ[R] Y →ₗ[R] R) (e : X) (f : Y)
    (ha : A e f = 1) (kernel : ∀ x y, A x y = 0 → B x y = 0) :
    B = (B e f) • A := by
  let D := B - (B e f) • A
  have hd : (A+D) e f = 1 := by simp [D, ha]
  have eq : A = A+D := (chart A (A+D) e f ha hd).mp (by
    intro x y h
    simp [D, h, kernel x y h])
  refine LinearMap.ext fun x => LinearMap.ext fun y => ?_
  have he : A x y = A x y + D x y := congrArg (fun C : X →ₗ[R] Y →ₗ[R] R => C x y) eq
  have hz : D x y = 0 := add_left_cancel (show A x y + D x y = A x y + 0 by rw [add_zero]; exact he.symm)
  exact sub_eq_zero.mp hz

/-- Paper VI. Propagation from a projective representative at precision four. -/
def capThree (a : ℤ) : ℕ := if 4 ∣ a then (if 8 ∣ a then 3 else 2)
  else if 2 ∣ a then 1 else 0

set_option maxHeartbeats 1000000 in
theorem liftsThree (a b s t : ℤ) (h : capThree a = capThree b)
    (same : 8 ∣ s-t) (step : 4 ∣ s) :
    capThree (a+s) = capThree (b+t) := by
  unfold capThree at *
  split_ifs at * <;> omega

def isolated (x t y z : ℕ) : Bool :=
  let a := x*t*(y*y+y*z)+(x*x+x*t+t*t)*z*z
  let b := a+2*x*x*y*z
  (capThree a != capThree b) ==
    (x%2 == 1 && y%2 == 1 && t%4 == 0 && z%4 == 2)

/- Complete table on representatives. The transfer to lifts uses liftsThree. -/
set_option maxHeartbeats 4000000 in
theorem isolatedTable :
    (List.range 4).all (fun x => (List.range 4).all (fun t =>
      (List.range 4).all (fun y => (List.range 4).all (isolated x t y)))) = true := by
  decide

/-- Conditional arithmetic only. The rank histogram is computed separately. -/
theorem histogramTotal :
    50 + 18*2 + 90*4 + 327*8 + 1134*16 + 1908*32 + 4290*64 +
      3969*128 + 7896*256 + 512 = 2886742 ∧
    2^21 < 2886742 ∧ 2886742 ≤ 2^22 := by decide

#print axioms proportional
#print axioms liftsThree
#print axioms isolatedTable
#print axioms histogramTotal
end ATG.Memory
