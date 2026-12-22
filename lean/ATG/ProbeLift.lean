import ATG.ProbeCover
namespace ATG.ProbeGame
open Finset
abbrev I := Fin 3
variable {h : ℕ}
def bit (u : 1 ≤ h) : R h →+* R 1 := ZMod.castHom (pow_dvd_pow 2 u) _
theorem bit_zero (u : 1 ≤ h) (x : R h) : bit u x = 0 ↔ 2 ∣ x := by
  have e : bit u x = (x.val : R 1) := by simpa using map_natCast (bit u) x.val
  rw [e,ZMod.natCast_eq_zero_iff,← val_test _ u,mult_test _ u,pow_one]

theorem bits (a : R 1) : a = 0 ∨ a = 1 :=
  (by decide : ∀ b : R 1, b = 0 ∨ b = 1) a

def proj (u : 1 ≤ h) (x : Pt h) : Pt 1 := (bit u x.1,bit u x.2)
@[simp] theorem proj_pt (u : 1 ≤ h) (i : I) : proj u (pt i) = pt i := by
  fin_cases i <;> simp [pt,proj]

theorem Lpt (v : I → R h) (i : I) : L (pt i) (v 0) (v 1) (v 2) = v i := by
  fin_cases i <;> simp [L,pt]

def tr (T : Table h) : Table h := fun i j => T j i
theorem rev_eval (T : Table h) (x y : Pt h) :
    eval (x,y) (tr T) = eval (y,x) T := by
  simp only [tr,eval,L,AddMonoidHom.coe_mk,ZeroHom.coe_mk]
  ring

def sum3 (v : I → R h) := v 0 + v 1 + v 2
def col (T : Table h) (j : I) := sum3 fun i => T i j
def bump (i : I) (x : Pt h) (t : R h) : Pt h :=
  if i = 1 then (x.1+t,x.2) else (x.1,x.2+t)

theorem bumped (u : 1 ≤ h) (i : I) {x : Pt h} (hx : proj u x = pt i)
    {t : R h} (ht : bit u t = 0) : proj u (bump i x t) = pt i := by
  rw [← hx]
  unfold bump
  split <;> simp [proj,ht]

theorem inc (u : 1 ≤ h) (i : I) {x : Pt h} (hx : proj u x = pt i)
    {t : R h} (ht : bit u t = 0) :
    ∃ a b c : R h, bit u a = 1 ∧ bit u b = 1 ∧ bit u c = 1 ∧
    ∀ r s w, L (bump i x t) r s w = L x r s w + t*(a*r+b*s+c*w) := by
  have two : bit u 2 = 0 := by rw [bit_zero]
  fin_cases i <;> simp [proj,pt] at hx
  · refine ⟨-x.1,2*x.2+t-x.1,x.1,?_,?_,hx.1,?_⟩
    · rw [map_neg,hx.1]; decide
    · simp only [map_sub,map_add,map_mul,two,ht,hx.1,hx.2]; decide
    intro r s w; simp [bump,L]; ring
  · refine ⟨2*x.1+t-x.2,-x.2,x.2,?_,?_,hx.2,?_⟩
    · simp only [map_sub,map_add,map_mul,two,ht,hx.1,hx.2]; decide
    · rw [map_neg,hx.2]; decide
    intro r s w; simp [bump,L]; ring
  · refine ⟨-x.1,2*x.2+t-x.1,x.1,?_,?_,hx.1,?_⟩
    · rw [map_neg,hx.1]; decide
    · simp only [map_sub,map_add,map_mul,two,ht,hx.1,hx.2]; decide
    intro r s w; simp [bump,L]; ring

