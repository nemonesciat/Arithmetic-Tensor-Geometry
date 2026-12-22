import ATG.ProbeGrid
namespace ATG.ProbeGame
open Finset
variable {h : ℕ}

theorem val_test (z : R h) {k : ℕ} (hk : k ≤ h) :
    k ≤ val z ↔ (2:ℕ)^k ∣ z.val := by
  rw [spec,and_iff_right hk]
  exact_mod_cast (Iff.rfl : (2:ℕ)^k ∣ z.val ↔ (2:ℕ)^k ∣ z.val)

theorem mult_test (z : R h) {k : ℕ} (hk : k ≤ h) :
    k ≤ val z ↔ (2:R h)^k ∣ z := by
  rw [val_test z hk]
  constructor
  · rintro ⟨m,hm⟩
    refine ⟨(m:R h),?_⟩
    simpa using congrArg (fun a : ℕ => (a:R h)) hm
  · rintro ⟨x,rfl⟩
    rw [ZMod.val_mul]
    apply (Nat.dvd_mod_iff (pow_dvd_pow 2 hk)).mpr
    apply dvd_mul_of_dvd_left
    rw [show (2:R h)^k = ((2^k:ℕ):R h) by simp,ZMod.val_natCast]
    exact (Nat.dvd_mod_iff (pow_dvd_pow 2 hk)).mpr (dvd_refl _)

theorem unit_val (u : (R h)ˣ) (x : R h) : val ((u:R h)*x) = val x := by
  have inc (v : (R h)ˣ) (z : R h) : val z ≤ val ((v:R h)*z) := by
    rw [mult_test _ (bound z)]
    exact dvd_mul_of_dvd_right ((mult_test z (bound z)).mp le_rfl) _
  exact le_antisymm (by simpa using inc u⁻¹ (↑u*x)) (inc u x)

theorem pivot_unit (z : R h) : ∃ u : (R h)ˣ, ↑u*z = 2^(val z) := by
  obtain ⟨m,hm⟩ := (val_test z (bound z)).mp le_rfl
  have e : z = (2:R h)^(val z)*m := by
    simpa using congrArg (fun a : ℕ => (a:R h)) hm
  by_cases top : val z = h
  · have zero : (2:R h)^h = 0 := by
      simpa only [Nat.cast_pow,Nat.cast_ofNat] using (ZMod.natCast_self (2^h))
    exact ⟨1,by rw [Units.val_one,one_mul,top,zero]; rw [top,zero,zero_mul] at e; exact e⟩
  have lt := lt_of_le_of_ne (bound z) top
  have odd : ¬ 2 ∣ m := by
    intro ev
    have u := (val_test z lt).mpr (by rw [hm,pow_succ]; exact mul_dvd_mul_left _ ev)
    omega
  let u : (R h)ˣ := ZMod.unitOfCoprime m
    ((Nat.prime_two.coprime_iff_not_dvd.mpr odd).symm.pow_right h)
  have ue : (u:R h) = m := ZMod.coe_unitOfCoprime _ _
  refine ⟨u⁻¹,?_⟩
  calc
    _ = (↑u⁻¹ : R h) * ((2:R h)^(val z) * ↑u) := by
      exact congrArg ((↑u⁻¹:R h) * ·) (by rw [ue]; exact e)
    _ = _ := by rw [mul_comm _ (u:R h),← mul_assoc,Units.inv_mul,one_mul]

def red (hi : 2 ≤ h) : R h →+* R 2 := ZMod.castHom (pow_dvd_pow 2 hi) _

theorem reduce_val (hi : 2 ≤ h) (z : R h) :
    val (red hi z) = min 2 (val z) := by
  have t (k : ℕ) (hk : k ≤ 2) : k ≤ val (red hi z) ↔ k ≤ val z := by
    rw [val_test _ hk,val_test _ (hk.trans hi)]
    have e : red hi z = (z.val : R 2) := by
      simpa using (map_natCast (red hi) z.val)
    rw [e,ZMod.val_natCast]
    exact Nat.dvd_mod_iff (pow_dvd_pow 2 hk)
  have a := bound (red hi z)
  exact le_antisymm (le_min a ((t _ a).mp le_rfl))
    ((t _ (min_le_left _ _)).mpr (min_le_right _ _))

