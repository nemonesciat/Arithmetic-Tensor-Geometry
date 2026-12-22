import ATG.ReviewBounds
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Push

/- Capped dyadic answers for any family of additive evaluations.
For biquadratics X is the nine-sample module and q a pair of inputs. -/
namespace ATG.ProbeGame
open Finset
variable {H : ℕ} {X Q : Type} [AddCommGroup X]

def levels (z : ZMod (2^H)) :=
  (range (H+1)).filter fun k => (2:ℤ)^k ∣ (z.val : ℤ)

theorem nonempty (z : ZMod (2^H)) : (levels z).Nonempty :=
  ⟨0, by simp [levels]⟩

def val (z : ZMod (2^H)) := (levels z).max' (nonempty z)

theorem spec (z : ZMod (2^H)) (k : ℕ) :
    k ≤ val z ↔ k ≤ H ∧ (2:ℤ)^k ∣ (z.val : ℤ) := by
  have h : val z ∈ levels z := max'_mem _ _
  obtain ⟨b,d⟩ := mem_filter.mp h
  constructor
  · intro hk
    exact ⟨hk.trans (Nat.le_of_lt_succ (mem_range.mp b)), (pow_dvd_pow _ hk).trans d⟩
  · rintro ⟨hk,e⟩
    exact le_max' _ _ (mem_filter.mpr ⟨mem_range.mpr (by omega),e⟩)

theorem bound (z : ZMod (2^H)) : val z ≤ H :=
  ((spec z _).mp le_rfl).1

theorem addSub (a b c : ZMod (2^H)) (k : ℕ) (hk : k ≤ H) :
    (2:ℤ)^k ∣ ((a-b+c).val : ℤ) - ((a.val:ℤ)-b.val+c.val) := by
  apply (pow_dvd_pow (2:ℤ) hk).trans
  have h := ZMod.intCast_zmod_eq_zero_iff_dvd
    (((a-b+c).val : ℤ) - ((a.val:ℤ)-b.val+c.val)) (2^H)
  rw [Nat.cast_pow, Nat.cast_ofNat] at h
  apply h.mp
  simp

theorem same (a b c : ZMod (2^H)) (ha : val a = val c)
    (hb : val b = val c) : val (a-b+c) = val c := by
  let d := val c
  have low (z : ZMod (2^H)) (h : val z = d) := ((spec z d).mp h.ge).2
  have hd : d ≤ H := bound c
  have dc := low c rfl
  have da := low a ha
  have db := low b hb
  have lo : d ≤ val (a-b+c) := by
    apply (spec _ _).mpr
    exact ⟨hd,(dvd_sub_left (dvd_add (dvd_sub da db) dc)).mp (addSub a b c d hd)⟩
  apply le_antisymm _ lo
  by_contra! h
  have h1 := (spec (a-b+c) (d+1)).mp h
  have dz := (dvd_sub_right h1.2).mp (addSub a b c (d+1) h1.1)
  have odd (z : ZMod (2^H)) (hz : val z = d) (x : ℤ)
      (e : (z.val:ℤ) = 2^d*x) : ¬ 2 ∣ x := by
    intro hx
    have hh := (spec z (d+1)).mpr ⟨h1.1,by rw [e,pow_succ]; exact mul_dvd_mul_left _ hx⟩
    omega
  obtain ⟨u,hu⟩ := da
  obtain ⟨v,hv⟩ := db
  obtain ⟨w,hw⟩ := dc
  have ou := odd a ha _ hu
  have ov := odd b hb _ hv
  have ow := odd c rfl _ hw
  rw [hu,hv,hw,← mul_sub,← mul_add,pow_succ,mul_dvd_mul_iff_left (by positivity : (2:ℤ)^d ≠ 0)] at dz
  omega

