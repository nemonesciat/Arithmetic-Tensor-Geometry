import ATG.OrderWidth

/-! Arithmetic width. Equal inventories imply equal counts at every threshold.
A selected active set A leaves its complement to pay the residual charge. -/
namespace ATG.InventoryExchange
open Finset
variable {I : Type} [Fintype I] [DecidableEq I]

theorem thresholdFall (z x : I → ℕ) (s : Equiv.Perm I) (perm : ∀ i, x i = z (s i))
    (A : Finset I) (K : ℕ) (upper : ∀ i ∈ A, z i ≤ K)
    (high : ∃ i ∈ A, K < x i) : ∃ i ∉ A, x i ≤ K ∧ K < z i := by
  classical
  obtain ⟨j,hj,gj⟩ := high
  by_contra miss
  let f := fun i => if K < z i then 1 else (0 : ℕ)
  have le : ∀ i, f i ≤ f (s i) := by
    intro i
    by_cases h : K < z i
    · have out : i ∉ A := fun ha => Nat.not_le_of_lt h (upper i ha)
      have g : K < x i := Nat.lt_of_not_ge (fun e => miss ⟨i,out,e,h⟩)
      rw [perm] at g
      simp [f,h,g]
    · simp [f,h]
  have e := SimultaneousWidth.fixedColumn f f s rfl le j
  rw [perm] at gj
  simp [f,gj,not_lt.mpr (upper j hj)] at e

theorem compensation (A : Finset I) (z x : I → ℕ) (k : ℕ)
    (balance : ∑ i, z i = ∑ i, x i)
    (bill : (∑ i ∈ A, z i) + 1 = (∑ i ∈ A, x i) + k)
    (step : ∀ i ∉ A, x i ≤ z i + 1) :
    k ≤ #(Aᶜ) + 1 := by
  have le := sum_le_sum (s := Aᶜ) (fun i h => step i (mem_compl.mp h))
  rw [sum_add_distrib] at le
  have a := sum_add_sum_compl A z
  have b := sum_add_sum_compl A x
  simp at le
  omega

theorem extra (A : Finset I) (z x : I → ℕ) (k K : ℕ)
    (s : Equiv.Perm I) (perm : ∀ i, x i = z (s i))
    (upper : ∀ i ∈ A, z i ≤ K) (high : ∃ i ∈ A, K < x i)
    (bill : (∑ i ∈ A, z i) + 1 = (∑ i ∈ A, x i) + k)
    (step : ∀ i ∉ A, x i ≤ z i + 1) :
    k + 1 ≤ #(Aᶜ) := by
  obtain ⟨j,out,lo,hi⟩ := thresholdFall z x s perm A K upper high
  have hj : j ∈ Aᶜ := mem_compl.mpr out
  have le := sum_le_sum (s := (Aᶜ).erase j) (fun i h =>
    step i (mem_compl.mp (mem_erase.mp h).2))
  rw [sum_add_distrib] at le
  simp [card_erase_of_mem hj] at le
  have a := sum_add_sum_compl A z
  have b := sum_add_sum_compl A x
  rw [← add_sum_erase _ z hj] at a
  rw [← add_sum_erase _ x hj] at b
  have balance : ∑ i, x i = ∑ i, z i := by
    simp_rw [perm]
    exact Equiv.sum_comp s z
  have pos := card_pos.mpr (show (Aᶜ : Finset I).Nonempty from ⟨j,hj⟩)
  omega

theorem twoBlocks (k m a b t : ℕ) (ak : m ≤ a) (bk : m ≤ b)
    (base : k ≤ t+1)
    (sharp : a = m ∨ b = m → k+1 ≤ t) :
    2*m+k+1 ≤ a+b+t := by
  by_cases h : a = m ∨ b = m
  · have := sharp h
    omega
  · omega

