import ATG.Emergence

namespace ATG.MemoryResources

/-- One input per output and a deterministic predictor give two separate bounds. -/
theorem bothBudgets {A S W R : Type} [Fintype A] [Fintype S] [Fintype W]
    [Fintype R] (emit : A × S → W) (pick : W → A × S) (label : A × S → R)
    (decode : R → W) (covers : ∀ w, emit (pick w) = w)
    (correct : ∀ i, decode (label i) = emit i) :
    Fintype.card W ≤ min (Fintype.card A * Fintype.card S) (Fintype.card R) := by
  have hp : Function.Injective pick := Function.LeftInverse.injective covers
  have hd : Function.LeftInverse decode (label ∘ pick) := by
    intro w
    exact (correct (pick w)).trans (covers w)
  apply le_min
  · simpa using Fintype.card_le_of_injective pick hp
  · exact Fintype.card_le_of_injective _ hd.injective

/-- A witness for the hard cylinder cannot fit inside the smaller box. -/
theorem heightBarrier (x y B : ℤ) (hx : |x| < B) (hy : |y| < B) :
    |x+y| < 2*B := by
  have h := abs_add_le x y
  omega

/-- In the large-residue case choose the first odd multiplier reaching B. -/
theorem oddBox (B delta x : ℤ) (hd : 1 ≤ delta) (hs : delta < B)
    (lo : B ≤ delta*x) (prev : delta*(x-2) < B) :
    x ≤ B+1 ∧ |2*B-delta*x| ≤ B := by
  have h : x ≤ B+1 := by
    by_contra! hh
    have hm : B ≤ delta*(x-2) := by nlinarith
    omega
  exact ⟨h, by rw [abs_le]; constructor <;> linarith⟩

/-- One squaring increases the exact dyadic order for units 1 mod 4. -/
theorem squareLift (x u : ℤ) (k : ℕ) (l : x-1 = 2^k*u)
    (a : ℤ) (h : x = 1+4*a) :
    x^2-1 = 2^(k+1)*(u*(1+2*a)) := by
  rw [pow_succ]
  linear_combination (x+1)*l + (2^k*u)*h

#print axioms bothBudgets
#print axioms heightBarrier
#print axioms oddBox
#print axioms squareLift
end ATG.MemoryResources
