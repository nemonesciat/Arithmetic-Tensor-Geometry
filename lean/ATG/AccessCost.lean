import Std

namespace ATG.AccessCost

/-- Pull back a solution along a map intertwining bit flips and odd tests. -/
theorem parity_pullback {X Y : Type} (flip : Nat → X → X) (shift : Nat → Y → Y)
    (embed : X → Y) (comm : ∀ i x, embed (flip i x) = shift i (embed x))
    (f : Y → Bool) (odd : ∀ i y, f (shift i y) = !(f y)) :
    ∃ p : X → Bool, ∀ i x, p (flip i x) = !(p x) := by
  exact ⟨fun x => f (embed x), fun i x => by dsimp only; rw [comm, odd]⟩

/-- The elementary cancellation behind the boundary of a path. -/
def hit {V : Type} [DecidableEq V] (x y : V) : Bool := decide (x = y)

def boundary {V : Type} [DecidableEq V] (x : V) : List (V × V) → Bool
  | [] => false
  | (a,b) :: es => (hit x a ^^ hit x b) ^^ boundary x es

def path {V : Type} (a : V) : List V → List (V × V)
  | [] => []
  | b :: bs => (a,b) :: path b bs

theorem path_boundary {V : Type} [DecidableEq V] (x a : V) (bs : List V) :
    boundary x (path a bs) = (hit x a ^^ hit x (bs.foldl (fun _ b => b) a)) := by
  induction bs generalizing a with
  | nil => simp [path, boundary]
  | cons b bs ih =>
    rw [path, boundary, ih, List.foldl_cons]
    generalize hit x a = u
    generalize hit x b = v
    generalize hit x (List.foldl (fun _ b => b) b bs) = w
    cases u <;> cases v <;> cases w <;> decide

/-- A finite component cannot carry a single odd vertex. -/
def parity {V : Type} (s : V → Bool) : List (V × V) → Bool
  | [] => false
  | (a,b) :: es => (s a ^^ s b) ^^ parity s es

theorem closed_cut {V : Type} (s : V → Bool) (es : List (V × V))
    (closed : ∀ e ∈ es, s e.1 = s e.2) : parity s es = false := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have he := closed e (by simp)
    have h := ih (fun a ha => closed a (by simp [ha]))
    cases e
    simp at he
    simp [parity, he, h]

/-- A packet of at most cap samples ending at distance d. -/
theorem packet (d m cap R : Nat) (h : m ≤ cap) :
    R*m ≤ d*m + (R-d)*cap := by
  have a := Nat.mul_le_mul_right m (show R ≤ d + (R-d) by omega)
  rw [Nat.add_mul] at a
  exact Nat.le_trans a (Nat.add_le_add_left (Nat.mul_le_mul_left _ h) _)

/-- The dual lower bound, in integer units, for a histogram of endpoints.
Each entry records distance and multiplicity. -/
theorem histogram (xs : List (Nat × Nat)) (cap R : Nat)
    (h : ∀ e ∈ xs, e.2 ≤ cap) :
    R * (xs.map Prod.snd).sum ≤
      (xs.map (fun e => e.1 * e.2)).sum +
      (xs.map (fun e => (R-e.1)*cap)).sum := by
  induction xs with
  | nil => simp
  | cons e es ih =>
    have a := packet e.1 e.2 cap R (h e (by simp))
    have b := ih (fun f hf => h f (by simp [hf]))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    omega

/-- The line has 2j+1 possible endpoints within j steps. -/
theorem line_tail (j cap total inside outside : Nat)
    (mass : total = inside + outside) (bound : inside ≤ (2*j+1)*cap) :
    total - (2*j+1)*cap ≤ outside := by omega

end ATG.AccessCost
