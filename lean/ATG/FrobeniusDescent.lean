import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Paper CI. Phase resonance and the transcript price obstruction. -/
namespace ATG.FrobeniusDescent

/-- A nonnegative frequency in turns. A torsion observation means that
some positive multiple of the phase is an integral number of turns. -/
def Resonant (a : ℝ) (p : ℕ) : Prop :=
  ∃ m n : ℕ, 0 < m ∧ (m : ℝ) * a * Real.log p = n

theorem twoPrimes (a : ℝ) (ha : 0 ≤ a) {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (ne : p ≠ q) :
    Resonant a p ∧ Resonant a q ↔ a = 0 := by
  constructor
  · rintro ⟨⟨m,n,hm,h⟩,⟨u,v,hu,g⟩⟩
    by_contra nz
    have ap : 0 < a := lt_of_le_of_ne ha (Ne.symm nz)
    have lp : 0 < Real.log p := Real.log_pos (by exact_mod_cast hp.one_lt)
    have lq : 0 < Real.log q := Real.log_pos (by exact_mod_cast hq.one_lt)
    have nv : 0 < (v : ℝ) := by rw [← g]; positivity
    have vp : 0 < v := by exact_mod_cast nv
    have pp := hp.pos
    have qp := hq.pos
    have eq : (p : ℝ)^(m*v) = (q : ℝ)^(u*n) := by
      apply Real.log_injOn_pos (Set.mem_Ioi.mpr (by positivity)) (Set.mem_Ioi.mpr (by positivity))
      rw [Real.log_pow, Real.log_pow, Nat.cast_mul, Nat.cast_mul, ← h, ← g]
      ring
    have e : p^(m*v) = q^(u*n) := by exact_mod_cast eq
    have dv : p ∣ q^(u*n) := e ▸ dvd_pow_self p (Nat.mul_pos hm vp).ne'
    exact ne ((Nat.prime_dvd_prime_iff_eq hp hq).mp (hp.dvd_of_dvd_pow dv))
  · intro h
    subst a
    exact ⟨⟨1,0,by decide,by simp⟩,⟨1,0,by decide,by simp⟩⟩

theorem onePrime {p : ℕ} (hp : p.Prime) :
    ∃ a : ℝ, 0 < a ∧ Resonant a p := by
  have lp : 0 < Real.log p := Real.log_pos (by exact_mod_cast hp.one_lt)
  exact ⟨(Real.log p)⁻¹, by positivity, 1, 1, by decide, by simp [lp.ne']⟩

/-- The separating transcript must contain two different places at full
degree if an alternative for each place mimics every low degree query
and every query at that place. -/
theorem twoPlaces {Q X Y : Type} (ask : Q → X → Y) (place degree : Q → ℕ)
    (d : ℕ) (a : X) (b : ℕ → X) (path : Finset Q)
    (mimic : ∀ j i, i ∈ path → degree i < d ∨ place i = j → ask i a = ask i (b j))
    (separate : ∀ j, ∃ i ∈ path, ask i a ≠ ask i (b j)) :
    ∃ i ∈ path, ∃ k ∈ path, d ≤ degree i ∧ d ≤ degree k ∧ place i ≠ place k := by
  obtain ⟨i,hi,di⟩ := separate 2
  obtain ⟨k,hk,dk⟩ := separate (place i)
  exact ⟨i,hi,k,hk,le_of_not_gt (fun h => di (mimic 2 i hi (.inl h))),
    le_of_not_gt (fun h => dk (mimic (place i) k hk (.inl h))),
    fun h => dk (mimic (place i) k hk (.inr h.symm))⟩

theorem price {p q d a b : ℕ} (hp : p.Prime) (hq : q.Prime)
    (ne : p ≠ q) (ha : d ≤ a) (hb : d ≤ b) :
    6^d ≤ p^a*q^b := by
  have p2 := hp.two_le
  have q2 := hq.two_le
  have pq : 6 ≤ p*q := by
    rcases lt_or_gt_of_ne ne with h | h
    · exact Nat.mul_le_mul p2 (show 3 ≤ q by omega)
    · exact Nat.mul_le_mul (show 3 ≤ p by omega) q2
  calc
    6^d ≤ (p*q)^d := Nat.pow_le_pow_left pq d
    _ = p^d*q^d := mul_pow _ _ _
    _ ≤ p^a*q^b := Nat.mul_le_mul (Nat.pow_le_pow_right hp.pos ha)
        (Nat.pow_le_pow_right hq.pos hb)

#print axioms twoPrimes
#print axioms onePrime
#print axioms twoPlaces
#print axioms price
end ATG.FrobeniusDescent
