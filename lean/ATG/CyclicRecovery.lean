import ATG.SelfEncoding
import Mathlib.Algebra.Polynomial.Degree.SmallDegree

/- General exponent triples. Reuse the leading-exponent argument of TernaryValuation. -/
namespace ATG.Cyclic
noncomputable section
open Polynomial ATG.Valuation ATG.Ternary Filter Topology
variable {K R : Type} [CommRing K] [IsDomain K] [CommRing R]
variable {ρ : R →+* Tri K} {p : R}

def evolve (p : R) (a h b : ℕ) (f : R × R × R) : R × R × R :=
  (row p a b f.1 f.2.2, row p h a f.2.1 f.1, row p b h f.2.2 f.2.1)

def cert (ρ : R →+* Tri K) (p : R) (a h b : ℕ) (f : R × R × R) (w : ℕ × ℕ × ℕ) : Prop :=
  ∃ (u v t : ℕ) (x y z : R), f = (p^u*x,p^v*y,p^t*z) ∧ w = (a+u,h+v,b+t) ∧
  ρ x ≠ 0 ∧ ρ y ≠ 0 ∧ ρ z ≠ 0 ∧
  det ((lexW K).wt (ρ x)) ((lexW K).wt (ρ y)) ((lexW K).wt (ρ z)) ≠ 0

theorem advance {a h b : ℕ} (ha : 0 < a) (hh : 0 < h) (hb : 0 < b) (hp : ρ p = 0)
    {f : R × R × R} {w : ℕ × ℕ × ℕ} (witness : cert ρ p a h b f w) :
    cert ρ p a h b (evolve p a h b f) (Ternary.step w) := by
  obtain ⟨u,v,t,x,y,z,rfl,rfl,hx,hy,hz,hd⟩ := witness
  obtain ⟨d1,d2,d3⟩ := distinct hd
  obtain ⟨x',ex,nx,ax⟩ := normRow hp a b u t hb x z hx hz d1
  obtain ⟨y',ey,ny,ay⟩ := normRow hp h a v u ha y x hy hx d2
  obtain ⟨z',ez,nz,az⟩ := normRow hp b h t v hh z y hz hy d3
  exact ⟨_,_,_,x',y',z',Prod.ext ex (Prod.ext ey ez),
    by simp only [Ternary.step,Prod.mk.injEq]; omega, nx,ny,nz,survives hd ax ay az⟩

theorem exact_step (K : Type) [CommRing K] [IsDomain K]
    (p a h b n : ℕ) (hK : (p : K) = 0) (ha : 0 < a) (hh : 0 < h) (hb : 0 < b) :
    cert (reduce K) (p : Tri ℤ) a h b ((evolve (p : Tri ℤ) a h b)^[n] (indets ℤ))
      (Ternary.step^[n] (a,h,b)) := by
  have hp : reduce K (p : Tri ℤ) = 0 := by
    rw [map_natCast]
    rw [← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast, hK]; simp
  induction n with
  | zero =>
    refine ⟨0,0,0,X,C X,C (C X),by simp [indets],by simp,?_⟩
    have x : reduce K X = X := Polynomial.map_X (mapRingHom (mapRingHom (Int.castRingHom K)))
    have y : reduce K (C X) = C X := by
      change Polynomial.map (mapRingHom (mapRingHom (Int.castRingHom K))) (C X) = C X
      rw [Polynomial.map_C]
      exact congrArg C (Polynomial.map_X (mapRingHom (Int.castRingHom K)))
    have z : reduce K (C (C X)) = C (C X) := by
      change Polynomial.map (mapRingHom (mapRingHom (Int.castRingHom K))) (C (C X)) = C (C X)
      rw [Polynomial.map_C]
      apply congrArg C
      change Polynomial.map (mapRingHom (Int.castRingHom K)) (C X) = C X
      rw [Polynomial.map_C]
      exact congrArg C (Polynomial.map_X (Int.castRingHom K))
    rw [x,y,z]
    simp [lexW,extend,base,det]
  | succ n ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply']
    exact advance ha hh hb hp ih

