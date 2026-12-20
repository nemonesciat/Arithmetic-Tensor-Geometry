import ATG.MemoryPapers

namespace ATG.Adaptive

/-- A translate missing the ideal has exactly the same divisibility
    tests below and above it throughout the translate. -/
theorem constant_tests (m a x y k : ℤ) (hx : m ∣ x) (hy : m ∣ y)
    (miss : ¬m ∣ a) (chain : k ∣ m ∨ m ∣ k) :
    k ∣ a+x ↔ k ∣ a+y := by
  rcases chain with h|h
  · exact (dvd_add_left (h.trans hx)).trans (dvd_add_left (h.trans hy)).symm
  · have hn : ¬ k ∣ a+x := fun b => miss ((dvd_add_left hx).mp (h.trans b))
    have hp : ¬ k ∣ a+y := fun b => miss ((dvd_add_left hy).mp (h.trans b))
    simp [hn,hp]

/-- Adding an odd multiple of the current scale flips the next bit. -/
theorem toggle (m x t : ℤ) (hm : m ≠ 0) (hx : m ∣ x) (ht : m ∣ t)
    (odd : ¬ (m*2) ∣ t) : (m*2 ∣ x+t) ↔ ¬ (m*2 ∣ x) := by
  obtain ⟨u,rfl⟩ := hx
  obtain ⟨v,rfl⟩ := ht
  rw [← mul_add, mul_dvd_mul_iff_left hm, mul_dvd_mul_iff_left hm]
  rw [mul_dvd_mul_iff_left hm] at odd
  omega

/-- In the divided system only the two differences and the pivot matter. -/
theorem tangentAny (a b c : ℤ) (pivot : 2 ∣ a ∨ 2 ∣ b ∨ 2 ∣ c)
    (row : 2 ∣ a+b) (diag : 2 ∣ a+c) :
    2 ∣ a ∧ 2 ∣ b ∧ 2 ∣ c := by omega

theorem matching (h : ℕ) (hh : 2 ≤ h) :
    9 + 8*(h-2) = 3 + (6*(h-1)+2*(h-1)-2) ∧
    9 + 8*(h-2) = 8*h-7 := by omega

/-- Exact quadratic Taylor step. A step of size m in an odd derivative
    direction flips root status at the next level when m is even. -/
theorem rootStep (m a b c x : ℤ) (hm : m ≠ 0) (even : 2 ∣ m)
    (odd : ¬ 2 ∣ 2*a*x+b) (root : m ∣ a*x^2+b*x+c) :
    (m*2 ∣ a*(x+m)^2+b*(x+m)+c) ↔ ¬ (m*2 ∣ a*x^2+b*x+c) := by
  have he : a*(x+m)^2+b*(x+m)+c =
      a*x^2+b*x+c + m*(2*a*x+b+a*m) := by ring
  rw [he]
  apply toggle m _ _ hm root (dvd_mul_right _ _)
  rw [mul_dvd_mul_iff_left hm, dvd_add_left (dvd_mul_of_dvd_right even a)]
  exact odd

/-- An evaluation already fixed modulo m that hits zero there can be
    lifted to a root modulo twice m by one of the two choices. -/
theorem rootChoice (m a b c x : ℤ) (hm : m ≠ 0) (even : 2 ∣ m)
    (odd : ¬ 2 ∣ 2*a*x+b) (root : m ∣ a*x^2+b*x+c) :
    ∃ y : ℤ, m ∣ y-x ∧ m*2 ∣ a*y^2+b*y+c := by
  by_cases h : m*2 ∣ a*x^2+b*x+c
  · exact ⟨x, by simp, h⟩
  exact ⟨x+m, by simp, (rootStep m a b c x hm even odd root).mpr h⟩

#print axioms rootChoice
#print axioms constant_tests
#print axioms toggle
#print axioms tangentAny
#print axioms matching
end ATG.Adaptive
