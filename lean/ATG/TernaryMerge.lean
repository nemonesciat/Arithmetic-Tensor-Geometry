import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import ATG.TernaryIndependence
import ATG.TernaryCut
import ATG.TernarySeparation
import Mathlib.Analysis.SpecificLimits.Basic

/-! Global digit separation and algebraic independence for disjoint orbits. -/
namespace ATG.Ternary
open Filter Topology
noncomputable section

lemma digitStrict (b : ℕ) : StrictMono (pos b) := by
  apply strictMono_nat_of_lt_succ
  intro n
  rw [pos]
  omega

lemma phaseStep {b : ℕ} (hb : 30 ≤ b) (n : ℕ) : phase b n < phase b (n+1) := by
  have h := (large b hb n).1
  have g := growth (show 30 ≤ phase b n by omega)
  rw [phase]
  nlinarith

variable {ι : Type} (B : ι → ℕ)
def Separate : Prop := ∀ i j, i ≠ j → ∀ k l, phase (B i) k ≠ phase (B j) l

variable (hb : ∀ i, 30 ≤ B i) (dis : Separate B)

include hb dis in
lemma adjacent (i j : ι) (N : ℕ) :
    ∀ᶠ k in atTop, ∀ l, (i ≠ j → pos (B i) k ≠ pos (B j) l) ∧
      (pos (B i) k < pos (B j) l → N * pos (B i) k < pos (B j) l) := by
  by_cases e : i = j
  · subst j
    obtain ⟨K,hK⟩ := eventually_atTop.1 (shifted_pos_separation (hb i) (hb i) (phaseStep (hb i) 0) N)
    filter_upwards [eventually_ge_atTop (K+1)] with k hk l
    refine ⟨by simp, fun h => ?_⟩
    have hkl := (digitStrict (B i)).lt_iff_lt.mp h
    have t := hK (k-1) (by omega)
    rw [show 0+(k-1)+1 = k by omega,show 0+1+(k-1)+1 = k+1 by omega] at t
    exact t.trans_le ((digitStrict _).monotone hkl)
  classical
  let u := B j + 1
  have hex : ∃ n, phase (B i) u < phase (B j) n :=
    ⟨phase (B i) u, by have := (large (B j) (hb j) (phase (B i) u)).1; omega⟩
  obtain ⟨v,lo,hi⟩ : ∃ v, phase (B j) v < phase (B i) u ∧ phase (B i) u < phase (B j) (v+1) := by
    have ht := Nat.find_spec hex
    cases he : Nat.find hex with
    | zero =>
      rw [he, phase] at ht
      have := (large (B i) (hb i) u).1
      unfold u at *
      omega
    | succ v =>
      rw [he] at ht
      exact ⟨v, lt_of_le_of_ne (le_of_not_gt (Nat.find_min hex (show v < Nat.find hex by omega)))
        (dis j i (Ne.symm e) v u), ht⟩
  obtain ⟨K,hK⟩ := eventually_atTop.1 ((shifted_pos_separation (hb j) (hb i) lo 1).and
    (shifted_pos_separation (hb i) (hb j) hi (N+1)))
  filter_upwards [eventually_ge_atTop (u+K+1)] with k hk l
  obtain ⟨a,c⟩ := hK (k-u-1) (by omega)
  rw [one_mul, show u+(k-u-1)+1 = k by omega] at a
  rw [show u+(k-u-1)+1 = k by omega, Nat.succ_mul] at c
  by_cases t : l ≤ v+(k-u-1)+1
  · have := (digitStrict _).monotone t |>.trans_lt a
    exact ⟨fun _ => by omega, by omega⟩
  · have := c.trans_le ((digitStrict _).monotone (show v+1+(k-u-1)+1 ≤ l by omega))
    exact ⟨fun _ => by omega, by omega⟩

open Classical in
def tick (n : ℕ) : ℕ := sInf {m | n ≤ m ∧ ∃ i k, pos (B i) k = m}

