import ATG.TernaryGrowth

/-! Separation of digit positions from strictly ordered phase states. -/
open Filter
namespace ATG.Ternary
noncomputable section

private lemma upperAux (n c : ℕ) : 2 * descend n c ≤ 2*c + n*(n-1) := by
  induction n generalizing c with
  | zero => simp [descend]
  | succ n ih =>
    rw [descend, Nat.succ_sub_one]
    have h := ih (c + min c n)
    have := min_le_right c n
    cases n with
    | zero => simp at *; omega
    | succ n => rw [Nat.succ_sub_one] at h; nlinarith

theorem next_upper {b : ℕ} (hb : 30 ≤ b) : 2 * next b ≤ b*b := by
  rw [← phase_formula]
  have h := upperAux b 1
  cases b with
  | zero => omega
  | succ b => rw [Nat.succ_sub_one] at h; nlinarith

private lemma cut_bound {b : ℕ} (hb : 30 ≤ b) : 4 * (cut b + 1) ≤ b := by
  have h : ∀ n : ℕ, 6 ≤ n → 4*n + 7 ≤ 2^n := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => decide
    | succ n hn ih => rw [pow_succ]; omega
  have hv := h (b/4-1) (by omega)
  have := cut_min (b := b) (i := b/4-1) (by omega)
  omega

theorem next_increment {b : ℕ} (hb : 30 ≤ b) :
    4 * next b + 3 * b ≤ 4 * next (b+1) := by
  have ht := cut_bound hb
  have hs := cut_spec b
  have hl : cut b ≤ cut (b+1) := cut_min (by have := cut_spec (b+1); omega)
  have hu : cut (b+1) ≤ cut b + 1 := cut_min (by rw [pow_succ]; omega)
  unfold next
  rcases eq_or_lt_of_le hl with h|h
  · rw [← h]
    let m := b - cut b - 1
    have hu' : b - cut b = m+1 := by unfold m; omega
    have hv : b+1-cut b = m+2 := by unfold m; omega
    rw [hv, hu', Nat.add_sub_cancel, show m+2-1 = m+1 by omega,
        show (m+2)*(m+1) = (m+1)*m + 2*(m+1) by ring]
    omega
  · have hx : 2^cut b + cut b + 1 < b+1 := lt_of_not_ge (fun h' =>
      (not_le_of_gt h) (cut_min h'))
    rw [show cut (b+1) = cut b + 1 by omega, Nat.add_sub_add_right, pow_succ]
    omega

theorem next_difference {b d : ℕ} (hb : 30 ≤ b) (h : b ≤ d) :
    4 * next b + 3 * b * (d-b) ≤ 4 * next d := by
  induction d, h using Nat.le_induction with
  | base => simp
  | succ d hd ih =>
    rw [Nat.succ_sub hd, Nat.mul_succ]
    have := next_increment (hb.trans hd)
    omega
private lemma phase_bound {b d : ℕ} (hb : 30 ≤ b) (hbd : b < d) (k : ℕ) :
    (k+2)*phase b k ≤ 2*b*(phase d k - phase b k) := by
  induction k with
  | zero =>
    simp only [phase]
    simpa using Nat.mul_le_mul_left (2*b) (show 1 ≤ d-b by omega)
  | succ k ih =>
    let x := phase b k
    let y := phase d k
    have hx : 30 ≤ x := by have := (large b hb k).1; unfold x; omega
    change (k+2)*x ≤ 2*b*(y-x) at ih
    have hxy : x ≤ y := by
      by_contra! h
      rw [Nat.sub_eq_zero_of_le h.le, Nat.mul_zero] at ih
      exact (not_lt_of_ge ih) (by positivity)
    have hn : 3*x*(y-x) ≤ 4*(next y - next x) := by
      have := next_difference hx hxy
      omega
    change (k+1+2)*next x ≤ 2*b*(next y - next x)
    apply Nat.le_of_mul_le_mul_left _ (show 0 < 4*x by positivity)
    calc
      _ = (2*x*(k+3))*(2*next x) := by ring
      _ ≤ (2*x*(k+3))*(x*x) := Nat.mul_le_mul_left _ (next_upper hx)
      _ ≤ (3*x*x)*((k+2)*x) := by nlinarith [show 0 ≤ x*x*x*k by positivity]
      _ ≤ (3*x*x)*(2*b*(y-x)) := Nat.mul_le_mul_left _ ih
      _ = (x*(2*b))*(3*x*(y-x)) := by ring
      _ ≤ (x*(2*b))*(4*(next y-next x)) := Nat.mul_le_mul_left _ hn
      _ = _ := by ring

theorem phase_separation {b d : ℕ} (hb : 30 ≤ b) (hbd : b < d) (N : ℕ) :
    ∀ᶠ k in atTop, N * phase b k < phase d k := by
  filter_upwards [eventually_ge_atTop (2*b*N)] with k hk
  have h := phase_bound hb hbd k
  have hx := (large b hb k).1
  have ht : 2*b*(N * phase b k) < 2*b*(phase d k-phase b k) := by
    rw [← mul_assoc]
    exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right (by omega) (by omega)) h
  have := Nat.lt_of_mul_lt_mul_left ht
  omega

private lemma phase_add (b i k : ℕ) : phase b (i+k) = phase (phase b i) k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [← Nat.add_assoc]; simp only [phase, ih]

theorem shifted_pos_separation {b d i j : ℕ} (hb : 30 ≤ b) (_hd : 30 ≤ d)
    (h : phase b i < phase d j) (N : ℕ) :
    ∀ᶠ k in atTop, N * pos b (i+k+1) < pos d (j+k+1) := by
  have hi := (large b hb i).1
  filter_upwards [phase_separation (by omega : 30 ≤ phase b i) h (N*3)] with k hk
  rw [← phase_add, ← phase_add, mul_assoc] at hk
  have hl : pos b (i+k+1) ≤ 3 * phase b (i+k) := by
    obtain ⟨h1,h2⟩ := large b hb (i+k)
    rw [pos]
    omega
  have hlast : phase d (j+k) < pos d (j+k+1) := by rw [pos]; omega
  exact lt_of_le_of_lt (Nat.mul_le_mul_left _ hl) (hk.trans hlast)

theorem pos_separation {b d : ℕ} (hb : 30 ≤ b) (hbd : b < d) (N : ℕ) :
    ∀ᶠ k in atTop, N * pos b (k+1) < pos d (k+1) := by
  simpa using shifted_pos_separation (i := 0) (j := 0) hb (d := d) (by omega) hbd N

#print axioms shifted_pos_separation
end
end ATG.Ternary
