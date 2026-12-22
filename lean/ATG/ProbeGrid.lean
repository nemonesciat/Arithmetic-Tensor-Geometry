import ATG.ProbeGame
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Abel

namespace ATG.ProbeGame
open Finset

variable {X Q : Type} [AddCommGroup X] {H : ℕ} (E : Q → X →+ ZMod (2^H))

theorem fixed (qs : List Q) (S : Finset X)
    (cover : ∀ x ∈ S, ∀ y ∈ S, (∀ q ∈ qs, ans E q x = ans E q y) →
      ∀ q, ans E q x = ans E q y) : Win E qs.length S := by
  induction qs generalizing S with
  | nil => rw [List.length_nil,Win]; exact fun x hx y hy => cover x hx y hy (by simp)
  | cons q qs ih =>
    rw [List.length_cons,Win]
    refine Or.inr ⟨q,fun r => ih _ ?_⟩
    intro x hx y hy e
    obtain ⟨h1,h2⟩ := mem_filter.mp hx
    obtain ⟨h3,h4⟩ := mem_filter.mp hy
    apply cover x h1 y h3
    intro z hz
    rcases List.mem_cons.mp hz with rfl|h
    · exact h2.trans h4.symm
    exact e z h

/-- On a binary-valued subfamily, a correct tree has at most 2^n profiles. -/
theorem binary {S : Finset X} {n : ℕ} (h : Win E n S)
    (sep : ∀ x ∈ S, ∀ y ∈ S, (∀ q, ans E q x = ans E q y) → x = y)
    (two : ∀ q, ∃ a b, ∀ x ∈ S, ans E q x = a ∨ ans E q x = b) : S.card ≤ 2^n := by
  classical
  induction n generalizing S with
  | zero =>
    rw [Win] at h
    rw [pow_zero,card_le_one]
    exact fun x hx y hy => sep x hx y hy (h x hx y hy)
  | succ n ih =>
    rw [Win] at h
    rcases h with f|⟨q,k⟩
    · have sm : S.card ≤ 1 := card_le_one.mpr fun x hx y hy => sep x hx y hy (f x hx y hy)
      exact sm.trans (by exact Nat.one_le_pow _ _ (by decide))
    obtain ⟨a,b,ab⟩ := two q
    have child (d : ℕ) : (cell E S q d).card ≤ 2^n := by
      apply ih (k d)
      · exact fun x hx y hy => sep x (mem_filter.mp hx).1 y (mem_filter.mp hy).1
      · intro r
        obtain ⟨i,j,t⟩ := two r
        exact ⟨i,j,fun x hx => t x (mem_filter.mp hx).1⟩
    have incl : S ⊆ cell E S q a ∪ cell E S q b := by
      intro x hx
      simp [cell,hx,ab x hx]
    refine (card_le_card incl).trans ((card_union_le _ _).trans ?_)
    rw [pow_succ]
    have := child a
    have := child b
    omega

abbrev R (h : ℕ) := ZMod (2^h)
abbrev Table (h : ℕ) := Fin 3 → Fin 3 → R h
abbrev Pt (h : ℕ) := R h × R h

def L {h} (x : Pt h) (a b c : R h) :=
  (x.1^2-x.1*x.2)*a + (x.2^2-x.1*x.2)*b + x.1*x.2*c

def eval {h} (q : Pt h × Pt h) : Table h →+ R h where
  toFun T := let r := fun i => L q.2 (T i 0) (T i 1) (T i 2)
             L q.1 (r 0) (r 1) (r 2)
  map_zero' := by simp [L]
  map_add' := by intro a b; simp [L,mul_add]; abel

def pt {h} (i : Fin 3) : Pt h := if i=0 then (1,0) else if i=1 then (0,1) else (1,1)

theorem sample {h} (T : Table h) (i j : Fin 3) :
    eval (pt i, pt j) T = T i j := by
  fin_cases i <;> fin_cases j <;> simp [eval,pt,L]

noncomputable def grid (h : ℕ) : List (Pt h × Pt h) :=
  (univ : Finset (Fin 3 × Fin 3)).toList.map fun i => (pt i.1,pt i.2)