theorem action (u : 1 ≤ h) (i j : I) {x y : Pt h}
    (hx : proj u x = pt i) (hy : proj u y = pt j) {t : R h} (ht : bit u t = 0)
    (T : Table h) :
    ∃ z, eval (bump i x t,y) T = eval (x,y) T + t*z ∧ bit u z = bit u (col T j) := by
  obtain ⟨a,b,c,ha,hb,hc,e⟩ := inc u i hx ht
  let v := fun k => L y (T k 0) (T k 1) (T k 2)
  have m (k) : bit u (v k) = bit u (T k j) := by
    have p := Lpt (fun l => bit u (T k l)) j
    rw [← hy] at p
    simpa only [v,L,proj,map_add,map_sub,map_mul,map_pow] using p
  refine ⟨a*v 0+b*v 1+c*v 2,e _ _ _,?_⟩
  simp [map_add,map_mul,m,ha,hb,hc,col,sum3]


theorem four_factor (hi : 2 ≤ h) (x : R h) (z : 4*x = 0) : (2:R h)^(h-2) ∣ x := by
  have k : 2^h ∣ 4*x.val := by
    rw [← ZMod.natCast_eq_zero_iff]
    simpa using z
  have e : (2:ℕ)^h = 4*2^(h-2) := by
    rw [show (4:ℕ) = 2^2 by decide, ← pow_add,Nat.add_sub_of_le hi]
  conv_lhs at k => rw [e]
  rw [← mult_test _ (by omega),val_test _ (by omega)]
  exact (Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 4) k)

theorem act4 (hi : 2 ≤ h) (u : 1 ≤ h) (i j : I) {x y : Pt h}
    (hx : proj u x = pt i) (hy : proj u y = pt j) {t : R h} (ht : bit u t = 0)
    (D : Table h) (four : ∀ a b, 4*D a b = 0) :
    eval (bump i x t,y) D = eval (x,y) D + t*col D j := by
  choose T e using fun a b => four_factor hi _ (four a b)
  let M := (2:R h)^(h-2)
  obtain ⟨z,eq,hz⟩ := action u i j hx hy ht T
  have zero : bit u (z-col T j) = 0 := by rw [map_sub,hz,sub_self]
  obtain ⟨r,hr⟩ := (bit_zero u _).mp zero
  obtain ⟨s,hs⟩ := (bit_zero u _).mp ht
  have van : M*4 = 0 := by
    have k : (2:R h)^h = 0 := by
      simpa only [Nat.cast_pow,Nat.cast_ofNat] using (ZMod.natCast_self (2^h))
    unfold M
    rw [show (4:R h) = 2^2 by ring,← pow_add,Nat.sub_add_cancel hi,k]
  have eqd : D = fun a b => M*T a b := funext fun a => funext (e a)
  rw [eqd,eval_scale,eval_scale,eq]
  have ec : col (fun a b => M*T a b) j = M*col T j := by simp [col,sum3,mul_add]
  rw [ec]
  apply sub_eq_zero.mp
  calc
    _ = M*t*(z-col T j) := by ring
    _ = M*4*s*r := by rw [hr,hs]; ring
    _ = 0 := by rw [van,zero_mul,zero_mul]


def Kills (X D : Table h) := ∀ q, eval q X = 0 → eval q D = 0