theorem flip (a b c : ZMod (2^H)) (d : ℕ)
    (ha : val a = d) (hb : d < val b) (hc : d ≤ val c) :
    d ≤ val (a-b+c) ∧ (val (a-b+c) = d ↔ d < val c) := by
  have ⟨hd,db⟩ := (spec b (d+1)).mp hb
  have da := ((spec a d).mp ha.ge).2
  have dc := ((spec c d).mp hc).2
  have low := dvd_add (dvd_sub da ((pow_dvd_pow (2:ℤ) (Nat.le_succ d)).trans db)) dc
  have lo := (spec (a-b+c) d).mpr ⟨by omega,(dvd_sub_left low).mp (addSub a b c d (by omega))⟩
  have eq : d+1 ≤ val (a-b+c) ↔ (2:ℤ)^(d+1) ∣ (a.val:ℤ) - b.val + c.val := by
    rw [spec, and_iff_right hd]
    exact (dvd_iff_dvd_of_dvd_sub (addSub a b c (d+1) hd))
  have na : ¬ (2:ℤ)^(d+1) ∣ (a.val:ℤ) := fun e => by
    have := (spec a (d+1)).mpr ⟨hd,e⟩
    omega
  obtain ⟨u,hu⟩ := da
  obtain ⟨w,hw⟩ := dc
  have p : d+1 ≤ val c ↔ (2:ℤ)^(d+1) ∣ (c.val:ℤ) := by rw [spec, and_iff_right hd]
  rw [show (a.val:ℤ)-b.val+c.val = a.val+(c.val:ℤ)-b.val by ring,
      dvd_sub_left db,hu,hw,← mul_add] at eq
  rw [hu] at na
  rw [hw] at p
  have ne : (2:ℤ)^d ≠ 0 := by positivity
  rw [pow_succ,mul_dvd_mul_iff_left ne] at eq na p
  omega


variable (E : Q → X →+ ZMod (2^H))

def ans (q : Q) (x : X) := val (E q x)
def cell (S : Finset X) (q : Q) (d : ℕ) := S.filter fun x => ans E q x = d
def Flat (S : Finset X) := ∀ x ∈ S, ∀ y ∈ S, ∀ q, ans E q x = ans E q y

/-- A tree of depth at most n. Each child may ask a different query. -/
def Win : ℕ → Finset X → Prop
  | 0, S => Flat E S
  | n+1, S => Flat E S ∨ ∃ q, ∀ d, Win n (cell E S q d)

def Moves (S T : Finset X) :=
  ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ T, x-y+z ∈ T

theorem restrict {S T : Finset X} (m : Moves S T) (q : Q) (d : ℕ) :
    Moves (cell E S q d) (cell E T q d) := by
  intro x hx y hy z hz
  obtain ⟨sx,ex⟩ := mem_filter.mp hx
  obtain ⟨sy,ey⟩ := mem_filter.mp hy
  obtain ⟨sz,ez⟩ := mem_filter.mp hz
  refine mem_filter.mpr ⟨m x sx y sy z sz, ?_⟩
  unfold ans
  rw [map_add,map_sub]
  exact (same _ _ _ (ex.trans ez.symm) (ey.trans ez.symm)).trans ez

def Mixed (S : Finset X) (q : Q) (d : ℕ) :=
  (∀ z ∈ S, d ≤ ans E q z) ∧ (∃ x ∈ S, ans E q x = d) ∧ ∃ y ∈ S, d < ans E q y

theorem mixed {S : Finset X} (q : Q) (h : ¬ ∃ d, ∀ x ∈ S, ans E q x = d) :
    ∃ d, Mixed E S q d := by
  have ne : S.Nonempty := by
    by_contra hs
    exact h ⟨0, by simp [not_nonempty_iff_eq_empty.mp hs]⟩
  obtain ⟨x,hx,lo⟩ := S.exists_min_image (ans E q) ne
  refine ⟨_,lo,⟨x,hx,rfl⟩,?_⟩
  by_contra! high
  exact h ⟨_,fun y hy => le_antisymm (high y hy) (lo y hy)⟩

