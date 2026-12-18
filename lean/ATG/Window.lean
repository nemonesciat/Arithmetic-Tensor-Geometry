import ATG.Tilt
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Nat.Choose.Sum

/-!
First steps toward the lower estimate.

* `lower_of_windows` reduces `LowerEstimate` to exhibiting finite windows on which
  the target law outweighs the source law.
* `tally_target` and `tally_source` identify the two cumulative counts with explicit
  sums of binomial coefficients, so that the analytic work can be done on binomial sums.
-/

open Filter Topology
namespace ATG
noncomputable section

/-- For each `x < K`, eventually some finite window carries more target mass than
`x` times its source mass. This is what a central-interval argument produces. -/
def WindowEstimate (m : ℕ → ℕ) : Prop :=
  ∀ x < K, ∀ᶠ n in atTop, ∃ S : Finset ℕ,
    x * ∑ k ∈ S, mass r k (task 2 n (m n)) < ∑ k ∈ S, mass r k (task 1 n (m n))

/-- The event inequality turns a window estimate into the lower estimate. -/
theorem lower_of_windows (m : ℕ → ℕ) (h : WindowEstimate m) : LowerEstimate m := by
  intro x hx
  filter_upwards [h x hx] with n hn
  obtain ⟨S, hS⟩ := hn
  by_contra hle
  have hle' : normalized n (m n) ≤ x := not_lt.mp hle
  have hnn : 0 ≤ ∑ k ∈ S, mass r k (task 2 n (m n)) :=
    Finset.sum_nonneg fun k _ => (mass_pos 2 n (m n) k r r_pos r_lt).le
  have h1 := event_bound n (m n) S
  have h2 := mul_le_mul_of_nonneg_right hle' hnn
  linarith

/-- Pascal's rule for partial sums of a row. -/
theorem choose_partial_succ (n k : ℕ) :
    ∑ i ∈ Finset.range (k+2), (n+1).choose i =
      ∑ i ∈ Finset.range (k+2), n.choose i + ∑ i ∈ Finset.range (k+1), n.choose i := by
  rw [Finset.sum_range_succ' (fun i => (n+1).choose i) (k+1)]
  rw [Finset.sum_range_succ' (fun i => n.choose i) (k+1)]
  simp only [Nat.choose_succ_succ', Nat.choose_zero_right, Finset.sum_add_distrib]
  omega

/-- The threshold recursion for `n` unit gaps is a partial sum of a binomial row. -/
theorem cumulative_ones (n k : ℕ) :
    cumulative (List.replicate n 1) k = ∑ i ∈ Finset.range (k+1), n.choose i := by
  induction n generalizing k with
  | zero =>
    rw [Finset.sum_range_succ']
    simp [cumulative]
  | succ n ih =>
    rw [List.replicate_succ, cumulative]
    cases k with
    | zero => simp [ih]
    | succ k =>
      have h1 : (1 : ℕ) ≤ k + 1 := Nat.succ_le_succ (Nat.zero_le k)
      rw [if_pos h1, Nat.add_sub_cancel, ih, ih, choose_partial_succ]

/-- The cumulative count of the target, with `m` extra copies of `T`, in closed form. -/
theorem tally_target (n m k : ℕ) :
    tally k (task 1 n m) = ∑ i ∈ Finset.range (k+1), (m+n).choose i := by
  rw [task, cumulative_correct, List.replicate_append_replicate, cumulative_ones]

/-- The threshold recursion for `n` gaps of two reaches index `k / 2` of a binomial row. -/
theorem cumulative_twos (n k : ℕ) :
    cumulative (List.replicate n 2) k = ∑ j ∈ Finset.range (k/2+1), n.choose j := by
  induction n generalizing k with
  | zero =>
    rw [Finset.sum_range_succ']
    simp [cumulative]
  | succ n ih =>
    rw [List.replicate_succ, cumulative]
    by_cases h : 2 ≤ k
    · obtain ⟨k', rfl⟩ : ∃ k', k = k' + 2 := ⟨k - 2, by omega⟩
      rw [if_pos h, Nat.add_sub_cancel, ih, ih, Nat.add_div_right k' (by norm_num : 0 < 2)]
      exact (choose_partial_succ n (k'/2)).symm
    · have hk : k / 2 = 0 := Nat.div_eq_of_lt (by omega)
      rw [if_neg h, ih, hk]
      simp

/-- Peel off `m` unit gaps: each choice of `i` of them shifts the threshold by `i`. -/
theorem cumulative_peel (m : ℕ) (L : List ℕ) (k : ℕ) :
    cumulative (List.replicate m 1 ++ L) k =
      ∑ i ∈ Finset.range (k+1), m.choose i * cumulative L (k-i) := by
  induction m generalizing k with
  | zero =>
    rw [Finset.sum_range_succ']
    simp
  | succ m ih =>
    rw [List.replicate_succ, List.cons_append, cumulative]
    cases k with
    | zero => simp [ih]
    | succ k =>
      have h1 : (1 : ℕ) ≤ k + 1 := Nat.succ_le_succ (Nat.zero_le k)
      rw [if_pos h1, Nat.add_sub_cancel, ih, ih]
      rw [Finset.sum_range_succ' (fun i => (m+1).choose i * cumulative L (k+1-i)) (k+1)]
      rw [Finset.sum_range_succ' (fun i => m.choose i * cumulative L (k+1-i)) (k+1)]
      simp only [Nat.choose_succ_succ', Nat.choose_zero_right, Nat.add_sub_add_right,
        Nat.sub_zero, add_mul, Finset.sum_add_distrib]
      omega

/-- The cumulative count of the source, with `m` extra copies of `T`, in closed form. -/
theorem tally_source (n m k : ℕ) :
    tally k (task 2 n m) =
      ∑ i ∈ Finset.range (k+1), m.choose i * ∑ j ∈ Finset.range ((k-i)/2+1), n.choose j := by
  rw [task, cumulative_correct, cumulative_peel]
  exact Finset.sum_congr rfl fun i _ => by rw [cumulative_twos]

end
end ATG
