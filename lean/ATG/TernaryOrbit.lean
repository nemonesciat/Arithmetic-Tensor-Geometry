import Mathlib.Algebra.Field.ZMod
import ATG.TernaryValuation
import Mathlib.Analysis.SpecificLimits.Basic

/-! From the full sequence of shifted minima to the digit-defined constant. -/
namespace ATG.Ternary
open Filter Topology
noncomputable section

abbrev Triple := ℕ × ℕ × ℕ
def low (w : Triple) := min w.1 (min w.2.1 w.2.2)
def orbit (b n : ℕ) := step^[n] (1,3,b)
def normMin (b n : ℕ) : ℝ := low (orbit b n) / (2:ℝ)^n

theorem low_turn (w : Triple) (k : ℕ) : low (turn^[k] w) = low w := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply', ← ih]
    simp only [low, turn]
    omega

theorem phase_state (b : ℕ) (hb : 30 ≤ b) (j : ℕ) :
    ∃ m : ℕ, 0 < m ∧
    turn^[j+1] (orbit b (pos b j)) = (m,m+phase b j,m+1) ∧
    (m:ℝ) / 2^pos b j = trunc b j := by
  induction j with
  | zero =>
    exact ⟨7, by decide, start b hb, by norm_num [pos,trunc,bit]⟩
  | succ j ih =>
    obtain ⟨m,hm,hw,hr⟩ := ih
    let u := 2 * (2^phase b j * m)
    have hu : 2 ≤ u := by
      have : 0 < 2^phase b j * m := by positivity
      unfold u
      omega
    refine ⟨u-1, by omega, ?_, ?_⟩
    · have comm : Function.Commute turn step := fun _ => rfl
      have hpos : pos b (j+1) = (phase b j + 1) + pos b j := by rw [pos]; omega
      have orb : orbit b (pos b (j+1)) =
          step^[phase b j+1] (orbit b (pos b j)) := by
        unfold orbit
        rw [hpos, Function.iterate_add_apply]
      rw [orb, Function.iterate_succ_apply' turn, (comm.iterate_left (j+1)).iterate_right (phase b j+1) (orbit b (pos b j)), hw, Function.iterate_succ_apply' step]
      exact phase_switch (phase b j) m hm
    · rw [trunc, ← hr, Nat.cast_sub (by omega : 1 ≤ u)]
      unfold bit u
      push_cast
      rw [show pos b (j+1) = pos b j + (phase b j + 1) by rw [pos]; omega, pow_add, pow_succ]
      field_simp

theorem event_eq (b : ℕ) (hb : 30 ≤ b) (j : ℕ) :
    normMin b (pos b j) = trunc b j := by
  obtain ⟨m,_,hw,hr⟩ := phase_state b hb j
  unfold normMin
  rw [← low_turn _ (j+1), hw, show low (m,m+phase b j,m+1) = m by unfold low; dsimp; omega]
  exact hr