theorem minimum_le {S T : Finset X} {q : Q} {d e : ℕ}
    (m : Moves S T) (a : Mixed E S q d) (b : Mixed E T q e) : e ≤ d := by
  obtain ⟨x,hx,ex⟩ := a.2.1
  obtain ⟨y,hy,ey⟩ := a.2.2
  obtain ⟨z,hz,ez⟩ := b.2.1
  by_contra! lt
  have h := b.1 _ (m x hx y hy z hz)
  unfold ans at h
  rw [map_add,map_sub,(flip _ _ _ d ex ey (lt.trans_eq ez.symm).le).2.mpr
      (lt.trans_eq ez.symm)] at h
  exact lt.not_ge h

theorem half {S : Finset X} {q : Q} {d : ℕ}
    (m : Moves S S) (a : Mixed E S q d) :
    S.card = 2*(cell E S q d).card ∧ ∀ r, 2*(cell E S q r).card ≤ S.card := by
  obtain ⟨x,hx,ex⟩ := a.2.1
  obtain ⟨y,hy,ey⟩ := a.2.2
  let P := fun z => ans E q z = d
  letI : DecidablePred P := fun z => inferInstanceAs (Decidable (ans E q z = d))
  have tog (z) (hz : z ∈ S) : P (x-y+z) ↔ ¬ P z := by
    change val (E q (x-y+z)) = d ↔ ans E q z ≠ d
    rw [map_add,map_sub,(flip _ _ _ d ex ey (a.1 z hz)).2]
    have := a.1 z hz
    unfold ans at *
    omega
  have swap (R : X → Prop) [DecidablePred R] (L : X → Prop) [DecidablePred L]
      (step : ∀ z ∈ S, R z → L (x-y+z)) : (S.filter R).card ≤ (S.filter L).card := by
    apply card_le_card_of_injOn (fun z => x-y+z)
    · intro z hz
      obtain ⟨sz,rz⟩ := mem_filter.mp hz
      exact mem_filter.mpr ⟨m x hx y hy z sz,step z sz rz⟩
    · intro u _ v _ h
      exact add_left_cancel h
  have h1 := swap P (fun z => ¬P z) (fun z hz p n => (tog z hz).mp n p)
  have h2 := swap (fun z => ¬P z) P (fun z hz => (tog z hz).mpr)
  have total : (S.filter P).card + (S.filter fun z => ¬P z).card = S.card := by
    classical
    rw [← card_union_of_disjoint]
    · congr 1
      ext z
      simp only [mem_union,mem_filter]
      tauto
    · exact disjoint_left.mpr fun z l r => (mem_filter.mp r).2 (mem_filter.mp l).2
  change S.card = 2*(S.filter P).card ∧ _
  refine ⟨by omega,fun r => ?_⟩
  by_cases e : r = d
  · subst r
    change 2*(S.filter P).card ≤ S.card
    omega
  · have k : (cell E S q r).card ≤ (S.filter fun z => ¬ P z).card := by
      apply card_le_card
      intro z hz
      obtain ⟨sz,rz⟩ := mem_filter.mp hz
      exact mem_filter.mpr ⟨sz,fun p => e (rz.symm.trans p)⟩
    omega

theorem weaken {n : ℕ} {S T : Finset X} (h : Win E n S) (sub : T ⊆ S) : Win E n T := by
  induction n generalizing S T with
  | zero => rw [Win] at h ⊢; exact fun x hx y hy => h x (sub hx) y (sub hy)
  | succ n ih =>
    rw [Win] at h ⊢
    rcases h with f | ⟨q,k⟩
    · exact Or.inl (fun x hx y hy => f x (sub hx) y (sub hy))
    · exact Or.inr ⟨q, fun d => ih (k d) (fun z hz => mem_filter.mpr
        ⟨sub (mem_filter.mp hz).1,(mem_filter.mp hz).2⟩)⟩

