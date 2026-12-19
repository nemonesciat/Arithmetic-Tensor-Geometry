import ATG.CyclicRecovery
import Mathlib.Algebra.BigOperators.Ring.Finset

/- A port consists of three equal labels, one on each leg of a bilinear map.
   These proofs concern the wiring, its normalized content and the scalar law. -/
namespace ATG.Port
open Finset
variable {I J K : Type} [Fintype J]

def join (A : I → J → ℤ) (B : J → K → ℤ) (i : I) (k : K) : ℤ :=
  ∑ j, A i j * B j k

def wire [DecidableEq J] (x : J → ℤ) (a b c : J) : ℤ :=
  if a = b ∧ a = c then x a else 0

theorem contraction [DecidableEq J] (A : I → J → ℤ) (B : J → K → ℤ)
    (i : I) (k : K) (t u : ℤ) :
    (∑ a : J, ∑ b : J, ∑ c : J,
      (wire (A i) a b c * t) * (wire (fun j => B j k) a b c * u)) =
        join A B i k * (t*u) := by
  unfold join
  rw [sum_mul]
  apply sum_congr rfl
  intro a _
  rw [sum_eq_single a]
  · simp [wire, ← ite_and]
    ring
  · intro b _ h
    simp [wire, Ne.symm h]
  · simp

def layer (p : ℤ) (a : ℕ) (A : I → J → ℤ) (i : I) (j : J) := p^a * A i j

theorem layers (p : ℤ) (a b : ℕ) (A : I → J → ℤ) (B : J → K → ℤ) :
    join (layer p a A) (layer p b B) = layer p (a+b) (join A B) := by
  funext i k
  simp only [layer, join, mul_sum, pow_add]
  exact sum_congr rfl fun j _ => by ring

def primitive (p : ℤ) (A : I → J → ℤ) : Prop := ∃ i j, ¬ p ∣ A i j

def exactLevel (p : ℤ) (a : ℕ) (A : I → J → ℤ) : Prop :=
  (∀ i j, p^a ∣ A i j) ∧ ∃ i j, ¬ p^(a+1) ∣ A i j

omit [Fintype J] in
theorem exact_layer {p : ℤ} (hp : p ≠ 0) (a : ℕ) (A : I → J → ℤ) :
    exactLevel p a (layer p a A) ↔ primitive p A := by
  simp [exactLevel, primitive, layer, pow_succ,
    mul_dvd_mul_iff_left (pow_ne_zero a hp)]

theorem sharp {p : ℤ} (hp : p ≠ 0) (a b : ℕ) (A : I → J → ℤ) (B : J → K → ℤ) :
    exactLevel p (a+b) (join (layer p a A) (layer p b B)) ↔
      primitive p (join A B) := by
  rw [layers, exact_layer hp]

theorem correction {p : ℤ} (hp : p ≠ 0) (a b d : ℕ) (A : I → J → ℤ)
    (B : J → K → ℤ) (C : I → K → ℤ) (h : join A B = layer p d C)
    (hc : primitive p C) :
    exactLevel p (a+b+d) (join (layer p a A) (layer p b B)) := by
  rw [layers, h]
  have e : layer p (a+b) (layer p d C) = layer p (a+b+d) C := by
    funext i k
    simp [layer, pow_add, mul_assoc]
  rw [e, exact_layer hp]
  exact hc

/-- Full-support primitive vectors can lose arbitrarily many levels. -/
theorem cancellation (p : ℤ) (n : ℕ) :
    join (fun (_ : Unit) (_ : Bool) => (1 : ℤ))
      (fun j (_ : Unit) => if j then p^n-1 else 1) () () = p^n := by
  simp [join]

theorem scalar_law (x y : ℝ) (a b d : ℕ) :
    (x+y) + ((a+b+d : ℕ) : ℝ) = (x+a) + (y+b) + d := by
  push_cast
  ring

open ATG.Ternary

def twice (w : ℕ × ℕ × ℕ) := (2*w.1,2*w.2.1,2*w.2.2)

def doubleStep (w : ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ :=
  let (x,y,z) := w
  (x + min x (z-2), y + min y (x-2), z + min z (y-2))

theorem aligned (w : ℕ × ℕ × ℕ) (n : ℕ) :
    doubleStep^[n] (twice w) = twice (step^[n] w) := by
  have aux (v : ℕ × ℕ × ℕ) : doubleStep (twice v) = twice (step v) := by
    obtain ⟨x,y,z⟩ := v
    simp only [twice, doubleStep, step, Prod.mk.injEq]
    omega
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, aux]

theorem distinct_outputs :
    2 * signal 1 2 30 ≠ 2 * signal 2 15 14 := by
  intro h
  have bad := recover 1 2 2 15 30 14 (by decide) (by decide) (by linarith)
  omega

/-- The shifted minimum returns after three levels, up to cyclic relabelling. -/
theorem three_steps (m : ℕ) (hm : 1 ≤ m) :
    turn (step (step (step (m,m,m+2)))) = (8*m-4,8*m-4,8*m-4+2) := by
  have a : step (m,m,m+2) = (2*m,2*m-1,2*m+1) := by
    simp only [step, Prod.mk.injEq]
    omega
  have b : step (2*m,2*m-1,2*m+1) = (4*m,4*m-2,4*m-1) := by
    simp only [step, Prod.mk.injEq]
    omega
  rw [a,b]
  simp only [step, turn, Prod.mk.injEq]
  omega

theorem cycle_identity (m : ℝ) :
    (8*m-4) - 4/7 = 8*(m-4/7) := by ring

#print axioms three_steps
#print axioms aligned
#print axioms distinct_outputs
#print axioms contraction
#print axioms correction
#print axioms sharp
#print axioms cancellation
end ATG.Port
