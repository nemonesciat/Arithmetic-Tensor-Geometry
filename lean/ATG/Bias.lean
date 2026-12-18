import ATG.Limits

namespace ATG
noncomputable section

theorem eval_bound (cs : List Nat) : |evalH (-r) cs| ≤ evalH r cs := by
  induction cs with
  | nil => simp [evalH]
  | cons c cs ih =>
    rw [evalH, evalH]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_neg, abs_of_pos r_pos, abs_of_nonneg (Nat.cast_nonneg c)]
    exact add_le_add_left (mul_le_mul_of_nonneg_left ih r_pos.le) _

theorem positive_eval (c : Nat) (cs : List Nat) (hc : 0 < c) :
    0 < evalH r (c :: cs) := by
  rw [evalH]
  have hz := (abs_nonneg _).trans (eval_bound cs)
  exact add_pos_of_pos_of_nonneg (by exact_mod_cast hc) (mul_nonneg r_pos.le hz)

def penalty (cs : List Nat) : ℝ :=
  K / (1 - r * |evalH (-r) cs / evalH r cs|)

/-- The proposed leading coefficient is strictly larger than K for every
admissible fixed list. Identifying it with an actual limit is a separate step. -/
theorem strict_penalty (c : Nat) (cs : List Nat) (hc : 0 < c) :
    K < penalty (c :: cs) := by
  have hp := positive_eval c cs hc
  have hn := fixed_obstruction c cs hc
  have hu : |evalH (-r) (c::cs) / evalH r (c::cs)| ≤ 1 := by
    rw [abs_div, abs_of_pos hp, div_le_iff₀ hp, one_mul]
    exact eval_bound _
  have hl := abs_pos.mpr (div_ne_zero hn hp.ne')
  have hh := mul_le_mul_of_nonneg_left hu r_pos.le
  rw [mul_one] at hh
  rw [penalty, lt_div_iff₀ (sub_pos.mpr (hh.trans_lt r_lt))]
  linarith [mul_pos K_pos (mul_pos r_pos hl)]

/-- Generating polynomial of an exponent list (as opposed to coefficients). -/
def gen (x : ℝ) : List Nat → ℝ
  | [] => 0
  | j :: js => x^j + gen x js

theorem gen_append (x : ℝ) (a b : List Nat) :
    gen x (a ++ b) = gen x a + gen x b := by
  induction a with
  | nil => simp [gen]
  | cons j js ih => simp [gen, ih, add_assoc]

theorem gen_shift (x : ℝ) (a : List Nat) (j : Nat) :
    gen x (a.map (j + ·)) = x^j * gen x a := by
  induction a with
  | nil => simp [gen]
  | cons k ks ih => simp [gen, ih, pow_add, mul_add]

theorem gen_tensor (x : ℝ) (a b : List Nat) :
    gen x (tensor a b) = gen x a * gen x b := by
  induction b with
  | nil => simp [gen, tensor]
  | cons j js ih =>
    rw [tensor, gen_append, gen_shift, ih]
    simp only [gen]
    ring

theorem gen_power (x : ℝ) (a : List Nat) (n : Nat) :
    gen x (power a n) = gen x a ^ n := by
  induction n with
  | zero => simp [power, gen]
  | succ n ih => rw [power, gen_tensor, ih, pow_succ]

theorem gen_task (x : ℝ) (s n m : Nat) :
    gen x (task s n m) = (1+x^s)^n * (1+x)^m := by
  induction m with
  | zero => simp [task_zero, gen_power, gen]
  | succ m ih =>
    rw [task_next, gen_tensor, ih, pow_succ (1+x)]
    simp [T, gen, mul_assoc]

theorem bias_power (m : Nat) : gen (-r) (power T m) / gen r (power T m) = r^m := by
  rw [gen_power, gen_power, ← div_pow]
  have h : gen (-r) T / gen r T = r := by
    simp only [T, gen, pow_zero, pow_one, add_zero]
    rw [div_eq_iff (ne_of_gt (by linarith [r_pos]))]
    nlinarith [r_eq]
  rw [h]

theorem coefficient_power (m : Nat) :
    K / (1 - r * |gen (-r) (power T m) / gen r (power T m)|) = coeff m := by
  rw [bias_power, abs_of_pos (pow_pos r_pos m), coeff, pow_succ']

end
end ATG
