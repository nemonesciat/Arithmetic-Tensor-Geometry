import ATG.TernaryMerge
import ATG.TernaryOrbit

namespace ATG.Ternary
noncomputable section

theorem descend_strict (d : ℕ) : StrictMono (descend d) := by
  induction d with
  | zero => exact fun _ _ h => h
  | succ d ih =>
    intro a b h
    rw [descend, descend]
    exact ih (by omega)

theorem first_turn (m d c : ℕ) (hm : 0 < m) (hc : 0 < c) :
    let u := 2*(2^d*m)-1
    turn (step ((step^[d]) (m,m+d,m+c))) = (u,u+descend d c,u+1) := by
  have h : 0 < 2^d*m := by positivity
  have h' : 0 < descend d c := lt_of_le_of_lt (Nat.zero_le _) (descend_strict d hc)
  rw [run_phase d c m hc hm]
  simp only [step, turn, Prod.mk.injEq]
  omega

private theorem antitone_digit (a b : ℕ) (h : a < b) : 2 * bit b 1 ≤ bit a 1 := by
  have hh : 2 * (2:ℝ)^(pos a 1) ≤ 2^(pos b 1) := by
    rw [mul_comm, ← pow_succ]
    apply pow_le_pow_right₀ (by norm_num)
    simp only [pos, phase]
    omega
  unfold bit
  rw [← mul_div_assoc, mul_one]
  exact (div_le_div_iff₀ (by positivity) (by positivity)).2 (by linarith)

theorem value_strict : StrictMono value := by
  intro a b h
  have upper := (bounds a 1).2
  have lowerB := (bounds b 0).1
  rw [trunc] at upper
  have same : trunc a 0 = trunc b 0 := rfl
  linarith [antitone_digit a b h]

def signal (m d c : ℕ) : ℝ :=
  m - 8 * (1 - value (descend d c)) / 2^(d+1)

private theorem window (d c : ℕ) (hc : 0 < c) :
    1 < 8*(1-value (descend d c)) ∧ 8*(1-value (descend d c)) < 2 := by
  let b := descend d c
  have hb : 0 < b := lt_of_le_of_lt (Nat.zero_le _) (descend_strict d hc)
  have init : trunc b 0 = 7/8 := by norm_num [trunc,bit,pos]
  have h := bounds b 0
  have hh : bit b 1 < 1/16 := by
    apply one_div_lt_one_div_of_lt (by norm_num)
    calc
      (16:ℝ) = 2^4 := by norm_num
      _ < 2 ^ pos b 1 := by
        apply pow_lt_pow_right₀ (by norm_num)
        simp only [pos,phase]
        omega
  change 1 < 8*(1-value b) ∧ 8*(1-value b) < 2
  constructor <;> linarith

theorem signal_bounds (m d c : ℕ) (hc : 0 < c) :
    (m:ℝ)-1 < signal m d c ∧ signal m d c < m := by
  have h : (2:ℝ) ≤ 2^(d+1) := by
    exact le_self_pow₀ (by norm_num) (by omega)
  have w := window d c hc
  unfold signal
  have lo : 0 < 8*(1-value (descend d c))/2^(d+1) :=
    div_pos (by linarith) (by positivity)
  have hi : 8*(1-value (descend d c))/2^(d+1) < 1 :=
    (div_lt_iff₀ (by positivity)).mpr (by linarith)
  constructor <;> linarith

theorem signal_order (m d e c f : ℕ) (hc : 0 < c) (hf : 0 < f) (h : d < e) :
    signal m d c < signal m e f := by
  unfold signal
  apply sub_lt_sub_left
  apply (div_lt_div_iff₀ (by positivity) (by positivity)).mpr
  have he : (2:ℝ)^(d+1)*2 ≤ 2^(e+1) := by
    rw [← pow_succ]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have u := mul_lt_mul_of_pos_right (window e f hf).2 (by positivity : (0:ℝ)<2^(d+1))
  have v := mul_lt_mul_of_pos_right (window d c hc).1 (by positivity : (0:ℝ)<2^(e+1))
  linarith

