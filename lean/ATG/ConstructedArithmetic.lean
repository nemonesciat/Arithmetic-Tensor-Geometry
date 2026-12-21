import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Scalar semantics of signed pairs of tests. The gate has common mass c.
The syntax of experiments and the stochastic realization are in Paper XXXII. -/
namespace ATG.ConstructedArithmetic
variable {K : Type} [Field K]

structure Tests (K : Type) where
  yes : K
  no : K

def delta (x : Tests K) := x.yes - x.no
def plus (c : K) (x y : Tests K) : Tests K :=
  ⟨c * (x.yes + y.yes), c * (x.no + y.no)⟩
def times (c : K) (x y : Tests K) : Tests K :=
  ⟨c * (x.yes * y.yes + x.no * y.no), c * (x.yes * y.no + x.no * y.yes)⟩
def flip (x : Tests K) : Tests K := ⟨x.no, x.yes⟩

theorem plus_delta (c : K) (x y : Tests K) :
    delta (plus c x y) = c * (delta x + delta y) := by
  unfold delta plus
  dsimp
  ring

theorem times_delta (c : K) (x y : Tests K) :
    delta (times c x y) = c * (delta x * delta y) := by
  simp only [delta, times]
  ring

theorem flip_delta (x : Tests K) : delta (flip x) = -delta x := by
  simp [delta, flip]

structure Code (K : Type) where
  num : Tests K
  den : Tests K

def read (x : Code K) := delta x.num / delta x.den
def addCode (c : K) (x y : Code K) : Code K :=
  ⟨plus c (times c x.num y.den) (times c y.num x.den),
   plus c (times c x.den y.den) ⟨0, 0⟩⟩
def mulCode (c : K) (x y : Code K) : Code K :=
  ⟨times c x.num y.num, times c x.den y.den⟩
def residual (c : K) (x y : Code K) :=
  plus c (times c x.num y.den) (flip (times c y.num x.den))

variable {c : K} {x y : Code K}

theorem add_den : delta (addCode c x y).den = c^2 * delta x.den * delta y.den := by
  simp only [addCode, plus_delta, times_delta, show delta (⟨0,0⟩ : Tests K) = 0 by simp [delta]]
  ring

theorem mul_den : delta (mulCode c x y).den = c * delta x.den * delta y.den := by
  simp only [mulCode, times_delta, mul_assoc]

theorem read_add (hc : c ≠ 0) (hx : delta x.den ≠ 0) (hy : delta y.den ≠ 0) :
    read (addCode c x y) = read x + read y := by
  unfold read
  rw [add_den]
  simp only [addCode, plus_delta, times_delta]
  field_simp

theorem read_mul (hc : c ≠ 0) (hx : delta x.den ≠ 0) (hy : delta y.den ≠ 0) :
    read (mulCode c x y) = read x * read y := by
  unfold read
  rw [mul_den]
  simp only [mulCode, times_delta]
  field_simp

theorem read_neg (z : Code K) : read ⟨flip z.num, z.den⟩ = -read z := by
  simp [read, flip_delta, neg_div]

theorem read_inv (z : Code K) : read ⟨z.den, z.num⟩ = (read z)⁻¹ := by
  simp [read]

theorem difference (hc : c ≠ 0) (hx : delta x.den ≠ 0) (hy : delta y.den ≠ 0) :
    delta (residual c x y) = c^2 * delta x.den * delta y.den * (read x - read y) := by
  simp only [residual, plus_delta, flip_delta, times_delta, read]
  field_simp
  ring

theorem recover_slot (a b t m : K) (hb : b ≠ 0) (h : m = a + b*t) :
    (m-a)/b = t := by
  rw [h, add_sub_cancel_left]
  field_simp

theorem parity_change (a b t u : K) (zeros : ℕ) :
    (a + (-1)^zeros * (b*t)) - (a + (-1)^zeros * (b*u)) =
      (-1)^zeros * b * (t-u) := by ring
end ATG.ConstructedArithmetic
