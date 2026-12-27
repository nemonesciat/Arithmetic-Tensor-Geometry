import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Basic

namespace ATG.Maintenance

variable {A : Type} [AddCommGroup A]

theorem path_bound (cost : A → ℕ) (zero : cost 0 = 0)
    (tri : ∀ a b, cost (a + b) ≤ cost a + cost b) (xs : List A) :
    cost xs.sum ≤ (xs.map cost).sum := by
  induction xs with
  | nil => simpa using le_of_eq zero
  | cons x xs ih =>
    simp only [List.sum_cons, List.map_cons]
    exact (tri _ _).trans (Nat.add_le_add_left ih _)

/-- Return to the initial representative on the final request. -/
theorem reset_bound (cost : A → ℕ) (zero : cost 0 = 0)
    (tri : ∀ a b, cost (a + b) ≤ cost a + cost b)
    (symm : ∀ a, cost (-a) = cost a) (xs : List A) (opt : ℕ)
    (lb : (xs.map cost).sum ≤ opt) :
    (xs.map cost).sum + cost (-xs.sum) ≤ 2 * opt := by
  rw [symm]
  have := path_bound cost zero tri xs
  omega

/-- On a periodic sequence of slices, equal adjacent differences fix
the entire difference once one coordinate is known. -/
theorem ring_kernel (x y : ℕ → Bool)
    (eq : ∀ i, xor (x i) (x (i+1)) = xor (y i) (y (i+1))) (n : ℕ) :
    xor (x n) (y n) = xor (x 0) (y 0) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    refine Eq.trans ?_ ih
    have h := eq n
    revert h
    cases x n <;> cases x (n+1) <;> cases y n <;> cases y (n+1) <;> decide

/-- A suffix of m single-site moves on 2m sites. A complemented
move toggles the sheet and adds 2m-2 writes. -/
def suffix (m : ℕ) (moves : List Bool) : ℕ :=
  (moves.map (fun b => if b then 2*m-1 else 1)).sum

theorem suffix_price (m : ℕ) (hm : 1 ≤ m) (moves : List Bool) :
    suffix m moves = moves.length + (2*m-2) * moves.count true := by
  induction moves with
  | nil => simp [suffix]
  | cons b xs ih =>
    cases b <;> simp [suffix, Nat.mul_add] at * <;> omega

theorem wrong_sheet (m : ℕ) (hm : 1 ≤ m) (moves : List Bool)
    (len : moves.length = m) (flip : moves.foldl xor false = true) :
    4*m-2 ≤ m + suffix m moves := by
  have aux : ∀ l : List Bool, l.count true = 0 → l.foldl xor false = false := by
    intro l
    induction l with
    | nil => simp
    | cons b xs ih => cases b <;> simp; exact ih
  have pos : 1 ≤ moves.count true := by
    by_contra h
    have e := aux moves (by omega)
    simp [e] at flip
  have le := Nat.mul_le_mul_left (2*m-2) pos
  rw [suffix_price m hm, len]
  omega

/-- At a given budget, advice succeeds iff the prefix predictions
can cover every continuation within the indicated radius. -/
theorem advice_iff {P X I : Type} (price : P → X → ℕ) (dist : X → X → ℕ)
    (base penalty radius : ℕ) (pos : 0 < penalty)
    (decode : P → X)
    (lower : ∀ p x, base + penalty * dist (decode p) x ≤ price p x)
    (realize : ∀ a, ∃ p, ∀ x, price p x ≤ base + penalty * dist a x) :
    (∃ plans : I → P, ∀ x, ∃ i, price (plans i) x ≤ base + penalty * radius) ↔
    (∃ centers : I → X, ∀ x, ∃ i, dist (centers i) x ≤ radius) := by
  constructor
  · rintro ⟨plans, ok⟩
    refine ⟨fun i => decode (plans i), fun x => ?_⟩
    obtain ⟨i, hi⟩ := ok x
    exact ⟨i, Nat.le_of_mul_le_mul_left
      (Nat.le_of_add_le_add_left ((lower (plans i) x).trans hi)) pos⟩
  · rintro ⟨centers, ok⟩
    let plans := fun i => Classical.choose (realize (centers i))
    refine ⟨plans, fun x => ?_⟩
    obtain ⟨i, hi⟩ := ok x
    exact ⟨i, (Classical.choose_spec (realize (centers i)) x).trans
      (Nat.add_le_add_left (Nat.mul_le_mul_left penalty hi) _)⟩

end ATG.Maintenance
