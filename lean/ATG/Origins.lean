import ATG.OpenGrowth
import Mathlib.Topology.Homeomorph.Defs

namespace ATG.Origins
open Filter Topology

variable {X Y Z : Type} [TopologicalSpace X] [TopologicalSpace Y]

/-- A point has a neighbourhood whose output image satisfies P. -/
def localImage (P : Set Z → Prop) (f : X → Z) (x : X) : Prop :=
  ∃ U ∈ 𝓝 x, P (f '' U)

/-- In particular this works for countable images and singleton images. -/
theorem recode (P : Set Z → Prop) (f : Y → Z) (e : X ≃ₜ Y) (x : X) :
    localImage P (f ∘ e) x ↔ localImage P f (e x) := by
  constructor
  · rintro ⟨U,hU,h⟩
    have hU' : U ∈ 𝓝 (e.symm (e x)) := by simpa using hU
    refine ⟨e.symm ⁻¹' U, e.symm.continuous.continuousAt.preimage_mem_nhds hU', ?_⟩
    have he : e.symm ⁻¹' U = e '' U := by
      ext y
      constructor
      · intro hy
        exact ⟨e.symm y, hy, e.apply_symm_apply y⟩
      · rintro ⟨z,hz,rfl⟩
        change e.symm (e z) ∈ U
        simpa using hz
    rwa [he, Set.image_image]
  · rintro ⟨V,hV,h⟩
    refine ⟨e ⁻¹' V, e.continuous.continuousAt.preimage_mem_nhds hV, ?_⟩
    have he : e '' (e ⁻¹' V) = V := Set.image_preimage_eq _ e.surjective
    rw [← he, Set.image_image] at h
    exact h

/-- The two allowed return blocks are 1 and 10 after dividing the rate by two. -/
def fast (z : ℚ) := (1+z)/2
def slow (z : ℚ) := 1/2+z/4

theorem separated (x y : ℚ) (hx : 2/3 ≤ x) (hy : y ≤ 1) :
    slow y + 1/12 ≤ fast x := by
  unfold slow fast
  linarith

variable {R : Type} [CommRing R]

def cyclic (w : R × R × R) :=
  let (x,y,z) := w
  (x*(2*x+z),y*(2*y+x),z*(2*z+y))

theorem shell (u v : R) :
    cyclic (1,4*u,2*v) = (2*(1+v),4*(u*(1+8*u)),8*v*(v+u)) := by
  simp only [cyclic, Prod.mk.injEq]
  exact ⟨by ring,by ring,by ring⟩

theorem delay (a c : R) :
    cyclic (a,1,4*c) = (2*a*(a+2*c),2+a,4*c*(8*c+1)) := by
  simp only [cyclic, Prod.mk.injEq]
  exact ⟨by ring,by ring,by ring⟩

theorem divisor (a b : ℤ) :
    a*(a-b) - (a+2*b)*(a-3*b) = 6*b^2 := by ring

def stays : ℕ → ℤ → ℤ → Bool
  | 0, a, b => decide (a.natAbs ≤ 24 ∧ 0 < b ∧ b ≤ 24 ∧ b % 2 = 1)
  | n+1, a, b =>
    let x := a*(a-b)
    let y := 2*b*(a+2*b)
    let g : ℤ := Int.ofNat (Nat.gcd x.natAbs y.natAbs)
    let s := if y < 0 then -g else g
    decide (a.natAbs ≤ 24 ∧ 0 < b ∧ b ≤ 24 ∧ b % 2 = 1) &&
      stays n (x/s) (y/s)

def heightBox : List (ℤ × ℤ) :=
  (List.range 12).flatMap fun j =>
    let b := 2*j+1
    (List.range 49).filterMap fun i =>
      let a : ℤ := Int.ofNat i - 24
      if Nat.gcd a.natAbs b == 1 && stays 3 a (Int.ofNat b) then
        some (a, Int.ofNat b)
      else none

set_option maxHeartbeats 20000000 in
theorem six : heightBox = [(-5,1),(-4,1),(-1,1),(0,1),(1,1),(4,1)] := by
  decide +kernel

#print axioms six
#print axioms recode
#print axioms separated
#print axioms shell
#print axioms delay
#print axioms divisor
end ATG.Origins