theorem invisible (hi : 2 ≤ h) (x y : R h) (eq : min 2 (val x) = min 2 (val y)) :
    val (x + 2^(h-2)*(y-x)) = val x := by
  have common : (2:R h) ∣ y-x := by
    have er : val (red hi x) = val (red hi y) := by rw [reduce_val,reduce_val,eq]
    have ev : even4 (red hi y-red hi x) := by
      rw [bucket_val,bucket_val] at er
      exact (by decide : ∀ a b : R 2, bucket a = bucket b → even4 (b-a)) _ _ er
    have lev : 1 ≤ val (red hi (y-x)) := by
      rw [map_sub,bucket_val]
      unfold bucket
      split_ifs <;> decide
    rw [reduce_val] at lev
    simpa using (mult_test (y-x) (show 1 ≤ h by omega)).mp (by omega)
  by_cases zero : val x = 0
  · have nv : ¬ (2:R h) ∣ x := by
      simpa using (mt (mult_test x (show 1 ≤ h by omega)).mpr (by omega))
    have no : ¬ 1 ≤ val (x+2^(h-2)*(y-x)) := by
      rw [mult_test _ (by omega),pow_one,dvd_add_left (dvd_mul_of_dvd_right common _)]
      exact nv
    omega
  have er : val (red hi x) = val (red hi y) := by rw [reduce_val,reduce_val,eq]
  have pos : 1 ≤ val (red hi x) := by rw [reduce_val]; omega
  rw [bucket_val] at pos
  rw [bucket_val,bucket_val] at er
  have equal : red hi x = red hi y :=
    (by decide : ∀ a b : R 2, 1 ≤ bucket a → bucket a = bucket b → a=b) _ _ pos er
  have t : 2 ≤ val (red hi (y-x)) := by rw [map_sub,equal,sub_self,bucket_val]; decide
  rw [reduce_val] at t
  obtain ⟨c,hc⟩ := (mult_test (y-x) hi).mp (by omega)
  have van : (2:R h)^h = 0 := by simpa only [Nat.cast_pow,Nat.cast_ofNat] using (ZMod.natCast_self (2^h))
  rw [hc,← mul_assoc,← pow_add,Nat.sub_add_cancel hi,van,zero_mul,add_zero]


def scale {h} (T : Table h) := (2^(h-2):ℕ) • T

theorem eval_scale (u : R h) (T : Table h) (q : Pt h × Pt h) :
    eval q (fun i j => u*T i j) = u*eval q T := by
  have e (x : Pt h) (a b c : R h) : L x (u*a) (u*b) (u*c) = u * L x a b c := by
    unfold L
    ring
  simp only [eval,AddMonoidHom.coe_mk,ZeroHom.coe_mk,e]

theorem all_low (hi : 2 ≤ h) (x y : Table h) (q : Pt h × Pt h)
    (agree : ∀ i j, val (x i j) = val (y i j)) :
    min 2 (val (eval q x)) = min 2 (val (eval q y)) := by
  have a (i j) : val (red hi (x i j)) = val (red hi (y i j)) := by
    rw [reduce_val,reduce_val,agree]
  let rx := fun z : Pt h => (red hi z.1,red hi z.2)
  have row (i : Fin 3) := slot2 (rx q.2) _ _ _ _ _ _ (a i 0) (a i 1) (a i 2)
  have e := slot2 (rx q.1) _ _ _ _ _ _ (row 0) (row 1) (row 2)
  rw [← reduce_val hi,← reduce_val hi]
  simpa [eval,L,rx] using e

theorem thickness (hi : 2 ≤ h) (S : Finset (Table h)) (m : Moves S S)
    (agree : ∀ x ∈ S, ∀ y ∈ S, ∀ i j, val (x i j) = val (y i j)) :
    Thick (@eval h) S (S.image scale).card := by
  intro x hx
  let f := fun z : Table h => z - scale x + x
  have move (y) (hy : y ∈ S) (n : ℕ) : n • (y-x) + x ∈ S := by
    induction n with
    | zero => simpa using hx
    | succ n ih =>
      rw [succ_nsmul,add_assoc,sub_add_cancel]
      have := m _ ih _ hx _ hy
      rwa [add_sub_cancel_right] at this
  have fk (y : Table h) : f (scale y) = (2^(h-2):ℕ) • (y-x) + x := by
    simp [f,scale,smul_sub]
  have eq (z) (hz : z ∈ (S.image scale).image f) (q) :
      ans (@eval h) q z = ans (@eval h) q x := by
    obtain ⟨t,ht,rfl⟩ := mem_image.mp hz
    obtain ⟨y,hy,rfl⟩ := mem_image.mp ht
    unfold ans
    rw [fk,map_add,map_nsmul,map_sub,add_comm]
    simpa [nsmul_eq_mul] using invisible hi (eval q x) (eval q y) (all_low hi x y q (agree x hx y hy))
  refine ⟨(S.image scale).image f,?_,?_,?_,?_⟩
  · intro z hz
    obtain ⟨t,ht,rfl⟩ := mem_image.mp hz
    obtain ⟨y,hy,rfl⟩ := mem_image.mp ht
    rw [fk]
    exact move y hy _
  · exact mem_image.mpr ⟨scale x,mem_image_of_mem scale hx,by simp [f]⟩
  · exact fun z hz t ht q => (eq z hz q).trans (eq t ht q).symm
  · exact (card_image_of_injective _ (show Function.Injective f by
      intro u v a; simpa only [f,add_left_inj,sub_left_inj] using a)).ge


