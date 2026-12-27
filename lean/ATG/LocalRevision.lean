import Mathlib.Algebra.Group.Hom.Defs

namespace ATG.LocalRevision

/-- At each checkpoint one may stay on the present sheet or switch.
The terminal payment is compulsory on the wrong sheet. -/
def Can (last : ℕ) : List ℕ → Bool → ℕ → Prop
  | [], wrong, b => (if wrong then last else 0) ≤ b
  | p :: ps, wrong, b =>
    Can last ps wrong b ∨ (p ≤ b ∧ Can last ps (!wrong) (b - p))

theorem keep (last : ℕ) (ps : List ℕ) (b : ℕ) : Can last ps false b := by
  induction ps with
  | nil => simp [Can]
  | cons _ _ ih => exact Or.inl ih

/-- Arbitrarily many interventions cannot beat the cheapest switch. -/
theorem repair_iff (last : ℕ) (ps : List ℕ) (b : ℕ) :
    Can last ps true b ↔ last ≤ b ∨ ∃ p ∈ ps, p ≤ b := by
  induction ps with
  | nil => simp [Can]
  | cons p ps ih =>
    simp only [Can, ih, Bool.not_true, keep, and_true, List.mem_cons]
    constructor
    · rintro ((h | ⟨q,hq,e⟩) | h)
      · exact Or.inl h
      · exact Or.inr ⟨q, Or.inr hq, e⟩
      · exact Or.inr ⟨p, Or.inl rfl, h⟩
    · rintro (h | ⟨q, hq | hq, e⟩)
      · exact Or.inl (Or.inl h)
      · exact Or.inr (hq ▸ e)
      · exact Or.inl (Or.inr ⟨q,hq,e⟩)

/-- After revelation at equal arm length k, later stages have at least
min (2*k) N slices. The initial checkpoint itself costs 2*k. -/
theorem local_threshold (N k b : ℕ) (ps : List ℕ)
    (floor : ∀ p ∈ ps, min (2*k) N ≤ p) :
    Can N (2*k :: ps) true b ↔ min (2*k) N ≤ b := by
  rw [repair_iff]
  constructor
  · rintro (h | ⟨p,hp,e⟩)
    · omega
    · rcases List.mem_cons.mp hp with h | h
      · subst p
        omega
      · have := floor p h
        omega
  · intro h
    have choice : 2*k ≤ b ∨ N ≤ b := by omega
    rcases choice with e | e
    · exact Or.inr ⟨2*k, by simp, e⟩
    · exact Or.inl e

/-- A deterministic commitment has to work against both possible survivors. -/
theorem both_futures (N k b : ℕ) (ps : List ℕ)
    (floor : ∀ p ∈ ps, min (2*k) N ≤ p) :
    (∃ guess : Bool, ∀ survivor : Bool,
      Can N (2*k :: ps) (guess != survivor) b) ↔ min (2*k) N ≤ b := by
  constructor
  · rintro ⟨g,h⟩
    apply (local_threshold N k b ps floor).mp
    cases g
    · exact h true
    · exact h false
  · intro h
    refine ⟨false, ?_⟩
    intro s
    cases s
    · exact keep _ _ _
    · exact (local_threshold N k b ps floor).mpr h

section Quotient
variable {X A : Type} (proj : X → A) (raw : X → X → ℕ) (price : A → A → ℕ)
  (lower : ∀ x y, price (proj x) (proj y) ≤ raw x y)
  (lift : ∀ x a, ∃ y, proj y = a ∧ raw x y = price (proj x) a)

def Walk (move : X → X) : X → List A → ℕ → Prop
  | _, [], _ => True
  | x, a :: rest, b => ∃ y, proj y = a ∧ raw (move x) y ≤ b ∧
      Walk move y rest (b - raw (move x) y)

def Bill (step : A → A) : A → List A → ℕ
  | _, [] => 0
  | x, a :: rest => price (step x) a + Bill step a rest

include lower lift in
theorem exact_bill (move : X → X) (step : A → A)
    (comm : ∀ x, proj (move x) = step (proj x)) (x : X) (as : List A) (b : ℕ) :
    Walk proj raw move x as b ↔ Bill price step (proj x) as ≤ b := by
  induction as generalizing x b with
  | nil => simp [Walk, Bill]
  | cons a rest ih =>
    rw [Walk, Bill]
    constructor
    · rintro ⟨y,ey,hy,tail⟩
      have bound := lower (move x) y
      rw [comm, ey] at bound
      have t := (ih y _).mp tail
      rw [ey] at t
      omega
    · intro h
      obtain ⟨y,ey,e⟩ := lift (move x) a
      rw [comm] at e
      refine ⟨y,ey,by omega,(ih y _).mpr ?_⟩
      rw [ey]
      omega
end Quotient

section Offset
variable {S H S' H' H'' : Type} [AddCommGroup S] [AddCommGroup H]
    [AddCommGroup S'] [AddCommGroup H'] [AddCommGroup H'']

theorem composition (L : H →+ H') (M : H' →+ H'') (P : S →+ S')
    (u : S →+ H') (v : S' →+ H'') (h : H) (s : S) :
    M (L h + u s) + v (P s) = M (L h) + (M (u s) + v (P s)) := by
  rw [map_add, add_assoc]

end Offset
/-- Optimal worst excess cost on a stream with at most one positive.
Query now and continue on a negative, or risk one full mistake. -/
def onePositive (penalty fee : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => min penalty (fee + onePositive penalty fee n)

theorem onePositive_value (penalty fee n : ℕ) :
    onePositive penalty fee n = min penalty (n * fee) := by
  induction n with
  | zero => simp [onePositive]
  | succ n ih =>
    rw [onePositive, ih, Nat.succ_mul]
    omega

end ATG.LocalRevision
