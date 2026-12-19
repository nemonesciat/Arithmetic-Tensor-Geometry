import ATG.Partition
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Algebra.Field.ZMod

namespace ATG.Visibility
open Filter Topology

/-- A cut with finitely many blocks. The weight of block i is its
fraction of the leaves and size i is its number of leaves. -/
theorem cut_bound {ι : Type*} [Fintype ι] (weight size loss : ι → ℝ)
    (C ε : ℝ) (hw : ∀ i, 0 ≤ weight i) (mass : ∑ i, weight i = 1)
    (localBound : ∀ i, loss i ≤ C / size i + ε) :
    ∑ i, weight i * loss i ≤ C * (∑ i, weight i / size i) + ε := by
  calc
    _ ≤ ∑ i, weight i * (C / size i + ε) :=
      Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (localBound i) (hw i)
    _ = ∑ i, (C * (weight i / size i) + weight i * ε) := by
      apply Finset.sum_congr rfl
      intros
      ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul, mass, one_mul]

/-- Inverse block size tends to zero exactly when loss does, under
the two one-block envelopes established in the paper. -/
theorem threshold (loss density : ℕ → ℝ)
    (hl : ∀ n, 0 ≤ loss n) (hd : ∀ n, 0 ≤ density n)
    (upper : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ n, loss n ≤ C*density n + ε)
    (lower : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ n, density n ≤ C*loss n + ε) :
    Tendsto loss atTop (𝓝 0) ↔ Tendsto density atTop (𝓝 0) := by
  have aux (a b : ℕ → ℝ) (ha : ∀ n, 0 ≤ a n)
      (u : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ n, a n ≤ C*b n + ε)
      (hb : Tendsto b atTop (𝓝 0)) : Tendsto a atTop (𝓝 0) := by
    apply Metric.tendsto_nhds.mpr
    intro ε he
    obtain ⟨C, hC⟩ := u (ε/2) (by linarith)
    have ht : Tendsto (fun n => C*b n) atTop (𝓝 0) := by
      simpa using hb.const_mul C
    filter_upwards [ht.eventually (gt_mem_nhds (show (0:ℝ) < ε/2 by linarith))] with n hn
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (ha n)]
    change C * b n < ε / 2 at hn
    linarith [hC n]
  exact ⟨aux density loss hd lower, aux loss density hl upper⟩

/-- Reduction of a two-input slice to a nonzero rank-one form. -/
theorem unit_slice {K : Type} [Field K] (x y z : K)
    (hx : x ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) : z*(x*y) ≠ 0 :=
  mul_ne_zero hz (mul_ne_zero hx hy)

/-- Binary trees with three spins and all odd entries cannot give
a positive dyadic rate. Work directly with the reduced tensor. -/
def update (W : Fin 3 → Fin 3 → Fin 3 → ZMod 2)
    (x : Fin 3 → ZMod 2) (i : Fin 3) :=
  ∑ j, ∑ k, W i j k * x j * x k

theorem odd_total (W : Fin 3 → Fin 3 → Fin 3 → ZMod 2)
    (h : ∀ i j k, W i j k = 1) (n : ℕ) :
    (∑ i, (update W)^[n] (fun _ => 1) i) = 1 := by
  have e : update W (fun _ => 1) = fun _ => 1 := by
    funext i
    simp only [update, h]
    decide
  rw [Function.iterate_fixed e]
  decide

#print axioms odd_total
#print axioms threshold
#print axioms cut_bound
end ATG.Visibility
