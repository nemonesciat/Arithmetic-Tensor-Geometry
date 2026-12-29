import ATG.SimultaneousWidth

/-! XCIX. The charged endpoint variation in each column is nonnegative. -/
namespace ATG.OrderWidth
open Finset
variable {I : Type} {N D : ℕ}

theorem charge [Fintype I] (w : Fin (N+1) → I → ℕ)
    (bal : ∑ i, w 0 i = ∑ i, w (Fin.last N) i)
    (le : ∀ i, w 0 i ≤ w (Fin.last N) i + 1) :
    ∑ i, (w (Fin.last N) i + 1 - w 0 i) = Fintype.card I := by
  have eq : ∑ i, (w (Fin.last N) i + 1 - w 0 i) + ∑ i, w 0 i =
      ∑ i, (w (Fin.last N) i + 1) := by
    rw [← sum_add_distrib]
    exact sum_congr rfl (fun i _ => Nat.sub_add_cancel (le i))
  rw [sum_add_distrib] at eq
  simp at eq
  omega

theorem ordered [Fintype I] (w : Fin (N+1) → I → ℕ)
    (hn : 2 ≤ N) (hd : 2 ≤ D)
    (bal : ∑ i, w 0 i = ∑ i, w (Fin.last N) i)
    (low : ∀ x y, x ≤ y → ∀ i, w x i ≤ w y i + 1)
    (cap : ∀ x y i, w y i ≤ w x i + D)
    (hit : ∀ x y, x < y → ∃ i, w x i + D = w y i) :
    N*(D-1)+3 ≤ Fintype.card I := by
  classical
  have jumps : ∀ t : Fin N, ∃ i, w t.castSucc i + D = w t.succ i :=
    fun t => hit _ _ (Fin.castSucc_lt_succ t)
  choose p hp using jumps
  have sep : ∀ t u, t < u → p t ≠ p u := by
    intro t u h e
    have a := hp t
    rw [e] at a
    have b := hp u
    have c := low t.succ u.castSucc (by change t.val+1 ≤ u.val; omega) (p u)
    have d := cap t.castSucc u.succ (p u)
    omega
  have inj : Function.Injective p := by
    intro t u e
    rcases lt_trichotomy t u with h|h|h
    · exact (sep t u h e).elim
    · exact h
    · exact (sep u t h e.symm).elim
  let g := fun i => w (Fin.last N) i + 1 - w 0 i
  have eq : ∑ i, g i = Fintype.card I := charge w bal
    (low 0 _ (Fin.zero_le _))
  let l : Fin N := ⟨0,by omega⟩
  let r : Fin N := ⟨N-1,by omega⟩
  have diff : l ≠ r := by intro eq; have h := congrArg Fin.val eq; change 0 = N-1 at h; omega
  let b := fun t => D-1 + (if t=l then 1 else 0) + (if t=r then 1 else 0)
  have costs : ∀ t, b t ≤ g (p t) := by
    intro t
    have a := hp t
    have c := low 0 t.castSucc (Fin.zero_le _) (p t)
    have d := low t.succ (Fin.last N) (Fin.le_last _) (p t)
    unfold b g
    by_cases hl : t=l
    · have h0 : t.castSucc = 0 := by subst t; rfl
      rw [h0] at a
      simp only [if_pos hl, if_neg (show t ≠ r from hl.symm ▸ diff)]
      omega
    · by_cases hr : t=r
      · have h1 : t.succ = Fin.last N := by subst t; apply Fin.ext; change N-1+1 = N; omega
        rw [h1] at a
        simp only [if_neg hl,if_pos hr]
        omega
      · simp only [if_neg hl,if_neg hr]
        omega
  have calcB : ∑ t, b t = N*(D-1)+2 := by
    unfold b
    rw [sum_add_distrib,sum_add_distrib,sum_const]
    have mul : ∀ n : ℕ, n • (D-1) = n * (D-1) := by
      intro n
      induction n with
      | zero => simp
      | succ n ih => rw [succ_nsmul,ih,Nat.succ_mul]
    simp [mul,Nat.add_assoc]
  let S := univ.image p
  have sumS : ∑ i ∈ S, g i = ∑ t, g (p t) := sum_image inj.injOn
  obtain ⟨k,hk⟩ := hit 0 (Fin.last N) (by change 0 < N; omega)
  have big : g k = D+1 := by unfold g; omega
  have strict : (∑ t, b t) < ∑ i, g i := by
    by_cases h : k ∈ S
    · obtain ⟨t,ht,he⟩ := mem_image.mp h
      have lt : b t < g (p t) := by
        rw [he,big]
        unfold b
        split_ifs <;> omega
      apply lt_of_lt_of_le _ (sum_le_sum_of_subset (subset_univ S) (f := g))
      rw [sumS]
      exact sum_lt_sum (fun t _ => costs t) ⟨t,ht,lt⟩
    · have le := sum_le_sum_of_subset (subset_univ (insert k S)) (f := g)
      rw [sum_insert h,sumS,big] at le
      have hsum := sum_le_sum (s := univ) (fun t _ => costs t)
      omega
  omega

