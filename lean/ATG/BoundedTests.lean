import Std

namespace ATG.BoundedTests
/-- A successful nonzero test forces a read on its support.
An execution is described by its answer and the queried coordinates. -/
theorem must_hit {X I A : Type} (answer : X → A) (reads : X → List I)
    (same : X → X → I → Prop)
    (trace : ∀ x y, (∀ i ∈ reads x, same x y i) → answer x = answer y)
    (x y : X) (diff : answer x ≠ answer y) :
    ¬ (∀ i ∈ reads x, same x y i) :=
  fun h => diff (trace x y h)

/-- Remove a marked occurrence by a direct traversal. -/
theorem discard {I : Type} [DecidableEq I] (i : I) (xs : List I) (h : i ∈ xs) :
    ∃ ys : List I, ys.length + 1 = xs.length ∧
      ∀ j ∈ xs, j ≠ i → j ∈ ys := by
  induction xs with
  | nil => cases h
  | cons x xs ih =>
    by_cases e : i = x
    · subst x
      refine ⟨xs, rfl, ?_⟩
      intro j hj ne
      exact (List.mem_cons.mp hj).resolve_left ne
    · obtain ⟨ys, len, mem⟩ := ih ((List.mem_cons.mp h).resolve_left e)
      refine ⟨x :: ys, by simp only [List.length_cons]; omega, ?_⟩
      intro j hj ne
      rcases List.mem_cons.mp hj with same | tail
      · exact List.mem_cons.mpr (Or.inl same)
      · exact List.mem_cons.mpr (Or.inr (mem j tail ne))

/-- For a single run, disjoint detected tests need distinct reads. -/
theorem packing {I : Type} [DecidableEq I] (reads : List I) (witness : List I)
    (unique : witness.Nodup) (covered : ∀ i ∈ witness, i ∈ reads) :
    witness.length ≤ reads.length := by
  induction witness generalizing reads with
  | nil => simp
  | cons i xs ih =>
    obtain ⟨a,b⟩ := List.nodup_cons.mp unique
    have hi := covered i (by simp)
    obtain ⟨ys,len,mem⟩ := discard i reads hi
    have t : ∀ j ∈ xs, j ∈ ys := by
      intro j hj
      have h : j ≠ i := by intro e; subst j; exact a hj
      exact mem j (covered j (by simp [hj])) h
    have u := ih ys b t
    simp only [List.length_cons]
    omega

/-- Aggregate the count on several runs with integer weights by repetition. -/
theorem aggregate (runs : List (Nat × Nat)) (N : Nat)
    (bound : ∀ p ∈ runs, N ≤ p.1 + p.2) :
    runs.length * N ≤ (runs.map Prod.fst).sum + (runs.map Prod.snd).sum := by
  induction runs with
  | nil => simp
  | cons e es ih =>
    have a := bound e (by simp)
    have b := ih (fun p hp => bound p (by simp [hp]))
    simp only [List.length_cons, Nat.succ_mul, List.map_cons, List.sum_cons]
    omega

/-- Shifts add by telescoping even when only a bounded word is allowed. -/
theorem telescope {X : Type} (f : X → Bool) (x y z : X) :
    ((f x ^^ f y) ^^ (f y ^^ f z)) = (f x ^^ f z) := by
  cases f x <;> cases f y <;> cases f z <;> decide

/-- Lower estimate for the probability of odd detection.
A = alphabet size, B = magnitude of the signed sum for one draw.
Prove A^(k+1) ≥ (A+2k) B^k without division. -/
theorem amplification (A B k : Nat) (gap : B + 2 ≤ A) :
    (A + 2*k) * B^k ≤ A^(k+1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h : (A + 2*(k+1)) * B ≤ (A + 2*k)*A := by
      calc
        _ = (A + 2*k)*B + 2*B := by rw [Nat.mul_add, Nat.mul_one, ← Nat.add_assoc, Nat.add_mul]
        _ ≤ (A + 2*k)*B + (A + 2*k)*2 := by
          rw [Nat.mul_comm 2 B]
          exact Nat.add_le_add_left (Nat.mul_le_mul_right _ (by omega)) _
        _ = (A + 2*k)*(B+2) := (Nat.mul_add _ _ _).symm
        _ ≤ _ := Nat.mul_le_mul_left _ gap
    rw [Nat.pow_succ B, Nat.mul_comm (B^k), ← Nat.mul_assoc]
    refine Nat.le_trans (Nat.mul_le_mul_right _ h) ?_
    rw [Nat.mul_assoc, Nat.mul_comm A (B^k), ← Nat.mul_assoc, Nat.pow_succ A (k+1)]
    exact Nat.mul_le_mul_right _ ih

/-- A modulus detects a nonzero integer sum precisely past its last
divisible power. The caller supplies the valuation certificate. -/
theorem first_detection (p t a : Nat) (h : p^a ∣ t)
    (stop : ¬p^(a+1) ∣ t) (j : Nat) : (¬p^j ∣ t) ↔ a < j := by
  constructor
  · intro bad
    by_cases e : j ≤ a
    · exact False.elim (bad (Nat.dvd_trans (Nat.pow_dvd_pow p e) h))
    · omega
  · intro e hj
    exact stop (Nat.dvd_trans (Nat.pow_dvd_pow p e) hj)

/-- Toggling a crossing edge exchanges success and failure in the
uniform ray construction. -/
theorem toggle (b t : Bool) : ((!b) ^^ t) = !(b ^^ t) := by
  cases b <;> cases t <;> decide

/-- Pair subsets by complement on the first k+1 vertices. When total
defect parity is odd exactly one of each pair fails. -/
theorem complements (left right : Bool) (odd : (left ^^ right) = true) :
    left.toNat + right.toNat = 1 := by
  cases left <;> cases right <;> simp_all

/-- Normalized over n equally weighted samples, at most 2e can omit
the extra edge. Combine with the total front successes. -/
theorem ray_bound (k n e front extra : Nat)
    (first : k * n ≤ front + k * e)
    (second : n ≤ extra + 2 * e) :
    k * (n-e) + (n-2*e) ≤ front + extra := by
  rw [Nat.mul_sub]
  omega

/-- Every nonadjacent pair of successful source tests needs separate
incident edges. Two counts above a common floor beat one. -/
theorem adjacency_gap (n e left right : Nat) (h : e < n)
    (a : n ≤ left + e) (b : n ≤ right + e) :
    n - e < left + right := by omega

end ATG.BoundedTests
