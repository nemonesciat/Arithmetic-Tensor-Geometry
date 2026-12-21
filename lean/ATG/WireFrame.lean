import ATG.FrameBudget
import Mathlib.Tactic.Linarith

namespace ATG.WireFrame

-- Signed half-integer score in doubled units, with a strict half-unit error.
theorem margin (z e d : ℤ) (hd : 0 < d) (lo : -d < e) (hi : e < d) :
    (0 ≤ (2*z+1)*d + e) ↔ 0 ≤ z := by
  constructor
  · intro h
    by_contra hn
    have hz : 2*z+1 ≤ -1 := by omega
    have hmul := mul_le_mul_of_nonneg_right hz hd.le
    linarith
  · intro h
    have hz : 1 ≤ 2*z+1 := by omega
    have hmul := mul_le_mul_of_nonneg_right hz hd.le
    linarith

def bit (x : Bool) : ℤ := if x then 1 else 0

theorem nand (x y : Bool) :
    (0 ≤ 1 - bit x - bit y) ↔ (!(x && y)) = true := by
  cases x <;> cases y <;> decide

-- One signal slot, with bias in units of a quarter of the scale.
def read (x y p q : ℤ) := x-y-p-q

theorem neutral (t q : ℤ) : read (2*q+t) t q q = 0 := by
  unfold read
  ring

theorem erase (x y p q t : ℤ) : read (x+t) (y+t) p q = read x y p q := by
  unfold read
  ring

-- Numerators of Hx with common denominator four. The variables are
-- integer coordinates, which also cover rational inputs after scaling.
def energy (a b c d : ℤ) := a^2+b^2+c^2+d^2

theorem reflection_norm (a b c d e f g h : ℤ) :
    let k := read a b c d - read e f g h
    energy (4*a-k) (4*b+k) (4*c+k) (4*d+k) +
      energy (4*e+k) (4*f-k) (4*g-k) (4*h-k) =
    16*(energy a b c d + energy e f g h) := by
  dsimp [energy, read]
  ring

theorem reflection_reads (a b c d e f g h : ℤ) :
    let k := read a b c d - read e f g h
    read (4*a-k) (4*b+k) (4*c+k) (4*d+k) = 4*read e f g h ∧
    read (4*e+k) (4*f-k) (4*g-k) (4*h-k) = 4*read a b c d := by
  dsimp [read]
  constructor <;> ring

#print axioms reflection_norm
#print axioms reflection_reads

-- The geometry supplies K. Each observation also uses at most a bits.
theorem budget {N B K T a : ℕ}
    (route : Fin N → (Fin B → Bool) × (Fin T → Fin K))
    (observe : Fin N → (Fin T → Fin a → Bool))
    (hr : Function.Injective route) (ho : Function.Injective observe) :
    N ≤ min (2^B * K^T) ((2^a)^T) := by
  apply le_min
  · simpa using Fintype.card_le_of_injective route hr
  · simpa using Fintype.card_le_of_injective observe ho

theorem closed_budget {N B K : ℕ}
    (route : Fin N → (Fin B → Bool) × Fin K)
    (hr : Function.Injective route) : N ≤ 2^B * K := by
  simpa using Fintype.card_le_of_injective route hr

#print axioms margin
#print axioms nand
#print axioms budget
#print axioms closed_budget
end ATG.WireFrame
