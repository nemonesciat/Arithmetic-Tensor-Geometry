import Mathlib.NumberTheory.Transcendental.Liouville.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The real constant defined by the closed phase recurrence in the paper.
The identification with polynomial coefficient valuations is proved on paper. -/
namespace ATG.Ternary
noncomputable section

private theorem existsCut (b : ℕ) : ∃ j : ℕ, b ≤ 2^j + j + 1 :=
  ⟨b / 2, by have := @Nat.lt_two_pow_self (b / 2); omega⟩

def cut (b : ℕ) := Nat.find (existsCut b)

def next (b : ℕ) : ℕ :=
  2 ^ cut b + (b - cut b) * (b - cut b - 1) / 2

theorem cut_spec (b : ℕ) : b ≤ 2^cut b + cut b + 1 :=
  Nat.find_spec (existsCut b)

theorem cut_min {b i : ℕ} (h : b ≤ 2^i + i + 1) : cut b ≤ i :=
  Nat.find_min' (existsCut b) h

/-- The rising coordinate while the other counts down from b. -/
def descend : ℕ → ℕ → ℕ
  | 0, c => c
  | b+1, c => descend b (c + min c b)

private theorem tail (b c : ℕ) (h : b ≤ c+1) :
    2 * descend b c = 2*c + b*(b-1) := by
  induction b generalizing c with
  | zero => simp [descend]
  | succ b ih =>
    rw [descend, min_eq_right (show b ≤ c by omega), ih (c+b) (by omega)]
    cases b with
    | zero => simp
    | succ b => simp only [Nat.succ_sub_one]; ring

private theorem doublingPart (b i : ℕ) (hi : i ≤ cut b) :
    descend b 1 = descend (b-i) (2^i) := by
  induction i with
  | zero => simp
  | succ i ih =>
    have h : 2^i + i + 1 < b := lt_of_not_ge (fun h => by
      have := cut_min h
      omega)
    rw [ih (by omega)]
    have hn := Nat.zero_le (2^i)
    have he : b-i = (b-(i+1))+1 := by omega
    rw [he, descend, min_eq_left (show 2^i ≤ b-(i+1) by exact Nat.le_sub_of_add_le (by omega)), pow_succ]
    rw [mul_two]

theorem phase_formula (b : ℕ) : descend b 1 = next b := by
  rw [doublingPart b (cut b) le_rfl]
  have h := tail (b-cut b) (2^cut b) (by have := cut_spec b; have hn := Nat.zero_le (2^cut b); omega)
  unfold next
  omega

