import Mathlib.Tactic.Ring

namespace ATG.LemmaPlanning
variable {X : Type}

inductive Walk (E : X → X → Prop) : X → X → Nat → Prop
| nil (x) : Walk E x x 0
| cons {x y z n} : E x y → Walk E y z n → Walk E x z (n+1)

theorem meet {E : X → X → Prop} {a b c : X} {m n : Nat}
    (h : Walk E a b m) (g : Walk E b c n) : Walk E a c (m+n) := by
  induction h with
  | nil => simpa using g
  | cons e _ ih =>
    rw [Nat.succ_add]
    exact .cons e (ih g)

/-- Every shortcut can be expanded even when the planner that chose it is untrusted. -/
theorem expand {E H : X → X → Prop} (k : Nat)
    (cert : ∀ x y, H x y → ∃ m, m ≤ k ∧ Walk E x y m)
    {a b : X} {n : Nat} (p : Walk H a b n) :
    ∃ m, m ≤ n*k ∧ Walk E a b m := by
  induction p with
  | nil => exact ⟨0, Nat.zero_le _, .nil _⟩
  | cons e _ ih =>
    obtain ⟨i, hi, pi⟩ := cert _ _ e
    obtain ⟨j, hj, pj⟩ := ih
    exact ⟨i+j, by rw [Nat.succ_mul]; omega, meet pi pj⟩

theorem amortize (setup uses length : Nat) (h : 1 ≤ length) :
    setup + uses < uses * length ↔ setup < uses * (length-1) := by
  rw [Nat.mul_sub, Nat.mul_one]
  have := Nat.mul_le_mul_left uses h
  rw [Nat.mul_one] at this
  omega

variable {R : Type} [CommRing R]
def step (left : Bool) (p : R × R) : R × R :=
  if left then (p.1 + p.2, p.2) else (p.1, p.1 + p.2)

def undo (left : Bool) (p : R × R) : R × R :=
  if left then (p.1 - p.2, p.2) else (p.1, p.2 - p.1)

def run (w : List Bool) (p : R × R) := w.foldl (fun v b => step b v) p

theorem reverseStep (b : Bool) (p : R × R) : step b (undo b p) = p := by
  cases b <;> simp [step, undo]

theorem joinWords (v w : List Bool) (p : R × R) :
    run (v ++ w) p = run w (run v p) := by simp [run]

#print axioms meet
#print axioms expand
#print axioms amortize
#print axioms reverseStep
#print axioms joinWords
end ATG.LemmaPlanning
