import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Basic

/- Paper L. Certificate for a deadline converse, arithmetic envelope,
and choice-free local steps. Schedules and finite alphabets are explicit. -/
namespace ATG.Paradox

-- In a test family, earlier coordinates determine the next side information.
-- Exact decoding recovers the next coordinate from it and the transcript.
theorem triangular {X S M : Type} {n : ℕ} (A : Fin n → Type)
    (slot : X → (i : Fin n) → A i) (side : Fin n → X → S) (msg : X → M)
    (early : ∀ i x y, (∀ j, j < i → slot x j = slot y j) → side i x = side i y)
    (decode : ∀ i x y, side i x = side i y → msg x = msg y → slot x i = slot y i)
    (sep : Function.Injective slot) : Function.Injective msg := by
  intro x y he
  apply sep
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih => exact decode i x y (early i x y ih) he

-- The frozen snapshot at round i includes the first i+1 digits.
theorem envelope (H B : ℕ) (r : ℕ → ℕ)
    (peak : ∀ i < H, (i+1) * r i ≤ B) :
    ∑ i ∈ Finset.range H, r i ≤ ∑ i ∈ Finset.range H, B / (i+1) := by
  apply Finset.sum_le_sum
  intro i hi
  rw [Nat.le_div_iff_mul_le (by omega), Nat.mul_comm]
  exact peak i (Finset.mem_range.mp hi)

theorem star_peak (B i : ℕ) : (i+1) * (B / (i+1)) ≤ B :=
  Nat.mul_div_le B (i+1)

theorem star_nested (B i : ℕ) : B / (i+2) ≤ B / (i+1) := by
  rw [Nat.le_div_iff_mul_le (by omega)]
  exact le_trans (Nat.mul_le_mul_left _ (by omega : i+1 ≤ i+2)) (Nat.div_mul_le_self _ _)

-- One forest, with c components, sends two edge labels per requested site.
theorem boundary (sites outside components edges : ℕ)
    (tree : edges + components = sites + outside) (pairs : edges = 2 * sites) :
    outside = sites + components := by omega

-- A family of unordered pairs, presented without choosing an orientation.
theorem pickZero {V : Type} (color : V → Bool) (a b : V)
    (h : color a ≠ color b) :
    ∃! x, (x = a ∨ x = b) ∧ color x = false := by
  by_cases ha : color a = false
  · exact ⟨a, ⟨Or.inl rfl, ha⟩, fun x hx => hx.1.resolve_right (by
      intro e
      exact h (ha.trans (e ▸ hx.2 : color b = false).symm))⟩
  · have hb : color b = false := by
      cases ea : color a <;> cases eb : color b <;> simp_all
    exact ⟨b, ⟨Or.inr rfl, hb⟩, fun x hx => hx.1.resolve_left (by
      intro e
      exact ha (e ▸ hx.2))⟩

end ATG.Paradox