theorem on_four (hi : 2 ≤ h) (u : 1 ≤ h) (X D : Table h)
    (kill : Kills X D) (four : ∀ a b, 4*D a b = 0)
    (i j : I) (odd : bit u (col X j) = 1) {x y : Pt h}
    (hx : proj u x = pt i) (hy : proj u y = pt j)
    (hx4 : 4 ∣ eval (x,y) X) : eval (x,y) D = 0 := by
  suffices ∀ k : ℕ, 2 ≤ k → k ≤ h → ∀ z : Pt h, proj u z = pt i →
      (2:R h)^k ∣ eval (z,y) X → eval (z,y) D = 0 by
    exact this 2 le_rfl hi x hx (by rw [show (2:R h)^2 = 4 by ring]; exact hx4)
  intro k hk kh
  revert hk
  induction kh using Nat.decreasingInduction with
  | self =>
    intro _ z _ dz
    have van : (2:R h)^h = 0 := by
      simpa only [Nat.cast_pow,Nat.cast_ofNat] using (ZMod.natCast_self (2^h))
    rw [van,zero_dvd_iff] at dz
    exact kill _ dz
  | of_succ k lt ih =>
    intro hk z hz dz
    let t := -eval (z,y) X
    have dv : (2:R h)^k ∣ t := dvd_neg.mpr dz
    have ht := (bit_zero u t).mpr ((dvd_pow_self _ (by omega : k ≠ 0)).trans dv)
    obtain ⟨v,eq,hv⟩ := action u i j hz hy ht X
    have nxt : (2:R h)^(k+1) ∣ eval (bump i z t,y) X := by
      rw [eq,show eval (z,y) X + t*v = t*(v-1) by unfold t; ring,pow_succ]
      exact mul_dvd_mul dv ((bit_zero u _).mp (by rw [map_sub,hv,odd,map_one,sub_self]))
    have done := ih (by omega) _ (bumped u i hz ht) nxt
    rw [act4 hi u i j hz hy ht D four] at done
    have dt : 4 ∣ t := by rw [show (4:R h) = 2^2 by ring]; exact (pow_dvd_pow _ hk).trans dv
    obtain ⟨r,hr⟩ := dt
    have w : t*col D j = 0 := by
      rw [hr,mul_comm (4:R h),mul_assoc]
      simp [col,sum3,mul_add,four]
    rwa [w,add_zero] at done


theorem vanish4 (u : 1 ≤ h) {a b : R h} (ha : bit u a = 0) (hb : bit u b = 0) :
    4 ∣ a*b := by
  rw [show (4:R h) = 2*2 by ring]
  exact mul_dvd_mul ((bit_zero u _).mp ha) ((bit_zero u _).mp hb)

theorem rootEq (hi : 2 ≤ h) (u : 1 ≤ h) (X D : Table h)
    (kill : Kills X D) (four : ∀ a b, 4*D a b = 0)
    (i j : I) (odd : bit u (col X j) = 1) {y : Pt h}
    (hy : proj u y = pt j) (ev : bit u (eval (pt i,y) X) = 0) :
    eval (pt i,y) D = eval (pt i,y) X * col D j := by
  let t := -eval (pt i,y) X
  have ht : bit u t = 0 := by simp [t,ev]
  obtain ⟨v,eq,hv⟩ := action u i j (proj_pt u i) hy ht X
  have dx : 4 ∣ eval (bump i (pt i) t,y) X := by
    rw [eq,show eval (pt i,y) X + t*v = t*(v-1) by unfold t; ring]
    exact vanish4 u ht (by rw [map_sub,hv,odd,map_one,sub_self])
  have e := on_four hi u X D kill four i j odd (bumped u i (proj_pt u i) ht) hy dx
  rw [act4 hi u i j (proj_pt u i) hy ht D four] at e
  simpa only [t,neg_mul,← sub_eq_add_neg,sub_eq_zero] using e

