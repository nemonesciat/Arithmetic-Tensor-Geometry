import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators

/-! Paper XCV. Natural numbers encode valuations, not tensor entries. -/
namespace ATG.HallRepair
open Finset

variable {I P : Type} [Fintype I] [DecidableEq I]

def Fits (a b : I → P → ℕ) (h e : P → ℕ) :=
  ∃ s : Equiv.Perm I, ∀ i p, a i p + h p ≤ b (s i) p + e p

theorem hall (a b : I → P → ℕ) (h e : P → ℕ)
    [DecidablePred fun z : I × I => ∀ p, a z.1 p + h p ≤ b z.2 p + e p] :
    Fits a b h e ↔ ∀ S : Finset I, #S ≤ #(S.biUnion fun i =>
      univ.filter (fun j => (fun z : I × I => ∀ p, a z.1 p + h p ≤ b z.2 p + e p) (i,j))) := by
  rw [Finset.all_card_le_biUnion_card_iff_existsInjective']
  constructor
  · rintro ⟨s,hs⟩
    exact ⟨s,s.injective,fun i => mem_filter.mpr ⟨mem_univ _,hs i⟩⟩
  · rintro ⟨f,hf,g⟩
    exact ⟨Equiv.ofBijective f (Finite.injective_iff_bijective.mp hf),
      fun i => (mem_filter.mp (g i)).2⟩

variable [DecidableEq P] [Fintype P]

/-- A clause is indexed by its forbidden corner. -/
def src (o : P) (t : I → P → ℕ) (base : I → ℕ) (i : I × P) (p : P) :=
  base i.1 + if i.2 = o then t i.1 p else 0

def dst (t : I → P → ℕ) (base : I → ℕ) (h : P → ℕ) (j : I × P) (p : P) :=
  base j.1 + h p + if j.2 = p then 0 else t j.1 p

def blockSwap (o : P) (w : I → P) : Equiv.Perm (I × P) where
  toFun i := (i.1,Equiv.swap o (w i.1) i.2)
  invFun i := (i.1,Equiv.swap o (w i.1) i.2)
  left_inv := by intro i; simp
  right_inv := by intro i; simp

omit [Fintype I] [DecidableEq I] [Fintype P] in
lemma withinBlock (o : P) (t : I → P → ℕ) (base : I → ℕ) (h e : P → ℕ)
    (w : I → P) (i : I × P) (p : P) (hw : w i.1 = p → t i.1 p ≤ e p) :
    src o t base i p + h p ≤ dst t base h (blockSwap o w i) p + e p := by
  rcases i with ⟨i,j⟩
  simp only [src,dst,blockSwap,Equiv.coe_fn_mk] at *
  by_cases q : j = o
  · subst j
    simp only [if_true,Equiv.swap_apply_left]
    split
    · rename_i q; have := hw q; omega
    · omega
  · rw [if_neg q]
    omega

omit [DecidableEq I] in
lemma preserve (s : Equiv.Perm I) (b : I → ℕ) (le : ∀ i, b i ≤ b (s i)) :
    ∀ i, b i = b (s i) := by
  intro i
  by_contra ne
  have lt := sum_lt_sum (s := univ) (fun i _ => le i)
    ⟨i,mem_univ _,lt_of_le_of_ne (le i) ne⟩
  exact lt.ne (Equiv.sum_comp s b).symm

theorem clauses (o : P) (t : I → P → ℕ) (base : I → ℕ) (h e : P → ℕ)
    (sep : ∀ i j, i ≠ j → base j ≤ base i → ∀ p, base j + t j p + e p < base i) :
    Fits (src o t base) (dst t base h) h e ↔ ∀ i, ∃ p, t i p ≤ e p := by
  constructor
  · rintro ⟨s,hs⟩
    have lo (i : I × P) : base i.1 ≤ base (s i).1 := by
      by_contra! bad
      have neq : i.1 ≠ (s i).1 := fun q => bad.ne (congrArg base q.symm)
      have z := sep _ _ neq bad.le o
      have w := hs i o
      unfold src dst at w
      split_ifs at w <;> omega
    have eq (i : I × P) : i.1 = (s i).1 := by
      have g := preserve s (fun x => base x.1) lo i
      by_contra ne
      have z := sep _ _ ne (le_of_eq g.symm) o
      omega
    intro i
    refine ⟨(s (i,o)).2,?_⟩
    have z := hs (i,o) (s (i,o)).2
    simp only [src,dst,← eq (i,o),if_true] at z
    omega
  · intro f
    choose w hw using f
    exact ⟨blockSwap o w,fun i p => withinBlock o t base h e w i p
      (fun q => q ▸ hw i.1)⟩


/- A single prime always admits its own matching at the indicated height. -/
omit [Fintype I] [DecidableEq I] [Fintype P] in
theorem solo [Nontrivial P] (o p : P) (t : I → P → ℕ) (base : I → ℕ) (h : P → ℕ) :
    ∃ s : Equiv.Perm (I × P), ∀ i, src o t base i p + h p ≤ dst t base h (s i) p := by
  obtain ⟨q,ne⟩ := exists_ne p
  exact ⟨blockSwap o (fun _ => q), fun i => by
    simpa using withinBlock o t base h (fun _ => 0) (fun _ => q) i p (fun e => (ne e).elim)⟩

omit [Fintype I] [DecidableEq I] [Fintype P] in
theorem ceiling (o p : P) (t : I → P → ℕ) (base : I → ℕ) (h : P → ℕ)
    (a : I) (first : ∀ j, base a ≤ base j)
    (s : Equiv.Perm (I × P)) (k : ℕ)
    (hk : ∀ i, src o t base i p + k ≤ dst t base h (s i) p) : k ≤ h p := by
  obtain ⟨i,eq⟩ := s.surjective (a,p)
  specialize hk i
  simp only [eq,src,dst,if_true] at hk
  have := first i.1
  omega

/-- For a predicate on the box, take one block per maximal rejected point.
    Only the predicate's behaviour below h is used. -/
theorem realize (o : P) (h : P → ℕ) (U : (P → ℕ) → Prop)
    (up : ∀ x y, x ≤ y → y ≤ h → U x → U y)
    (f : I → P → ℕ) (bad : ∀ i, f i ≤ h ∧ ¬ U (f i))
    (allBad : ∀ x, x ≤ h → ¬ U x → ∃ i, x ≤ f i)
    (base : I → ℕ) (gap : ∀ i j, i ≠ j → base j ≤ base i →
      ∀ p, base j + h p + 1 + h p < base i)
    (e : P → ℕ) (he : e ≤ h) :
    Fits (src o (fun i p => f i p + 1) base)
      (dst (fun i p => f i p + 1) base h) h e ↔ U e := by
  rw [clauses]
  · constructor
    · intro w
      by_contra hn
      obtain ⟨i,hi⟩ := allBad e he hn
      obtain ⟨p,hp⟩ := w i
      exact Nat.not_lt_of_ge (hi p) hp
    · intro u i
      by_contra n
      apply (bad i).2
      apply up e (f i) _ (bad i).1 u
      intro p
      exact Nat.le_of_not_lt (fun lt => n ⟨p,lt⟩)
  · intro i j ne le p
    exact lt_of_le_of_lt (Nat.add_le_add (Nat.add_le_add_left (Nat.succ_le_succ ((bad j).1 p)) _) (he p)) (by simpa only [Nat.succ_eq_add_one,Nat.add_assoc] using gap i j ne le p)

/- A uniform stride enforces separation simultaneously at every prime. -/
omit [Fintype P] [DecidableEq P] [Fintype I] [DecidableEq I] in
theorem strides (h : P → ℕ) (m : ℕ) (bound : ∀ p, h p ≤ m)
    (code : I → ℕ) (inj : Function.Injective code)
    (i j : I) (ne : i ≠ j)
    (le : code j * (2*m+2) ≤ code i * (2*m+2)) (p : P) :
    code j * (2*m+2) + h p + 1 + h p < code i * (2*m+2) := by
  have hn := inj.ne ne
  have a := (Nat.mul_le_mul_right_iff (show 0 < 2*m+2 by omega)).mp le
  have b := Nat.mul_le_mul_right (2*m+2) (show code j + 1 ≤ code i by omega)
  rw [Nat.add_mul,one_mul] at b
  have z := bound p
  omega

#print axioms strides
#print axioms hall
#print axioms clauses
#print axioms solo
#print axioms ceiling
#print axioms realize