theorem recover (m n d e c f : ℕ) (hc : 0 < c) (hf : 0 < f)
    (h : signal m d c = signal n e f) : m=n ∧ d=e ∧ c=f := by
  have a := signal_bounds m d c hc
  have b := signal_bounds n e f hf
  have mn : m=n := by
    have h1 : (m:ℝ)<n+1 := by linarith
    have h2 : (n:ℝ)<m+1 := by linarith
    have e1 : m<n+1 := by exact_mod_cast h1
    have e2 : n<m+1 := by exact_mod_cast h2
    omega
  subst n
  have de : d=e := le_antisymm
    (le_of_not_gt (fun g => (signal_order m e d f c hf hc g).ne h.symm))
    (le_of_not_gt (fun g => (signal_order m d e c f hc hf g).ne h))
  subst e
  unfold signal at h
  have hi := (div_left_inj' (by positivity : (2:ℝ)^(d+1) ≠ 0)).mp (sub_right_inj.mp h)
  exact ⟨rfl,rfl,(descend_strict d).injective (value_strict.injective (by linarith))⟩

theorem multiplicities {ι : Type} [Fintype ι] (B : ι → ℕ)
    (hb : ∀ i, 30 ≤ B i) (dis : Separate B) (m n : ι → ℚ)
    (h : ∑ i, m i • value (B i) = ∑ i, n i • value (B i)) : m = n := by
  have hi := (algebraic_independence B hb dis).linearIndependent
  apply funext
  intro i
  apply sub_eq_zero.mp
  apply Fintype.linearIndependent_iff.mp hi (fun j => m j - n j) _ i
  simp only [sub_smul, Finset.sum_sub_distrib, sub_eq_zero]
  exact h

open Filter Topology

private def shift (j : ℕ) (w : Triple) : Triple := (w.1+j,w.2.1+j,w.2.2+j)

private theorem translate (w : Triple) (hw : 0 < low w) (n j : ℕ) :
    step^[n] (shift j w) = shift (2^n*j) (step^[n] w) := by
  induction n generalizing w j with
  | zero => simp
  | succ n ih =>
    obtain ⟨x,y,z⟩ := w
    have hs : step (shift j (x,y,z)) = shift (2*j) (step (x,y,z)) := by
      simp only [shift, step, Prod.mk.injEq,low] at *
      omega
    have hp : 0 < low (step (x,y,z)) := by simp only [low,step] at *; omega
    rw [Function.iterate_succ_apply, hs, ih (step (x,y,z)) hp (2*j),
      Function.iterate_succ_apply step, pow_succ, mul_assoc]

private theorem shifted_low (u b k : ℕ) (hu : 0 < u) (hb : 30 ≤ b) :
    low (step^[k] (u,u+b,u+1)) + 2^k*7 =
      low (orbit b (k+3)) + 2^k*u := by
  have comm : Function.Commute turn step := fun _ => rfl
  have hov : turn (orbit b (k+3)) = step^[k] (7,7+b,8) := by
    unfold orbit
    rw [Function.iterate_add_apply, comm.iterate_right k]
    exact congrArg (step^[k]) (start b hb)
  have h0 : shift 7 (u,u+b,u+1) = shift u (7,7+b,8) := by
    simp only [shift,Prod.mk.injEq]; omega
  have aux := congrArg (step^[k]) h0
  rw [translate (u,u+b,u+1) (by simp only [low]; omega), translate (7,7+b,8) (by simp only [low]; omega), ← hov] at aux
  have eq := congrArg low aux
  simp only [shift, low, turn] at *
  omega

theorem signal_limit (m d c : ℕ) (hm : 0 < m) (hc : 0 < c) (hb : 30 ≤ descend d c) :
    Tendsto (fun n => (low (step^[n] (m,m+d,m+c)) : ℝ) / 2^n)
      atTop (𝓝 (signal m d c)) := by
  let b := descend d c
  let u := 2*(2^d*m)-1
  have huge : 0 < 2^d*m := by positivity
  have hu : 0 < u := by unfold u; omega
  have cast : (u:ℝ) = 2*(2^d*m)-1 := by
    unfold u
    rw [Nat.cast_sub (by omega)]
    push_cast
    rfl
  have ht := (tendsto_add_atTop_iff_nat 3).mpr (normLimit b hb)
  have hlim := ((ht.const_mul 8).add_const ((u:ℝ)-7)).div_const ((2:ℝ)^(d+1))
  have goal : (8 * value b + ((u:ℝ)-7)) / 2^(d+1) = signal m d c := by
    rw [cast]; unfold signal; change _ = (m:ℝ)-8*(1-value b)/2^(d+1)
    field_simp
    <;> ring
  rw [goal] at hlim
  apply (tendsto_add_atTop_iff_nat (d+1)).mp
  apply hlim.congr'
  filter_upwards with k
  have turneq : turn (step^[k+(d+1)] (m,m+d,m+c)) = step^[k] (u,u+b,u+1) := by
    have comm : Function.Commute turn step := fun _ => rfl
    rw [Function.iterate_add_apply, comm.iterate_right k, Function.iterate_succ_apply' step]
    exact congrArg (step^[k]) (first_turn m d c hm hc)
  have eq := shifted_low u b k hu hb
  rw [← turneq, show ∀ x, low (turn x) = low x from fun x => low_turn x 1] at eq
  have e := congrArg Nat.cast (α := ℕ) (β := ℝ) eq
  push_cast at e
  simp only [normMin,pow_add]
  field_simp
  <;> linarith

#print axioms signal_limit
#print axioms recover
#print axioms first_turn
#print axioms multiplicities
end
end ATG.Ternary
