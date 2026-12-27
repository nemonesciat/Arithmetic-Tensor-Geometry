import Std

/- Paper LV. Finite class-coordinate verification, plus an abstract
   transcript theorem for targets that are equivalence classes. -/
namespace ATG.InformationCohomology

abbrev H := BitVec 4

def bit (x : Bool) (g : H) : H := if x then g else 0

def label (u v a b c d : Bool) : H :=
  bit (u ^^ d) 1 ^^^ bit (v ^^ b ^^ d) 2 ^^^ bit (a ^^ b) 4 ^^^ bit (c ^^ d) 8

def small (x : H) : Prop := x = 0 ∨ x = 1 ∨ x = 4 ∨ x = 6
def allowed (x : H) : Prop :=
  small x ∨ x = 2 ∨ x = 8 ∨ x = 11 ∨ x = 5 ∨ x = 7
instance (x : H) : Decidable (small x) := by unfold small; infer_instance
instance (x : H) : Decidable (allowed x) := by unfold allowed; infer_instance


def price (u v a b c d : Bool) : Nat :=
  u.toNat + 2*v.toNat + a.toNat + b.toNat + 2*c.toNat + 2*d.toNat

theorem graph_kernel (u v a b c d : Bool) :
    label u v a b c d = 0 ↔ a = b ∧ c = d ∧ u = d ∧ v = (b ^^ d) := by
  cases u <;> cases v <;> cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem prices (u v a b c d : Bool) :
    (price u v a b c d ≤ 1 → small (label u v a b c d)) ∧
    (price u v a b c d ≤ 2 → allowed (label u v a b c d)) := by
  cases u <;> cases v <;> cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem realize (e : H) (he : allowed e) :
    ∃ u v a b c d : Bool, label u v a b c d = e ∧ price u v a b c d ≤ 2 ∧
      (small e → price u v a b c d ≤ 1) := by
  rcases he with (rfl|rfl|rfl|rfl)|rfl|rfl|rfl|rfl|rfl
  · exact ⟨false,false,false,false,false,false,by decide⟩
  · exact ⟨true,false,false,false,false,false,by decide⟩
  · exact ⟨false,false,true,false,false,false,by decide⟩
  · exact ⟨false,false,false,true,false,false,by decide⟩
  · exact ⟨false,true,false,false,false,false,by decide⟩
  · exact ⟨false,false,false,false,true,false,by decide⟩
  · exact ⟨false,false,false,false,false,true,by decide⟩
  · exact ⟨true,false,true,false,false,false,by decide⟩
  · exact ⟨true,false,false,true,false,false,by decide⟩

/- First read a,b,c,d. Only one argument of the branch is then queried. -/
def action (u v a b c d : Bool) : H :=
  let different := a ^^ b
  let last := if different then (u ^^ d) else (v ^^ b ^^ d)
  if c ^^ d then (if last then 11 else 8)
  else if last then (if different then 1 else 2) else 0

theorem five_reads (u v a b c d : Bool) :
    allowed (action u v a b c d) ∧
    small (label u v a b c d ^^^ action u v a b c d) := by
  cases u <;> cases v <;> cases a <;> cases b <;> cases c <;> cases d <;> decide

def edge (x : H) : Prop :=
  x = 1 ∨ x = 2 ∨ x = 4 ∨ x = 6 ∨ x = 8 ∨ x = 11

def witness (g : H) : H :=
  if g = 1 then 12 else if g = 2 then 8 else if g = 4 ∨ g = 6 then 9 else 0

theorem fixed_fails (g e : H) (hg : edge g) (he : allowed e) :
    ¬ (small (witness g ^^^ e) ∧ small (witness g ^^^ g ^^^ e)) := by
  rcases hg with rfl|rfl|rfl|rfl|rfl|rfl <;>
    rcases he with (rfl|rfl|rfl|rfl)|rfl|rfl|rfl|rfl|rfl <;> decide

/- A four-read leaf must contain a translated plane. -/
theorem no_plane (x g h : H) (hg : edge g) (hh : edge h) (hne : g ≠ h)
    (hx : small x) : ¬ (small (x ^^^ g) ∧ small (x ^^^ h) ∧ small (x ^^^ g ^^^ h)) := by
  rcases hx with rfl|rfl|rfl|rfl <;>
    rcases hg with rfl|rfl|rfl|rfl|rfl|rfl <;>
    rcases hh with rfl|rfl|rfl|rfl|rfl|rfl <;> first | contradiction | decide

variable {I A X Y : Type}
inductive Tree (I A Y : Type) where
  | leaf (out : Y)
  | ask (i : I) (next : A → Tree I A Y)

def run (p : X → I → A) (x : X) : Tree I A Y → Y
  | .leaf y => y
  | .ask i f => run p x (f (p x i))

def path (p : X → I → A) (x : X) : Tree I A Y → List I
  | .leaf _ => []
  | .ask i f => i :: path p x (f (p x i))

theorem replay (p : X → I → A) (x y : X) (t : Tree I A Y)
    (h : ∀ i ∈ path p x t, p x i = p y i) : run p x t = run p y t := by
  induction t with
  | leaf => rfl
  | ask i f ih =>
    have hi := h i (by simp [path])
    simp only [run, ← hi]
    exact ih (p x i) (fun j hj => h j (by simp [path, hj]))

/- Transfer a zero-path strategy to one fixed list. Translation invariance
   is expressed without assuming algebraic type classes. -/
