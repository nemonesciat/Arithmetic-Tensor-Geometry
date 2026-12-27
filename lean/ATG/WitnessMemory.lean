/- Paper LII. Elementary implications only. No set-theoretic model assumptions. -/
namespace ATG.WitnessMemory

abbrev Stream := Nat → Bool
abbrev Grid := Nat → Nat → Bool

def Codes (a : Grid) (x : Stream) : Prop :=
  ∀ i, ∃ k, ∀ j, k ≤ j → a i j = x i

theorem unique_tail {a : Grid} {x y : Stream} (hx : Codes a x) (hy : Codes a y)
    (i : Nat) : x i = y i := by
  obtain ⟨k, hk⟩ := hx i
  obtain ⟨l, hl⟩ := hy i
  exact (hk (max k l) (Nat.le_max_left _ _)).symm.trans
    (hl (max k l) (Nat.le_max_right _ _))

theorem extend (a : Grid) (n : Nat) (x : Stream) :
    ∃ b : Grid, (∀ i j, j < n → b i j = a i j) ∧ Codes b x := by
  refine ⟨fun i j => if j < n then a i j else x i, ?_, ?_⟩
  · intro i j h
    exact if_pos h
  · intro i
    exact ⟨n, fun j h => if_neg (Nat.not_lt_of_ge h)⟩

theorem finite_blind (a : Grid) (n : Nat) (B : Stream → Prop) (h : ∃ x, B x) :
    ∃ b : Grid, (∀ i j, j < n → b i j = a i j) ∧ ∃ x, B x ∧ Codes b x := by
  obtain ⟨x, hx⟩ := h
  obtain ⟨b, hb, hc⟩ := extend a n x
  exact ⟨b, hb, x, hx, hc⟩

variable {X Y Z : Type}

/-- Visible deterministic outputs with a total decoder give a selector. -/
theorem extract (f : (X → Prop) → Y) (decode : Y → X)
    (ok : ∀ B : X → Prop, (∃ x, B x) → B (decode (f B))) :
    ∃ g : (X → Prop) → X, ∀ B : X → Prop, (∃ x, B x) → B (g B) :=
  ⟨fun B => decode (f B), ok⟩

/-- A relational encoder may send any code whose decoded label is allowed. -/
def Covers (decode : Y → X) : Prop :=
  ∀ B : X → Prop, (∃ x, B x) → ∃ y, B (decode y)

theorem erased_iff (d : Y → X) : Covers d ↔ ∀ x, ∃ y, d y = x := by
  constructor
  · intro h x
    exact h (fun t => t = x) ⟨x, rfl⟩
  · intro h B hb
    obtain ⟨x, hx⟩ := hb
    obtain ⟨y, hy⟩ := h x
    exact ⟨y, hy.symm ▸ hx⟩

/-- Even a relation of possible runs cannot share a state between distinct
singleton demands when each reachable state has an output. -/
theorem separation (send : X → Y → Prop) (run : Y → Z → Prop)
    (live : ∀ x y, send x y → ∃ z, run y z)
    (read : Z → X) (safe : ∀ x y z, send x y → run y z → read z = x)
    {x x' : X} {y : Y} (h : send x y) (h' : send x' y) : x = x' := by
  obtain ⟨z, hz⟩ := live x y h
  exact (safe x y z h hz).symm.trans (safe x' y z h' hz)

theorem compose {d : Y → X} {e : Z → Y} (hd : Covers d) (he : Covers e) :
    Covers (fun z => d (e z)) :=
  fun B h => he (fun y => B (d y)) (hd B h)

end ATG.WitnessMemory