theorem nine {h} (slot : ∀ (x : Pt h) (a b c u v w : R h),
    val a = val u → val b = val v → val c = val w →
    val (L x a b c) = val (L x u v w)) :
    Win (@eval h) 9 univ := by
  have size : (grid h).length = 9 := by simp [grid]
  rw [← size]
  apply fixed
  intro x _ y _ agree q
  have e (i j : Fin 3) : val (x i j) = val (y i j) := by
    have k := agree (pt i,pt j) (List.mem_map.mpr ⟨(i,j),by simp,rfl⟩)
    simpa only [ans,sample] using k
  have row (i : Fin 3) := slot q.2 _ _ _ _ _ _ (e i 0) (e i 1) (e i 2)
  exact slot q.1 _ _ _ _ _ _ (row 0) (row 1) (row 2)


def even4 (z : R 2) : Prop := z+z = 0
instance (z : R 2) : Decidable (even4 z) := inferInstanceAs (Decidable (z+z=0))
def bucket (z : R 2) := if z = 0 then 2 else if even4 z then 1 else 0

theorem bucket_val (z : R 2) : val z = bucket z := by
  have b := bound z
  have a : 1 ≤ val z ↔ even4 z := by
    rw [spec]
    exact (by decide : ∀ t : R 2, (1 ≤ (2:ℕ) ∧ (2:ℤ)^1 ∣ (t.val:ℤ)) ↔ even4 t) z
  have c : 2 ≤ val z ↔ z = 0 := by
    rw [spec]
    exact (by decide : ∀ t : R 2, (2 ≤ (2:ℕ) ∧ (2:ℤ)^2 ∣ (t.val:ℤ)) ↔ t = 0) z
  unfold bucket
  split_ifs with h e
  · exact le_antisymm b (c.mpr h)
  · have l := a.mpr e
    have u := mt c.mp h
    omega
  · have u := mt a.mp e
    omega

set_option maxHeartbeats 3000000 in
theorem vary : ∀ r a b z : R 2, bucket a = bucket b →
    (even4 r ∨ even4 z) → bucket (r*a+z) = bucket (r*b+z) := by decide

theorem slot2 (x : Pt 2) (a b c u v w : R 2)
    (p : val a = val u) (q : val b = val v) (r : val c = val w) :
    val (L x a b c) = val (L x u v w) := by
  simp only [bucket_val,L] at *
  let A := x.1^2-x.1*x.2
  let B := x.2^2-x.1*x.2
  let C := x.1*x.2
  have row : (even4 A ∧ even4 B) ∨ (even4 A ∧ even4 C) ∨ (even4 B ∧ even4 C) := by
    unfold A B C
    revert x
    decide
  have pair (i j z t : R 2) (hi : even4 i) (hj : even4 j) : even4 (i*z+j*t) := by
    unfold even4 at *
    rw [add_add_add_comm,← add_mul,← add_mul,hi,hj,zero_mul,zero_mul,add_zero]
  change bucket (A*a+B*b+C*c) = bucket (A*u+B*v+C*w)
  rw [add_assoc,vary A a u _ p (by
                                  rcases row with h|h|h
                                  · exact .inl h.1
                                  · exact .inl h.1
                                  · exact .inr (pair _ _ _ _ h.1 h.2))]
  rw [← add_assoc,add_comm (A*u),add_assoc]
  rw [vary B b v _ q (by
    rcases row with h|h|h
    · exact .inl h.2
    · exact .inr (pair _ _ _ _ h.1 h.2)
    · exact .inl h.1)]
  rw [← add_assoc,add_comm (B*v),add_comm _ (C*c),add_comm _ (C*w)]
  exact vary C c w _ r (by
    rcases row with h|h|h
    · exact .inr (pair _ _ _ _ h.1 h.2)
    · exact .inl h.2
    · exact .inl h.2)