lemma tick_le {n m : ℕ} (hm : n ≤ m) (i : ι) (k : ℕ) (e : pos (B i) k = m) :
    tick B n ≤ m := Nat.sInf_le (show m ∈ {t | n ≤ t ∧ ∃ i k, pos (B i) k = t} from ⟨hm,i,k,e⟩)

lemma tick_spec (j : ι) (n : ℕ) :
    n ≤ tick B n ∧ ∃ i k, pos (B i) k = tick B n :=
  Nat.sInf_mem (s := {t | n ≤ t ∧ ∃ i k, pos (B i) k = t})
    ⟨pos (B j) n,(digitStrict _).id_le n,j,n,rfl⟩

variable [Fintype ι]
include hb dis in
lemma isolated (j : ι) (N : ℕ) :
    ∀ᶠ n in atTop, ∀ l, tick B n < pos (B j) l → N * tick B n < pos (B j) l := by
  have each (i : ι) : ∀ᶠ n in atTop, ∀ k, n ≤ pos (B i) k →
      ∀ l, pos (B i) k < pos (B j) l → N * pos (B i) k < pos (B j) l := by
    obtain ⟨K,hK⟩ := eventually_atTop.1 (adjacent B hb dis i j N)
    filter_upwards [eventually_ge_atTop (pos (B i) K)] with n hn k hk l
    exact (hK k ((digitStrict _).le_iff_le.mp (hn.trans hk)) l).2
  filter_upwards [eventually_all.mpr each] with n hn
  obtain ⟨h,i,k,e⟩ := tick_spec B j n
  rw [← e] at h ⊢
  exact hn i k h

