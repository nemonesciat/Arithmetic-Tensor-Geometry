import ATG.Bound

namespace ATG
noncomputable section

/-- Each exponent j contributes x^j times the geometric weight of k-j.
The normalizing factor for choosing an exponent is applied separately. -/
def noiseSum (x : ℝ) (k : ℕ) : List ℕ → ℝ
  | [] => 0
  | j :: js =>
    (if j ≤ k then x^j * ((1-x)*x^(k-j)) else 0) + noiseSum x k js

theorem noise_identity (x : ℝ) (k : ℕ) (xs : List ℕ) :
    noiseSum x k xs = (1-x)*x^k * tally k xs := by
  induction xs with
  | nil => simp [noiseSum, tally]
  | cons j js ih =>
    rw [noiseSum, ih, tally]
    by_cases h : j ≤ k
    · have ht : x^j * x^(k-j) = x^k := by rw [← pow_add, Nat.add_sub_of_le h]
      simp only [if_pos h, Nat.cast_add, Nat.cast_one]
      linear_combination (1-x) * ht
    · simp [h]

def mass (x : ℝ) (k : ℕ) (xs : List ℕ) : ℝ := noiseSum x k xs / gen x xs

/-- For any fixed dial the two common factors cancel from the price.
Cross-multiplication keeps the statement meaningful for zero masses. -/
theorem tilt_cross (x : ℝ) (hx : 0 < x) (n m k : ℕ) :
    mass x k (task 1 n m) * ((1+x)/(1+x^2))^n * tally k (task 2 n m) =
    mass x k (task 2 n m) * tally k (task 1 n m) := by
  rw [mass, mass, noise_identity, noise_identity, gen_task, gen_task, pow_one, div_pow]
  field_simp

theorem mass_pos (s n m k : ℕ) (x : ℝ) (hx : 0 < x) (hu : x < 1) :
    0 < mass x k (task s n m) := by
  have ht : 0 < tally k (task s n m) := by
    rw [task, cumulative_correct]
    exact cumulative_pos _ _
  rw [mass, noise_identity, gen_task]
  have hd := sub_pos.mpr hu
  positivity

/-- Choosing the peak absorbs the entire exponential rate. -/
theorem peak_quotient (n m k : ℕ) :
    mass r k (task 1 n m) / mass r k (task 2 n m) =
    (tally k (task 1 n m) : ℝ) / (rate^n * tally k (task 2 n m)) := by
  have ht : 0 < tally k (task 2 n m) := by
    rw [task, cumulative_correct]
    exact cumulative_pos _ _
  have hr : 0 < rate := by unfold rate; positivity
  rw [div_eq_div_iff (mass_pos 2 n m k r r_pos r_lt).ne' (by positivity)]
  have h := tilt_cross r r_pos n m k
  rw [(price_eq r).2 rfl, mul_assoc, mul_comm (mass r k (task 2 n m))] at h
  exact h

/-- Event inequality for the central-window lower bound, including empty sets. -/
theorem event_bound (n m : ℕ) (S : Finset ℕ) :
    (∑ k ∈ S, mass r k (task 1 n m)) ≤
    normalized n m * ∑ k ∈ S, mass r k (task 2 n m) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro k _
  rw [← div_le_iff₀ (mass_pos 2 n m k r r_pos r_lt), peak_quotient, normalized]
  have hs : 0 < tally k (task 2 n m) := by
    rw [task, cumulative_correct]
    exact cumulative_pos _ _
  have hr : 0 < rate := by unfold rate; positivity
  rw [mul_comm (rate^n), ← div_div]
  apply div_le_div_of_nonneg_right _ (by positivity)
  rw [div_le_iff₀ (by positivity : (0:ℝ) < tally k (task 2 n m))]
  exact_mod_cast (blocks_exact n m).1 k

end
end ATG
