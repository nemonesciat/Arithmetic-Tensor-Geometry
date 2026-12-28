import Mathlib.Tactic.Linarith

namespace ATG.HeightPrice

inductive Tree where
  | leaf
  | fork (left right : Tree)

def leaves : Tree → ℕ
  | .leaf => 1
  | .fork l r => leaves l + leaves r

def bounded : ℕ → Tree → Prop
  | _, .leaf => True
  | 0, .fork _ _ => False
  | n+1, .fork l r => bounded n l ∧ bounded n r

def perfect : ℕ → Tree → Prop
  | 0, .leaf => True
  | _+1, .leaf => False
  | 0, .fork _ _ => False
  | n+1, .fork l r => perfect n l ∧ perfect n r

/-- Saturating binary capacity forces full depth on every path. -/
theorem saturation (n : ℕ) (t : Tree) (h : bounded n t) :
    leaves t ≤ 2^n ∧ (leaves t = 2^n → perfect n t) := by
  induction n generalizing t with
  | zero => cases t <;> simp_all [bounded, leaves, perfect]
  | succ n ih =>
    rw [pow_succ]
    cases t with
    | leaf =>
      have hp : 0 < 2^n := Nat.pow_pos (by decide)
      simp only [leaves, perfect]
      omega
    | fork l r =>
      change bounded n l ∧ bounded n r at h
      obtain ⟨hl, pl⟩ := ih l h.1
      obtain ⟨hr, pr⟩ := ih r h.2
      change leaves l + leaves r ≤ _ ∧ (_ → perfect n l ∧ perfect n r)
      simp only [leaves]
      exact ⟨by omega, fun e => ⟨pl (by omega), pr (by omega)⟩⟩

/-- With modulus m, all residues on [0,H] identify the input iff H < m. -/
theorem interval (H m : ℕ) (hm : 0 < m) :
    (∀ a ≤ H, ∀ b ≤ H, a % m = b % m → a = b) ↔ H < m := by
  constructor
  · intro h
    by_contra h'
    have e := h 0 (by omega) m (by omega) (by simp)
    omega
  · intro h a ha b hb e
    rwa [Nat.mod_eq_of_lt (lt_of_le_of_lt ha h),
         Nat.mod_eq_of_lt (lt_of_le_of_lt hb h)] at e

/-- The loss caused by omitting a mandatory prime from a product. -/
theorem swap_loss (rest p q : ℕ) (hr : 0 < rest) (hpq : p < q) :
    rest * p < rest * q := Nat.mul_lt_mul_of_pos_left hpq hr

end ATG.HeightPrice
