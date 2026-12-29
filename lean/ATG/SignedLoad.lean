import ATG.InventoryExchange
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Paper C. Threshold completion and the deterministic density certificate. -/
namespace ATG.SignedLoad

/-- After the active columns contribute a threshold count f, u is the
common target. A binary tail of length t can supply each deficit. -/
theorem level {X : Type} (f : X → ℕ) (hi lo : X) (t : ℕ)
    (upper : ∀ x, f x ≤ f hi) (lower : ∀ x, f lo ≤ f x) :
    (∃ u : ℕ, ∀ x, f x ≤ u ∧ u ≤ f x + t) ↔ f hi ≤ f lo + t := by
  constructor
  · rintro ⟨u,h⟩
    exact (h hi).1.trans (h lo).2
  · intro h
    exact ⟨f hi, fun x => ⟨upper x, h.trans (Nat.add_le_add_right (lower x) _)⟩⟩

/-- Summing conservation constraints can only weaken them. -/
theorem collapse {I X : Type} [Fintype I] (a : I → X → ℤ) (t : I → ℤ)
    (bounds : ∀ i x y, a i x - a i y ≤ t i) (x y : X) :
    (∑ i, a i x) - (∑ i, a i y) ≤ ∑ i, t i := by
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_le_sum fun i _ => bounds i x y

/-- On active positions the reference is in the middle. H and L count
highs and lows there. The inequality follows from equal sums and a unit
bound on each inactive position, with no hypothesis about histograms. -/
theorem reference {I : Type} [Fintype I] [DecidableEq I]
    (A : Finset I) (w ref : I → ℕ) (H L : ℕ)
    (active : (∑ i ∈ A, w i) + L = (∑ i ∈ A, ref i) + H)
    (balance : ∑ i, w i = ∑ i, ref i)
    (unit : ∀ i ∉ A, w i ≤ ref i + 1) :
    L ≤ H + (Aᶜ).card := by
  have le := Finset.sum_le_sum (s := Aᶜ) (fun i hi => unit i (Finset.mem_compl.mp hi))
  rw [Finset.sum_add_distrib] at le
  simp at le
  have a := Finset.sum_add_sum_compl A w
  have b := Finset.sum_add_sum_compl A ref
  omega

/-- Algebraic step for row stars x, column stars y, nonstars z.
All counts are unnormalized. e absorbs the rectangle discrepancy. -/
theorem slack (n x y z e : ℤ) (hn : 0 ≤ n) (hy : 0 ≤ y)
    (ord : y ≤ x) (cap : x ≤ n)
    (miss : 7*(n-x)*(n-y) ≤ 4*n*z + e) :
    0 ≤ 4*(49*x*y - 28*n*y + 7*n*z) + 7*e := by
  by_cases h : 49*n ≤ 245*y
  · nlinarith only [miss, mul_nonneg (sub_nonneg.mpr ord) (sub_nonneg.mpr h),
      sq_nonneg (7*y-3*n), sq_nonneg n]
  · nlinarith only [miss, mul_nonneg (sub_nonneg.mpr cap)
      (sub_nonneg.mpr (le_of_not_ge h)), mul_nonneg hn hy]

/-- A finite certificate. E and F are the two scaled error budgets. -/
theorem density (n x y z t E F : ℤ) (hn : 0 ≤ n) (hy : 0 ≤ y)
    (ord : y ≤ x) (cap : x ≤ n)
    (miss : 7*(n-x)*(n-y) ≤ 4*n*z + E)
    (imb : 28*n*y + 12*n*z + 49*n*t + F ≥ 14*n^2) :
    196*n*(x+y+z+t) + 35*E + 4*F ≥ 252*n^2 + 8*n*z := by
  nlinarith only [slack n x y z E hn hy ord cap miss, miss, imb]

#print axioms reference
#print axioms level
#print axioms collapse
#print axioms slack
#print axioms density
end ATG.SignedLoad