/-- The three shifted valuations. Subtraction is exact on positive inputs. -/
def step (w : ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ :=
  let (x,y,z) := w
  (x + min x (z-1), y + min y (x-1), z + min z (y-1))

def turn (w : ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ := (w.2.1,w.2.2,w.1)

theorem rotation (w : ℕ × ℕ × ℕ) : step (turn w) = turn (step w) := rfl

theorem start (b : ℕ) (hb : 30 ≤ b) :
    turn (step (step (step (1,3,b)))) = (7,7+b,8) := by
  simp only [step, turn, Prod.mk.injEq]
  omega

private theorem regular_step (b c m : ℕ) (hc : 0 < c) (hm : 0 < m) :
    step (m,m+(b+1),m+c) = (2*m,2*m+b,2*m+(c+min c b)) := by
  simp only [step, Prod.mk.injEq]
  omega

theorem run_phase (b c m : ℕ) (hc : 0 < c) (hm : 0 < m) :
    (step^[b]) (m,m+b,m+c) =
      (2^b*m,2^b*m,2^b*m + descend b c) := by
  induction b generalizing c m with
  | zero => simp [descend]
  | succ b ih =>
    rw [Function.iterate_succ_apply, regular_step b c m hc hm,
        ih (c + min c b) (2*m) (by omega) (by omega), descend, pow_succ, mul_assoc]

theorem phase_switch (b m : ℕ) (hm : 0 < m) :
    let u := 2*(2^b*m)-1
    turn (step ((step^[b]) (m,m+b,m+1))) = (u,u+next b,u+1) := by
  have hm' : 0 < 2^b*m := by positivity
  have hb : 0 < next b := by unfold next; positivity
  rw [run_phase b 1 m (by decide) hm, phase_formula]
  simp only [turn, step, Prod.mk.injEq]
  omega

theorem first_sample : next 30 = 332 := by
  rw [← phase_formula]
  decide

theorem growth {b : ℕ} (hb : 30 ≤ b) : b*b ≤ 10 * next b := by
  have hc : cut b ≤ b/2 := cut_min (by have := @Nat.lt_two_pow_self (b/2); omega)
  have h : b*b ≤ 10 * ((b - cut b) * (b - cut b - 1) / 2) := by
    have h1 : b ≤ 2 * (b - cut b) := by omega
    have h2 : b + 2 ≤ 2 * (b - cut b - 1) + 4 := by omega
    have m := Nat.mul_le_mul h1 h2
    have h3 : b - cut b ≤ b := Nat.sub_le _ _
    have h4 : b * b ≥ 30 * b := Nat.mul_le_mul_right b hb
    have h6 : b*b + 5 ≤ 5 * ((b - cut b) * (b - cut b - 1)) := by
      nlinarith
    omega
  exact h.trans (Nat.mul_le_mul_left _ (Nat.le_add_left _ _))

def phase (b : ℕ) : ℕ → ℕ
  | 0 => b
  | n+1 => next (phase b n)

def pos (b : ℕ) : ℕ → ℕ
  | 0 => 3
  | n+1 => pos b n + phase b n + 1

theorem large (b : ℕ) (hb : 30 ≤ b) (n : ℕ) :
    30+n ≤ phase b n ∧ pos b n ≤ phase b n := by
  induction n with
  | zero => simp [phase, pos]; omega
  | succ n ih =>
    have h : 30 ≤ phase b n := by omega
    have g := growth h
    have := Nat.mul_le_mul_right (phase b n) h
    rw [pos, phase]
    omega

theorem gap (b : ℕ) (hb : 30 ≤ b) (k : ℕ) :
    ∃ n, pos b n * k + 1 < pos b (n+1) := by
  let n := 20*k
  obtain ⟨h, hp⟩ := large b hb n
  have h' : 30 + 20*k ≤ phase b n := h
  have h'' := Nat.mul_le_mul_left (phase b n) h'
  have g := growth (show 30 ≤ phase b n by omega)
  have eq : phase b (n+1) = next (phase b n) := rfl
  refine ⟨n+1, ?_⟩
  change (pos b n + phase b n + 1) * k + 1 < pos b n + phase b n + 1 + phase b (n+1) + 1
  nlinarith [Nat.mul_le_mul_right k hp]

def bit (b n : ℕ) : ℝ := 1 / 2 ^ pos b n

def trunc (b : ℕ) : ℕ → ℝ
  | 0 => 1 - bit b 0
  | n+1 => trunc b n - bit b (n+1)

def value (b : ℕ) : ℝ := sInf (Set.range (trunc b))

theorem halves (b n : ℕ) : 2 * bit b (n+1) ≤ bit b n := by
  have h : (2:ℝ)^pos b n * 2 ≤ 2 ^ pos b (n+1) := by
    rw [← pow_succ]
    exact pow_le_pow_right₀ (by norm_num) (by change pos b n + 1 ≤ pos b n + phase b n + 1; omega)
  unfold bit
  rw [← mul_div_assoc]
  apply (div_le_div_iff₀ (by positivity) (by positivity)).2
  linarith

theorem lower (b n m : ℕ) : trunc b n - 2 * bit b (n+1) ≤ trunc b m := by
  have anti : Antitone (trunc b) := antitone_nat_of_succ_le fun i => by
    rw [trunc]; exact sub_le_self _ (by unfold bit; positivity)
  rcases le_total m n with h | h
  · exact le_trans (sub_le_self _ (by unfold bit; positivity)) (anti h)
  · have aux : trunc b n - 2 * bit b (n+1) ≤ trunc b m - 2 * bit b (m+1) := by
      induction m, h using Nat.le_induction with
      | base => exact le_rfl
      | succ i hi ih =>
        rw [trunc]
        linarith [halves b (i+1)]
    exact aux.trans (sub_le_self _ (by unfold bit; positivity))

theorem bounds (b n : ℕ) :
    trunc b n - 2 * bit b (n+1) ≤ value b ∧ value b < trunc b n := by
  constructor
  · exact le_csInf (Set.range_nonempty _) (by rintro _ ⟨m,rfl⟩; exact lower b n m)
  · have h : BddBelow (Set.range (trunc b)) :=
      ⟨_, by rintro _ ⟨m,rfl⟩; exact lower b n m⟩
    refine lt_of_le_of_lt (csInf_le h (Set.mem_range_self (n+1))) ?_
    rw [trunc]; exact sub_lt_self _ (by unfold bit; positivity)

theorem numerator (b n : ℕ) :
    ∃ a : ℤ, trunc b n = (a : ℝ) / 2 ^ pos b n := by
  induction n with
  | zero => exact ⟨7, by norm_num [trunc, bit, pos]⟩
  | succ i ih =>
    obtain ⟨a, ha⟩ := ih
    refine ⟨a * 2^(phase b i+1) - 1, ?_⟩
    rw [trunc, ha]
    unfold bit
    rw [show pos b (i+1) = pos b i + (phase b i+1) by rw [pos]; omega, pow_add]
    push_cast
    field_simp

theorem isLiouville (b : ℕ) (hb : 30 ≤ b) : Liouville (value b) := by
  intro k
  obtain ⟨n, hn⟩ := gap b hb k
  obtain ⟨a, ha⟩ := numerator b n
  have hpos : pos b n ≠ 0 := by cases n <;> simp [pos]
  refine ⟨a, (2 : ℤ)^pos b n, one_lt_pow₀ (by norm_num) hpos, ?_⟩
  push_cast
  rw [← ha]
  obtain ⟨lo,hi⟩ := bounds b n
  refine ⟨hi.ne, ?_⟩
  rw [abs_of_neg (sub_neg.mpr hi)]
  have h : 2 * bit b (n+1) < 1 / ((2:ℝ)^pos b n)^k := by
    unfold bit
    rw [← mul_div_assoc, ← pow_mul]
    apply (div_lt_div_iff₀ (by positivity) (by positivity)).2
    have hh := pow_lt_pow_right₀ (show (1:ℝ)<2 by norm_num) hn
    rw [pow_succ] at hh
    linarith
  linarith

theorem transcendence (b : ℕ) (hb : 30 ≤ b) : Transcendental ℤ (value b) :=
  (isLiouville b hb).transcendental

#print axioms phase_switch
#print axioms phase_formula
#print axioms transcendence
end
end ATG.Ternary
