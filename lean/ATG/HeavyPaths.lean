import Std

/- The local finite branching belongs only to the safety player.
   A state may encode an entire history. Responses are arbitrary naturals. -/
namespace ATG.HeavyPaths

theorem finiteCut (xs : List Nat) (P : Nat → Nat → Prop)
    (down : ∀ a m n, m ≤ n → P a n → P a m)
    (bad : ∀ a ∈ xs, ∃ n, ¬P a n) :
    ∃ n, ∀ a ∈ xs, ¬P a n := by
  induction xs with
  | nil => exact ⟨0, by simp⟩
  | cons x xs ih =>
    obtain ⟨n, hn⟩ := bad x (by simp)
    obtain ⟨m, hm⟩ := ih (fun a ha => bad a (List.mem_cons_of_mem x ha))
    refine ⟨max m n, ?_⟩
    intro a ha h
    rcases List.mem_cons.mp ha with rfl | ht
    · exact hn (down _ _ _ (Nat.le_max_right m n) h)
    · exact hm a ht (down _ _ _ (Nat.le_max_left m n) h)

theorem persist (xs : List Nat) (P : Nat → Nat → Prop)
    (down : ∀ a m n, m ≤ n → P a n → P a m)
    (live : ∀ n, ∃ a ∈ xs, P a n) :
    ∃ a ∈ xs, ∀ n, P a n := by
  apply Classical.byContradiction
  intro h
  have bad : ∀ a ∈ xs, ∃ n, ¬P a n := by
    intro a ha
    exact Classical.byContradiction fun no =>
      h ⟨a, ha, fun n => Classical.byContradiction fun hn => no ⟨n, hn⟩⟩
  obtain ⟨n, hn⟩ := finiteCut xs P down bad
  obtain ⟨a, ha, hpa⟩ := live n
  exact hn a ha hpa

structure Arena (S : Type) where
  safe : S → Prop
  moves : S → List Nat
  step : S → Nat → Nat → S

variable {S : Type} (G : Arena S)

def viable (s : S) : Nat → Prop
  | 0 => G.safe s
  | n+1 => G.safe s ∧ ∃ a ∈ G.moves s, ∀ b, viable (G.step s a b) n

theorem shrink (n : Nat) (s : S) : viable G s (n+1) → viable G s n := by
  induction n generalizing s with
  | zero => exact fun h => h.1
  | succ n ih =>
    rintro ⟨hs,a,ha,h⟩
    exact ⟨hs,a,ha,fun b => ih _ (h b)⟩

def forever (s : S) := ∀ n, viable G s n

theorem stable (s : S) (hs : forever G s) :
    ∃ a ∈ G.moves s, ∀ b, forever G (G.step s a b) := by
  let P := fun a n => ∀ b, viable G (G.step s a b) n
  have down : ∀ a m n, m ≤ n → P a n → P a m := by
    intro a m n h
    induction h with
    | refl => exact id
    | step _ ih => exact fun hn => ih (fun b => shrink G _ _ (hn b))
  obtain ⟨a,ha,h⟩ := persist (G.moves s) P down (fun n => (hs (n+1)).2)
  exact ⟨a,ha,fun b n => h n b⟩

def play (s : S) (policy : S → Nat) (reply : Nat → Nat) : Nat → S
  | 0 => s
  | n+1 => let t := play s policy reply n
           G.step t (policy t) (reply n)

theorem extract (s : S) (hs : forever G s) :
    ∃ policy : S → Nat, ∀ reply n, G.safe (play G s policy reply n) ∧
      policy (play G s policy reply n) ∈ G.moves (play G s policy reply n) := by
  classical
  let f := fun t => if ht : forever G t then Classical.choose (stable G t ht) else 0
  have good (t) (ht : forever G t) :
      f t ∈ G.moves t ∧ ∀ b, forever G (G.step t (f t) b) := by
    dsimp [f]
    rw [dif_pos ht]
    exact Classical.choose_spec (stable G t ht)
  refine ⟨f, ?_⟩
  intro r n
  have inv : forever G (play G s f r n) := by
    induction n with
    | zero => exact hs
    | succ n ih => exact (good _ ih).2 (r n)
  exact ⟨inv 0, (good _ inv).1⟩

/-- The opposing finite-horizon recursion, with the opponent seeing the move. -/
def spoil (s : S) : Nat → Prop
  | 0 => ¬G.safe s
  | n+1 => ¬G.safe s ∨ ∀ a ∈ G.moves s, ∃ b, spoil (G.step s a b) n

theorem dual (s : S) (n : Nat) : spoil G s n ↔ ¬viable G s n := by
  classical
  induction n generalizing s with
  | zero => rfl
  | succ n ih =>
    simp only [spoil, viable, ih]
    constructor
    · rintro (bad | force) ⟨good,a,ha,h⟩
      · exact bad good
      · obtain ⟨b,hb⟩ := force a ha
        exact hb (h b)
    · intro no
      by_cases good : G.safe s
      · right
        intro a ha
        exact Classical.byContradiction fun neg =>
          no ⟨good,a,ha,fun b => Classical.byContradiction fun hp => neg ⟨b,hp⟩⟩
      · exact Or.inl good

theorem dichotomy (s : S) (h : ∀ n, ¬spoil G s n) :
    ∃ policy : S → Nat, ∀ reply n, G.safe (play G s policy reply n) ∧
      policy (play G s policy reply n) ∈ G.moves (play G s policy reply n) := by
  apply extract G s
  exact fun n => Classical.byContradiction fun hn => h n ((dual G s n).mpr hn)

end ATG.HeavyPaths
