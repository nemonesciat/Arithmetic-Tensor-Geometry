import ATG.TernaryGrowth
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Polynomial.Degree.Domain

/-! The three coordinate polynomials live in a tower of three ordinary polynomial
rings. Leading degrees in this tower avoid needing a choice of monomial order.
A nonzero integer determinant certifies distinct leading exponents even over
a field of characteristic two. A factorization with nonzero reduction gives
an exact power of the constant polynomial p dividing the whole coordinate. -/
noncomputable section
namespace ATG.Valuation
open Polynomial

structure Lead (R D : Type) [CommRing R] [AddCommMonoid D] where
  wt : R → D
  prod : ∀ {x y : R}, x ≠ 0 → y ≠ 0 → wt (x*y) = wt x + wt y
  plus : ∀ {x y : R}, x ≠ 0 → y ≠ 0 → wt x ≠ wt y →
    x+y ≠ 0 ∧ (wt (x+y) = wt x ∨ wt (x+y) = wt y)

variable {K D : Type} [CommRing K] [IsDomain K] [AddCommMonoid D]

def extend (l : Lead K D) : Lead K[X] (ℕ × D) where
  wt x := (x.natDegree,l.wt x.leadingCoeff)
  prod := by
    intro x y hx hy
    simp only [natDegree_mul hx hy, leadingCoeff_mul,
      l.prod (leadingCoeff_ne_zero.mpr hx) (leadingCoeff_ne_zero.mpr hy)]
    rfl
  plus := by
    intro x y hx hy h
    rcases lt_trichotomy (degree x) (degree y) with hl | he | hg
    · have hd := leadingCoeff_add_of_degree_lt hl
      exact ⟨leadingCoeff_ne_zero.mp (by rw [hd]; exact leadingCoeff_ne_zero.mpr hy),
        Or.inr (by rw [hd, natDegree_add_eq_right_of_degree_lt hl])⟩
    · have he' := natDegree_eq_of_degree_eq he
      have hne : l.wt x.leadingCoeff ≠ l.wt y.leadingCoeff := by
        intro ee
        apply h
        rw [he',ee]
      obtain ⟨hn,hp⟩ := l.plus (leadingCoeff_ne_zero.mpr hx) (leadingCoeff_ne_zero.mpr hy) hne
      have hd := leadingCoeff_add_of_degree_eq he hn
      have hh := degree_add_eq_of_leadingCoeff_add_ne_zero hn
      rw [he,max_self] at hh
      refine ⟨leadingCoeff_ne_zero.mp (by rw [hd]; exact hn), ?_⟩
      rw [natDegree_eq_of_degree_eq hh, he', hd]
      rcases hp with h1|h1 <;> simp [h1]
    · have hd := leadingCoeff_add_of_degree_lt' hg
      exact ⟨leadingCoeff_ne_zero.mp (by rw [hd]; exact leadingCoeff_ne_zero.mpr hx),
        Or.inl (by rw [hd, natDegree_add_eq_left_of_degree_lt hg])⟩

abbrev Vec := ℕ × ℕ × ℕ × ℕ
abbrev Tri (K : Type) [CommRing K] := Polynomial (Polynomial (Polynomial K))
def base (K : Type) [CommRing K] : Lead K ℕ where
  wt _ := 0
  prod := by intros; rfl
  plus := by intros x y hx hy h; exact (h rfl).elim

def lexW (K : Type) [CommRing K] [IsDomain K] : Lead (Tri K) Vec :=
  extend (extend (extend (base K)))

def det (x y z : Vec) : ℤ :=
  x.1 * ((y.2.1 : ℤ)*z.2.2.1 - (y.2.2.1 : ℤ)*z.2.1) -
  x.2.1 * ((y.1 : ℤ)*z.2.2.1 - (y.2.2.1 : ℤ)*z.1) +
  x.2.2.1 * ((y.1 : ℤ)*z.2.1 - (y.2.1 : ℤ)*z.1)

theorem distinct {x y z : Vec} (h : det x y z ≠ 0) : x ≠ z ∧ y ≠ x ∧ z ≠ y := by
  unfold det at h
  refine ⟨?_,?_,?_⟩ <;> intro he <;> apply h <;> rw [he] <;> ring

theorem survives {x y z a b c : Vec} (h : det x y z ≠ 0)
    (ha : a = x+x ∨ a = x+z) (hb : b = y+y ∨ b = y+x)
    (hc : c = z+z ∨ c = z+y) : det a b c ≠ 0 := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;> rcases hc with rfl|rfl
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (8:ℤ) ≠ 0 by decide) h)
    simp [det]; ring
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (4:ℤ) ≠ 0 by decide) h)
    simp [det]; ring
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (4:ℤ) ≠ 0 by decide) h)
    simp [det]; ring
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (2:ℤ) ≠ 0 by decide) h)
    simp [det]; ring
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (4:ℤ) ≠ 0 by decide) h)
    simp [det]; ring
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (2:ℤ) ≠ 0 by decide) h)
    simp [det]; ring
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (2:ℤ) ≠ 0 by decide) h)
    simp [det]; ring
  · apply ne_of_eq_of_ne _ (mul_ne_zero (show (2:ℤ) ≠ 0 by decide) h)
    simp [det]; ring

