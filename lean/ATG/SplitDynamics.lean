import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Interval

/-! A discounted, integer-scaled valuation recurrence for a split net.
The algebraic normal form and choice of weights are proved in the paper. -/

namespace ATG.Split
open Filter Topology

abbrev State := ℤ × ℤ × ℤ

def low (s : State) : ℤ := min s.1 (min s.2.1 s.2.2)
def rel (s : State) : State := (s.1-low s, s.2.1-low s, s.2.2-low s)
def raw (c : ℤ) (s : State) : State :=
  (2*s.1, 2*s.2.1, min (2*s.2.2) (s.1+s.2.1+c))

lemma gain (s : State) (c : ℤ) :
    low (raw c s) = 2*low s + low (raw c (rel s)) := by
  simp only [raw, rel, low]
  omega

lemma normalize (s : State) (c : ℤ) :
    rel (raw c s) = rel (raw c (rel s)) := by
  have e := gain s c
  generalize h : raw c s = u at e ⊢
  generalize g : raw c (rel s) = w at e ⊢
  have dif : u.1 = 2*low s + w.1 ∧ u.2.1 = 2*low s + w.2.1 ∧
      u.2.2 = 2*low s + w.2.2 := by
    rw [← h, ← g]
    simp only [raw,rel]
    omega
  simp only [rel,Prod.mk.injEq]
  omega

variable (s : ℕ → State) (c : ℤ) (mix : State → State)
  (val : ∀ n, low (s (n+1)) = low (raw c (s n)))
  (dyn : ∀ n, rel (s (n+1)) = mix (rel (raw c (s n))))

include val dyn in
theorem periodic_defect :
    ∃ i j : ℕ, i < j ∧ ∀ k : ℕ,
      low (s (j+k+1)) - 2*low (s (j+k)) =
      low (s (i+k+1)) - 2*low (s (i+k)) := by
  classical
  by_cases rep : ∃ i j : ℕ, i < j ∧ rel (s i) = rel (s j)
  · obtain ⟨i,j,h,e⟩ := rep
    have same : ∀ k : ℕ, rel (s (i+k)) = rel (s (j+k)) := by
      intro k
      induction k with
      | zero => exact e
      | succ k ih =>
        rw [← Nat.add_assoc, ← Nat.add_assoc, dyn, dyn,
          normalize (s (i+k)), normalize (s (j+k)), ih]
    refine ⟨i,j,h,fun k => ?_⟩
    rw [val, val, gain, gain (s (i+k)), same]
    omega
  let B := Set.Icc (0 : ℤ) (-c)
  have avoid (p : ↥B × ↥B) :
      ∀ᶠ n in atTop, rel (s (n+1)) ≠
        mix (rel (2*p.1.val,2*p.2.val,p.1.val+p.2.val+c)) := by
    by_cases h : ∃ m, rel (s (m+1)) =
        mix (rel (2*p.1.val,2*p.2.val,p.1.val+p.2.val+c))
    · obtain ⟨m,hm⟩ := h
      filter_upwards [eventually_gt_atTop m] with n hn he
      exact rep ⟨m+1,n+1,by omega,hm.trans he.symm⟩
    · exact Eventually.of_forall fun n hn => h ⟨n,hn⟩
  have hz : ∀ᶠ n in atTop, low (s (n+1)) = 2*low (s n) := by
    filter_upwards [eventually_all.mpr avoid] with n hn
    rw [val]
    by_contra h
    have neg : (s n).1 + (s n).2.1 + c < 2*low (s n) := by
      simp only [raw,low] at *
      omega
    have x : (rel (s n)).1 ∈ B := by
      simp only [rel, B, Set.mem_Icc, low] at *
      omega
    have y : (rel (s n)).2.1 ∈ B := by
      simp only [rel, B, Set.mem_Icc, low] at *
      omega
    apply hn (⟨_,x⟩,⟨_,y⟩)
    rw [dyn, normalize]
    have hm : (rel (s n)).1 + (rel (s n)).2.1 + c ≤ 2*(rel (s n)).2.2 := by
      have hle : low (s n) ≤ (s n).2.2 := (min_le_right _ _).trans (min_le_right _ _)
      simp only [rel]
      omega
    simp only [raw, min_eq_right hm]
  obtain ⟨N,hN⟩ := eventually_atTop.1 hz
  refine ⟨N,N+1,by omega,fun k => ?_⟩
  rw [hN _ (by omega), hN (N+k) (by omega)]
  omega

include val dyn in
theorem rational_of_limit (L : ℝ)
    (h : Tendsto (fun n : ℕ => (low (s n) : ℝ) / 2^n) atTop (𝓝 L)) :
    ∃ q : ℚ, L = (q : ℝ) := by
  obtain ⟨i,j,hij,per⟩ := periodic_defect s c mix val dyn
  let D := low (s j) - low (s i)
  have diff : ∀ k : ℕ, low (s (j+k)) - low (s (i+k)) = 2^k * D := by
    intro k
    induction k with
    | zero => simp [D]
    | succ k ih =>
      rw [← Nat.add_assoc, ← Nat.add_assoc, pow_succ, mul_right_comm, ← ih]
      have := per k
      linarith
  have ht (b : ℕ) :
      Tendsto (fun k : ℕ => (low (s (b+k)) : ℝ) / 2^k) atTop (𝓝 ((2:ℝ)^b*L)) := by
    have u := (h.comp (tendsto_add_atTop_nat b)).const_mul ((2:ℝ)^b)
    refine u.congr' (Eventually.of_forall fun k => ?_)
    simp only [Function.comp_apply,show k+b = b+k by omega, pow_add]
    field_simp
  have eq : (2:ℝ)^j * L - 2^i * L = D := by
    apply tendsto_nhds_unique ((ht j).sub (ht i))
    refine (tendsto_const_nhds (x := (D:ℝ))).congr' (Eventually.of_forall fun k => ?_)
    dsimp
    rw [← sub_div, ← Int.cast_sub, diff]
    push_cast
    field_simp
  refine ⟨(D:ℚ)/(2^j-2^i),?_⟩
  push_cast
  have hne : (2:ℝ)^j - 2^i ≠ 0 :=
    sub_ne_zero.mpr (ne_of_gt (pow_lt_pow_right₀ (by norm_num) hij))
  apply (eq_div_iff hne).2
  linarith

#print axioms rational_of_limit

end ATG.Split