def Small (S : Finset X) := ∀ U ⊆ S, Flat E U → U.card ≤ 4

theorem subSmall {S T : Finset X} (a : Small E S) (s : T ⊆ S) : Small E T :=
  fun U h => a U (Subset.trans h s)

theorem full {S : Finset X} {q : Q} {d : ℕ} (h : ∀ x ∈ S, ans E q x = d) :
    cell E S q d = S := filter_true_of_mem h

open ATG.ReviewBounds

theorem solo {n : ℕ} {S : Finset X} (m : Moves S S) (a : Small E S)
    (h : Win E n S) : Trace false S.card n := by
  induction n generalizing S with
  | zero => rw [Win] at h; exact .leaf (a S Subset.rfl h)
  | succ n ih =>
    rw [Win] at h
    rcases h with f | ⟨q,k⟩
    · have small := a S Subset.rfl f
      have win : ∀ t, Win E t S := by intro t; cases t <;> simp [Win,f]
      exact .split (by omega : S.card ≤ 2*S.card) (ih m a (win n))
    · by_cases constant : ∃ d, ∀ x ∈ S, ans E q x = d
      · obtain ⟨d,hd⟩ := constant
        have w := k d
        rw [full E hd] at w
        exact .split (by omega : S.card ≤ 2*S.card) (ih m a w)
      · obtain ⟨d,u⟩ := mixed E q constant
        exact .split (half E m u).1.le (ih (restrict E m q d)
          (subSmall E a (filter_subset _ _)) (k d))

theorem paired [DecidableEq X] {n : ℕ} {S T : Finset X} (m : Moves S S) (p : Moves T T)
    (l : Moves S T) (r : Moves T S) (a : Small E S) (b : Small E T)
    (eq : S.card = T.card) (ne : 0 < S.card)
    (sep : ∀ x ∈ S, ∀ y ∈ T, ∃ q, ans E q x ≠ ans E q y)
    (h : Win E n (S ∪ T)) : Trace true S.card n := by
  induction n generalizing S T with
  | zero =>
    obtain ⟨x,hx⟩ := card_pos.mp ne
    obtain ⟨y,hy⟩ := card_pos.mp (eq ▸ ne : 0 < T.card)
    obtain ⟨q,hq⟩ := sep x hx y hy
    rw [Win] at h
    exact (hq (h x (mem_union_left _ hx) y (mem_union_right _ hy) q)).elim
  | succ n ih =>
    rw [Win] at h
    rcases h with f | ⟨q,k⟩
    · obtain ⟨x,hx⟩ := card_pos.mp ne
      obtain ⟨y,hy⟩ := card_pos.mp (eq ▸ ne : 0 < T.card)
      obtain ⟨q,hq⟩ := sep x hx y hy
      exact (hq (f x (mem_union_left _ hx) y (mem_union_right _ hy) q)).elim
    by_cases left : ∃ d, ∀ x ∈ S, ans E q x = d
    · obtain ⟨d,hd⟩ := left
      apply Trace.commit
      apply solo E m a
      exact weaken E (k d) fun x hx => mem_filter.mpr ⟨mem_union_left _ hx,hd x hx⟩
    by_cases right : ∃ d, ∀ x ∈ T, ans E q x = d
    · obtain ⟨d,hd⟩ := right
      rw [eq]
      apply Trace.commit
      apply solo E p b
      exact weaken E (k d) fun x hx => mem_filter.mpr ⟨mem_union_right _ hx,hd x hx⟩
    obtain ⟨d,hs⟩ := mixed E q left
    obtain ⟨e,ht⟩ := mixed E q right
    have de := le_antisymm (minimum_le E r ht hs) (minimum_le E l hs ht)
    subst e
    have us := (half E m hs).1
    have ut := (half E p ht).1
    apply Trace.split us.le
    apply ih (restrict E m q d) (restrict E p q d) (restrict E l q d) (restrict E r q d)
      (subSmall E a (filter_subset _ _)) (subSmall E b (filter_subset _ _)) (by omega) (by omega)
    · exact fun x hx y hy => sep x (mem_filter.mp hx).1 y (mem_filter.mp hy).1
    · simpa only [cell,filter_union] using k d