variable {R : Type} [CommRing R] {ρ : R →+* Tri K} {p : R}


def row (p : R) (s t : ℕ) (x y : R) : R := x * (p^s*x + p^(t-1)*y)

theorem normRow (hp : ρ p = 0) (s t u v : ℕ) (ht : 0 < t) (x y : R)
    (hx : ρ x ≠ 0) (hy : ρ y ≠ 0) (hne : (lexW K).wt (ρ x) ≠ (lexW K).wt (ρ y)) :
    ∃ a : R, row p s t (p^u*x) (p^v*y) = p^(u+min (s+u) (t+v-1))*a ∧
      ρ a ≠ 0 ∧ ((lexW K).wt (ρ a) = (lexW K).wt (ρ x) + (lexW K).wt (ρ x) ∨ (lexW K).wt (ρ a) = (lexW K).wt (ρ x) + (lexW K).wt (ρ y)) := by
  let i := s+u
  let j := t+v-1
  let m := min i j
  let f := p^(i-m)*x+p^(j-m)*y
  refine ⟨x*f, ?_, ?_⟩
  · change row p s t (p^u*x) (p^v*y) = p^(u+m)*(x*f)
    have hi : m+(i-m) = i := by unfold m; omega
    have hj : m+(j-m) = j := by unfold m; omega
    have hf : p^m * f = p^s*(p^u*x) + p^(t-1)*(p^v*y) := by
      unfold f
      rw [mul_add, ← mul_assoc, ← pow_add, hi, ← mul_assoc (p^m), ← pow_add, hj]
      have ej : j = t-1+v := by unfold j; omega
      rw [ej, pow_add, mul_assoc]
      simp only [pow_add,mul_assoc]
    rw [row, ← hf, pow_add]
    ring
  · have hf : ρ f ≠ 0 ∧ ((lexW K).wt (ρ f) = (lexW K).wt (ρ x) ∨ (lexW K).wt (ρ f) = (lexW K).wt (ρ y)) := by
      rcases lt_trichotomy i j with h|h|h
      · simpa [f,m,min_eq_left h.le,hp,zero_pow (show j-i ≠ 0 by omega)] using hx
      · simpa [f,m,h] using (lexW K).plus hx hy hne
      · simpa [f,m,min_eq_right h.le,hp,zero_pow (show i-j ≠ 0 by omega)] using hy
    rw [map_mul, (lexW K).prod hx hf.1]
    refine ⟨mul_ne_zero hx hf.1, ?_⟩
    rcases hf.2 with h|h <;> simp [h]

def evolve (p : R) (b : ℕ) (f : R × R × R) : R × R × R :=
  (row p 1 b f.1 f.2.2, row p 3 1 f.2.1 f.1, row p b 3 f.2.2 f.2.1)

def cert (ρ : R →+* Tri K) (p : R) (b : ℕ) (f : R × R × R) (w : ℕ × ℕ × ℕ) : Prop :=
  ∃ (u v t : ℕ) (x y z : R), f = (p^u*x,p^v*y,p^t*z) ∧ w = (1+u,3+v,b+t) ∧
  ρ x ≠ 0 ∧ ρ y ≠ 0 ∧ ρ z ≠ 0 ∧
  det ((lexW K).wt (ρ x)) ((lexW K).wt (ρ y)) ((lexW K).wt (ρ z)) ≠ 0