/-- The histogram multiplicity at a level pays for all simultaneous crossings. -/
theorem level [Fintype I] [DecidableEq I] (f g : I → ℕ)
    (perm : Equiv.Perm I) (same : ∀ i, g i = f (perm i))
    (down : ∀ i, f i ≤ g i + 1) (k : ℕ)
    (p : Fin N → I) (inj : Function.Injective p)
    (cross : ∀ j, f (p j) ≤ k ∧ k ≤ g (p j)) :
    N ≤ #(univ.filter (fun i => f i = k)) := by
  let z := fun i => if f i = k then 1 else (0:ℕ)
  let a := fun i => if k < f i then 1 else (0:ℕ)
  let b := fun i => if k ≤ f i then 1 else (0:ℕ)
  let c := fun i => b (perm i) - a i
  have id1 : ∀ i, c i + a i = b (perm i) := by
    intro i
    apply Nat.sub_add_cancel
    have h := down i
    rw [same] at h
    unfold a b
    split_ifs <;> omega
  have id2 : ∀ i, b i = z i + a i := by
    intro i
    unfold b z a
    split_ifs <;> omega
  have val : ∑ i, c i = ∑ i, z i := by
    have eq : ∑ i, (c i + a i) = ∑ i, b i := by
      simp_rw [id1]
      exact Equiv.sum_comp perm b
    rw [sum_add_distrib] at eq
    simp_rw [id2] at eq
    rw [sum_add_distrib] at eq
    omega
  have paid : ∀ j, c (p j) = 1 := by
    intro j
    obtain ⟨h1,h2⟩ := cross j
    rw [same] at h2
    unfold c b a
    split_ifs <;> omega
  have le := sum_le_sum_of_subset (subset_univ (univ.image p)) (f := c)
  rw [sum_image inj.injOn,val] at le
  simp_rw [paid] at le
  simpa [z, ← sum_filter] using le

/-- Tail at threshold k after subtracting a fixed set of columns.
The subsequent manuscript step uses the sorted residual lists. -/
theorem residual (s t a b : ℕ) (ht : b ≤ t) :
    s - a ≤ t - b ↔ s + b ≤ t + a := by omega

/-- The two cut directions used in the offset construction. -/
def cutVal (n u D i t : ℕ) :=
  if i ≤ u then
    if t < i then 1 else if t = i then 0 else if t ≤ n-i then D else D-1
  else if t ≤ i then (if t ≥ n-i then 1 else 2) else if t = i+1 then D+1 else D

theorem short (n u i x y : ℕ) (hd : 2 ≤ D) (h : x < y) :
    cutVal n u D i x ≤ cutVal n u D i y + 1 ∧
    cutVal n u D i y ≤ cutVal n u D i x + D := by
  unfold cutVal
  split_ifs <;> omega

theorem exactJump (n u x y : ℕ) (hu : 2*u ≤ n-1) (hu' : n-1 ≤ 2*u+1)
    (hx : 1 ≤ x) (h : x < y) (hy : y ≤ n) :
    ∃ i, 1 ≤ i ∧ i < n ∧ cutVal n u D i y = cutVal n u D i x + D := by
  by_cases e : x ≤ u ∧ y ≤ n-x
  · refine ⟨x,hx,by omega,?_⟩
    unfold cutVal
    split_ifs <;> omega
  · refine ⟨y-1,by omega,by omega,?_⟩
    unfold cutVal
    split_ifs <;> omega

#print axioms short
#print axioms exactJump
#print axioms residual
#print axioms level
#print axioms ordered
end ATG.OrderWidth