theorem crossing (bot top x y k D : ℕ)
    (lo : 1 ≤ k) (hi : k < D) (small : bot ≤ y+1) (large : x ≤ top+1)
    (jump : x = y + D) (span : x ≤ D) : bot ≤ k ∧ k ≤ top := by omega

/-- A rectangular witness written at the two extreme levels. U is the
upward closure of H. L and H are the low and high sets. -/
def label (D : ℕ) (L H U : Bool) :=
  if L then 0 else if H then D else if U then D-1 else 1

theorem comparable (D : ℕ) (hd : 2 ≤ D) (l h u l' h' u' : Bool)
    (lower : h = true → u = true) (upper : l' = true → u' = false)
    (closed : u = true → u' = true) :
    label D l h u ≤ label D l' h' u' + 1 := by
  unfold label
  split_ifs <;> simp_all <;> omega

omit [DecidableEq I] in
theorem posetCharge (b t : I → ℕ) (A : Finset I) (D : ℕ)
    (bal : ∑ i, b i = ∑ i, t i)
    (down : ∀ i, b i ≤ t i + 1)
    (cost : ∀ i ∈ A, D-1 ≤ t i + 1 - b i) :
    #A * (D-1) ≤ Fintype.card I := by
  let q := fun i => t i + 1 - b i
  have eq : ∑ i, q i + ∑ i, b i = ∑ i, (t i + 1) := by
    rw [← sum_add_distrib]
    exact sum_congr rfl (fun i _ => Nat.sub_add_cancel (down i))
  rw [sum_add_distrib] at eq
  simp at eq
  have le := sum_le_sum (s := A) (f := fun _ => D-1) (g := q) cost
  have le2 := sum_le_sum_of_subset (subset_univ A) (f := q)
  have mul : ∀ n : ℕ, n • (D-1) = n*(D-1) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [succ_nsmul, ih, Nat.succ_mul]
  rw [sum_const,mul] at le
  omega

/-- Counting point and line centres if an uncovered point and line
remain after selecting the centres. -/
theorem mixed (m k p l a b : ℕ) (hm : k+1 ≤ m)
    (pencil : k+a ≤ l) (onLine : k+b ≤ p)
    (residual : m-k-1 ≤ a+b) : m+k-1 ≤ l+p := by omega

/- A tight subfamily lying in one interval suffices. Clip all rows with
the same map to retain both the common inventory and every exact price. -/
omit [Fintype I] [DecidableEq I] in
theorem clipWitness {X : Type} (w : X → I → ℕ) (d : X → X → ℕ) (L B : ℕ)
    (same : ∀ x y, ∃ σ : Equiv.Perm I, ∀ i, w x i = w y (σ i))
    (bound : ∀ x y i, w x i ≤ w y i + d x y)
    (hit : ∀ x y, x ≠ y → ∃ i, L ≤ w y i ∧ w x i ≤ L + B ∧ w x i = w y i + d x y) :
    ∃ v : X → I → ℕ, (∀ x i, v x i ≤ B) ∧
      (∀ x y, ∃ σ : Equiv.Perm I, ∀ i, v x i = v y (σ i)) ∧
      (∀ x y i, v x i ≤ v y i + d x y) ∧
      (∀ x y, x ≠ y → ∃ i, v x i = v y i + d x y) := by
  refine ⟨fun x i => min B (w x i - L), ?_, ?_, ?_, ?_⟩
  · exact fun _ _ => min_le_left _ _
  · intro x y
    obtain ⟨σ,hσ⟩ := same x y
    exact ⟨σ, fun i => by dsimp only; rw [hσ i]⟩
  · intro x y i
    dsimp only
    have := bound x y i
    omega
  · intro x y h
    obtain ⟨i,lo,hi,e⟩ := hit x y h
    exact ⟨i, by dsimp only; omega⟩

#print axioms clipWitness
#print axioms comparable
#print axioms posetCharge
#print axioms mixed
#print axioms compensation
#print axioms extra
#print axioms twoBlocks
#print axioms crossing
end ATG.InventoryExchange
