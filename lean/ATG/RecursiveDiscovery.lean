import ATG.DiscoveryEngine
import Mathlib.Tactic.Ring

namespace ATG.RecursiveDiscovery

/-- Subtracting an earlier derived row and halving raises its certificate level. -/
theorem derive {R : Type} [CommRing R] (scale a b u v z : R)
    (ha : a = scale*u) (hb : b = scale*v) (hz : u-v = 2*z) :
    a-b = (scale*2)*z := by
  rw [ha,hb,← mul_sub,hz,mul_assoc]

theorem retain {R : Type} [CommRing R] (scale a u : R) (ha : a = scale*u) :
    2*a = (scale*2)*u := by rw [ha]; ring

/-- The example composes two cancellations in the actual ring. -/
theorem example8 (x y z e : ZMod 8) :
    (x+4*e) + 7*(x+2*y+4*e) + 2*(y+2*z) = 4*z := by
  have h : (8 : ZMod 8) = 0 := by decide
  calc
    _ = 4*z + 8*(x+2*y+4*e) := by ring
    _ = _ := by rw [h,zero_mul,add_zero]

/-- If completion can add any row, an unseen unit error rules out an odd coefficient. -/
theorem obstruction {ι : Type} [DecidableEq ι] (s : Finset ι)
    (f : ι → ZMod 2) (i : ι) (hi : i ∈ s)
    (universal : ∀ g : ι → ZMod 2, (∑ j ∈ s, f j * g j) = 0) :
    f i = 0 := by
  simpa [hi] using universal (fun j => if j = i then 1 else 0)

/-- Safe rejection of the fixed calibration policy, given conditional bounds. -/
theorem decline (a b c u v w baseline : ℕ)
    (ha : a ≤ u) (hb : b ≤ v) (hc : c ≤ w)
    (cap : 12*u+9*v+11*w ≤ 32*baseline) :
    12*a+9*b+11*c ≤ 32*baseline := by omega

#print axioms derive
#print axioms retain
#print axioms example8
#print axioms obstruction
#print axioms decline
end ATG.RecursiveDiscovery