theorem fixed_list (p : X → I → A) (zero : X) (diff : X → X → X)
    (ok : X → Y → Prop) (t : Tree I A Y)
    (read_diff : ∀ x y i, p x i = p y i → p zero i = p (diff x y) i)
    (transfer : ∀ x y a b, ok zero a → ok (diff x y) a → ok x b → ok y b)
    (win : ∀ x, ok x (run p x t)) (x y : X)
    (same : ∀ i ∈ path p zero t, p x i = p y i) : ok y (run p x t) := by
  have eq := replay p zero (diff x y) t (fun i hi => read_diff x y i (same i hi))
  exact transfer x y (run p zero t) _ (win zero) (eq.symm ▸ win (diff x y)) (win x)


/- Revision 2. The selector and the linear-transcript obstruction.
   A vector indexed by every address has a dummy zero bit at address zero. -/
namespace Selector

abbrev Addr (d : Nat) := BitVec d
variable {d : Nat}
def Valid (y : Addr d → Bool) : Prop := y 0 = false

def succeeds (i : Addr d) (y : Addr d → Bool) (a : Bool) : Prop :=
  i = 0 ∨ y i = a

theorem selected_read (i : Addr d) (y : Addr d → Bool) :
    succeeds i y (y i) := Or.inr rfl

theorem unique_answer (i : Addr d) (hi : i ≠ 0) (y : Addr d → Bool) (a : Bool)
    (h : succeeds i y a) : y i = a := h.resolve_left hi

/- Any common translation in a successful fixed transcript kernel must
   vanish. The room hypothesis holds for d >= 2. -/
theorem trivial_period (b : Addr d) (w : Addr d → Bool) (hw : Valid w)
    (room : ∀ z : Addr d, z ≠ 0 → ∃ i : Addr d, i ≠ 0 ∧ i ≠ z)
    (shared : ∀ (i : Addr d) (y : Addr d → Bool), Valid y →
      ∃ a, succeeds i y a ∧ succeeds (i ^^^ b) (fun j => y j ^^ w j) a) :
    b = 0 ∧ ∀ j, w j = false := by
  have hb : b = 0 := by
    by_cases hn : b = 0
    · exact hn
    exfalso
    obtain ⟨i, hi, hib⟩ := room b hn
    let j := i ^^^ b
    have hj : j ≠ 0 := by
      intro e
      apply hib
      change i ^^^ b = 0 at e
      simpa [BitVec.xor_assoc] using congrArg (fun x : Addr d => x ^^^ b) e
    have hji : j ≠ i := by
      intro e
      change i ^^^ b = i at e
      apply hn
      simpa [← BitVec.xor_assoc] using congrArg (fun x : Addr d => i ^^^ x) e
    let y := fun k : Addr d => if k = j then !(w j) else false
    obtain ⟨a, ha, ha'⟩ := shared i y (by exact if_neg (Ne.symm hj))
    have h1 := unique_answer i hi y a ha
    have h2 : (y j ^^ w j) = a := unique_answer j hj _ a ha'
    simp [y, Ne.symm hji] at h1
    rw [h1] at h2
    simp [y] at h2
  refine ⟨hb, ?_⟩
  intro j
  by_cases hj : j = 0
  · exact hj.symm ▸ (show w 0 = false from hw)
  obtain ⟨a, ha, ha'⟩ := shared j (fun _ => false) rfl
  have hf : false = a := unique_answer j hj _ a ha
  simp only [hb, show j ^^^ (0 : Addr d) = j by simp] at ha'
  simpa [← hf] using unique_answer j hj _ a ha'

/- Only the length-one pair can threaten the triangle inequality for
   this three-level cost once zero distances have been excluded. -/
theorem three_level (l r s : Nat) (hl : 1 ≤ l) (hr : 1 ≤ r) (hs : s ≤ 3)
    (cancel : l = 1 → r = 1 → s = 0) : s ≤ l+r := by
  by_cases a : l = 1
  · by_cases b : r = 1
    · rw [cancel a b]; omega
    · omega
  · omega

end Selector

/- A parallel refinement tree in an abstract family of cells. "uniform"
   means every translate of this cell is correctable. -/
namespace Refinement
variable {Cell : Type}
inductive Mark (good uniform : Cell → Prop)
    (split : Cell → (Cell → Prop) → Prop) : Cell → Prop where
  | stop (x) : good x → ¬ uniform x → Mark good uniform split x
  | branch (x) (kids) : split x kids →
      (∀ y, kids y → Mark good uniform split y) → Mark good uniform split x

theorem barrier {good uniform : Cell → Prop}
    {split : Cell → (Cell → Prop) → Prop} (blocked : Cell → Prop)
    (leaf : ∀ x, blocked x → good x → uniform x)
    (step : ∀ x kids, blocked x → split x kids → ∃ y, kids y ∧ blocked y)
    (x : Cell) (tree : Mark good uniform split x) : ¬ blocked x := by
  induction tree with
  | stop x hg hn => exact fun hx => hn (leaf x hx hg)
  | branch x kids hs _ ih =>
    intro hx
    obtain ⟨y, hy, hby⟩ := step x kids hx hs
    exact ih y hy hby

theorem branch_price (paid w tail : Nat) (cheap : tail < w) :
    paid + w + tail < paid + w + w := by omega
end Refinement

/- A mod-four coordinate killed by doubling has zero reduction mod two. -/
theorem even_coordinate (x : Fin 4) (hx : (2*x.val)%4 = 0) :
    x.val%2 = 0 := by omega

end ATG.InformationCohomology
