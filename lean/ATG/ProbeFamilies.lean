import ATG.ProbeLift
namespace ATG.ProbeGame
open Finset
variable {h : ℕ}

abbrev Pos := I × I
def atP (T : Table h) (x : Pos) := T x.1 x.2

def fam (u : 1 ≤ h) (p : Pattern) (o : Pos) : Finset (Table h) :=
  univ.filter fun T => atP T o = 1 ∧ ∀ i j, bit u (T i j) = p.mark i j

theorem memF (u : 1 ≤ h) (p : Pattern) (o : Pos) (T : Table h) :
    T ∈ fam u p o ↔ atP T o = 1 ∧ ∀ i j, bit u (T i j) = p.mark i j := by simp [fam]

def pack (h : ℕ) (m : R 1) (x : Fin (2^(h-1))) : R h := ↑m.val + 2*↑x.val

theorem pack_bit (u : 1 ≤ h) (m : R 1) (x : Fin (2^(h-1))) :
    bit u (pack h m x) = m := by
  have z : bit u 2 = 0 := by rw [bit_zero]
  simp [pack,z]

theorem pack_inj (u : 1 ≤ h) (m : R 1) : Function.Injective (pack h m) := by
  intro x y e
  have f (w : Fin (2^(h-1))) : ((2:R h)*↑w.val).val = 2*w.val := by
    rw [show (2:R h)*↑w.val = ↑(2*w.val) by simp,ZMod.val_natCast,Nat.mod_eq_of_lt]
    have z : 2*2^(h-1) = (2:ℕ)^h := by rw [← pow_succ',Nat.sub_add_cancel u]
    exact lt_of_lt_of_eq (Nat.mul_lt_mul_of_pos_left w.isLt (by decide)) z
  unfold pack at e
  have eq := congrArg ZMod.val (add_left_cancel e)
  rw [f,f] at eq
  exact Fin.ext (by omega)

theorem pack_all (u : 1 ≤ h) (m : R 1) (z : R h) (hz : bit u z = m) :
    ∃ x, pack h m x = z := by
  obtain ⟨k,hk⟩ := (bit_zero u (z-↑m.val)).mp (by simp [hz])
  let d : ℕ := 2^(h-1)
  have van : (2:R h)*↑d = 0 := by
    have t : 2*d = 2^h := by unfold d; rw [← pow_succ',Nat.sub_add_cancel u]
    simpa using (show ((↑(2*d):R h)) = 0 by rw [t]; exact ZMod.natCast_self _)
  refine ⟨⟨k.val%d,Nat.mod_lt _ (by unfold d; positivity)⟩,?_⟩
  have e := congrArg (fun a : ℕ => (2:R h)*↑a) (Nat.mod_add_div k.val d)
  simp only [Nat.cast_add,Nat.cast_mul,mul_add,← mul_assoc,van,zero_mul,add_zero,
    ZMod.natCast_zmod_val] at e
  change ↑m.val + (2:R h)*↑(k.val%d) = z
  rw [e,← hk,add_sub_cancel]

abbrev Other (o : Pos) := {x : Pos // x ≠ o}
theorem sizeF (u : 1 ≤ h) (p : Pattern) (o : Pos) (ho : atP p.mark o = 1) :
    (fam u p o).card = 2^(8*(h-1)) := by
  let put (v : Other o → Fin (2^(h-1))) : Table h :=
    fun i j => if e : (i,j) = o then 1 else pack h (p.mark i j) (v ⟨(i,j),e⟩)
  have mem (v) : put v ∈ fam u p o := by
    rw [memF]
    refine ⟨by simp [atP,put],?_⟩
    intro i j
    unfold put
    split
    next e => rw [← e] at ho; exact (map_one _).trans ho.symm
    exact pack_bit u _ _
  have inj : Function.Injective put := by
    intro x y e
    funext a
    obtain ⟨⟨i,j⟩,ne⟩ := a
    have t := congrFun (congrFun e i) j
    simp only [put,dif_neg ne] at t
    exact pack_inj u _ t
  have eq : fam u p o = univ.image put := by
    ext T
    constructor
    · intro ht
      obtain ⟨z,b⟩ := (memF _ _ _ _).mp ht
      choose v hv using fun i j => pack_all u _ _ (b i j)
      refine mem_image.mpr ⟨fun x => v x.val.1 x.val.2,mem_univ _,?_⟩
      funext i j
      unfold put
      split
      next e => rw [← e] at z; exact z.symm
      exact hv i j
    · intro e
      obtain ⟨v,_,rfl⟩ := mem_image.mp e
      exact mem v
  have r : Fintype.card (Other o) = 8 := by
    unfold Other
    rw [Fintype.card_subtype_compl (fun x : Pos => x=o)]
    simp [Pos,I]
  rw [eq,card_image_of_injective _ inj,card_univ,Fintype.card_fun,r,Fintype.card_fin,
      ← pow_mul,Nat.mul_comm (h-1)]


def Match (o : Pos) (p : Pattern) := o = (p.r,p.a) ∨ o = (p.s,p.c)

theorem smallF (hi : 2 ≤ h) (u : 1 ≤ h) (p : Pattern) (o : Pos) (m : Match o p) :
    Small (@eval h) (fam u p o) := by
  intro U sub f
  have a (X) (hx : X ∈ U) := (memF _ _ _ _).mp (sub hx)
  refine small_shape hi u p U (fun X hx => (a X hx).2) ?_ f ?_
  · intro X hx Y hy
    have e := (a X hx).1.trans (a Y hy).1.symm
    rcases m with rfl|rfl
    · exact Or.inl e
    exact Or.inr (Or.inr e)
  rcases m with rfl|rfl
  · exact Or.inl (fun X hx => (a X hx).1)
  exact Or.inr (fun X hx => (a X hx).1)

theorem moveF (u : 1 ≤ h) (p q : Pattern) (o : Pos) :
    Moves (fam u p o) (fam u q o) := by
  intro x hx y hy z hz
  obtain ⟨a,b⟩ := (memF _ _ _ _).mp hx
  obtain ⟨c,d⟩ := (memF _ _ _ _).mp hy
  obtain ⟨e,f⟩ := (memF _ _ _ _).mp hz
  rw [memF]
  unfold atP at *
  simp [a,b,c,d,e,f]

theorem val_odd (u : 1 ≤ h) (z : R h) : val z = 0 ↔ bit u z = 1 := by
  have e := mult_test z u
  rw [pow_one,← bit_zero u] at e
  rcases bits (bit u z) with a|a
  · rw [a] at e ⊢
    have g := e.mpr rfl
    exact iff_of_false (by omega) (by decide)
  rw [a] at e ⊢
  have b : ¬ 1 ≤ val z := mt e.mp (by decide)
  exact iff_of_true (by omega) rfl

def Both (u : 1 ≤ h) (o w : Pos) :=
  ∃ S T : Finset (Table h), (∀ X ∈ S ∪ T, bit u (atP X o) = 1 ∧ bit u (atP X w) = 1) ∧
    Moves S S ∧ Moves T T ∧ Moves S T ∧ Moves T S ∧
    Small (@eval h) S ∧ Small (@eval h) T ∧ S.card = T.card ∧ S.card = 2^(8*(h-1)) ∧
    ∀ x ∈ S, ∀ y ∈ T, ∃ z, ans (@eval h) z x ≠ ans (@eval h) z y

theorem from_patterns (hi : 2 ≤ h) (u : 1 ≤ h) (o w : Pos) (p q : Pattern)
    (a : Match o p) (b : Match o q) (c : atP p.mark w = 1) (d : atP q.mark w = 1)
    (i j : I) (e : p.mark i j = 1) (f : q.mark i j = 0) : Both u o w := by
  have mark (P : Pattern) (m : Match o P) : atP P.mark o = 1 := by
    rcases m with rfl|rfl <;> simp [atP,Pattern.mark]
  have sp := sizeF u p o (mark p a)
  have sq := sizeF u q o (mark q b)
  refine ⟨fam u p o,fam u q o,?_,moveF u _ _ o,moveF u _ _ o,moveF u _ _ o,moveF u _ _ o,smallF hi u p o a,
    smallF hi u q o b,sp.trans sq.symm,sp,?_⟩
  · intro X hx
    rcases mem_union.mp hx with hp|hq
    · obtain ⟨l,r⟩ := (memF _ _ _ _).mp hp
      exact ⟨by rw [l,map_one],(r _ _).trans c⟩
    obtain ⟨l,r⟩ := (memF _ _ _ _).mp hq
    exact ⟨by rw [l,map_one],(r _ _).trans d⟩
  intro x hx y hy
  refine ⟨(pt i,pt j),?_⟩
  unfold ans
  rw [sample,sample,(val_odd u _).mpr (((memF _ _ _ _).mp hx).2 i j |>.trans e)]
  intro t
  have g := (val_odd u _).mp t.symm
  rw [((memF _ _ _ _).mp hy).2 i j,f] at g
  exact (by decide : (0:R 1) ≠ 1) g

theorem columns (hi : 2 ≤ h) (u : 1 ≤ h) (i j k l : I) (ne : j ≠ l) :
    Both u (i,j) (k,l) := by
  obtain ⟨m,jl,jm,lm⟩ := third _ _ ne
  by_cases eq : i=k
  · subst k
    obtain ⟨s,ns⟩ : ∃ s : I, i ≠ s := (by decide : ∀ t : I, ∃ s, t ≠ s) i
    obtain ⟨t,_,nt,st⟩ := third _ _ ns
    exact from_patterns hi u _ _ ⟨i,s,j,l,m,ns,jl,jm,lm⟩ ⟨i,t,j,l,m,nt,jl,jm,lm⟩
      (.inl rfl) (.inl rfl) (by simp [atP,Pattern.mark]) (by simp [atP,Pattern.mark])
      s m (by simp [Pattern.mark]) (by simp [Pattern.mark,Ne.symm ns,st])
  exact from_patterns hi u _ _ ⟨i,k,j,m,l,eq,jm,jl,Ne.symm lm⟩
    ⟨k,i,l,m,j,Ne.symm eq,lm,Ne.symm jl,Ne.symm jm⟩
    (.inl rfl) (.inr rfl) (by simp [atP,Pattern.mark]) (by simp [atP,Pattern.mark])
    i m (by simp [Pattern.mark]) (by simp [Pattern.mark,eq,Ne.symm jm])


theorem exchanged (u : 1 ≤ h) (i j k l : I) (b : Both u (j,i) (l,k)) :
    Both u (i,j) (k,l) := by
  obtain ⟨S,T,m,ss,tt,st,ts,p,q,e,f,d⟩ := b
  have inj : Function.Injective (@tr h) := fun x y eq => congrArg tr eq
  have mv (A B : Finset (Table h)) (t : Moves A B) : Moves (A.image tr) (B.image tr) := by
    intro x hx y hy z hz
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hx
    obtain ⟨b,hb,rfl⟩ := mem_image.mp hy
    obtain ⟨c,hc,rfl⟩ := mem_image.mp hz
    exact mem_image.mpr ⟨_,t a ha b hb c hc,rfl⟩
  have sm (A : Finset (Table h)) (a : Small (@eval h) A) : Small (@eval h) (A.image tr) := by
    intro U sub flat
    rw [← card_image_of_injective U inj]
    apply a
    · intro x hx
      obtain ⟨y,hy1,rfl⟩ := mem_image.mp hx
      obtain ⟨z,hz,rfl⟩ := mem_image.mp (sub hy1)
      exact hz
    intro x hx y hy ⟨v,w⟩
    obtain ⟨x,hx1,rfl⟩ := mem_image.mp hx
    obtain ⟨y,hy1,rfl⟩ := mem_image.mp hy
    unfold ans
    rw [rev_eval,rev_eval]
    exact flat x hx1 y hy1 (w,v)
  refine ⟨S.image tr,T.image tr,?_,mv _ _ ss,mv _ _ tt,mv _ _ st,mv _ _ ts,sm _ p,sm _ q,
    by rw [card_image_of_injective _ inj,card_image_of_injective _ inj,e],
    by rw [card_image_of_injective _ inj,f],?_⟩
  · intro x hx
    rw [← image_union] at hx
    obtain ⟨y,hy1,rfl⟩ := mem_image.mp hx
    exact m y hy1
  intro x hx y hy
  obtain ⟨x,hx1,rfl⟩ := mem_image.mp hx
  obtain ⟨y,hy1,rfl⟩ := mem_image.mp hy
  obtain ⟨⟨v,w⟩,ne⟩ := d _ hx1 _ hy1
  refine ⟨(w,v),?_⟩
  unfold ans
  rw [rev_eval,rev_eval]
  exact ne

theorem both_all (hi : 2 ≤ h) (u : 1 ≤ h) (o w : Pos) : Both u o w := by
  obtain ⟨i,j⟩ := o
  obtain ⟨k,l⟩ := w
  by_cases ne : j ≠ l
  · exact columns hi u _ _ _ _ ne
  by_cases nk : i ≠ k
  · exact exchanged u i j k l (columns hi u _ _ _ _ nk)
  obtain rfl := not_not.mp ne
  obtain rfl := not_not.mp nk
  obtain ⟨z,hz⟩ := (by decide : ∀ a : I, ∃ b : I, a ≠ b) j
  obtain ⟨S,T,m,r⟩ := columns hi u i j i z hz
  exact ⟨S,T,fun x hx => ⟨(m x hx).1,(m x hx).1⟩,r⟩


theorem factor_pt (u : 1 ≤ h) (x : Pt h) :
    ∃ (i : I) (c : R h) (v : Pt h), proj u v = pt i ∧ x = (c*v.1,c*v.2) := by
  obtain ⟨a,b⟩ := x
  have div (a b : R h) (le : val a ≤ val b) : a ∣ b := by
    obtain ⟨v,hv⟩ := pivot_unit a
    have d := (mult_test b (bound a)).mp le
    rw [← hv] at d
    exact dvd_trans (dvd_mul_left _ _) d
  rcases le_total (val a) (val b) with le|le
  · obtain ⟨k,rfl⟩ := div a b le
    rcases bits (bit u k) with z|z
    · exact ⟨0,a,(1,k),by simp [proj,pt,z],by simp⟩
    exact ⟨2,a,(1,k),by simp [proj,pt,z],by simp⟩
  obtain ⟨k,rfl⟩ := div b a le
  rcases bits (bit u k) with z|z
  · exact ⟨1,b,(k,1),by simp [proj,pt,z],by simp⟩
  exact ⟨2,b,(k,1),by simp [proj,pt,z],by simp⟩

theorem slot_scale (x : Pt h) (c a b w : R h) :
    L (c*x.1,c*x.2) a b w = c^2*L x a b w := by unfold L; ring

theorem locate (u : 1 ≤ h) (q : Pt h × Pt h) : ∃ (o : Pos) (a : ℕ),
    ∀ X : Table h, bit u (atP X o) = 1 → ans (@eval h) q X = a := by
  obtain ⟨x,y⟩ := q
  obtain ⟨i,c,v,hv,rfl⟩ := factor_pt u x
  obtain ⟨j,d,w,hw,rfl⟩ := factor_pt u y
  refine ⟨(i,j),val (c^2*d^2),?_⟩
  intro X odd
  have one : bit u (eval (v,w) X) = 1 := by
    have e := sample (fun a b => bit u (X a b)) i j
    rw [← hv,← hw] at e
    simpa only [proj,eval,L,AddMonoidHom.coe_mk,ZeroHom.coe_mk,map_add,map_sub,map_mul,map_pow]
      using e.trans odd
  obtain ⟨r,er⟩ := pivot_unit (eval (v,w) X)
  rw [(val_odd u _).mpr one,pow_zero] at er
  have sc : eval ((c*v.1,c*v.2),(d*w.1,d*w.2)) X = c^2*d^2*eval (v,w) X := by
    simp only [eval,AddMonoidHom.coe_mk,ZeroHom.coe_mk,slot_scale v c,slot_scale w d]
    unfold L
    ring
  unfold ans
  rw [sc,← unit_val r,mul_left_comm,er,mul_one]

theorem families (hi : 2 ≤ h) : Start (@eval h) univ := by
  have u : 1 ≤ h := by omega
  intro q
  obtain ⟨o,a,ha⟩ := locate u q
  refine ⟨a,?_⟩
  intro r
  obtain ⟨w,b,hb⟩ := locate u r
  obtain ⟨S,T,m,t⟩ := both_all hi u o w
  refine ⟨b,S,T,?_,t⟩
  intro X hx
  exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,ha X (m X hx).1⟩,hb X (m X hx).2⟩

theorem adaptive_exact (hi : 2 ≤ h) :
    IsLeast {n | Win (@eval h) n univ} (8*h-7) := adaptive_of_start hi (families hi)

#print axioms adaptive_exact

end ATG.ProbeGame