theorem scale_inj (hi : 2 ≤ h) (a b : R h)
    (eq : (2^(h-2):ℕ) • a = (2^(h-2):ℕ) • b)
    (top : a.val/4 = b.val/4) : a = b := by
  have mul (z : R h) : ((2^(h-2):ℕ) • z).val = 2^(h-2)*(z.val%4) := by
    rw [nsmul_eq_mul,← ZMod.natCast_zmod_val z, ← Nat.cast_mul,ZMod.val_natCast]
    have t : 2^h = (2:ℕ)^(h-2)*4 := by
      calc
        _ = 2^(h-2+2) := by rw [Nat.sub_add_cancel hi]
        _ = _ := pow_add _ _ _
    conv_lhs => rhs; rw [t]
    rw [ZMod.natCast_zmod_val]
    exact Nat.mul_mod_mul_left _ _ _
  have e := congrArg ZMod.val eq
  rw [mul,mul] at e
  have same := Nat.eq_of_mul_eq_mul_left (show 0 < (2:ℕ)^(h-2) by positivity) e
  have v : a.val = b.val := by omega
  simpa using congrArg (fun n : ℕ => (n : R h)) v

abbrev Rest := {p : Fin 3 × Fin 3 // p ≠ (0,0)}

theorem size_bound (hi : 2 ≤ h) (S : Finset (Table h))
    (fixed : ∀ x ∈ S, ∀ y ∈ S, x 0 0 = y 0 0) :
    S.card ≤ (S.image scale).card * 2^(8*(h-2)) := by
  let top : Table h → Rest → Fin (2^(h-2)) := fun x p =>
    ⟨(x p.val.1 p.val.2).val / 4, by
      apply (Nat.div_lt_iff_lt_mul (by decide : 0 < 4)).mpr
      have t : (2:ℕ)^(h-2)*4 = 2^h := by
        rw [show (4:ℕ) = 2^2 by decide,← pow_add,Nat.sub_add_cancel hi]
      rw [t]
      exact ZMod.val_lt _⟩
  let key : (↥S) → (↥(S.image scale)) × (Rest → Fin (2^(h-2))) :=
    fun x => (⟨scale x.val,mem_image_of_mem _ x.property⟩,top x.val)
  have inj : Function.Injective key := by
    rintro ⟨x,hx⟩ ⟨y,hy⟩ e
    have f : scale x = scale y := congrArg (fun a => a.1.val) e
    have z : top x = top y := congrArg Prod.snd e
    apply Subtype.ext
    change x = y
    funext i j
    by_cases a : (i,j) = ((0:Fin 3), (0:Fin 3))
    · simp only [Prod.mk.injEq] at a
      rw [a.1,a.2]
      exact fixed x hx y hy
    apply scale_inj hi
    · exact congrFun (congrFun f i) j
    · exact congrArg Fin.val (congrFun z ⟨(i,j),a⟩)
  have rest : Fintype.card Rest = 8 := by decide
  have k := Fintype.card_le_of_injective key inj
  rw [Fintype.card_prod,Fintype.card_fun,rest,Fintype.card_fin,← pow_mul,Nat.mul_comm (h-2),
    Fintype.card_coe,Fintype.card_coe] at k
  exact k

theorem cover_all (hi : 2 ≤ h) : SampleCover h := by
  intro U agree
  by_cases n : U.Nonempty
  · obtain ⟨c,hc⟩ := n
    let S := univ.filter fun x : Table h =>
      x 0 0 = 2^(val (c 0 0)) ∧ ∀ i j, val (x i j) = val (c i j)
    have get (x) (hx : x ∈ S) := (mem_filter.mp hx).2
    have m : Moves S S := by
      intro x hx y hy z hz
      refine mem_filter.mpr ⟨mem_univ _,?_,?_⟩
      · simp [(get x hx).1,(get y hy).1,(get z hz).1]
      intro i j
      have p := (get x hx).2 i j
      have q := (get y hy).2 i j
      have r := (get z hz).2 i j
      exact (same _ _ _ (p.trans r.symm) (q.trans r.symm)).trans r
    refine ⟨S,_,m,thickness hi S m ?_,size_bound hi S ?_,?_⟩
    · exact fun x hx y hy i j => ((get x hx).2 i j).trans ((get y hy).2 i j).symm
    · exact fun x hx y hy => (get x hx).1.trans (get y hy).1.symm
    intro x hx
    obtain ⟨u,hu⟩ := pivot_unit (x 0 0)
    refine ⟨fun i j => (u:R h)*x i j,mem_filter.mpr ⟨mem_univ _,?_,?_⟩,?_⟩
    · rw [agree 0 0 x hx c hc] at hu
      exact hu
    · exact fun i j => (unit_val u (x i j)).trans (agree i j x hx c hc)
    intro q
    unfold ans
    rw [eval_scale,unit_val]
  · rw [not_nonempty_iff_eq_empty.mp n]
    exact ⟨∅,0,by simp [Moves],by simp [Thick],by simp,by simp⟩

theorem adaptive_upper (hi : 2 ≤ h) : Win (@eval h) (8*h-7) univ := by
  rw [show 8*h-7 = 9+8*(h-2) by omega]
  exact nine_then_adapt (cover_all hi)

#print axioms adaptive_upper

theorem adaptive_of_start (hi : 2 ≤ h) (families : Start (@eval h) univ) :
    IsLeast {n | Win (@eval h) n univ} (8*h-7) :=
  adaptive_of_certificates hi (cover_all hi) families
#print axioms adaptive_of_start
end ATG.ProbeGame
