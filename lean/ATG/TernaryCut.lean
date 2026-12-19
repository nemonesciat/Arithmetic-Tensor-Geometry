import ATG.TernaryGrowth

/-! Dyadic truncation at a common clock, including positions between events. -/
namespace ATG.Ternary
noncomputable section

private theorem posMono (b : ℕ) : StrictMono (pos b) :=
  strictMono_nat_of_lt_succ fun k => by rw [pos]; omega

private theorem beyond (b n : ℕ) : ∃ k, n < pos b k :=
  ⟨n+1, (Nat.lt_succ_self n).trans_le ((posMono b).id_le _)⟩

private def count (b n : ℕ) := Nat.find (beyond b n)

private theorem count_spec (b n k : ℕ) : count b n ≤ k ↔ n < pos b k := by
  constructor
  · intro h
    exact (Nat.find_spec (beyond b n)).trans_le ((posMono b).monotone h)
  · exact Nat.find_min' (beyond b n)

private def partialValue (b : ℕ) : ℕ → ℝ
  | 0 => 1
  | k+1 => trunc b k

def slice (b n : ℕ) : ℝ := partialValue b (count b n)

theorem slice_den (b n : ℕ) : ∃ u : ℤ, ((2^n : ℕ) : ℝ) * slice b n = u := by
  unfold slice
  cases he : count b n with
  | zero => exact ⟨2^n, by simp [partialValue]⟩
  | succ k =>
    have hk : pos b k ≤ n := le_of_not_gt fun h => by
      have := (count_spec b n k).mpr h
      omega
    obtain ⟨a,ha⟩ := numerator b k
    refine ⟨2^(n-pos b k)*a, ?_⟩
    rw [partialValue, ha]
    push_cast
    have hp : (2:ℝ)^n = 2^(n-pos b k)*2^pos b k := by
      rw [← pow_add, Nat.sub_add_cancel hk]
    rw [hp]
    field_simp

theorem slice_gap (b n m : ℕ) (h : ∀ k, n < pos b k → m ≤ pos b k) :
    |slice b n - value b| ≤ 2 / 2^m := by
  have hn := h (count b n) ((count_spec b n _).mp le_rfl)
  have he : 2 * bit b (count b n) ≤ 2 / 2^m := by
    unfold bit
    rw [← mul_div_assoc, mul_one]
    exact div_le_div_of_nonneg_left (by norm_num) (by positivity)
      (pow_le_pow_right₀ (by norm_num) hn)
  refine le_trans ?_ he
  unfold slice
  cases hcount : count b n with
  | zero =>
    obtain ⟨lo,hi⟩ := bounds b 0
    rw [trunc] at lo hi
    rw [partialValue]
    have hp : 0 < bit b 0 := by unfold bit; positivity
    exact abs_le.mpr (by constructor <;> linarith [halves b 0])
  | succ k =>
    obtain ⟨lo,hi⟩ := bounds b k
    rw [partialValue]
    rw [abs_of_pos (sub_pos.mpr hi)]
    linarith

theorem slice_change (b n m : ℕ) (_hn : 3 ≤ n) (hnm : n ≤ m) :
    slice b m ≠ slice b n ↔ ∃ k, n < pos b k ∧ pos b k ≤ m := by
  have ha : StrictAnti (partialValue b) := by
    apply strictAnti_nat_of_succ_lt
    intro i
    cases i <;> simp only [partialValue, trunc] <;>
      apply sub_lt_self <;> unfold bit <;> positivity
  have hc : count b n ≤ count b m :=
    (count_spec b n _).mpr (hnm.trans_lt ((count_spec b m _).mp le_rfl))
  unfold slice
  rw [Ne, ha.injective.eq_iff]
  constructor
  · intro h
    refine ⟨count b n, (count_spec b n _).mp le_rfl, ?_⟩
    exact le_of_not_gt fun g => h (le_antisymm ((count_spec b m _).mpr g) hc)
  · rintro ⟨k, hk, hm⟩ he
    apply (not_lt_of_ge hm)
    exact (count_spec b m k).mp (he ▸ (count_spec b n k).mpr hk)

private theorem bit_step (b k : ℕ) : bit b (k+1) = bit (next b) k / 2^(b+1) := by
  have hphase (j : ℕ) : phase b (j+1) = phase (next b) j := by
    induction j with
    | zero => rfl
    | succ j ih => rw [phase, ih, phase]
  have hpos : pos b (k+1) = pos (next b) k + (b+1) := by
    induction k with
    | zero => simp [pos, phase, Nat.add_assoc]
    | succ k ih => rw [pos, ih, hphase, pos]; omega
  unfold bit
  rw [hpos, pow_add]
  field_simp

private theorem trunc_step (b k : ℕ) :
    trunc b (k+1) = 7 / 8 - (1 - trunc (next b) k) / 2^(b+1) := by
  induction k with
  | zero =>
    rw [trunc, trunc, bit_step, trunc]
    have he : bit b 0 = 1 / 8 := by norm_num [bit, pos]
    rw [he]
    ring
  | succ k ih => rw [trunc, ih, bit_step, trunc]; ring

/-- Advancing a phase changes the limit by an invertible rational affine map. -/
theorem affine_step (b : ℕ) :
    value b = 7 / 8 - (1 - value (next b)) / 2^(b+1) := by
  have hp : (0:ℝ) < 2^(b+1) := by positivity
  apply le_antisymm
  · rw [le_sub_comm, div_le_iff₀ hp, sub_le_comm]
    apply le_csInf (Set.range_nonempty _)
    rintro _ ⟨k,rfl⟩
    have h := (bounds b (k+1)).2.le
    rw [trunc_step, le_sub_comm, div_le_iff₀ hp, sub_le_comm] at h
    exact h
  · apply le_csInf (Set.range_nonempty _)
    rintro _ ⟨k,rfl⟩
    cases k with
    | zero =>
      have h := (bounds (next b) 0).2
      rw [trunc] at h ⊢
      have h₀ : bit b 0 = 1 / 8 := by norm_num [bit, pos]
      rw [h₀]
      have h₁ : 0 < bit (next b) 0 := by unfold bit; positivity
      linarith [div_nonneg (show 0 ≤ 1 - value (next b) by linarith) hp.le]
    | succ k =>
      rw [trunc_step]
      exact sub_le_sub_left (div_le_div_of_nonneg_right
        (sub_le_sub_left (bounds (next b) k).2.le _) hp.le) _

#print axioms affine_step
end
end ATG.Ternary
