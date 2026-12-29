import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ATG.QuarticTests

-- Aggregate the two parts of a monochromatic cut after orienting it positive.
theorem twoParts (a b P Q r : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hm : 0 ≤ P + Q)
    (hA : a * (Q - P) + P ≤ a * r)
    (hB : b * (P - Q) + Q ≤ b * r) :
    P + Q ≤ (a + b) * r := by
  have hab : 0 < 4*a*b-a-b := by
    nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]
  have h : (4*a*b-a-b) * (P+Q) ≤ (4*a*b-a-b) * ((a+b)*r) := by
    have u := mul_le_mul_of_nonneg_left hA
      (show 0 ≤ (a+b)*(2*b-1) from mul_nonneg (by linarith) (by linarith))
    have v := mul_le_mul_of_nonneg_left hB
      (show 0 ≤ (a+b)*(2*a-1) from mul_nonneg (by linarith) (by linarith))
    linarith only [u, v, mul_nonneg (sq_nonneg (a-b)) hm]
  exact le_of_mul_le_mul_left h hab

variable {ι : Type} [DecidableEq ι]

def row (S T : Finset ι) (w : ι → ℝ) (K : ι → ι → ℝ) (i : ι) : ℝ :=
  (∑ j ∈ S, K i j * w j) + ∑ j ∈ T, K i j * w j

theorem side (S T : Finset ι) (w : ι → ℝ) (K : ι → ι → ℝ) (r : ℝ)
    (hw : ∀ i ∈ S, 0 ≤ w i)
    (diag : ∀ i ∈ S, K i i = 0)
    (inside : ∀ i ∈ S, ∀ j ∈ S, -1 ≤ K i j)
    (cross : ∀ i ∈ S, ∀ j ∈ T, K i j = 1)
    (bound : ∀ i ∈ S, row S T w K i ≤ r) :
    (S.card : ℝ) * ((∑ j ∈ T, w j) - ∑ j ∈ S, w j) + (∑ j ∈ S, w j) ≤
      S.card * r := by
  have each (i : ι) (hi : i ∈ S) :
      ((∑ j ∈ T, w j) - ∑ j ∈ S, w j) + w i ≤ r := by
    have h : (∑ j ∈ S, ((if j = i then w i else 0) - w j)) ≤ ∑ j ∈ S, K i j * w j := by
      apply Finset.sum_le_sum
      intro j hj
      by_cases e : j = i
      · subst j
        simp [diag i hi]
      · simp only [if_neg e]
        linarith [mul_le_mul_of_nonneg_right (inside i hi j hj) (hw j hj)]
    rw [Finset.sum_sub_distrib] at h
    have single : (∑ j ∈ S, if j = i then w i else 0) = w i := by
      rw [Finset.sum_eq_single_of_mem i hi]
      · simp
      · intro j _ hj
        simp [hj]
    rw [single] at h
    have eq : (∑ j ∈ T, K i j * w j) = ∑ j ∈ T, w j :=
      Finset.sum_congr rfl fun j hj => by rw [cross i hi j hj, one_mul]
    have b := bound i hi
    unfold row at b
    rw [eq] at b
    linarith
  have total := Finset.sum_le_sum each
  simpa only [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul] using total

theorem residual (S T : Finset ι) (w : ι → ℝ) (K : ι → ι → ℝ) (r : ℝ)
    (hs : 1 ≤ (S.card : ℝ)) (ht : 1 ≤ (T.card : ℝ))
    (hw : ∀ i, 0 ≤ w i) (diag : ∀ i, K i i = 0)
    (inside : ∀ i j, -1 ≤ K i j) (sym : ∀ i j, K i j = K j i)
    (cross : ∀ i ∈ S, ∀ j ∈ T, K i j = 1)
    (bound : ∀ i ∈ S ∪ T, row S T w K i ≤ r) :
    (∑ j ∈ S, w j) + (∑ j ∈ T, w j) ≤ ((S.card : ℝ) + T.card) * r := by
  apply twoParts _ _ _ _ _ hs ht
  · exact add_nonneg (Finset.sum_nonneg fun i _ => hw i) (Finset.sum_nonneg fun i _ => hw i)
  · exact side S T w K r (fun i _ => hw i) (fun i _ => diag i)
      (fun i _ j _ => inside i j) cross (fun i hi => bound i (Finset.mem_union_left _ hi))
  · apply side T S w K r (fun i _ => hw i) (fun i _ => diag i)
      (fun i _ j _ => inside i j) (fun i hi j hj => (sym i j).trans (cross j hj i hi))
    intro i hi
    simpa only [row, add_comm] using bound i (Finset.mem_union_right _ hi)

-- In the split-graph obstruction the tests read total and total minus w i.
theorem localPoint (I : ι → Prop) (avoid : ∃ x, ¬ I x) :
    ∃ w : ι → ℝ, (∃ i, w i = 1) ∧ ∀ i, I i → 1 - w i = 1 := by
  obtain ⟨x, hx⟩ := avoid
  refine ⟨fun i => if i = x then 1 else 0, ⟨x, by simp⟩, ?_⟩
  intro i hi
  have h : i ≠ x := by rintro rfl; contradiction
  simp [h]

omit [DecidableEq ι] in
theorem noGlobal (w : ι → ℝ) (positive : ∃ i, 0 < w i)
    (tests : ∀ i, (1 : ℝ) - w i = 1) : False := by
  obtain ⟨i, hi⟩ := positive
  linarith [tests i]

theorem splitObstruction (P Q p q : ℝ) (hp : 0 < p)
    (hqQ : q ≤ Q) (yrow : P - 2*p - Q + q = 0) (single : P = p) : False := by
  linarith

end ATG.QuarticTests
