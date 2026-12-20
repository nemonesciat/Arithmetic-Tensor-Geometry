import ATG.Deletion

namespace ATG.VisibilityProgramme

/-- The permutation (0 i)(0 j) on positive, distinct vertex names. -/
def edge (i j x : ℕ) : ℕ :=
  if x = 0 then j else if x = j then i else if x = i then 0 else x

theorem compose (i j l : ℕ) (hi : 0 < i) (h : i < j) (g : j < l) :
    edge i j ∘ edge j l = edge i l := by
  funext x
  simp only [Function.comp_apply, edge]
  split_ifs <;> omega

/-- In an ordered graph a product can survive only along a path. -/
theorem path (i j k l u v : ℕ) (hi : 0 < i) (hk : 0 < k) (hu : 0 < u)
    (a : i < j) (b : k < l) (c : u < v)
    (h : edge i j ∘ edge k l = edge u v) :
    j = k ∧ u = i ∧ v = l := by
  have h0 := congrFun h 0
  have hl := congrFun h l
  have hi' := congrFun h i
  have lp : l ≠ 0 := by omega
  have ip : i ≠ 0 := by omega
  have kp : k ≠ 0 := by omega
  simp [edge, lp] at h0
  by_cases lj : l = j
  · have iv : i = v := by simpa [lj] using h0
    have il : i ≠ l := by omega
    by_cases ik : i = k
    · simp [edge, ik, ← iv] at hi'
      grind
    · simp [edge, ip, il, ik, ← iv, a.ne] at hi'
      omega
  have li : l ≠ i := by
    intro he
    simp [he, a.ne] at h0
    omega
  have lv : l = v := by simpa [lj, li] using h0
  simp [edge, lp, kp, ← lv] at hl
  by_cases kj : k = j
  · simp [kj] at hl
    exact ⟨kj.symm, hl.symm, lv.symm⟩
  have ki : k ≠ i := by
    intro he
    simp [he, a.ne] at hl
    omega
  have ku : k = u := by simpa [kj, ki] using hl
  simp [edge, ip, Ne.symm li, Ne.symm ki, ← ku, ← lv, a.ne] at hi'
  omega

/-- The two unordered pairs in the first class and the mixed pair. -/
def tag (i j : ℕ) := 3634^(3*j+i) % 4447

theorem positions :
    (tag 0 28 + tag 0 52) % 4447 = 1 ∧
    (tag 0 34 + tag 0 43) % 4447 = 1 ∧
    (tag 0 45 + tag 2 51) % 4447 = 1 := by decide

/-- Both unordered self pairs in a coset have equal offsets mod 3. -/
theorem coarse :
    28 % 3 = 1 ∧ 52 % 3 = 1 ∧ 34 % 3 = 1 ∧ 43 % 3 = 1 := by decide

/-- On a geometric progression the two self pairs have unequal
    exponents mod 19. The derivative multiplier factors as well. -/
theorem fine {R : Type} [CommRing R] (t : R) :
    (t^28 * t^52 + t^34 * t^43 = t^77 * (t^3 + 1)) ∧
    (t^28 + t^52 + t^34 + t^43 = t^28 * (1+t^6+t^15+t^24)) := by
  constructor <;> ring

theorem cap (m h : ℕ) :
    min h (2^(m+2)-2) ≠ min h (2^(m+2)-3) ↔ 2^(m+2)-2 ≤ h := by
  have hh : 0 < (2:ℕ)^m := by positivity
  rw [pow_add]
  omega

#print axioms path
#print axioms compose
#print axioms fine
end ATG.VisibilityProgramme
