import Std

/-! Local certificates for LXXVI-B. No assertion of effectiveness for arbitrary functions. -/
namespace ATG.ObserverDegrees

def code (n : Nat) := 2 * ((n+1)*(n+1))
theorem injective {a b : Nat} (h : code a = code b) : a = b := by
  have step : ∀ x y, x < y → code x < code y := by
    intro x y lt
    exact Nat.mul_lt_mul_of_pos_left
      (Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left (Nat.succ_lt_succ lt) (by omega : 0 < x+1))
        (Nat.mul_le_mul_right (y+1) (by omega : x+1 ≤ y+1))) (by decide)
  exact Nat.le_antisymm (Nat.le_of_not_gt fun g => Nat.ne_of_lt (step b a g) h.symm)
    (Nat.le_of_not_gt fun g => Nat.ne_of_lt (step a b g) h)

def allowed (A : Nat → Prop) (m : Nat) :=
  (∃ k, m = 2*k+3) ∨ ∃ n, A n ∧ m = code n

theorem decode (A : Nat → Prop) (n : Nat) : allowed A (code n) ↔ A n := by
  constructor
  · rintro (⟨k,h⟩ | ⟨a,ha,h⟩)
    · unfold code at h
      omega
    · exact injective h ▸ ha
  · exact fun ha => Or.inr ⟨n,ha,rfl⟩

/-- Closed pulses in a Boolean trace, flanked by zeros. -/
def pulse (s : Nat → Bool) (t m : Nat) :=
  s t = false ∧ (∀ i, i < m → s (t+1+i) = true) ∧ s (t+1+m) = false

theorem unique {s : Nat → Bool} {t a b : Nat} (ha : pulse s t a) (hb : pulse s t b) :
    a = b := by
  have lt : ¬ a < b := fun h => by have := hb.2.1 a h; rw [ha.2.2] at this; contradiction
  have gt : ¬ b < a := fun h => by have := ha.2.1 b h; rw [hb.2.2] at this; contradiction
  omega

/-- Two positive samples in distinct event intervals force the first index below L. -/
theorem early (start stop : Nat → Nat)
    (spaced : ∀ i j, i < j → stop i + (i+1) ≤ start j)
    {i j t L a b : Nat} (ij : i < j) (ha : t+a < stop i)
    (hb : start j ≤ t+b) (inside : b < L) : i < L := by
  have := spaced i j
  omega

theorem recover (A : Nat → Prop) (s : Nat → Bool)
    (sound : ∀ t m, pulse s t m → allowed A m)
    (complete : ∀ m, allowed A m → ∃ t, pulse s t m) (n : Nat) :
    (∃ t, pulse s t (code n)) ↔ A n :=
  (Iff.intro (fun ⟨t,h⟩ => sound t _ h) (complete _)).trans (decode A n)

def tailSet (C : Nat → Nat → Prop) (k i x : Nat) := k ≤ i ∧ C i x
theorem drop (C : Nat → Nat → Prop) (k i x : Nat) :
    tailSet C (k+1) i x ↔ k < i ∧ tailSet C k i x := by
  unfold tailSet
  exact ⟨fun h => ⟨h.1, Nat.le_of_lt h.1, h.2⟩,fun h => ⟨h.1,h.2.2⟩⟩
theorem vanishes (C : Nat → Nat → Prop) (i x : Nat) :
    ∀ k, i < k → ¬ tailSet C k i x := by
  intro k h p
  exact Nat.not_le_of_lt h p.1

/-- Abstract separation. A reduction to a tail would recover the omitted column.
R is a relation on sets of pairs. No recursion theory is assumed by Lean. -/
theorem strict (C : Nat → Nat → Prop)
    (R : (Nat → Nat → Prop) → (Nat → Nat → Prop) → Prop)
    (trans : ∀ a b c, R a b → R b c → R a c)
    (extract : ∀ k, R (fun _ x => C k x) (tailSet C k))
    (discard : ∀ k, R (tailSet C (k+1)) (tailSet C k))
    (indep : ∀ k, ¬ R (fun _ x => C k x) (tailSet C (k+1))) (k : Nat) :
    R (tailSet C (k+1)) (tailSet C k) ∧ ¬ R (tailSet C k) (tailSet C (k+1)) :=
  ⟨discard k, fun h => indep k (trans _ _ _ (extract k) h)⟩

/-- Even and odd tags represented by a sum. A common core moves to row k. -/
def moving (C : Nat → Nat → Prop) (B : Nat → Prop) (k : Nat) :
    (Nat × Nat) ⊕ (Nat × Nat) → Prop
  | .inl (i,x) => tailSet C k i x
  | .inr (i,x) => i = k ∧ B x

theorem common (C : Nat → Nat → Prop) (B : Nat → Prop) (k x : Nat) :
    moving C B k (.inr (k,x)) ↔ B x := by simp [moving]

theorem stabilizes (C : Nat → Nat → Prop) (B : Nat → Prop)
    (q : (Nat × Nat) ⊕ (Nat × Nat)) :
    ∃ N, ∀ k, N ≤ k → ¬ moving C B k q := by
  rcases q with ⟨i,x⟩ | ⟨i,x⟩
  · exact ⟨i+1, fun k h => vanishes C i x k h⟩
  · refine ⟨i+1, fun k h => ?_⟩
    simp [moving, show i ≠ k by omega]

theorem retag (C : Nat → Nat → Prop) (B : Nat → Prop) (k i x : Nat) :
    moving C B (k+1) (.inr (i,x)) ↔
      i = k+1 ∧ moving C B k (.inr (k,x)) := by simp [moving]
end ATG.ObserverDegrees
