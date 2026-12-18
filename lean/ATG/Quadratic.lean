import Std

/-!
An exact integer certificate for the quadratic obstruction. A coefficient list
starts at degree zero. The two coordinates encode a - b√2, with a,b natural.
-/
namespace ATG

def hornerPair : List Nat → Nat × Nat
  | [] => (0,0)
  | c :: cs =>
    let (a,b) := hornerPair cs
    (c + a + 2*b, a + b)

theorem pair_nonzero (c : Nat) (cs : List Nat) (hc : 0 < c) :
    0 < (hornerPair (c :: cs)).1 := by
  simp only [hornerPair]
  omega

/-- The norm of a nonzero pair cannot vanish. A hypothetical solution
a² = 2b² descends to (2b-a, a-b). -/
theorem no_square_twice (a b : Nat) (ha : 0 < a) : a*a ≠ 2*b*b := by
  induction a using Nat.strongRecOn generalizing b with
  | ind a ih =>
    intro eq
    have lo : b < a := by
      apply Classical.byContradiction
      intro h
      have hle : a ≤ b := by omega
      have hh := Nat.mul_le_mul hle hle
      have hp := Nat.mul_pos ha ha
      rw [Nat.mul_assoc] at eq
      omega
    have hi : a < 2*b := by
      apply Classical.byContradiction
      intro h
      have hle : 2*b ≤ a := by omega
      have hh := Nat.mul_le_mul hle hle
      have hp := Nat.mul_pos ha ha
      rw [Nat.mul_assoc] at eq
      have he : 2*b*(2*b) = 4*(b*b) := by grind
      omega
    apply ih (2*b-a) (by omega) (a-b) (by omega)
    have h₁ : 2*b-a+a = 2*b := by omega
    have h₂ : a-b+b = a := by omega
    grind

theorem obstruction (c : Nat) (cs : List Nat) (hc : 0 < c) :
    let p := hornerPair (c :: cs)
    p.1*p.1 ≠ 2*p.2*p.2 :=
  no_square_twice _ _ (pair_nonzero c cs hc)

end ATG
