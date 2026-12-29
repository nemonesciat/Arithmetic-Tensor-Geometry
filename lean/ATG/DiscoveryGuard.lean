import ATG.RecursiveVocabulary

namespace ATG.DiscoveryGuard
variable {A M : Type}

/-- A budget on suffixes pays for violations of an old potential.
    For an adjacent pair the claim on an edge is at most one. -/
theorem paid (legal : List A → Prop) (p b : List A → Nat) (base : p [] = 0)
    (price : ∀ u v, legal u →
      1 + p v < p (u ++ v) → p (u ++ v) ≤ 2 + p v ∧ 1 + b v ≤ b (u ++ v))
    (mono : ∀ u v, legal u → b v ≤ b (u ++ v))
    (ws : List (List A)) (valid : ∀ w ∈ ws, legal w) :
    p ws.flatten ≤ ws.length + b ws.flatten := by
  induction ws with
  | nil => simp [base]
  | cons u ws ih =>
    have hu := valid u (by simp)
    have h := ih (fun w hw => valid w (by simp [hw]))
    have m := mono u ws.flatten hu
    have e := price u ws.flatten hu
    rw [List.flatten_cons, List.length_cons]
    omega

theorem pair_step (old : List A → Prop) (p : List A → Nat)
    (ok : ∀ u v, old u → p (u ++ v) ≤ 1 + p v)
    (a b v : List A) (ha : old a) (hb : old b) :
    p ((a ++ b) ++ v) ≤ 2 + p v := by
  rw [List.append_assoc]
  have h := ok a (b ++ v) ha
  have g := ok b v hb
  omega

/-- The two bounds meet at a feasible parse. -/
theorem tight (w : List A) (legal : List A → Prop) (p b : List A → Nat)
    (base : p [] = 0)
    (price : ∀ u v, legal u →
      1 + p v < p (u ++ v) → p (u ++ v) ≤ 2 + p v ∧ 1 + b v ≤ b (u ++ v))
    (mono : ∀ u v, legal u → b v ≤ b (u ++ v))
    (candidate : List (List A)) (spells : candidate.flatten = w)
    (valid : ∀ u ∈ candidate, legal u) (attain : candidate.length + b w = p w) :
    (candidate.flatten = w ∧ ∀ u ∈ candidate, legal u) ∧
    ∀ other : List (List A), other.flatten = w → (∀ u ∈ other, legal u) →
      candidate.length ≤ other.length := by
  refine ⟨⟨spells, valid⟩, ?_⟩
  intro other ho hv
  have h := paid legal p b base price mono other hv
  rw [ho] at h
  omega

theorem preserve [Monoid M] (f : A → M) (u v : List (List A))
    (h : u.flatten = v.flatten) :
    (u.map (fun w => (w.map f).prod)).prod = (v.map (fun w => (w.map f).prod)).prod := by
  rw [ATG.RecursiveVocabulary.replay, ATG.RecursiveVocabulary.replay, h]

#print axioms paid
#print axioms pair_step
#print axioms tight
#print axioms preserve
end ATG.DiscoveryGuard
