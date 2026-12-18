import ATG.Counts

namespace ATG

/-- A list of gaps represents a tensor product of two-entry diagonals. -/
def diagonal : List Nat → List Nat
  | [] => [0]
  | s :: ss => tensor (diagonal ss) [0,s]

/-- Threshold recursion. Entries at the shifted copy start at s. -/
def cumulative : List Nat → Nat → Nat
  | [], _ => 1
  | s :: ss, k => cumulative ss k + if s ≤ k then cumulative ss (k-s) else 0

theorem cumulative_correct (ss : List Nat) (k : Nat) :
    tally k (diagonal ss) = cumulative ss k := by
  induction ss generalizing k with
  | nil => simp [diagonal, tally, cumulative]
  | cons s ss ih =>
    simp only [diagonal, tensor, tally_append, tally_shift, tally, ih, cumulative]
    simp

theorem diagonal_bound (ss : List Nat) : ∀ x ∈ diagonal ss, x ≤ ss.sum := by
  induction ss with
  | nil => simp [diagonal]
  | cons s ss ih =>
    intro x hx
    simp [diagonal, tensor] at hx
    rw [List.sum_cons]
    rcases hx with h | ⟨y,hy,rfl⟩
    · exact Nat.le_trans (ih x h) (by omega)
    · exact Nat.add_le_add_left (ih y hy) _

theorem repeat_diagonal (s n : Nat) :
    diagonal (List.replicate n s) = power [0,s] n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [List.replicate_succ, diagonal, ih, power]

theorem certificate (xs ys : List Nat) (c k : Nat)
    (upper : ∀ j : Fin (xs.sum+1), cumulative xs j ≤ c * cumulative ys j)
    (lower : (c-1) * cumulative ys k < cumulative xs k) :
    Exact (diagonal xs) (diagonal ys) c := by
  constructor
  · apply finite_check
    intro j hj
    rw [cumulative_correct, cumulative_correct]
    exact upper ⟨j, Nat.lt_succ_of_le (diagonal_bound xs j hj)⟩
  · intro d hd
    have hh := hd k
    rw [cumulative_correct, cumulative_correct] at hh
    apply Classical.byContradiction
    intro hn
    have he := Nat.mul_le_mul_right (cumulative ys k) (show d ≤ c-1 by omega)
    omega

set_option maxRecDepth 4096 in
theorem original_ten : Exact (power T 10) (power Q 10) 16 := by
  unfold T Q
  rw [← repeat_diagonal, ← repeat_diagonal]
  exact certificate _ _ 16 3 (by decide +kernel) (by decide +kernel)

set_option maxRecDepth 4096 in
theorem assisted_ten : Exact (tensor (power T 10) T) (tensor (power Q 10) T) 11 := by
  unfold T Q
  rw [← repeat_diagonal, ← repeat_diagonal]
  exact certificate (1 :: List.replicate 10 1) (1 :: List.replicate 10 2) 11 3
    (by decide +kernel) (by decide +kernel)

end ATG
