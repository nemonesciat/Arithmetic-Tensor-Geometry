import Mathlib.Data.Finset.Card
import Mathlib.Data.Set.Basic

namespace ATG.WitnessCover

variable {X W : Type} (R : X → W → Prop)

def hit (t : Finset W) : Set X := {x | ∃ w ∈ t, R x w}

def small (S : Set X) (n : ℕ) : Prop :=
  ∃ t : Finset W, t.card ≤ n ∧ S ⊆ hit R t

theorem joinCover {S A : Set X} {a b : ℕ}
    (h : small R (S ∩ A) a) (g : small R (S \ A) b) : small R S (a+b) := by
  classical
  obtain ⟨s, hs, f⟩ := h
  obtain ⟨t, ht, k⟩ := g
  refine ⟨s ∪ t, (Finset.card_union_le _ _).trans (Nat.add_le_add hs ht), ?_⟩
  intro x hx
  by_cases e : x ∈ A
  · obtain ⟨w, hw, hr⟩ := f ⟨hx,e⟩
    exact ⟨w, Finset.mem_union_left _ hw, hr⟩
  · obtain ⟨w, hw, hr⟩ := k ⟨hx,e⟩
    exact ⟨w, Finset.mem_union_right _ hw, hr⟩

theorem splitCover {S : Set X} {a b : ℕ} (h : small R S (a+b)) :
    ∃ t : Finset W, t.card ≤ a ∧ small R (S ∩ hit R t) a ∧ small R (S \ hit R t) b := by
  classical
  obtain ⟨s, hs, f⟩ := h
  obtain ⟨t, sub, eq⟩ := Finset.exists_subset_card_eq (min_le_right a s.card)
  have le : t.card ≤ a := by omega
  refine ⟨t, le, ⟨t, le, fun _ hx => hx.2⟩, s \ t, ?_, ?_⟩
  · rw [Finset.card_sdiff_of_subset sub]
    omega
  · intro x hx
    obtain ⟨w, hw, hr⟩ := f hx.1
    exact ⟨w, Finset.mem_sdiff.mpr ⟨hw, fun e => hx.2 ⟨w,e,hr⟩⟩, hr⟩

def cap (b r : ℕ) : ℕ → ℕ
  | 0 => r
  | q+1 => min b (cap b r q) + cap b r q

def probes (b r : ℕ) : ℕ → Set X → Prop
  | 0, S => small R S r
  | q+1, S => ∃ t : Finset W, t.card ≤ b ∧
      probes b r q (S ∩ hit R t) ∧ probes b r q (S \ hit R t)

theorem capacity (b r q : ℕ) (S : Set X) :
    probes R b r q S ↔ small R S (cap b r q) := by
  induction q generalizing S with
  | zero => simp [probes,cap]
  | succ q ih =>
    rw [probes,cap]
    constructor
    · rintro ⟨t,ht,f,g⟩
      apply joinCover R _ ((ih _).mp g)
      rcases le_total b (cap b r q) with e | e
      · rw [min_eq_left e]
        exact ⟨t,ht,fun _ hx => hx.2⟩
      · rw [min_eq_right e]
        exact (ih _).mp f
    · intro h
      obtain ⟨t,ht,_,g⟩ := splitCover R h
      exact ⟨t,ht.trans (min_le_left _ _),
        (ih _).mpr ⟨t,ht.trans (min_le_right _ _),fun _ hx => hx.2⟩,(ih _).mpr g⟩

-- A hint partitions the domain arbitrarily before paid observation.
def hints (b r q : ℕ) : ℕ → Set X → Prop
  | 0, S => S = ∅
  | m+1, S => ∃ A : Set X, probes R b r q (S ∩ A) ∧ hints b r q m (S \ A)

theorem exchange (b r q m : ℕ) (S : Set X) :
    hints R b r q m S ↔ small R S (m * cap b r q) := by
  induction m generalizing S with
  | zero =>
    simp [hints,small,hit,Set.subset_def,Set.eq_empty_iff_forall_notMem]
  | succ m ih =>
    rw [hints,Nat.succ_mul,Nat.add_comm]
    constructor
    · rintro ⟨A,f,g⟩
      exact joinCover R ((capacity R b r q _).mp f) ((ih _).mp g)
    · intro h
      obtain ⟨t,_,f,g⟩ := splitCover R h
      exact ⟨hit R t,(capacity R b r q _).mpr f,(ih _).mpr g⟩

#print axioms exchange
end ATG.WitnessCover