theorem advance {b : ℕ} (hb : 0 < b) (hp : ρ p = 0)
    {f : R × R × R} {w : ℕ × ℕ × ℕ} (h : cert ρ p b f w) :
    cert ρ p b (evolve p b f) (Ternary.step w) := by
  obtain ⟨u,v,t,x,y,z,rfl,rfl,hx,hy,hz,hd⟩ := h
  obtain ⟨d1,d2,d3⟩ := distinct hd
  obtain ⟨x',ex,nx,ax⟩ := normRow hp 1 b u t hb x z hx hz d1
  obtain ⟨y',ey,ny,ay⟩ := normRow hp 3 1 v u (by decide) y x hy hx d2
  obtain ⟨z',ez,nz,az⟩ := normRow hp b 3 t v (by decide) z y hz hy d3
  exact ⟨_,_,_,x',y',z',Prod.ext ex (Prod.ext ey ez),
    by simp only [Ternary.step,Prod.mk.injEq]; omega, nx,ny,nz,survives hd ax ay az⟩

def indets (S : Type) [CommRing S] : Tri S × Tri S × Tri S := (X,C X,C (C X))

def reduce (K : Type) [CommRing K] : Tri ℤ →+* Tri K :=
  mapRingHom (mapRingHom (mapRingHom (Int.castRingHom K)))

theorem exact_step (K : Type) [CommRing K] [IsDomain K]
    (p b n : ℕ) (hK : (p : K) = 0) (hb : 0 < b) :
    cert (reduce K) (p : Tri ℤ) b ((evolve (p : Tri ℤ) b)^[n] (indets ℤ))
      (Ternary.step^[n] (1,3,b)) := by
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
    exact advance hb hp ih

omit [IsDomain K] in
/-- The p-power dividing a polynomial is exact whenever the quotient
has nonzero reduction in the residue domain. -/
theorem content {p x : Tri ℤ} {ρ : Tri ℤ →+* Tri K}
    (hp : p ≠ 0) (hr : ρ p = 0) (hx : ρ x ≠ 0) (u : ℕ) :
    p^u ∣ p^u*x ∧ ¬ p^(u+1) ∣ p^u*x := by
  refine ⟨dvd_mul_right _ _, ?_⟩
  rintro ⟨y,hy⟩
  rw [pow_succ, mul_assoc] at hy
  have e := mul_left_cancel₀ (pow_ne_zero u hp) hy
  apply hx
  rw [e,map_mul,hr,zero_mul]

/-- Exact coordinate divisibilities for every iterate. Use any residue domain
in which p vanishes, in particular the prime field for a prime p. -/
theorem valuation_recurrence (K : Type) [CommRing K] [IsDomain K]
    (p b n : ℕ) (hp : 0 < p) (hK : (p : K) = 0) (hb : 0 < b) :
    let P : Tri ℤ := p
    let f := (evolve P b)^[n] (indets ℤ)
    ∃ u v t : ℕ, Ternary.step^[n] (1,3,b) = (1+u,3+v,b+t) ∧
      (P^u ∣ f.1 ∧ ¬ P^(u+1) ∣ f.1) ∧ (P^v ∣ f.2.1 ∧ ¬ P^(v+1) ∣ f.2.1) ∧
      (P^t ∣ f.2.2 ∧ ¬ P^(t+1) ∣ f.2.2) := by
  obtain ⟨u,v,t,x,y,z,ef,ew,hx,hy,hz,_⟩ := exact_step K p b n hK hb
  have hn : (p : Tri ℤ) ≠ 0 := by
    rw [← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast]
    simp [hp.ne']
  have hr : reduce K (p : Tri ℤ) = 0 := by
    rw [map_natCast, ← Polynomial.C_eq_natCast, ← Polynomial.C_eq_natCast,
      ← Polynomial.C_eq_natCast, hK]; simp
  refine ⟨u,v,t,ew,?_⟩
  rw [ef]
  exact ⟨content hn hr hx u,content hn hr hy v,content hn hr hz t⟩

#print axioms valuation_recurrence
#print axioms exact_step
#print axioms content
end ATG.Valuation
end