theorem tangent (hi : 2 ≤ h) (u : 1 ≤ h) (X D : Table h)
    (kill : Kills X D) (four : ∀ a b, 4*D a b = 0)
    (i j : I) (odd : bit u (col X j) = 1) (ev : bit u (X i j) = 0) :
    D i j = X i j * col D j ∧ 2*D i j = 0 ∧
      2*col (tr D) i = (if bit u (col (tr X) i) = 0 then 0 else 2*col D j) := by
  have eq := rootEq hi u X D kill four i j odd (proj_pt u j) (by rwa [sample])
  rw [sample,sample] at eq
  have ht : bit u 2 = 0 := (bit_zero u _).mpr (dvd_refl _)
  have z : 4*col D j = 0 := by simp [col,sum3,mul_add,four]
  have aux (a : R h) (ha : bit u a = 0) : 2*a*col D j = 0 := by
    obtain ⟨r,hr⟩ := vanish4 u ht ha
    rw [hr,mul_comm (4:R h),mul_assoc,z,mul_zero]
  refine ⟨eq,by rw [eq,← mul_assoc]; exact aux _ ev,?_⟩
  obtain ⟨v,e,hv⟩ := action u j i (proj_pt u j) (proj_pt u i) ht (tr X)
  rw [rev_eval,rev_eval,sample] at e
  have p := act4 hi u j i (proj_pt u j) (proj_pt u i) ht (tr D) (fun a b => four b a)
  rw [rev_eval,rev_eval,sample] at p
  have s := rootEq hi u X D kill four i j odd (bumped u j (proj_pt u j) ht)
    (by rw [e,map_add,map_mul,ht,zero_mul,add_zero,ev])
  rw [p,e,add_mul,← eq,add_right_inj] at s
  rw [s,← hv]
  split
  · exact aux _ (by assumption)
  next ne =>
    have r := aux (v-1) (by rw [map_sub,map_one,(bits _).resolve_left ne,sub_self])
    rwa [mul_sub,sub_mul,mul_one,sub_eq_zero] at r

#print axioms tangent

abbrev Tri (a b c : I) := a ≠ b ∧ a ≠ c ∧ b ≠ c

theorem third (a b : I) (ne : a ≠ b) : ∃ c, Tri a b c :=
  (by decide : ∀ a b : I, a ≠ b → ∃ c, Tri a b c) a b ne

theorem sumTri (v : I → R h) {a b c : I} (dist : Tri a b c) :
    sum3 v = v a + v b + v c := by
  fin_cases a <;> fin_cases b <;> fin_cases c <;> simp [Tri] at dist <;>
    simp [sum3] <;> abel

structure Pattern where
  r : I
  s : I
  a : I
  b : I
  c : I
  rs : r ≠ s
  abc : Tri a b c

def Pattern.mark (p : Pattern) (i j : I) : R 1 :=
  if (i=p.r ∧ (j=p.a ∨ j=p.b)) ∨ (i=p.s ∧ j=p.c) then 1 else 0

theorem shape (u : 1 ≤ h) (X : Table h) (p : Pattern)
    (pat : ∀ i j, bit u (X i j) = p.mark i j) :
    (∀ j, bit u (col X j) = 1) ∧ bit u (col (tr X) p.r) = 0 ∧
      bit u (col (tr X) p.s) = 1 := by
  obtain ⟨t,ht⟩ := third _ _ p.rs
  have ⟨rs,rt,st⟩ := ht
  have ⟨ab,ac,bc⟩ := p.abc
  constructor
  · intro j
    have allj : j=p.a ∨ j=p.b ∨ j=p.c :=
      (by decide : ∀ a b c j : I, (a ≠ b ∧ a ≠ c ∧ b ≠ c) → j=a ∨ j=b ∨ j=c) _ _ _ _ p.abc
    unfold col
    rw [sumTri _ ht]
    rcases allj with rfl|rfl|rfl <;>
      simp [pat,Pattern.mark,rs,Ne.symm rs,Ne.symm rt,Ne.symm st,ac,bc,Ne.symm ac,Ne.symm bc]
  unfold col
  rw [sumTri _ p.abc,sumTri _ p.abc]
  simp [tr,pat,Pattern.mark,rs,Ne.symm rs,ac,bc,Ne.symm ac,Ne.symm bc]
  decide

def Tight (D : Table h) (p : Pattern) :=
  (∀ i j, 2*D i j = 0) ∧ (∀ i j, p.mark i j = 0 → D i j = 0)

