import ATG.Price
import ATG.Blocks
import Mathlib.Analysis.SpecificLimits.Basic

open Filter Topology
namespace ATG

noncomputable section

def K : ℝ := Real.sqrt (1 + Real.sqrt 2)

theorem K_pos : 0 < K := by unfold K; positivity

def coeff (m : ℕ) : ℝ := K / (1 - r ^ (m+1))

theorem coeff_gt (m : ℕ) : K < coeff m := by
  have h : r ^ (m+1) < 1 := pow_lt_one₀ r_pos.le r_lt (by omega)
  rw [coeff, lt_div_iff₀ (sub_pos.mpr h)]
  have hp := mul_pos K_pos (pow_pos r_pos (m+1))
  linarith

theorem coeff_limit : Tendsto coeff atTop (𝓝 K) := by
  have hp : Tendsto (fun m : ℕ => r^(m+1)) atTop (𝓝 0) := by
    simpa [pow_succ] using
      (tendsto_pow_atTop_nhds_zero_of_lt_one r_pos.le r_lt).mul_const r
  have hd : Tendsto (fun m : ℕ => 1 - r^(m+1)) atTop (𝓝 (1-(0:ℝ))) :=
    tendsto_const_nhds.sub hp
  simpa [coeff] using
    (tendsto_const_nhds (x := K) (f := (atTop : Filter ℕ))).div hd (by norm_num)

theorem saved_fraction : 1 - K / coeff 0 = r := by
  simp only [coeff, zero_add, pow_one]
  have hk := K_pos.ne'
  have hd := sub_pos.mpr r_lt |>.ne'
  field_simp
  ring

/-- The diagonal squeeze. The two probabilistic estimates are explicit
hypotheses. No convergence uniform in the fixed number of copies is assumed. -/
theorem growing_limit (cost : ℕ → ℕ → ℝ) (m : ℕ → ℕ)
    (mono : ∀ n, Antitone (cost n))
    (fixed : ∀ b, Tendsto (fun n => cost n b) atTop (𝓝 (coeff b)))
    (lower : ∀ x < K, ∀ᶠ n in atTop, x < cost n (m n))
    (diverges : Tendsto m atTop atTop) :
    Tendsto (fun n => cost n (m n)) atTop (𝓝 K) := by
  refine tendsto_order.2 ⟨lower, ?_⟩
  intro y hy
  obtain ⟨b, hb⟩ := (coeff_limit.eventually (gt_mem_nhds hy)).exists
  filter_upwards [(fixed b).eventually (gt_mem_nhds hb),
    diverges.eventually (eventually_ge_atTop b)] with n hn hm
  exact lt_of_le_of_lt (mono n hm) hn

/-- Conversely, bounded subsequences of copy numbers leave a penalty. -/
theorem divergence_necessary (cost : ℕ → ℕ → ℝ) (m : ℕ → ℕ)
    (mono : ∀ n, Antitone (cost n))
    (fixed : ∀ b, Tendsto (fun n => cost n b) atTop (𝓝 (coeff b)))
    (optimal : Tendsto (fun n => cost n (m n)) atTop (𝓝 K)) :
    Tendsto m atTop atTop := by
  apply tendsto_atTop.2
  intro b
  obtain ⟨y, h₁, h₂⟩ := exists_between (coeff_gt b)
  filter_upwards [optimal.eventually (gt_mem_nhds h₁),
    (fixed b).eventually (lt_mem_nhds h₂)] with n hn hb
  by_contra! h
  exact (not_lt_of_ge (mono n h.le)) (lt_trans hn hb)

/-- The specific cost, normalized by Sheshadri's exponential rate. -/
def normalized (n m : ℕ) : ℝ := (blocks n m : ℝ) / rate^n

theorem normalized_anti (n : ℕ) : Antitone (normalized n) := by
  intro i j hij
  unfold normalized
  apply div_le_div_of_nonneg_right _ (by unfold rate; positivity)
  exact_mod_cast blocks_antitone n hij

/-- These are the two outstanding analytic estimates from §§4–5 of the note. -/
def FixedEstimate : Prop :=
  ∀ b, Tendsto (fun n => normalized n b) atTop (𝓝 (coeff b))

def LowerEstimate (m : ℕ → ℕ) : Prop :=
  ∀ x < K, ∀ᶠ n in atTop, x < normalized n (m n)

theorem optimal_iff (m : ℕ → ℕ) (fixed : FixedEstimate) (lower : LowerEstimate m) :
    Tendsto (fun n => normalized n (m n)) atTop (𝓝 K) ↔ Tendsto m atTop atTop :=
  ⟨divergence_necessary normalized m normalized_anti fixed,
   growing_limit normalized m normalized_anti fixed lower⟩

/-- Conditional on the two stated estimates. No claim about total dimension. -/
theorem saving_limit (m : ℕ → ℕ) (fixed : FixedEstimate) (lower : LowerEstimate m)
    (hm : Tendsto m atTop atTop) :
    Tendsto (fun n => 1 - (blocks n (m n) : ℝ) / blocks n 0) atTop (𝓝 r) := by
  have hn := (optimal_iff m fixed lower).2 hm
  have hc : 0 < coeff 0 := K_pos.trans (coeff_gt 0)
  have hdiv := hn.div (fixed 0) hc.ne'
  have hs := (tendsto_const_nhds (x := (1 : ℝ)) (f := (atTop : Filter ℕ))).sub hdiv
  rw [saved_fraction] at hs
  refine hs.congr' (Eventually.of_forall fun n => ?_)
  have hp : rate ≠ 0 := by unfold rate; positivity
  simp only [Pi.div_apply, normalized, div_div_div_cancel_right₀ (pow_ne_zero n hp)]

end
end ATG
