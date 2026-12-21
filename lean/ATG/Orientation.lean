import Mathlib.Tactic.Ring

namespace ATG.Orientation

-- Drives in thousandths, states in integer grid units. Floor after adding half.
abbrev V := ℤ × ℤ
def step (b w : V) : V :=
  ((10*w.1+b.1+500)/1000, (10*w.2+b.2+500)/1000)
def finish (b c : V) := step c (step b (0,0))
def dot (a b : V) := a.1*b.1 + a.2*b.2
-- 2000 times mean loss, up to an additive constant.
def loss (b c w : V) := 990*dot w w - dot b w - dot c w
def refl5 (x : V) : V := (3*x.1+4*x.2,4*x.1-3*x.2)
theorem similarity (x y : V) : dot (refl5 x) (refl5 y) = 25*dot x y := by
  simp only [dot, refl5]
  ring
def b : V := (550,0)
def c : V := (336,448)
def b' : V := (330,440)
def c' : V := (560,0)
theorem frames : refl5 b = (5*b'.1,5*b'.2) ∧ refl5 c = (5*c'.1,5*c'.2) := by decide
theorem reversal :
    finish b c = (0,0) ∧ finish c b = (1,0) ∧
    finish b' c' = (1,0) ∧ finish c' b' = (0,0) ∧
    loss b c (finish b c) < loss b c (finish c b) ∧
    loss b' c' (finish c' b') < loss b' c' (finish b' c') := by decide
-- Unrounded endpoint in units of 1/100000.
def exactEnd (a d : V) : V := (a.1+100*d.1,a.2+100*d.2)
def exactLoss (a d w : V) := 990*dot w w - 100000*(dot a w + dot d w)
theorem exactOrder :
    exactLoss b c (exactEnd b c) < exactLoss b c (exactEnd c b) ∧
    exactLoss b' c' (exactEnd b' c') < exactLoss b' c' (exactEnd c' b') := by decide
end ATG.Orientation
#print axioms ATG.Orientation.reversal
#print axioms ATG.Orientation.exactOrder
#print axioms ATG.Orientation.similarity