include hb dis in
lemma rapid (d : ℕ) (i : ι) :
    Tendsto (fun n => ((2 ^ tick B n : ℕ) : ℝ)^d *
      (slice (B i) (tick B n) - value (B i))) atTop (𝓝 0) := by
  have ht : Tendsto (fun n : ℕ => (2:ℝ) / 2^n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  refine squeeze_zero_norm' ?_ ht
  simp only [Real.norm_eq_abs]
  filter_upwards [isolated B hb dis i (d+1)] with n hn
  have ge := (tick_spec B i n).1
  have h := slice_gap (B i) (tick B n) (tick B n * d + n) (by
    intro k hk
    have := hn k hk
    rw [Nat.succ_mul,mul_comm d] at this
    omega)
  rw [abs_mul,abs_of_nonneg (by positivity : 0 ≤ ((2 ^ tick B n : ℕ) : ℝ)^d)]
  refine (mul_le_mul_of_nonneg_left h (by positivity)).trans ?_
  push_cast
  rw [pow_add,pow_mul]
  exact le_of_eq (by field_simp)

include hb dis in
lemma jumps (i : ι) :
    ∃ᶠ n in atTop, slice (B i) (tick B (n+1)) ≠ slice (B i) (tick B n) ∧
      ∀ j, j ≠ i → slice (B j) (tick B (n+1)) = slice (B j) (tick B n) := by
  classical
  rw [frequently_atTop]
  intro a
  obtain ⟨K,hK⟩ := eventually_atTop.1 (eventually_all.mpr
    (fun j => adjacent B hb dis i j 1))
  let k := K+a+3
  let m := pos (B i) (k+1)
  let E := fun t => ∃ j l, pos (B j) l = t
  let n := Nat.findGreatest E (m-1)
  have hl : pos (B i) k < m := digitStrict _ (Nat.lt_succ_self k)
  have hs : k ≤ pos (B i) k := (digitStrict (B i)).id_le k
  have hle : pos (B i) k ≤ n := Nat.le_findGreatest (by omega : pos (B i) k ≤ m-1)
    (show E (pos (B i) k) from ⟨i,k,rfl⟩)
  have he : E n := Nat.findGreatest_spec (by omega : pos (B i) k ≤ m-1)
    (show E (pos (B i) k) from ⟨i,k,rfl⟩)
  have hnm : n < m := by
    have : n ≤ m-1 := Nat.findGreatest_le _
    omega
  have en : tick B n = n := by
    obtain ⟨j,l,e⟩ := he
    exact le_antisymm (tick_le B le_rfl j l e) (tick_spec B i n).1
  have em : tick B (n+1) = m := by
    apply le_antisymm (tick_le B hnm i (k+1) rfl)
    apply le_of_not_gt
    intro h
    have ht := tick_spec B i (n+1)
    have : tick B (n+1) ≤ n := Nat.le_findGreatest (Nat.le_sub_one_of_lt h) (show E (tick B (n+1)) from ht.2)
    omega
  have hk : K+a+3 = k := rfl
  refine ⟨n,by omega,?_⟩
  rw [em,en]
  refine ⟨(slice_change _ _ _ (by omega) hnm.le).2 ⟨k+1,hnm,le_rfl⟩,?_⟩
  intro j hj
  by_contra h
  obtain ⟨l,h1,h2⟩ := (slice_change _ _ _ (by omega) hnm.le).1 h
  have ne : m ≠ pos (B j) l := (hK (k+1) (by omega) j l).1 (Ne.symm hj)
  have : pos (B j) l ≤ n := Nat.le_findGreatest (by omega : pos (B j) l ≤ m-1)
    (show E _ from ⟨j,l,rfl⟩)
  omega

include hb dis in
theorem independent_values (P : MvPolynomial ι ℤ)
    (rel : MvPolynomial.aeval (fun i => value (B i)) P = 0) : P = 0 := by
  classical
  exact ATG.Sparse.no_relation (a := fun n i => slice (B i) (tick B n))
    (fun n => 2 ^ tick B n) (fun _ => by positivity)
    (fun n i => slice_den _ _) (rapid B hb dis) (jumps B hb dis) P rel

#print axioms independent_values

theorem affine_phase (b k : ℕ) :
    ∃ r s : ℚ, r ≠ 0 ∧ value (phase b k) = (r : ℝ) * value b + s := by
  induction k with
  | zero => exact ⟨1,0,one_ne_zero,by simp [phase]⟩
  | succ k ih =>
    obtain ⟨r,s,hr,hs⟩ := ih
    let u := phase b k
    refine ⟨2^(u+1)*r, 1 + 2^(u+1)*(s-7/8), mul_ne_zero (by positivity) hr, ?_⟩
    have h := affine_step u
    change value u = _ at hs
    rw [hs] at h
    change value (next u) = _
    push_cast
    field_simp at h
    linarith

theorem meeting_values {b d i j : ℕ} (h : phase b i = phase d j) :
    ∃ r s : ℚ, r ≠ 0 ∧ value b = (r : ℝ) * value d + s := by
  obtain ⟨r,s,hr,hs⟩ := affine_phase b i
  obtain ⟨u,v,hu,hv⟩ := affine_phase d j
  refine ⟨u/r,(v-s)/r,div_ne_zero hu hr,?_⟩
  rw [h,hv] at hs
  have : (r : ℝ) ≠ 0 := by exact_mod_cast hr
  push_cast
  field_simp
  linarith

#print axioms meeting_values

include hb dis in
theorem algebraic_independence :
    AlgebraicIndependent ℚ (fun i => value (B i)) := by
  have h : AlgebraicIndependent ℤ (fun i => value (B i)) := by
    apply algebraicIndependent_iff_injective_aeval.mpr
    intro p q e
    exact sub_eq_zero.mp (independent_values B hb dis (p-q) (by rw [map_sub,e,sub_self]))
  letI : Algebra.IsAlgebraic ℤ ℚ := IsLocalization.isAlgebraic ℚ (nonZeroDivisors ℤ)
  exact h.extendScalars ℚ

#print axioms algebraic_independence
end
end ATG.Ternary
