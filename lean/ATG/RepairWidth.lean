import ATG.HallRepair
import Mathlib.Tactic.Linarith

/-! XCVI. Width is measured in frame terms. A repair opens a set of matrix cells. -/
namespace ATG.RepairWidth
open Finset
variable {I P : Type} [Fintype I] [DecidableEq I] [Fintype P] [DecidableEq P]

def Hit (G : I → Finset I) := ∃ s : Equiv.Perm I, ∀ i, s i ∈ G i

lemma hall (G : I → Finset I) :
    Hit G ↔ ∀ S : Finset I, #S ≤ #(S.biUnion G) := by
  rw [Finset.all_card_le_biUnion_card_iff_existsInjective']
  constructor
  · rintro ⟨s, hs⟩
    exact ⟨s,s.injective,hs⟩
  · rintro ⟨f,h,g⟩
    exact ⟨Equiv.ofBijective f (Finite.injective_iff_bijective.mp h),g⟩

lemma rectangle {G : I → Finset I} (no : ¬ Hit G) :
    ∃ S T : Finset I, #S + #T = Fintype.card I + 1 ∧ ∀ i ∈ S, ∀ j ∈ T, j ∉ G i := by
  rw [hall] at no
  push_neg at no
  obtain ⟨S,h⟩ := no
  have w : Fintype.card I + 1 - #S ≤ #(S.biUnion G)ᶜ := by
    rw [Finset.card_compl]
    omega
  obtain ⟨T,t,ht⟩ := Finset.exists_subset_card_eq w
  have := card_le_univ S
  exact ⟨S,T,by omega,fun i hi j hj he =>
    (mem_compl.mp (t hj)) (mem_biUnion.mpr ⟨i,hi,he⟩)⟩

lemma cross {S T : Finset I} (size : #S + #T = Fintype.card I + 1)
    (s : Equiv.Perm I) : ∃ i ∈ S, s i ∈ T := by
  by_contra! bad
  have incl : S.image s ⊆ Tᶜ := by
    intro j hj
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hj
    exact mem_compl.mpr (bad i hi)
  have := card_le_card incl
  rw [card_image_of_injective _ s.injective,card_compl] at this
  have := card_le_univ T
  omega

/- Every pair of repairs has an infeasible intersection graph contained in G. -/
omit [DecidableEq P] in
theorem capacity {G : I → Finset I} (no : ¬Hit G) (D : P → I → Finset I)
    (ok : ∀ p, Hit (D p))
    (disjoint : ∀ p q i j, j ∈ D p i → j ∈ D q i → j ∉ G i → p = q) :
    4 * Fintype.card P ≤ (Fintype.card I + 1)^2 := by
  obtain ⟨S,T,size,empty⟩ := rectangle no
  choose s hs using ok
  choose i hi hj using fun p => cross size (s p)
  let f : P → (↥S × ↥T) := fun p => (⟨i p,hi p⟩,⟨s p (i p),hj p⟩)
  have inj : Function.Injective f := by
    intro p q eq
    have a : i p = i q := congrArg (fun z : ↥S × ↥T => z.1.val) eq
    have b : s p (i p) = s q (i q) := congrArg (fun z : ↥S × ↥T => z.2.val) eq
    exact disjoint p q _ _ (hs p (i p)) (by rw [b,a];exact hs q (i q))
      (empty _ (hi p) _ (hj p))
  have bound := Fintype.card_le_of_injective f inj
  rw [Fintype.card_prod,Fintype.card_coe,Fintype.card_coe] at bound
  rw [← size]
  exact (Nat.mul_le_mul_left 4 bound).trans (by rw [← mul_assoc]; exact four_mul_le_sq_add _ _)

#print axioms capacity

/- The lower bound applies directly to the valuation predicates of XCV. -/
theorem oneStep (a b : I → P → ℕ) (h : P → ℕ)
    (no : ¬ HallRepair.Fits a b h 0)
    (ok : ∀ p : P, HallRepair.Fits a b h (fun q => if q = p then 1 else 0)) :
    4 * Fintype.card P ≤ (Fintype.card I + 1)^2 := by
  classical
  let G (e : P → ℕ) (i : I) := univ.filter fun j => ∀ p, a i p + h p ≤ b j p + e p
  have iffG (e : P → ℕ) : Hit (G e) ↔ HallRepair.Fits a b h e := by
    simp only [Hit,HallRepair.Fits,G,mem_filter,mem_univ,true_and]
  apply capacity (G := G 0) (fun t => no ((iffG _).mp t))
    (fun p => G (fun q => if q = p then 1 else 0)) (fun p => (iffG _).mpr (ok p))
  intro p q i j hp hq hn
  by_contra ne
  apply hn
  refine mem_filter.mpr ⟨mem_univ _,fun l => ?_⟩
  by_cases e : l = p
  · simpa [e,ne] using (mem_filter.mp hq).2 l
  · simpa [e] using (mem_filter.mp hp).2 l

/- A rectangle with one common pivot has exactly one unavoidable crossing.
   Specify its position by swapping the requested row and column with the pivot. -/
omit [Fintype I] in
theorem route (S T : Finset I) (o : I) (hs : o ∈ S) (ht : o ∈ T)
    (only : ∀ i ∈ S, i ∈ T → i = o)
    (x : I) (hx : x ∈ S) (y : I) (hy : y ∈ T) :
    ∃ s : Equiv.Perm I, ∀ i ∈ S, s i ∈ T → i = x ∧ s i = y := by
  let f := Equiv.swap x o
  let g := Equiv.swap o y
  have fx : f x = o := Equiv.swap_apply_left _ _
  have go : g o = y := Equiv.swap_apply_left _ _
  refine ⟨f.trans g, ?_⟩
  intro i hi hj
  change g (f i) ∈ T at hj
  have h1 : f i ∈ S := by
    unfold f
    rw [Equiv.swap_apply_def]
    split_ifs <;> assumption
  have h2 : f i ∈ T := by
    by_cases e : f i = o
    · rwa [e]
    by_cases e' : f i = y
    · rwa [e']
    simpa [g,Equiv.swap_apply_of_ne_of_ne e e'] using hj
  have w := only (f i) h1 h2
  exact ⟨f.injective (w.trans fx.symm),by change g (f i) = y;rw [w,go]⟩

theorem rectangleTest (S T : Finset I) (size : #S + #T = Fintype.card I + 1)
    (o : I) (hs : o ∈ S) (ht : o ∈ T) (only : ∀ i ∈ S, i ∈ T → i = o)
    (G : I → Finset I) (outside : ∀ i j, j ∉ G i → i ∈ S ∧ j ∈ T) :
    Hit G ↔ ∃ i ∈ S, ∃ j ∈ T, j ∈ G i := by
  constructor
  · rintro ⟨s,h⟩
    obtain ⟨i,hi,hj⟩ := cross size s
    exact ⟨i,hi,_,hj,h i⟩
  · rintro ⟨x,hx,y,hy,edge⟩
    obtain ⟨s,hw⟩ := route S T o hs ht only x hx y hy
    refine ⟨s,fun i => ?_⟩
    by_contra n
    obtain ⟨u,v⟩ := outside i (s i) n
    obtain ⟨r,t⟩ := hw i u v
    exact n (by rw [t,r]; exact edge)

#print axioms oneStep
#print axioms rectangleTest

/- Each label belongs to one row, and may recur across that row. -/
def rowVal (row : P → I) (i : I) (p : P) : ℕ := if i = row p then 1 else 0
def colVal (T : Finset I) (row : P → I) (label : I → I → P) (j : I) (p : P) : ℕ :=
  if j ∈ T ∧ label (row p) j = p then 1 else 2

omit [Fintype I] [Fintype P] in
lemma cell (S T : Finset I) (row : P → I) (label : I → I → P)
    (inside : ∀ p, row p ∈ S)
    (owns : ∀ i ∈ S, ∀ j ∈ T, row (label i j) = i)
    (e : P → ℕ) (i j : I) :
    (∀ p, rowVal row i p + 1 ≤ colVal T row label j p + e p) ↔
      (i ∈ S → j ∈ T → 1 ≤ e (label i j)) := by
  constructor
  · intro g hi hj
    specialize g (label i j)
    simp [rowVal,colVal,owns i hi j hj,hj] at g
    omega
  · intro h p
    unfold rowVal colVal
    split
    · rename_i eq
      subst i
      split
      · rename_i w
        have z := h (inside p) w.1
        rw [w.2] at z
        omega
      · omega
    · split <;> omega

omit [Fintype P] in
theorem colored (S T : Finset I) (size : #S + #T = Fintype.card I + 1)
    (o : I) (hs : o ∈ S) (ht : o ∈ T) (only : ∀ i ∈ S, i ∈ T → i = o)
    (row : P → I) (label : I → I → P)
    (inside : ∀ p, row p ∈ S)
    (owns : ∀ i ∈ S, ∀ j ∈ T, row (label i j) = i)
    (onto : ∀ p, ∃ i ∈ S, ∃ j ∈ T, label i j = p)
    (e : P → ℕ) :
    HallRepair.Fits (rowVal row) (colVal T row label) (fun _ => 1) e ↔
    ∃ p, 1 ≤ e p := by
  constructor
  · rintro ⟨s,ok⟩
    obtain ⟨i,hi,hj⟩ := cross size s
    exact ⟨_,(cell S T row label inside owns e i (s i)).mp (ok i) hi hj⟩
  · rintro ⟨p,hp⟩
    obtain ⟨i,hi,j,hj,rfl⟩ := onto p
    obtain ⟨s,g⟩ := route S T o hs ht only i hi j hj
    refine ⟨s,fun x => (cell S T row label inside owns e x (s x)).mpr ?_⟩
    intro a b
    obtain ⟨x1,x2⟩ := g x a b
    rw [x2,x1]
    exact hp

omit [Fintype P] [Fintype I] [DecidableEq P] [DecidableEq I] in
lemma fourCycle (a b : I → P → ℤ) (p : P) (i j k l : I) :
    (a i p - b j p) + (a k p - b l p) =
    (a i p - b l p) + (a k p - b j p) := by omega

#print axioms colored
#print axioms fourCycle


/- Row and column potentials exist exactly when every oriented rectangle sums to zero. -/
omit [Fintype I] [DecidableEq I] in
theorem potentials (o : I) (m : I → I → ℤ) :
    (∀ i j k l, m i j + m k l = m i l + m k j) ↔
    ∃ a b : I → ℤ, ∀ i j, m i j = a i - b j := by
  constructor
  · intro h
    refine ⟨fun i => m i o, fun j => m o o - m o j, fun i j => ?_⟩
    have := h i j o o
    dsimp only
    omega
  · rintro ⟨a,b,h⟩ i j k l
    simp only [h]
    omega

/- Each coordinate of a minimal repair occurs as an actual tight difference. -/
omit [DecidableEq I] [Fintype I] [Fintype P] in
theorem tight {a b : I → P → ℕ} {h e : P → ℕ}
    (ok : HallRepair.Fits a b h e)
    (minimal : ∀ w, w ≤ e → HallRepair.Fits a b h w → e ≤ w)
    (p : P) (pos : 0 < e p) :
    ∃ i j, a i p + h p = b j p + e p := by
  obtain ⟨s,hs⟩ := ok
  by_contra! no
  let w := fun q => if q = p then e q - 1 else e q
  have le : w ≤ e := by intro q; dsimp [w];split <;> omega
  have good : HallRepair.Fits a b h w := by
    refine ⟨s,fun i q => ?_⟩
    by_cases eq : q = p
    · subst q
      have lt := lt_of_le_of_ne (hs i p) (no i (s i))
      simp only [w,if_true]
      omega
    · simpa [w,eq] using hs i q
  have bad : e p ≤ e p - 1 := by simpa [w] using minimal w le good p
  omega

#print axioms potentials
#print axioms tight
end ATG.RepairWidth
