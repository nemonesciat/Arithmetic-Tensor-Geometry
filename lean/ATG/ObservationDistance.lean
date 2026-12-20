import Std

/-! Order, metric and counting lemmas for the finite model of Paper XXVIII.
A ceiling fixes every index above the height. -/
namespace ATG.ObservationDistance

structure Scale (h : Nat) where
  up : Nat → Nat
  extensive : ∀ i, i ≤ up i
  mono : ∀ {i j}, i ≤ j → up i ≤ up j
  idem : ∀ i, up (up i) = up i
  tail : ∀ i, h ≤ i → up i = i
  root : up 0 = 0

variable {h : Nat}

def Bound (S T : Scale h) (k : Nat) : Prop :=
  ∀ i, T.up i = i → S.up i ≤ i + k

theorem compose {S T U : Scale h} {a b : Nat}
    (st : Bound S T a) (tu : Bound T U b) : Bound S U (a+b) := by
  intro i hi
  have h₁ := S.mono (T.extensive i)
  have h₂ := st _ (T.idem i)
  have h₃ := tu i hi
  omega

theorem zero_iff (S T : Scale h) :
    Bound S T 0 ↔ ∀ i, T.up i = i → S.up i = i := by
  constructor
  · intro H i hi
    have := H i hi
    have := S.extensive i
    omega
  · intro H i hi
    rw [H i hi, Nat.add_zero]
    exact Nat.le_refl _

theorem separate (S T : Scale h) (a : Bound S T 0) (b : Bound T S 0) :
    S.up = T.up := by
  funext i
  have x := S.mono (T.extensive i)
  have y := T.mono (S.extensive i)
  rw [(zero_iff S T).mp a _ (T.idem i)] at x
  rw [(zero_iff T S).mp b _ (S.idem i)] at y
  omega

def Both (S T : Scale h) (k : Nat) := Bound S T k ∧ Bound T S k

theorem triangle {S T U : Scale h} {a b : Nat}
    (st : Both S T a) (tu : Both T U b) : Both S U (a+b) := by
  exact ⟨compose st.1 tu.1, by rw [Nat.add_comm]; exact compose tu.2 st.2⟩

/-- If every member of a finite set of cells can only be isolated by a
probe in that cell, a default branch must cover the smaller side.
The two counts below describe coverage on that branch. -/
theorem default_branch {inside outside hitsIn hitsOut budget : Nat}
    (size : inside ≤ outside) (cost : hitsIn + hitsOut ≤ budget)
    (correct : hitsIn ≥ inside ∨ hitsOut ≥ outside) : inside ≤ budget := by
  omega

/-- Exponents at the visible endpoints a,b, with b = a+1+gap. -/
theorem landmark_identity (p a gap : Nat) (hp : 1 ≤ p) :
    (p^(a+1+gap) - p^(a+1)) + p^(a+1) = p^(a+1) * p^gap := by
  rw [Nat.pow_add]
  apply Nat.sub_add_cancel
  exact Nat.le_mul_of_pos_right _ (Nat.pow_pos (by omega))

/-- Half of the row Hamming distances, after separating the first
differing shell. The two complementary tail deficits must both vanish
for a tie. -/
theorem contrast {shell tail left right : Nat}
    (size : tail ≤ shell) (cap : right ≤ tail) :
    right ≤ shell + left ∧
    (shell + left = right ↔ shell = tail ∧ left = 0 ∧ right = tail) := by
  omega

/-- Equal depth labels permit a free interchange of subballs. -/
theorem flat_swap {C : Type} (f : Nat → C) (k : Nat) (e : f k = f (k+1))
    {i j : Nat} (hi : i = k ∨ i = k+1) (hj : j = k ∨ j = k+1) :
    f i = f j := by
  rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;> simp [e]

/- Two binary digits, low digit first. The exceptional color occurs
exactly at depth one. -/
abbrev Point := Bool × Bool

def readBit (x y : Point) : Bool := (x.1 == y.1) && (x.2 != y.2)
def sibling (x : Point) : Point := (x.1, !x.2)
def columns (x : Point) : Point := sibling (sibling x).swap

theorem unaligned (x y : Point) : readBit x.swap (columns y) = readBit x y := by
  rcases x with ⟨a,b⟩
  rcases y with ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem column_inverse (x : Point) : columns (columns x) = x := by
  rcases x with ⟨a,b⟩
  cases a <;> cases b <;> decide

theorem no_decoder :
    ¬ ∃ f : (Point → Point → Bool) → Point → Point → Prop,
      (∀ x y, f readBit x y ↔ x.1 = y.1) ∧
      (∀ x y, f (fun i j => readBit i.swap (columns j)) x y ↔ x.2 = y.2) := by
  rintro ⟨f, old, new⟩
  have e : (fun i j => readBit i.swap (columns j)) = readBit :=
    funext fun i => funext fun j => unaligned i j
  rw [e] at new
  have h := (new (false,false) (false,true)).mp
    ((old (false,false) (false,true)).mpr rfl)
  contradiction

end ATG.ObservationDistance
