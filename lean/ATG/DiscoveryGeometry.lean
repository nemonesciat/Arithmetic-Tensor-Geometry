import ATG.LemmaPlanning
import Mathlib.Tactic.Linarith

namespace ATG.DiscoveryGeometry
open ATG.LemmaPlanning

/-- Two certified generations compose. No condition on the policy choosing edges. -/
theorem twoLevels {X : Type} {E F G : X → X → Prop} (k l : Nat)
    (first : ∀ x y, F x y → ∃ i, i ≤ k ∧ Walk E x y i)
    (second : ∀ x y, G x y → ∃ i, i ≤ l ∧ Walk F x y i)
    {x y : X} {n : Nat} (p : Walk G x y n) :
    ∃ i, i ≤ n*l*k ∧ Walk E x y i := by
  obtain ⟨j, hj, q⟩ := expand l second p
  obtain ⟨i, hi, r⟩ := expand k first q
  exact ⟨i, hi.trans (Nat.mul_le_mul_right k hj), r⟩

/-- Each successive definition uses the preceding name twice. -/
def tower : Nat → List Bool
  | 0 => [true]
  | n+1 => tower n ++ tower n

theorem towerLength (n : Nat) : (tower n).length = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [tower, ih, pow_succ, Nat.mul_two]

theorem towerAction {R : Type} [CommRing R] (n : Nat) (x y : R) :
    run (tower n) (x,y) = (x+2^n*y,y) := by
  induction n generalizing x with
  | zero => simp [tower, run, step]
  | succ n ih =>
    rw [tower, joinWords, ih, ih]
    ring_nf

abbrev Point := Nat × Nat
def left (p : Point) : Point := ((p.1+p.2)%11,p.2)
def right (p : Point) : Point := (p.1,(p.1+p.2)%11)
def moves (a b : Bool) (p : Point) : List Point :=
  [left p, right p] ++ (if a then [left (left p)] else []) ++
    (if b then [left (left (left p))] else [])

/-- Search through depth n, accepting the empty walk too. -/
def within (a b : Bool) (goal : Point) : Nat → Point → Bool
  | 0, p => p == goal
  | n+1, p => p == goal || (moves a b p).any (within a b goal n)

def exactDistance (a b : Bool) (d : Nat) : Bool :=
  within a b (9,7) d (1,0) && !(within a b (9,7) (d-1) (1,0))

set_option maxHeartbeats 4000000 in
theorem localComplement :
    exactDistance false false 6 && exactDistance true false 6 &&
    exactDistance false true 6 && exactDistance true true 5 := by
  decide +kernel

/- On the directed m²-cycle the target is m-1. Count the ordinary
   steps and uses of the one allowed shortcut separately. -/
theorem strideLower (m i j : Nat) (hm : 8 ≤ m)
    (h : (i + j*m) % (m*m) = m-1) : m-1 ≤ i+j := by
  have he : m-1+1=m := by omega
  by_contra! e
  have hsmall : i+j*m < m*m := by nlinarith
  rw [Nat.mod_eq_of_lt hsmall] at h
  by_cases hj : j = 0
  · subst j
    simp at h
    omega
  · have : 1 ≤ j := by omega
    nlinarith

theorem reverseLower (m i j : Nat) (hm : 8 ≤ m)
    (h : i % (m*m) = (m-1+j) % (m*m)) : m-1 ≤ i+j := by
  have he : m-1+1=m := by omega
  by_contra! e
  rw [Nat.mod_eq_of_lt (show i < m*m by nlinarith),
    Nat.mod_eq_of_lt (show m-1+j < m*m by nlinarith)] at h
  omega

theorem together (m : Nat) (hm : 8 ≤ m) :
    (m + (m*m-1)) % (m*m) = m-1 := by
  have h : 1 ≤ m*m := by nlinarith
  have he : m-1+1=m := by omega
  rw [show m + (m*m-1) = m-1 + m*m by omega, Nat.add_mod_right,
      Nat.mod_eq_of_lt (by nlinarith)]

/-- Four times the aggregate bounds per source, N = m². -/
theorem aggregateGap (m : Nat) (hm : 8 ≤ m) :
    8*(m-1)*(m*m) + (m*m)^2 < 2*(m*m)*(m*m-1) := by
  have he : m-1+1=m := by omega
  have h : 8*(m-1)+2 < m*m := by nlinarith
  have h' := Nat.mul_lt_mul_of_pos_right h (show 0 < m*m by nlinarith)
  have hp : 1 ≤ m*m := by nlinarith
  have hh : m*m-1+1=m*m := by omega
  nlinarith [congrArg (fun t => t*(m*m)) hh]

#print axioms strideLower
#print axioms reverseLower
#print axioms together
#print axioms aggregateGap
#print axioms twoLevels
#print axioms towerLength
#print axioms towerAction
#print axioms localComplement
end ATG.DiscoveryGeometry
