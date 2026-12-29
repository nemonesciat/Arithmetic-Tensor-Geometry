import Mathlib.Data.Finset.Card

/-! Conditional finite lemmas for Paper LXXIX-B. A cochain over F₂ is its support.
The boundary of a simplex has facets indexed by the omitted vertex.
Changing a cochain by a ridge coboundary toggles two distinct facets. -/
namespace ATG.CompatibilityHoles
variable {V : Type} [DecidableEq V]

def toggle (x : V) (s : Finset V) : Finset V :=
  if x ∈ s then s.erase x else insert x s

lemma flip (x : V) (s : Finset V) : (toggle x s).card % 2 ≠ s.card % 2 := by
  unfold toggle
  split
  next h =>
    have := Finset.card_pos.mpr (show s.Nonempty from ⟨x,h⟩)
    rw [Finset.card_erase_of_mem h]
    omega
  next h =>
    rw [Finset.card_insert_of_notMem h]
    omega

/-- Each pair in the list records one elementary ridge coboundary. -/
def change (s : Finset V) : List (V × V) → Finset V
  | [] => s
  | (x,y)::l => change (toggle x (toggle y s)) l

theorem parity (s : Finset V) (l : List (V × V)) :
    (change s l).card % 2 = s.card % 2 := by
  induction l generalizing s with
  | nil => rfl
  | cons a l ih =>
    rcases a with ⟨x,y⟩
    rw [change,ih]
    have := flip x (toggle y s)
    have := flip y s
    omega

theorem generator (x : V) (l : List (V × V)) :
    change ({x} : Finset V) l ≠ ∅ := by
  intro h
  have := parity ({x} : Finset V) l
  simp [h] at this

/-- Every even support can be reduced to zero with pairs from that support. -/
theorem eliminate (s : Finset V) (even : s.card % 2 = 0) :
    ∃ l, change s l = ∅ ∧ ∀ p ∈ l, p.1 ∈ s ∧ p.2 ∈ s ∧ p.1 ≠ p.2 := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases h : s = ∅
    · subst s; exact ⟨[],rfl,by simp⟩
    obtain ⟨x,hx⟩ := Finset.nonempty_iff_ne_empty.mpr h
    have e := Finset.card_erase_of_mem hx
    have hp := Finset.card_pos.mpr (show s.Nonempty from ⟨x,hx⟩)
    obtain ⟨y,hy⟩ := Finset.card_pos.mp (show 0 < (s.erase x).card by omega)
    have f := Finset.card_erase_of_mem hy
    have ss : (s.erase x).erase y ⊂ s :=
      ⟨fun _ hz => (Finset.mem_erase.mp (Finset.mem_erase.mp hz).2).2,
       fun sub => (Finset.mem_erase.mp (Finset.mem_erase.mp (sub hx)).2).1 rfl⟩
    obtain ⟨l,hl,ok⟩ := ih _ ss (by omega)
    refine ⟨(y,x)::l,?_,?_⟩
    · simpa [change,toggle,hx,hy] using hl
    · intro p hmem
      rcases List.mem_cons.mp hmem with rfl | tail
      · exact ⟨(Finset.mem_erase.mp hy).2,hx,(Finset.mem_erase.mp hy).1⟩
      · obtain ⟨ha,hb,hne⟩ := ok p tail
        exact ⟨ss.1 ha,ss.1 hb,hne⟩

/-- Knowing the number of remaining holes makes positive enumeration sufficient. -/
theorem stop (candidates occurred seen : Finset V)
    (a : seen ⊆ occurred) (b : occurred ⊆ candidates)
    (h : seen.card + (candidates \ occurred).card = candidates.card) :
    seen = occurred := by
  rw [Finset.card_sdiff_of_subset b] at h
  have := Finset.card_le_card b
  exact Finset.eq_of_subset_of_card_le a (by omega)

/-- If a tuple never occurs, no finite horizon can create it. A hole after
all its facets occur persists precisely until the first joint occurrence. -/
def hole (ready filled : Nat → Prop) (t : Nat) := ready t ∧ ¬ filled t

theorem persists (ready filled : Nat → Prop) (b : Nat)
    (birth : ∀ t, b ≤ t → ready t)
    (mono : ∀ s t, s ≤ t → filled s → filled t) :
    (∀ t, b ≤ t → hole ready filled t) ↔ ¬ ∃ t, filled t := by
  constructor
  · rintro holes ⟨t,h⟩
    exact (holes (max b t) (Nat.le_max_left _ _)).2
      (mono t _ (Nat.le_max_right _ _) h)
  · exact fun h t ht => ⟨birth t ht,fun yes => h ⟨t,yes⟩⟩

/-- r unused sensors, a alternative letters per sensor. -/
def weight (a : Nat) : Nat → Nat
  | 0 => 1
  | r+1 => (r+1) * a * weight a r + 1

/-- Numerical minimality given the necessary one-row inequalities. -/
theorem least (a : Nat) (v : Nat → Nat) (base : 1 ≤ v 0)
    (step : ∀ r, (r+1)*a*v r < v (r+1)) (r : Nat) : weight a r ≤ v r := by
  induction r with
  | zero => exact base
  | succ r ih =>
    rw [weight]
    exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ ih) (step r)

/-- With labels represented as vertices, any extra vertex in b outside
an old missing face a must equal the unique label not in the new row z. -/
theorem oneExtra (a b z : Finset V) (sub : a ⊆ b) (proper : a ≠ b)
    (absent : ¬ b ⊆ z)
    (filled : ∀ v ∈ b, v ∉ a → b.erase v ⊆ z) :
    ∃ v, v ∉ a ∧ v ∉ z ∧ b = insert v a := by
  obtain ⟨v,hv,hz⟩ := Finset.not_subset.mp absent
  have out : ∀ u ∈ b, u ∉ a → u = v := by
    intro u hu ha
    by_contra h
    exact hz (filled u hu ha (Finset.mem_erase.mpr ⟨Ne.symm h,hv⟩))
  have ha : ¬ b ⊆ a := fun h => proper (Finset.Subset.antisymm sub h)
  obtain ⟨u,hu,nu⟩ := Finset.not_subset.mp ha
  obtain rfl := out u hu nu
  refine ⟨u,nu,hz,?_⟩
  ext x
  rw [Finset.mem_insert]
  constructor
  · intro hx
    by_cases h : x ∈ a
    · exact Or.inr h
    · exact Or.inl (out x hx h)
  · rintro (rfl | h)
    · exact hu
    · exact sub h

theorem strictLoss (a r count : Nat) (h : count ≤ (r+1)*a) :
    count * weight a r < weight a (r+1) := by
  rw [weight]
  exact Nat.lt_succ_of_le (Nat.mul_le_mul_right _ h)
end ATG.CompatibilityHoles
