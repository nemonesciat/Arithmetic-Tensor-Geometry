import ATG.Certificates

namespace ATG

def task (s n m : Nat) := diagonal (List.replicate m 1 ++ List.replicate n s)

theorem task_zero (s n : Nat) : task s n 0 = power [0,s] n := repeat_diagonal s n

theorem task_next (s n m : Nat) : task s n (m+1) = tensor (task s n m) T := by
  simp only [task, List.replicate_succ, List.cons_append, diagonal, T]

theorem cumulative_pos (ss : List Nat) (k : Nat) : 1 ≤ cumulative ss k := by
  induction ss with
  | nil => exact Nat.le_refl _
  | cons s ss ih =>
    rw [cumulative]
    exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem covers_some (n m : Nat) : ∃ c, Covers (task 1 n m) (task 2 n m) c := by
  refine ⟨(task 1 n m).length, ?_⟩
  intro k
  have ht (xs : List Nat) : tally k xs ≤ xs.length := by
    induction xs with
    | nil => exact Nat.le_refl _
    | cons x xs ih =>
      simp only [tally, List.length_cons]
      split <;> omega
  have hp : 1 ≤ tally k (task 2 n m) := by
    rw [task, cumulative_correct]
    exact cumulative_pos _ _
  exact Nat.le_trans (ht _) (by simpa using Nat.mul_le_mul_left (task 1 n m).length hp)

theorem exact_exists (n m : Nat) : ∃ c, Exact (task 1 n m) (task 2 n m) c := by
  obtain ⟨c,h⟩ := covers_some n m
  induction c using Nat.strongRecOn with
  | ind c ih =>
    by_cases hmin : ∀ d, Covers (task 1 n m) (task 2 n m) d → c ≤ d
    · exact ⟨c,h,hmin⟩
    · apply Classical.byContradiction
      intro hn
      apply hmin
      intro d hd
      exact Nat.le_of_not_lt fun hlt => hn (ih d hlt hd)

/-- Least number of source lists in the exact threshold model. -/
noncomputable def blocks (n m : Nat) : Nat := Classical.choose (exact_exists n m)

theorem blocks_exact (n m : Nat) : Exact (task 1 n m) (task 2 n m) (blocks n m) :=
  Classical.choose_spec (exact_exists n m)

theorem blocks_antitone (n : Nat) {i j : Nat} (h : i ≤ j) : blocks n j ≤ blocks n i := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step m _ ih =>
    apply Nat.le_trans _ ih
    apply (blocks_exact n (m+1)).2
    rw [task_next, task_next]
    exact common_factor (blocks_exact n m).1 T

theorem blocks_eq {n m c : Nat} (h : Exact (task 1 n m) (task 2 n m) c) :
    blocks n m = c :=
  Nat.le_antisymm ((blocks_exact n m).2 c h.1) (h.2 _ (blocks_exact n m).1)

end ATG