theorem rigid4 (hi : 2 ≤ h) (u : 1 ≤ h) (X D : Table h) (p : Pattern)
    (pat : ∀ i j, bit u (X i j) = p.mark i j) (kill : Kills X D)
    (pivot : D p.r p.a = 0 ∨ D p.r p.b = 0 ∨ D p.s p.c = 0)
    (four : ∀ i j, 4*D i j = 0) : Tight D p := by
  obtain ⟨odd,r0,s1⟩ := shape u X p pat
  obtain ⟨t,ht⟩ := third _ _ p.rs
  have ⟨rs,rt,st⟩ := ht
  have ⟨ab,ac,bc⟩ := p.abc
  have step (i j) (e : p.mark i j = 0) :=
    tangent hi u X D kill four i j (odd j) ((pat i j).trans e)
  have ev (i j) (e : p.mark i j = 0) := (step i j e).2.1
  have rc := step p.r p.c (by simp [Pattern.mark,rs,Ne.symm ac,Ne.symm bc])
  have sa := step p.s p.a (by simp [Pattern.mark,Ne.symm rs,ac])
  have sb := ev p.s p.b (by simp [Pattern.mark,Ne.symm rs,bc])
  have ta := ev t p.a (by simp [Pattern.mark,Ne.symm rt,Ne.symm st])
  have x := rc.2.2
  have y := sa.2.2
  rw [r0,if_pos rfl,col,sumTri _ p.abc,mul_add,mul_add] at x
  rw [s1,if_neg (by decide : (1:R 1) ≠ 0),col,col,sumTri _ p.abc,sumTri _ ht,
      mul_add,mul_add,mul_add,mul_add] at y
  simp only [tr,rc.2.1,add_zero] at x
  simp only [tr,sa.2.1,sb,ta,zero_add,add_zero] at y
  have za : 2*D p.r p.a = 0 := by
    rcases pivot with e|e|e
    · rw [e,mul_zero]
    · simpa [e] using x
    · simpa [e] using y.symm
  have zb : 2*D p.r p.b = 0 := by simpa [za] using x
  have zc : 2*D p.s p.c = 0 := y.trans za
  have allD (i j) : 2*D i j = 0 := by
    by_cases m : (i=p.r ∧ (j=p.a ∨ j=p.b)) ∨ (i=p.s ∧ j=p.c)
    · rcases m with ⟨rfl,rfl|rfl⟩|⟨rfl,rfl⟩
      · exact za
      · exact zb
      · exact zc
    exact ev _ _ (if_neg m)
  refine ⟨allD,?_⟩
  intro i j e
  obtain ⟨k,hk⟩ := (bit_zero u _).mp ((pat i j).trans e)
  rw [(step i j e).1,hk,mul_comm (2:R h),mul_assoc]
  simp [col,sum3,mul_add,allD]


theorem rigid (hi : 2 ≤ h) (u : 1 ≤ h) (X D : Table h) (p : Pattern)
    (pat : ∀ i j, bit u (X i j) = p.mark i j) (kill : Kills X D)
    (pivot : D p.r p.a = 0 ∨ D p.r p.b = 0 ∨ D p.s p.c = 0) :
    Tight D p := by
  suffices ∀ n : ℕ, ∀ Z : Table h, Kills X Z →
      (Z p.r p.a = 0 ∨ Z p.r p.b = 0 ∨ Z p.s p.c = 0) →
      (∀ i j, (2:R h)^n*Z i j = 0) → Tight Z p by
    have van : (2:R h)^h = 0 := by
      simpa only [Nat.cast_pow,Nat.cast_ofNat] using (ZMod.natCast_self (2^h))
    exact this h D kill pivot (by simp [van])
  intro n
  induction n with
  | zero =>
    intro Z _ _ e
    simp only [pow_zero,one_mul] at e
    exact ⟨by simp [e],fun i j _ => e i j⟩
  | succ n ih =>
    intro Z hz hp he
    have k : Kills X (fun i j => 2*Z i j) := by
      intro q eq
      rw [eval_scale,hz q eq,mul_zero]
    have l := ih _ k (by rcases hp with e|e|e <;> simp [e])
      (fun i j => by rw [← mul_assoc,← pow_succ]; exact he i j)
    exact rigid4 hi u X Z p pat hz hp (fun i j => by
      rw [show (4:R h) = 2*2 by ring,mul_assoc]; exact l.1 i j)

