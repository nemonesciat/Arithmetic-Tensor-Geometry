import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ATG.Discovery

/-- Cost of a transcript. One list per input permits adaptive paths. -/
def price {T : Type} (w : T → ℕ) (xs : List T) := (xs.map w).sum

theorem path_bounds {T : Type} (w v : T → ℕ) (a b : ℕ)
    (lo : ∀ t, a * w t ≤ v t) (hi : ∀ t, v t ≤ b * w t)
    (xs : List T) :
    a * price w xs ≤ price v xs ∧ price v xs ≤ b * price w xs := by
  induction xs with
  | nil => simp [price]
  | cons t xs ih =>
    simp only [price, List.map_cons, List.sum_cons, Nat.mul_add] at *
    exact ⟨Nat.add_le_add (lo t) ih.1, Nat.add_le_add (hi t) ih.2⟩

/-- If a genuine integral gap exceeds the distortion, a new optimum
cannot have worse old worst-case cost. Compare at its old worst input. -/
theorem preserve_optimum {T X : Type} (w v : T → ℕ) (a b k : ℕ)
    (lo : ∀ t, a * w t ≤ v t) (hi : ∀ t, v t ≤ b * w t)
    (gap : b * k < a * (k + 1)) (old new : X → List T)
    (oldBound : ∀ x, price w (old x) ≤ k)
    (better : ∀ x, ∃ y, price v (new x) ≤ price v (old y))
    (x : X) : price w (new x) ≤ k := by
  obtain ⟨y, hy⟩ := better x
  by_contra h
  have h1 := Nat.mul_le_mul_left a (show k + 1 ≤ price w (new x) by omega)
  have h2 := Nat.mul_le_mul_left b (oldBound y)
  have h3 := (path_bounds w v a b lo hi (new x)).1
  have h4 := (path_bounds w v a b lo hi (old y)).2
  omega

/-- With ordered thresholds only the cut after i can separate neighbors. -/
theorem required_cut (i : ℕ) (cuts : Set ℕ)
    (sep : ∃ t ∈ cuts, ¬ (i < t ↔ i + 1 < t)) : i + 1 ∈ cuts := by
  obtain ⟨t, ht, h⟩ := sep
  have : t = i + 1 := by omega
  exact this ▸ ht

end ATG.Discovery