theorem valuation_recurrence (K : Type) [CommRing K] [IsDomain K]
    (p a h b n : ℕ) (hp : 0 < p) (hK : (p : K) = 0) (ha : 0 < a) (hh : 0 < h) (hb : 0 < b) :
    let P : Tri ℤ := p
    let f := (evolve P a h b)^[n] (indets ℤ)
    ∃ u v t : ℕ, Ternary.step^[n] (a,h,b) = (a+u,h+v,b+t) ∧
      (P^u ∣ f.1 ∧ ¬ P^(u+1) ∣ f.1) ∧ (P^v ∣ f.2.1 ∧ ¬ P^(v+1) ∣ f.2.1) ∧
      (P^t ∣ f.2.2 ∧ ¬ P^(t+1) ∣ f.2.2) := by
  obtain ⟨u,v,t,x,y,z,ef,ew,hx,hy,hz,_⟩ := exact_step K p a h b n hK ha hh hb
  have hn : (p : Tri ℤ) ≠ 0 := by
    rw [← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast]
    simp [hp.ne']
  have hr : reduce K (p : Tri ℤ) = 0 := by
    rw [map_natCast, ← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast,
      ← Polynomial.C_eq_natCast, hK]; simp
  refine ⟨u,v,t,ew,?_⟩
  rw [ef]
  exact ⟨content hn hr hx u,content hn hr hy v,content hn hr hz t⟩

def cost (m d c n : ℕ) : ℕ :=
  let w := step^[n] (m,m+d,m+c)
  low (w.1-m,w.2.1-(m+d),w.2.2-(m+c))

def common (p m d c n j : ℕ) : Prop :=
  let P : Tri ℤ := p
  let f := (evolve P m (m+d) (m+c))^[n] (indets ℤ)
  P^j ∣ f.1 ∧ P^j ∣ f.2.1 ∧ P^j ∣ f.2.2

theorem exact_cost (p m d c n : ℕ) (hp : p.Prime) (hm : 0 < m) :
    common p m d c n (cost m d c n) ∧ ¬ common p m d c n (cost m d c n+1) := by
  letI : Fact p.Prime := ⟨hp⟩
  obtain ⟨u,v,t,hw,⟨hu,nu⟩,⟨hv,nv⟩,⟨ht,nt⟩⟩ :=
    valuation_recurrence (ZMod p) p m (m+d) (m+c) n hp.pos (ZMod.natCast_self p)
      hm (by omega) (by omega)
  have he : cost m d c n = min u (min v t) := by
    unfold cost
    rw [hw]
    simp [low]
  rw [he]
  constructor
  · exact ⟨dvd_trans (pow_dvd_pow _ (by omega)) hu,
      dvd_trans (pow_dvd_pow _ (by omega)) hv, dvd_trans (pow_dvd_pow _ (by omega)) ht⟩
  · rintro ⟨x,y,z⟩
    by_cases h : u ≤ min v t
    · apply nu; rw [min_eq_left h] at x; exact x
    rw [min_eq_right (by omega : min v t ≤ u)] at y z
    rcases le_total v t with g | g
    · rw [min_eq_left g] at y; exact nv y
    · rw [min_eq_right g] at z; exact nt z

theorem growth (m d c : ℕ) (hm : 0 < m) (hc : 0 < c) (hb : 30 ≤ descend d c) :
    Tendsto (fun n => (cost m d c n : ℝ) / 2^n) atTop (𝓝 (signal m d c)) := by
  let B := m+d+c
  have h0 : Tendsto (fun n : ℕ => (B:ℝ) / 2^n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  have h := signal_limit m d c hm hc hb
  have h1 := h.sub h0
  rw [sub_zero] at h1
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le h1 h
  · intro i
    have hh : low (step^[i] (m,m+d,m+c)) ≤ cost m d c i + B := by
      simp only [cost,low,B]; omega
    dsimp only
    rw [← sub_div]
    apply div_le_div_of_nonneg_right _ (by positivity)
    rw [sub_le_iff_le_add]
    exact_mod_cast hh
  · intro i
    have hh : cost m d c i ≤ low (step^[i] (m,m+d,m+c)) := by
      simp only [cost,low]; omega
    exact div_le_div_of_nonneg_right (Nat.cast_le.mpr hh) (by positivity)

/-- Exact scalar evaluation retains the whole integer polynomial. -/
theorem faithful (b : ℕ) (hb : 30 ≤ b) :
    Function.Injective (Polynomial.aeval (value b) : Polynomial ℤ →ₐ[ℤ] ℝ) :=
  transcendental_iff_injective.mp (transcendence b hb)

/-- Packed matrix multiplication has no cross-talk at the selected exponents. -/
theorem match_index (k i x y r : ℕ) (hk : 0 < k) (hx : x < k) (hy : y < k) :
    (2*k-1)*i+x+(k-1-y) = (2*k-1)*r+(k-1) ↔ i=r ∧ x=y := by
  constructor
  · intro h
    have hh : i=r := by
      rcases lt_trichotomy i r with a|a|a
      · have := Nat.mul_le_mul_left (2*k-1) (show i+1 ≤ r by omega)
        rw [Nat.mul_add, Nat.mul_one] at this
        omega
      · exact a
      · have := Nat.mul_le_mul_left (2*k-1) (show r+1 ≤ i by omega)
        rw [Nat.mul_add, Nat.mul_one] at this
        omega
    subst r
    omega
  · rintro ⟨rfl,rfl⟩
    omega

theorem signal_transcendental (m d c : ℕ) (hb : 30 ≤ descend d c) :
    Transcendental ℚ (signal m d c) := by
  letI : Algebra.IsAlgebraic ℤ ℚ := IsLocalization.isAlgebraic ℚ (nonZeroDivisors ℤ)
  have ht : Transcendental ℚ (value (descend d c)) := (transcendence _ hb).extendScalars ℚ
  let a : ℚ := 8/2^(d+1)
  have ha : a ≠ 0 := by unfold a; positivity
  let f : Polynomial ℚ := C a * X + C ((m:ℚ)-a)
  have hf : f.natDegree ≠ 0 := by
    unfold f
    rw [natDegree_linear ha]
    decide
  have he : aeval (value (descend d c)) f = signal m d c := by
    simp [f,signal,a]
    <;> ring
  rw [← he]
  have hn : f ≠ 0 := fun e => hf (by rw [e]; simp)
  exact ht.aeval_of_transcendental (Polynomial.transcendental f hf
    (mem_nonZeroDivisors_of_ne_zero (leadingCoeff_ne_zero.mpr hn)))

#print axioms signal_transcendental
#print axioms exact_cost
#print axioms growth
#print axioms faithful
#print axioms match_index
end
end ATG.Cyclic