theorem full_val (x : R h) : h ≤ val x ↔ x = 0 := by
  have van : (2:R h)^h = 0 := by
    simpa only [Nat.cast_pow,Nat.cast_ofNat] using (ZMod.natCast_self (2^h))
  rw [mult_test _ le_rfl,van,zero_dvd_iff]

theorem small_shape (hi : 2 ≤ h) (u : 1 ≤ h) (p : Pattern) (U : Finset (Table h))
    (pat : ∀ X ∈ U, ∀ i j, bit u (X i j) = p.mark i j)
    (pivot : ∀ X ∈ U, ∀ Y ∈ U,
      X p.r p.a = Y p.r p.a ∨ X p.r p.b = Y p.r p.b ∨ X p.s p.c = Y p.s p.c)
    (flat : Flat (@eval h) U)
    (fix : (∀ X ∈ U, X p.r p.a = 1) ∨ (∀ X ∈ U, X p.s p.c = 1)) : U.card ≤ 4 := by
  let f := fun X : ↥U => if ∀ Z ∈ U, Z p.r p.a = 1 then X.val p.s p.c else X.val p.r p.a
  let g := fun X : ↥U => X.val p.r p.b
  have hd (X Y : ↥U) : Tight (X.val-Y.val) p := by
    apply rigid hi u X.val _ p (pat X.val X.property)
    · intro q eq
      have e := flat X.val X.property Y.val Y.property q
      unfold ans at e
      rw [map_sub,eq,sub_eq_zero]
      exact ((full_val _).mp (by rw [← e]; exact (full_val _).mpr eq)).symm
    · simpa only [Pi.sub_apply,sub_eq_zero] using pivot _ X.property _ Y.property
  have doub (X Y : ↥U) (i j) : 2*X.val i j = 2*Y.val i j := by
    rw [← sub_eq_zero,← mul_sub]; exact (hd X Y).1 i j
  have dm (x y : R h) (e : 2*x = 2*y) :
      2*x.val % (2*2^(h-1)) = 2*y.val % (2*2^(h-1)) := by
    rw [← pow_succ',Nat.sub_add_cancel u,← ZMod.val_natCast,← ZMod.val_natCast]
    simp [e]
  rw [← Fintype.card_coe]
  have lim (x : R h) : x.val < 2*2^(h-1) := by
    rw [← pow_succ',Nat.sub_add_cancel u]; exact ZMod.val_lt _
  refine ATG.ReviewBounds.fibre_bound (X := ↥U) (2^(h-1)) (fun X => (f X).val)
    (fun X => (g X).val) (fun _ => lim _) (fun _ => lim _) ?_ ?_ ?_
  · intro X Y
    apply dm
    unfold f
    split <;> apply doub
  · exact fun X Y => dm _ _ (doub X Y _ _)
  intro X Y a b
  have ef : f X = f Y := by simpa using congrArg (fun n : ℕ => (n:R h)) a
  have eg : X.val p.r p.b = Y.val p.r p.b := by
    simpa [g] using congrArg (fun n : ℕ => (n:R h)) b
  have both : X.val p.r p.a = Y.val p.r p.a ∧ X.val p.s p.c = Y.val p.s p.c := by
    unfold f at ef
    split at ef
    next e => exact ⟨(e _ X.property).trans (e _ Y.property).symm,ef⟩
    next e =>
      have t := fix.resolve_left e
      exact ⟨ef,(t _ X.property).trans (t _ Y.property).symm⟩
  apply Subtype.ext
  funext i j
  by_cases m : (i=p.r ∧ (j=p.a ∨ j=p.b)) ∨ (i=p.s ∧ j=p.c)
  · rcases m with ⟨rfl,rfl|rfl⟩|⟨rfl,rfl⟩
    · exact both.1
    · exact eg
    · exact both.2
  exact sub_eq_zero.mp ((hd X Y).2 i j (if_neg m))

end ATG.ProbeGame
