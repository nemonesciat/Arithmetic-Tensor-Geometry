import Std

/-! Exponent lists of diagonal matrices. All inequalities here concern
natural-number counts. No field or probability assumptions enter. -/
namespace ATG

/-- Entries with exponent at most k, including repeats. -/
def tally (k : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if x ≤ k then 1 else 0) + tally k xs

def Covers (xs ys : List Nat) (c : Nat) : Prop :=
  ∀ k, tally k xs ≤ c * tally k ys

def Exact (xs ys : List Nat) (c : Nat) : Prop :=
  Covers xs ys c ∧ ∀ d, Covers xs ys d → c ≤ d

theorem tally_append (k : Nat) (xs ys : List Nat) :
    tally k (xs ++ ys) = tally k xs + tally k ys := by
  induction xs with
  | nil => simp [tally]
  | cons x xs ih => simp [tally, ih, Nat.add_assoc]

def copies (ys : List Nat) : Nat → List Nat
  | 0 => []
  | c+1 => ys ++ copies ys c

theorem tally_copies (k c : Nat) (ys : List Nat) :
    tally k (copies ys c) = c * tally k ys := by
  induction c with
  | zero => simp [tally, copies]
  | succ c ih => simp [copies, tally_append, ih, Nat.succ_mul, Nat.add_comm]

/-- Pair each target exponent with a source exponent no larger.
Any unused source suffix is discarded. -/
def Fits : List Nat → List Nat → Prop
  | [], _ => True
  | _ :: _, [] => False
  | x :: xs, y :: ys => y ≤ x ∧ Fits xs ys

theorem fits_counts {xs ys : List Nat} (h : Fits xs ys) :
    ∀ k, tally k xs ≤ tally k ys := by
  induction xs generalizing ys with
  | nil => simp [tally]
  | cons x xs ih =>
    cases ys with
    | nil => simp [Fits] at h
    | cons y ys =>
      simp only [Fits] at h
      intro k
      have ht := ih h.2 k
      simp only [tally]
      have hy := h.1
      split <;> split <;> omega

theorem tally_zero_above {k : Nat} {ys : List Nat} (h : ∀ y ∈ ys, k < y) :
    tally k ys = 0 := by
  induction ys with
  | nil => rfl
  | cons y ys ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at h
    simp [tally, Nat.not_le_of_gt h.1, ih h.2]

/-- The sorted threshold criterion, valid even for empty lists.
Both lists are ordered by exponent. -/
theorem counts_fit {xs ys : List Nat} (ord : ys.Pairwise (· ≤ ·))
    (h : ∀ k, tally k xs ≤ tally k ys) (tx : xs.Pairwise (· ≤ ·)) : Fits xs ys := by
  induction xs generalizing ys with
  | nil => simp [Fits]
  | cons x xs ih =>
    simp only [List.pairwise_cons] at tx
    cases ys with
    | nil =>
      have hk := h x
      simp [tally] at hk
    | cons y ys =>
      simp only [List.pairwise_cons] at ord
      have hy : y ≤ x := by
        apply Classical.byContradiction
        intro hbad
        have hz : tally x ys = 0 :=
          tally_zero_above fun z hz => Nat.lt_of_lt_of_le (Nat.lt_of_not_le hbad) (ord.1 z hz)
        have hk := h x
        simp [tally, hbad, hz] at hk
      refine And.intro hy (ih ord.2 ?_ tx.2)
      intro k
      by_cases hx : x ≤ k
      · have hk := h k
        simpa [tally, hx, Nat.le_trans hy hx] using hk
      · rw [tally_zero_above (ys := xs) (k := k)
          (fun z hz => Nat.lt_of_lt_of_le (Nat.lt_of_not_le hx) (tx.1 z hz))]
        exact Nat.zero_le _

theorem perm_tally {xs ys : List Nat} (h : xs.Perm ys) (k : Nat) :
    tally k xs = tally k ys := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp [tally, ih]
  | swap x y zs => simp only [tally]; omega
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

def ordered (xs : List Nat) := xs.mergeSort Nat.ble

