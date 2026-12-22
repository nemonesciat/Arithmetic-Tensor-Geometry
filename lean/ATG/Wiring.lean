import Init

/- Paper XLVIII. A path plan is a tree whose leaves are blank or carry a
path name. At every merge either a name continues or two equal names close.
Evaluation has a separate failure value, distinct from a blank wire. -/
namespace ATG.Wiring

inductive Plan (I : Type) : Option I → Type where
  | blank : Plan I none
  | tip (i : I) : Plan I (some i)
  | left {s} : Plan I s → Plan I none → Plan I s
  | right {i} : Plan I none → Plan I (some i) → Plan I (some i)
  | close {i} : Plan I (some i) → Plan I (some i) → Plan I none

variable {I C : Type} [DecidableEq C]

def gate : Option (Option C) → Option (Option C) → Option (Option C)
  | none, _ => none
  | _, none => none
  | some none, z => z
  | z, some none => z
  | some (some a), some (some b) => if a = b then some none else none

-- A leaf holds a basis label.
inductive Tree (C : Type) where
  | leaf (v : Option C)
  | fork (l r : Tree C)

def run : Tree C → Option (Option C)
  | .leaf v => some v
  | .fork l r => gate (run l) (run r)

def paint (f : I → C) : {s : Option I} → Plan I s → Tree C
  | _, .blank => .leaf none
  | _, .tip i => .leaf (some (f i))
  | _, .left x y => .fork (paint f x) (paint f y)
  | _, .right x y => .fork (paint f x) (paint f y)
  | _, .close x y => .fork (paint f x) (paint f y)

theorem diagonal (f : I → C) {s} (p : Plan I s) :
    run (paint f p) = some (s.map f) := by
  induction p with
  | blank => rfl
  | tip => rfl
  | @left s x y hx hy => cases s <;> simp [paint, run, hx, hy, gate]
  | right x y hx hy => simp [paint, run, hx, hy, gate]
  | close x y hx hy => simp [paint, run, hx, hy, gate]

-- A second recursion allows a different label at each end of a path.
-- The pending label is supplied only to the continuing subtree.
def mix (f g : I → C) : {s : Option I} → Plan I s → (I → C) → Tree C
  | _, .blank, _ => .leaf none
  | _, .tip i, h => .leaf (some (h i))
  | _, .left x y, h => .fork (mix f g x h) (mix f g y h)
  | _, .right x y, h => .fork (mix f g x h) (mix f g y h)
  | _, .close x y, _ => .fork (mix f g x f) (mix f g y g)

def good (f g : I → C) : {s : Option I} → Plan I s → Prop
  | _, .blank => True
  | _, .tip _ => True
  | _, .left x y => good f g x ∧ good f g y
  | _, .right x y => good f g x ∧ good f g y
  | _, @Plan.close _ i x y => (good f g x ∧ good f g y) ∧ f i = g i

open Classical in
theorem evaluate (f g : I → C) {s} (p : Plan I s) (h : I → C) :
    run (mix f g p h) = if good f g p then some (s.map h) else none := by
  classical
  induction p generalizing h with
  | blank => simp [run, mix, good]
  | tip => simp [run, mix, good]
  | @left s x y hx hy =>
    cases s <;> by_cases a : good f g x <;> by_cases b : good f g y <;>
      simp [mix, run, hx, hy, good, a, b, gate]
  | right x y hx hy =>
    by_cases a : good f g x <;> by_cases b : good f g y <;>
      simp [mix, run, hx, hy, good, a, b, gate]
  | @close i x y hx hy =>
    by_cases a : good f g x <;> by_cases b : good f g y <;>
      simp [mix, run, hx, hy, good, a, b, gate]

end ATG.Wiring

namespace ATG.Wiring.Binary

abbrev V := Bool × Bool
abbrev T := Bool × Bool × Bool × Bool

def e (a : Bool) : V := (!a,a)
def add (x y : V) : V := (xor x.1 y.1, xor x.2 y.2)
def bit (a b c : Bool) (x y : V) : Bool :=
  xor (xor (a && x.1 && y.1) (c && x.2 && y.2))
      (b && xor (x.1 && y.2) (x.2 && y.1))
def mul (t : T) (x y : V) : V :=
  (bit t.1 t.2.1 t.2.2.1 x y, bit t.2.1 t.2.2.1 t.2.2.2 x y)
def pair (t : T) (x y : Bool) := mul t (e x) (e y)
def two (t : T) (a b i j : Bool) := mul t (pair t a i) (pair t b j)
def three (t : T) (a b c i j k : Bool) :=
  mul t (pair t a i) (two t b c j k)
def eight (t : T) (x i j k l m n o p : Bool) :=
  mul t (two t x x i j)
    (mul t (three t x x x k l m) (three t x x x n o p))

def zero : V := (false,false)

-- Equal rows, a zero row, or the sum of four rows vanishes.
set_option maxRecDepth 10000
set_option maxHeartbeats 8000000
theorem obstruction :
    ∀ a b c d : Bool, let t : T := (a,b,c,d)
      (∀ i j : Bool, two t false true i j = two t true false i j) ∨
      (∀ i j : Bool, two t false true i j = zero) ∨
      (∃ x : Bool, ∀ i j k : Bool,
        add (add (three t x false false i j k) (three t x false true i j k))
            (add (three t x true false i j k) (three t x true true i j k)) = zero) ∨
      (∃ x : Bool, ∀ i j k l m n o p : Bool, eight t x i j k l m n o p = zero) := by
  decide +kernel

end ATG.Wiring.Binary

#print axioms ATG.Wiring.evaluate
#print axioms ATG.Wiring.Binary.obstruction