/-- Every nonempty profile class has a specified multiplicity. -/
def Thick (S : Finset X) (B : ℕ) := ∀ x ∈ S, ∃ U ⊆ S, x ∈ U ∧ Flat E U ∧ B ≤ U.card

theorem upper {S : Finset X} {B n : ℕ} (m : Moves S S) (a : Thick E S B)
    (size : S.card ≤ B * 2^n) : Win E n S := by
  induction n generalizing S with
  | zero =>
    simp only [pow_zero,mul_one] at size
    rw [Win]
    intro x hx y hy
    obtain ⟨U,hU,hx',f,lo⟩ := a x hx
    have e := eq_of_subset_of_card_le hU (size.trans lo)
    subst U
    exact f x hx y hy
  | succ n ih =>
    rw [Win]
    by_cases flat : Flat E S
    · exact Or.inl flat
    unfold Flat at flat
    push Not at flat
    obtain ⟨x,hx,y,hy,q,diff⟩ := flat
    obtain ⟨d,u⟩ := mixed E (S := S) q (by
      rintro ⟨r,h⟩
      exact diff ((h x hx).trans (h y hy).symm))
    refine Or.inr ⟨q,fun r => ih (restrict E m q r) ?_ ?_⟩
    · intro z hz
      obtain ⟨sz,ez⟩ := mem_filter.mp hz
      obtain ⟨U,hU,hz',f,lo⟩ := a z sz
      exact ⟨U,fun t ht => mem_filter.mpr ⟨hU ht,(f t ht z hz' q).trans ez⟩,hz',f,lo⟩
    · rw [pow_succ,← mul_assoc] at size
      have := (half E m u).2 r
      omega

#print axioms paired
#print axioms upper


/-- A certificate is fixed before seeing the decision tree. For each first
query its answer has to work for every possible second query. -/
def Start [DecidableEq X] (U : Finset X) :=
  ∀ q : Q, ∃ a : ℕ, ∀ r : Q, ∃ (b : ℕ) (S T : Finset X),
    S ∪ T ⊆ cell E (cell E U q a) r b ∧
    Moves S S ∧ Moves T T ∧ Moves S T ∧ Moves T S ∧
    Small E S ∧ Small E T ∧ S.card = T.card ∧ S.card = 2^(8*(H-1)) ∧
    ∀ x ∈ S, ∀ y ∈ T, ∃ z, ans E z x ≠ ans E z y

theorem peel [Nonempty Q] {S : Finset X} {n} (w : Win E (n+1) S) :
    ∃ q, ∀ d, Win E n (cell E S q d) := by
  rw [Win] at w
  rcases w with f|h
  · obtain ⟨q⟩ := ‹Nonempty Q›
    have a : Win E n S := by cases n <;> simp [Win,f]
    exact ⟨q,fun d => weaken E a (filter_subset _ _)⟩
  exact h

theorem trace_of_tree [DecidableEq X] [Nonempty Q] {U : Finset X}
    (start : Start E U) {t} (w : Win E (t+2) U) :
    Trace true (2^(8*(H-1))) t := by
  obtain ⟨q,k⟩ := peel E w
  obtain ⟨a,f⟩ := start q
  obtain ⟨r,j⟩ := peel E (k a)
  obtain ⟨b,S,T,sub,m,p,l,r',u,v,eq,sz,sep⟩ := f r
  rw [← sz]
  exact paired E m p l r' u v eq (by rw [sz]; positivity) sep (weaken E (j b) sub)

theorem extend {S : Finset X} {t} (w : Win E t S) : Win E (t+1) S := by
  induction t generalizing S with
  | zero => rw [Win] at w; rw [Win]; exact Or.inl w
  | succ t ih =>
    rw [Win] at w ⊢
    rcases w with f|⟨q,k⟩
    · exact Or.inl f
    exact Or.inr ⟨q,fun d => ih (k d)⟩

theorem tree_lower [DecidableEq X] [Nonempty Q] {U : Finset X}
    (high : 2 ≤ H) (start : Start E U) {t} (w : Win E t U) : 8*H-7 ≤ t := by
  cases t with
  | zero =>
    have := adaptive_lower H 0 high (trace_of_tree E start (extend E (extend E w)))
    omega
  | succ t =>
    cases t with
    | zero =>
      have := adaptive_lower H 0 high (trace_of_tree E start (extend E w))
      omega
    | succ t =>
      have := adaptive_lower H t high (trace_of_tree E start w)
      omega

/-- At the end of the sample phase it suffices to keep one normalized
family covering the same profiles, with multiplicities bounded below. -/
def Covered (U : Finset X) (n : ℕ) :=
  ∃ (S : Finset X) (B : ℕ), Moves S S ∧ Thick E S B ∧ S.card ≤ B * 2^n ∧
    ∀ x ∈ U, ∃ y ∈ S, ∀ q, ans E q x = ans E q y

theorem transfer {S U : Finset X} {n} (w : Win E n S)
    (rep : ∀ x ∈ U, ∃ y ∈ S, ∀ q, ans E q x = ans E q y) : Win E n U := by
  have go : Flat E S → Flat E U := by
    intro f x hx z hz q
    obtain ⟨y,hy,ex⟩ := rep x hx
    obtain ⟨b,hb,ez⟩ := rep z hz
    exact (ex q).trans ((f y hy b hb q).trans (ez q).symm)
  induction n generalizing S U with
  | zero => rw [Win] at w ⊢; exact go w
  | succ n ih =>
    rw [Win] at w ⊢
    rcases w with f|⟨q,k⟩
    · exact Or.inl (go f)
    refine Or.inr ⟨q,fun d => ?_⟩
    have h : ∀ x ∈ cell E U q d, ∃ y ∈ cell E S q d, ∀ r, ans E r x = ans E r y := by
      intro x hx
      obtain ⟨y,hy,e⟩ := rep x (mem_filter.mp hx).1
      exact ⟨y,mem_filter.mpr ⟨hy,(e q).symm.trans (mem_filter.mp hx).2⟩,e⟩
    apply ih (k d) h
    intro f x hx z hz r
    obtain ⟨y,hy,ex⟩ := h x hx
    obtain ⟨b,hb,ez⟩ := h z hz
    exact (ex r).trans ((f y hy b hb r).trans (ez r).symm)

theorem after_list {U : Finset X} (qs : List Q) (n : ℕ)
    (cert : ∀ S ⊆ U, (∀ q ∈ qs, ∀ x ∈ S, ∀ y ∈ S, ans E q x = ans E q y) →
      Covered E S n) : Win E (n+qs.length) U := by
  induction qs generalizing U with
  | nil =>
    obtain ⟨S,B,m,a,size,rep⟩ := cert U Subset.rfl (by simp)
    exact transfer E (upper E m a size) rep
  | cons q qs ih =>
    rw [List.length_cons,← Nat.add_assoc,Win]
    refine Or.inr ⟨q,fun d => ih ?_⟩
    intro S sub sameQ
    apply cert S (Subset.trans sub (filter_subset _ _))
    intro r hr x hx y hy
    rcases List.mem_cons.mp hr with rfl|e
    · exact (mem_filter.mp (sub hx)).2.trans (mem_filter.mp (sub hy)).2.symm
    exact sameQ r e x hx y hy

#print axioms tree_lower
#print axioms after_list

end ATG.ProbeGame
