import ATG.DiscoveryForecast
import Mathlib.Data.ZMod.Basic

namespace ATG.DiscoveryEngine
open Finset

/-- Every latent coordinate cancels when its total loading is even.
Apply independently to each column of a proposed certificate. -/
theorem cancel {ι κ : Type} (s : Finset ι) (t : Finset κ)
    (a : ι → ZMod 4) (b : ι → κ → ZMod 4) (y : κ → ZMod 4)
    (v : ZMod 4) (offset : ∑ i ∈ s, a i = 2*v)
    (even : ∀ j ∈ t, ∃ z : ZMod 4, ∑ i ∈ s, b i j = 2*z) :
    (∑ i ∈ s, (a i + ∑ j ∈ t, 2 * b i j * y j)) = 2*v := by
  rw [sum_add_distrib, offset, sum_comm (s := s) (t := t)]
  suffices (∑ j ∈ t, ∑ i ∈ s, 2 * b i j * y j) = 0 by rw [this, add_zero]
  refine sum_eq_zero ?_
  intro j hj
  obtain ⟨z,hz⟩ := even j hj
  rw [← sum_mul, ← mul_sum, hz, ← mul_assoc, show (2:ZMod 4)*2 = 0 by decide,
    zero_mul, zero_mul]

/-- A node can be discarded after an equally good earlier leaf. -/
theorem prune {ι : Type} (s : Finset ι) (budget old new incumbent : ℕ)
    (room later gain : ι → ℕ) (mono : old ≤ new)
    (shrinks : ∀ t ∈ s, later t ≤ room t)
    (bound : ∀ t ∈ s, gain t ≤ min (budget-new) (later t))
    (cut : (∑ t ∈ s, min (budget-old) (room t)) ≤ incumbent) :
    (∑ t ∈ s, gain t) ≤ incumbent := by
  refine le_trans (sum_le_sum ?_) cut
  intro t ht
  exact le_trans (bound t ht) (min_le_min (Nat.sub_le_sub_left mono budget) (shrinks t ht))

/-- Matching a scalar count pins down the final unknown nested line count. -/
theorem recover (k l known base : ℕ)
    (hk : known + (k-base) = l) (hb : base ≤ k) : k = base + (l-known) := by omega

#print axioms cancel
#print axioms prune
end ATG.DiscoveryEngine