theorem ordered_pairwise (xs : List Nat) : (ordered xs).Pairwise (· ≤ ·) := by
  apply List.Pairwise.imp (R := fun x y : Nat => Nat.ble x y = true)
    (by intro x y; simp [Nat.ble_eq])
  apply List.sorted_mergeSort
  · intro a b c
    simp only [Nat.ble_eq]
    omega
  · intro a b
    simp only [Bool.or_eq_true, Nat.ble_eq]
    omega

theorem ordered_tally (xs : List Nat) (k : Nat) : tally k (ordered xs) = tally k xs :=
  perm_tally (List.mergeSort_perm xs Nat.ble) k

/-- The numerical criterion exactly characterizes sorted coordinate matching. -/
theorem matching_iff (xs ys : List Nat) (c : Nat) :
    Fits (ordered xs) (ordered (copies ys c)) ↔ Covers xs ys c := by
  constructor
  · intro h k
    simpa only [ordered_tally, tally_copies] using fits_counts h k
  · intro h
    apply counts_fit (ordered_pairwise _) _ (ordered_pairwise _)
    intro k
    simpa only [ordered_tally, tally_copies] using h k

/-- Sum the exponents for every pair, retaining multiplicities. -/
def tensor (xs : List Nat) : List Nat → List Nat
  | [] => []
  | j :: js => xs.map (j + ·) ++ tensor xs js

theorem tally_shift (k j : Nat) (xs : List Nat) :
    tally k (xs.map (j + ·)) = if j ≤ k then tally (k-j) xs else 0 := by
  induction xs with
  | nil => simp [tally]
  | cons x xs ih =>
    simp only [List.map_cons, tally, ih]
    split <;> split <;> (try split) <;> omega

/-- A common auxiliary diagonal cannot increase the required block count. -/
theorem common_factor {xs ys : List Nat} {c : Nat} (h : Covers xs ys c)
    (extra : List Nat) : Covers (tensor xs extra) (tensor ys extra) c := by
  intro k
  induction extra with
  | nil => simp [tensor, tally]
  | cons j js ih =>
    simp only [tensor, tally_append, tally_shift, Nat.mul_add]
    apply Nat.add_le_add _ ih
    split
    · exact h _
    · simp

def power (xs : List Nat) : Nat → List Nat
  | 0 => [0]
  | n+1 => tensor (power xs n) xs

def T := [0,1]
def Q := [0,2]

/-- Checking only the occupied target thresholds suffices. -/
theorem finite_check {xs ys : List Nat} {c : Nat}
    (h : ∀ k ∈ xs, tally k xs ≤ c * tally k ys) : Covers xs ys c := by
  intro k
  induction k with
  | zero =>
    by_cases hk : 0 ∈ xs
    · exact h 0 hk
    · rw [tally_zero_above (ys := xs) (k := 0) (by
        intro x hx
        have : x ≠ 0 := by intro he; exact hk (he ▸ hx)
        omega)]
      exact Nat.zero_le _
  | succ k ih =>
    by_cases hk : k+1 ∈ xs
    · exact h _ hk
    · have same (zs : List Nat) (hn : k+1 ∉ zs) : tally (k+1) zs = tally k zs := by
        induction zs with
        | nil => rfl
        | cons z zs hi =>
          simp only [List.mem_cons, not_or] at hn
          simp only [tally, hi hn.2]
          have := hn.1
          split <;> split <;> omega
      have mono (zs : List Nat) : tally k zs ≤ tally (k+1) zs := by
        induction zs with
        | nil => exact Nat.le_refl _
        | cons z zs hi =>
          simp only [tally]
          split <;> split <;> omega
      rw [same xs hk]
      exact Nat.le_trans ih (Nat.mul_le_mul_left c (mono ys))

theorem original_two : Exact (power T 2) (power Q 2) 3 := by
  constructor
  · apply finite_check
    simp [power, tensor, T, Q, tally]
  · intro d hd
    have h := hd 1
    simpa [power, tensor, T, Q, tally] using h

theorem assisted_two : Exact (tensor (power T 2) T) (tensor (power Q 2) T) 2 := by
  constructor
  · apply finite_check
    simp [power, tensor, T, Q, tally]
  · intro d hd
    have h := hd 1
    simp [power, tensor, T, Q, tally] at h
    omega

end ATG