theorem normAnti (b : ℕ) : Antitone (normMin b) := by
  apply antitone_nat_of_succ_le
  intro i
  have h : low (orbit b (i+1)) ≤ 2 * low (orbit b i) := by
    rw [show orbit b (i+1) = step (orbit b i) by exact Function.iterate_succ_apply' _ _ _]
    have aux (x y : ℕ) : x + min x (y-1) ≤ 2*x := by omega
    have mm (x y : ℕ) : 2 * min x y = min (2*x) (2*y) := by omega
    simp only [step,low,mm]
    exact min_le_min (aux _ _) (min_le_min (aux _ _) (aux _ _))
  have hh : (low (orbit b (i+1)) : ℝ) ≤ 2 * low (orbit b i) := by exact_mod_cast h
  unfold normMin
  rw [pow_succ]
  field_simp
  linarith

theorem normLimit (b : ℕ) (hb : 30 ≤ b) : Tendsto (normMin b) atTop (𝓝 (value b)) := by
  have lb (n : ℕ) : value b ≤ normMin b n := by
    have hn : n ≤ pos b n := by
      induction n with
      | zero => omega
      | succ i ih => rw [pos]; omega
    exact (bounds b n).2.le.trans ((event_eq b hb n).symm.le.trans (normAnti b hn))
  apply tendsto_order.2
  constructor
  · intro a ha
    exact Eventually.of_forall fun n => ha.trans_le (lb n)
  · intro a ha
    obtain ⟨j,hj⟩ : ∃ j, trunc b j < a := by
      by_contra! h
      exact ha.not_ge (le_csInf (Set.range_nonempty _) (by rintro _ ⟨j,rfl⟩; exact h j))
    exact (eventually_ge_atTop (pos b j)).mono fun n hn =>
      (normAnti b hn).trans_lt ((event_eq b hb j).trans_lt hj)

def unshift (b : ℕ) (w : Triple) : Triple := (w.1-1,w.2.1-3,w.2.2-b)
def depth (b n : ℕ) := low (unshift b (orbit b n))

theorem depthLimit (b : ℕ) (hb : 30 ≤ b) :
    Tendsto (fun n => (depth b n : ℝ) / 2^n) atTop (𝓝 (value b)) := by
  have h0 : Tendsto (fun n : ℕ => (b:ℝ) / 2^n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  have h1 := (normLimit b hb).sub h0
  rw [sub_zero] at h1
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le h1 (normLimit b hb)
  · intro i
    have h : low (orbit b i) ≤ depth b i + b := by
      simp only [depth,unshift,low]
      omega
    change (low (orbit b i) : ℝ) / 2^i - (b:ℝ) / 2^i ≤ (depth b i:ℝ) / 2^i
    rw [← sub_div]
    apply div_le_div_of_nonneg_right _ (by positivity)
    rw [sub_le_iff_le_add]
    exact_mod_cast h
  · intro i
    have h : depth b i ≤ low (orbit b i) := by
      simp only [depth,unshift,low]
      omega
    change (depth b i : ℝ) / 2^i ≤ (low (orbit b i) : ℝ) / 2^i
    exact div_le_div_of_nonneg_right (Nat.cast_le.mpr h) (by positivity)

open ATG.Valuation

/-- Exact common divisibility of all three coordinate polynomials. -/
def common (p b n j : ℕ) : Prop :=
  let P : Tri ℤ := p
  let f := (evolve P b)^[n] (indets ℤ)
  (P^j ∣ f.1) ∧ (P^j ∣ f.2.1) ∧ (P^j ∣ f.2.2)

theorem exactDepth (K : Type) [CommRing K] [IsDomain K]
    (p b n : ℕ) (hp : 0 < p) (hK : (p : K) = 0) (hb : 30 ≤ b) :
    common p b n (depth b n) ∧ ¬ common p b n (depth b n + 1) := by
  obtain ⟨u,v,t,hw,⟨hu,nu⟩,⟨hv,nv⟩,⟨ht,nt⟩⟩ :=
    valuation_recurrence K p b n hp hK (by omega)
  have he : depth b n = min u (min v t) := by
    unfold depth unshift orbit
    rw [hw]
    simp [low]
  rw [he]
  constructor
  · exact ⟨dvd_trans (pow_dvd_pow _ (by omega)) hu,
      dvd_trans (pow_dvd_pow _ (by omega)) hv, dvd_trans (pow_dvd_pow _ (by omega)) ht⟩
  · rintro ⟨x,y,z⟩
    by_cases h : u ≤ min v t
    · apply nu; rw [min_eq_left h] at x; exact x
    rw [min_eq_right (by omega : min v t ≤ u)] at y z
    rcases le_total v t with g | g
    · rw [min_eq_left g] at y; exact nv y
    · rw [min_eq_right g] at z; exact nt z

/-- Use the prime field for K. The sequence is exact common content,
and its normalized limit is transcendental. -/
theorem polynomial_growth (K : Type) [CommRing K] [IsDomain K]
    (p b : ℕ) (hp : 0 < p) (hK : (p : K) = 0) (hb : 30 ≤ b) :
    (∀ n, common p b n (depth b n) ∧ ¬ common p b n (depth b n + 1)) ∧
    Tendsto (fun n => (depth b n : ℝ) / 2^n) atTop (𝓝 (value b)) ∧
    Transcendental ℤ (value b) :=
  ⟨fun n => exactDepth K p b n hp hK hb, depthLimit b hb, transcendence b hb⟩

theorem prime_growth (p b : ℕ) (hp : p.Prime) (hb : 30 ≤ b) :
    (∀ n, common p b n (depth b n) ∧ ¬ common p b n (depth b n + 1)) ∧
    Tendsto (fun n => (depth b n : ℝ) / 2^n) atTop (𝓝 (value b)) ∧
    Transcendental ℤ (value b) := by
  letI : Fact p.Prime := ⟨hp⟩
  exact polynomial_growth (ZMod p) p b hp.pos (ZMod.natCast_self p) hb

#print axioms prime_growth
end
end ATG.Ternary