set_option maxHeartbeats 1600000 in
theorem binary_nine {h n} (tree : Win (@eval h) n univ)
    (f : Bool → R h) (inj : Function.Injective (fun b => val (f b)))
    (closed : ∀ (T : Fin 3 → Fin 3 → Bool) (q : Pt h × Pt h),
      ∃ b, eval q (fun i j => f (T i j)) = f b) : 9 ≤ n := by
  let g := fun (T : Fin 3 → Fin 3 → Bool) i j => f (T i j)
  have gi : Function.Injective g := by
    intro x y e
    funext i j
    have hxy : f (x i j) = f (y i j) := congrFun (congrFun e i) j
    apply inj
    exact congrArg (@val h) hxy
  have w := weaken _ tree (subset_univ (univ.image g))
  have low : (univ.image g).card ≤ 2^n := by
    apply binary _ w
    · intro x hx y hy eq
      obtain ⟨x,_,rfl⟩ := mem_image.mp hx
      obtain ⟨y,_,rfl⟩ := mem_image.mp hy
      apply congrArg g
      funext i j
      apply inj
      have ez := eq (pt i,pt j)
      simp only [ans,sample] at ez
      exact ez
    · intro q
      refine ⟨val (f false),val (f true),?_⟩
      intro z hz
      obtain ⟨x,_,rfl⟩ := mem_image.mp hz
      obtain ⟨b,eb⟩ := closed x q
      change val (eval q (g x)) = _ ∨ _
      change eval q (g x) = _ at eb
      cases b
      · exact .inl (congrArg _ eb)
      · exact .inr (congrArg _ eb)
  rw [card_image_of_injective _ gi, card_univ] at low
  apply (Nat.pow_le_pow_iff_right (by decide : 1 < (2:ℕ))).mp
  simpa only [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] using low

theorem cap_two (n : ℕ) : Win (@eval 2) n univ → 9 ≤ n := by
  intro w
  let f : Bool → R 2 := fun b => if b then 2 else 0
  apply binary_nine w f
  · intro a b e
    simp only [bucket_val] at e
    exact (by decide : ∀ a b, bucket (f a) = bucket (f b) → a = b) a b e
  · intro T q
    have ev : ∀ z : R 2, even4 z → ∃ b, z = f b := by decide
    apply ev
    unfold even4
    rw [← map_add,show (fun i j => f (T i j)) + (fun i j => f (T i j)) = (0 : Table 2) by
      funext i j
      change f (T i j)+f (T i j) = 0
      cases T i j <;> decide, map_zero]

theorem two_exact : Win (@eval 2) 9 univ ∧ ∀ n, Win (@eval 2) n univ → 9 ≤ n :=
  ⟨nine slot2,cap_two⟩

#print axioms two_exact

theorem one_inj {x y : R 1} (e : val x = val y) : x = y := by
  have same : 1 ≤ val x ↔ 1 ≤ val y := by rw [e]
  rw [spec,spec] at same
  exact (by decide : ∀ u v : R 1, ((1 ≤ (1:ℕ) ∧ (2:ℤ)^1 ∣ (u.val:ℤ)) ↔
     (1 ≤ (1:ℕ) ∧ (2:ℤ)^1 ∣ (v.val:ℤ))) → u = v) x y same

theorem one_exact : Win (@eval 1) 9 univ ∧ ∀ n, Win (@eval 1) n univ → 9 ≤ n := by
  constructor
  · apply nine
    intro x a b c u v w p q r
    rw [one_inj p,one_inj q,one_inj r]
  · intro n tree
    let f : Bool → R 1 := fun b => if b then 1 else 0
    apply binary_nine tree f
    · intro a b h
      have e : f a = f b := one_inj h
      exact (by decide : ∀ i j, f i = f j → i = j) a b e
    · intro T q
      exact (by decide : ∀ z : R 1, ∃ i, z = f i) _

#print axioms one_exact

/-- Precise interface left to the arithmetic proof. A cover may discard
duplicates but must include a representative of every attainable profile. -/
def SampleCover (h : ℕ) : Prop :=
  ∀ S : Finset (Table h), (∀ i j : Fin 3, ∀ x ∈ S, ∀ y ∈ S,
    val (x i j) = val (y i j)) → Covered (@eval h) S (8*(h-2))

theorem nine_then_adapt {h} (cover : SampleCover h) :
    Win (@eval h) (9 + 8*(h-2)) univ := by
  have sz : (grid h).length = 9 := by simp [grid]
  rw [Nat.add_comm,← sz]
  apply after_list
  intro S _ sameGrid
  apply cover S
  intro i j x hx y hy
  have e := sameGrid (pt i,pt j) (List.mem_map.mpr ⟨(i,j),by simp,rfl⟩) x hx y hy
  simpa only [ans,sample] using e

theorem adaptive_of_certificates {h} (high : 2 ≤ h) (cover : SampleCover h)
    (families : Start (@eval h) univ) :
    IsLeast {n | Win (@eval h) n univ} (8*h-7) := by
  constructor
  · show Win (@eval h) (8*h-7) univ
    rw [show 8*h-7 = 9+8*(h-2) by omega]
    exact nine_then_adapt cover
  · exact fun _ w => tree_lower _ high families w

#print axioms adaptive_of_certificates

end ATG.ProbeGame
