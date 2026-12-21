import ATG.CarrierScale

namespace ATG.PersistentGeometry
variable {K : Type} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

-- Rooted spine ratios for the signless Laplacian on a tree.
def charge (x : K) (b : Bool) : K := if b then 3 + (x-1)⁻¹ else 2

def ratio (x : K) : List Bool → K
  | [] => (x-1)⁻¹
  | b :: w => (x - charge x b - ratio x w)⁻¹

theorem chargeBounds (x : K) (hx : 7 ≤ x) (b : Bool) :
    2 ≤ charge x b ∧ charge x b ≤ 4 := by
  have h : 0 < x-1 := by linarith
  have hu : (x-1)⁻¹ ≤ 1 := by
    rw [← one_div, div_le_iff₀ h]
    linarith
  have hp := inv_pos.mpr h
  cases b <;> simp only [charge, Bool.false_eq_true, if_false, if_true] <;>
    constructor <;> linarith

theorem ratioBounds (x : K) (hx : 7 ≤ x) (w : List Bool) :
    0 < ratio x w ∧ ratio x w < 1 := by
  induction w with
  | nil =>
    rw [ratio, ← one_div]
    have h : 0 < x-1 := by linarith
    exact ⟨div_pos one_pos h, (div_lt_iff₀ h).mpr (by linarith)⟩
  | cons b w ih =>
    rw [ratio, ← one_div]
    obtain ⟨_, hu⟩ := chargeBounds x hx b
    have h : 0 < x - charge x b - ratio x w := by linarith [ih.2]
    exact ⟨div_pos one_pos h, (div_lt_iff₀ h).mpr (by linarith [ih.2])⟩

theorem nonterminal (x : K) (hx : 7 ≤ x) (b : Bool) (w : List Bool) :
    ratio x [] ≠ ratio x (b :: w) := by
  rw [ratio, ratio, Ne, inv_inj]
  linarith [(chargeBounds x hx b).1, (ratioBounds x hx w).1]

theorem decode (x : K) (hx : 7 ≤ x) : Function.Injective (ratio x) := by
  intro u
  induction u with
  | nil =>
    intro v h
    cases v with
    | nil => rfl
    | cons b w => exact (nonterminal x hx b w h).elim
  | cons b w ih =>
    intro v h
    cases v with
    | nil => exact (nonterminal x hx b w h.symm).elim
    | cons c z =>
      rw [ratio, ratio, inv_inj] at h
      have eq : b = c := by
        obtain ⟨hw, hw'⟩ := ratioBounds x hx w
        obtain ⟨hz, hz'⟩ := ratioBounds x hx z
        have hp : 0 < (x-1)⁻¹ := inv_pos.mpr (by linarith)
        cases b <;> cases c <;> first | rfl | (simp [charge] at h; linarith)
      subst c
      rw [ih (show ratio x w = ratio x z by linarith)]

omit [LinearOrder K] [IsStrictOrderedRing K] in
theorem hubGain (s t : K) (hs : s ≠ 0) (ht : t ≠ 0) :
    2*(1-s/t)*(1-s/t)/s - s*((1-s/t)/s)^2 = (1-s/t)^2/s := by
  field_simp
  ring

theorem starValue (n t : K) (hn : 2 ≤ n) (ht : 0 < t) :
    2/n + ((n-1-t+3)+(n-1-t+1)^2/t)/(n*(n-1)) = (n+t)/((n-1)*t) := by
  have h : 0 < n-1 := by linarith
  have g : 0 < n := by linarith
  field_simp
  ring

omit [LinearOrder K] [IsStrictOrderedRing K] in
theorem mixDrop (x y z : K) :
    2*((x-z)^2+(y-z)^2) - (x+y-2*z)^2 = (x-y)^2 := by ring

omit [LinearOrder K] [IsStrictOrderedRing K] in
theorem resourceGap (x y : K) : (x+y)^2 - 4*x*y = (x-y)^2 := by ring

#print axioms decode
#print axioms starValue
end ATG.PersistentGeometry
