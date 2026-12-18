import ATG.Bias
namespace ATG

theorem gen_ordered (xs : List Nat) : gen r (ordered xs) = gen r xs := by
  have aux {a b : List Nat} (h : a.Perm b) : gen r a = gen r b := by
    induction h with
    | nil => rfl
    | cons x _ ih => simp [gen, ih]
    | swap x y zs => simp only [gen]; ring
    | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂
  exact aux (List.mergeSort_perm xs Nat.ble)

theorem gen_nonneg (xs : List Nat) : 0 ≤ gen r xs := by
  induction xs with
  | nil => simp [gen]
  | cons j js ih => exact add_nonneg (pow_nonneg r_pos.le j) ih

theorem gen_fits {xs ys : List Nat} (h : Fits xs ys) : gen r xs ≤ gen r ys := by
  induction xs generalizing ys with
  | nil => exact gen_nonneg ys
  | cons x xs ih =>
    cases ys with
    | nil => simp [Fits] at h
    | cons y ys =>
      simp only [Fits] at h
      exact add_le_add (pow_le_pow_of_le_one r_pos.le r_lt.le h.1) (ih h.2)

theorem gen_copies (ys : List Nat) (c : Nat) :
    gen r (copies ys c) = c * gen r ys := by
  induction c with
  | zero => simp [copies, gen]
  | succ c ih =>
    rw [copies, gen_append, ih, Nat.cast_succ]
    ring

theorem price_certificate {xs ys : List Nat} {c : Nat} (h : Covers xs ys c) :
    gen r xs ≤ c * gen r ys := by
  have hp := gen_fits ((matching_iff xs ys c).2 h)
  simpa only [gen_ordered, gen_copies] using hp

/-- Unconditional lower bound for every n and every m, even for m larger than n. -/
theorem rate_bound (n m : Nat) : rate^n ≤ (blocks n m : ℝ) := by
  have ht := price_certificate (blocks_exact n m).1
  rw [gen_task, gen_task, pow_one] at ht
  have hr : 0 < r := r_pos
  have he : rate = (1+r)/(1+r^2) := ((price_eq r).2 rfl).symm
  rw [he, div_pow, div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (1+r)^m)
  simpa only [mul_assoc] using ht

theorem normalized_ge_one (n m : Nat) : 1 ≤ normalized n m := by
  rw [normalized, le_div_iff₀ (by unfold rate; positivity), one_mul]
  exact rate_bound n m

theorem tensor_size (xs ys : List Nat) :
    (tensor xs ys).length = xs.length * ys.length := by
  induction ys with
  | nil => simp [tensor]
  | cons j js ih =>
    simp [tensor, ih, Nat.mul_succ, Nat.add_comm]

/-- Each additional T doubles the size of a block on both sides. -/
theorem task_size (s n m : Nat) : (task s n m).length = 2^n * 2^m := by
  induction m with
  | zero =>
    simp only [task_zero, pow_zero, mul_one]
    induction n with
    | zero => rfl
    | succ n ih => simp [power, tensor_size, ih, pow_succ]
  | succ m ih => simp [task_next, tensor_size, ih, T, pow_succ, Nat.mul_assoc]

end ATG
