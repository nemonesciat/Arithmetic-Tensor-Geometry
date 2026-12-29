import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import ATG.CompatibilityHoles

namespace ATG.DiscoveryForecast
open Finset

/-- A nonempty set of removed patterns pays for all newly exposed ones.
The charge need only dominate the total weight of new patterns. -/
theorem charge {ι : Type} (s : Finset ι) (hs : s.Nonempty)
    (w bill : ι → ℕ) (newMass : ℕ)
    (covers : newMass ≤ ∑ a ∈ s, bill a)
    (reserve : ∀ a ∈ s, bill a < w a) :
    newMass < ∑ a ∈ s, w a := by
  exact lt_of_le_of_lt covers (sum_lt_sum_of_nonempty hs reserve)

/-- A witness with just one removed pattern forces each branching inequality. -/
theorem witness (common current next children : ℕ)
    (fall : common + children * next < common + current) :
    1 + children * next ≤ current := by omega

/-- Count missing arithmetic directions at each price threshold.
There are h - 1 later layers. The module bounds are inputs. -/
theorem envelope {ι : Type} (s : Finset ι) (k layers : ℕ)
    (codim : ι → ℕ) (gain : ℕ → ι → ℕ)
    (rows : ∀ i ∈ range layers, ∀ t ∈ s, gain i t ≤ k)
    (room : ∀ i ∈ range layers, ∀ t ∈ s, gain i t ≤ codim t) :
    (∑ i ∈ range layers, ∑ t ∈ s, gain i t) ≤
      layers * ∑ t ∈ s, min k (codim t) := by
  calc
    _ ≤ ∑ _i ∈ range layers, ∑ t ∈ s, min k (codim t) := by
      exact sum_le_sum fun i hi => sum_le_sum fun t ht =>
        le_min (rows i hi t ht) (room i hi t ht)
    _ = _ := by simp

theorem saturates {ι : Type} (s : Finset ι) (k layers : ℕ)
    (codim : ι → ℕ) (gain : ℕ → ι → ℕ)
    (sat : ∀ i ∈ range layers, ∀ t ∈ s, gain i t = min k (codim t)) :
    (∑ i ∈ range layers, ∑ t ∈ s, gain i t) =
      layers * ∑ t ∈ s, min k (codim t) := by
  calc
    _ = ∑ _i ∈ range layers, ∑ t ∈ s, min k (codim t) := by
      exact sum_congr rfl fun i hi => sum_congr rfl fun t ht => sat i hi t ht
    _ = _ := by simp

/-- Distinct designs with equal summaries defeat every summary-only predictor. -/
theorem indistinguishable {X Y Z : Type} (view : X → Y) (value : X → Z)
    (a b : X) (same : view a = view b) (diff : value a ≠ value b) :
    ¬ ∃ f : Y → Z, ∀ x, f (view x) = value x := by
  rintro ⟨f,h⟩
  exact diff ((h a).symm.trans ((congrArg f same).trans (h b)))

#print axioms charge
#print axioms envelope
#print axioms saturates
#print axioms indistinguishable
end ATG.DiscoveryForecast
