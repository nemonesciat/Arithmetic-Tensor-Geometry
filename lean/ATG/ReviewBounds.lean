import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ATG.ReviewBounds
open Finset
/-- Binary kernel of the reduced root matrix. The six even columns
are identity columns. The pivot is inserted as zero among A, B, C. -/
theorem pivot_kernel (a b c : ℤ) (pivot : a = 0 ∨ b = 0 ∨ c = 0)
    (ab : 2 ∣ a+b) (ac : 2 ∣ a+c) (u s t v : Fin 6 → ℤ)
    (rows : ∀ i, 2 ∣ u i + s i*a + t i*b + v i*c) :
    (∀ i, 2 ∣ u i) ∧ 2 ∣ a ∧ 2 ∣ b ∧ 2 ∣ c := by
  have ha : 2 ∣ a := by omega
  have hb : 2 ∣ b := by omega
  have hc : 2 ∣ c := by omega
  refine ⟨fun i => ?_, ha,hb,hc⟩
  have h := rows i
  have x := dvd_mul_of_dvd_right ha (s i)
  have y := dvd_mul_of_dvd_right hb (t i)
  have z := dvd_mul_of_dvd_right hc (v i)
  omega

#print axioms pivot_kernel

/-- For any integer evaluation operator respecting doubling, a trivial
kernel modulo two lifts to every power of two. -/
theorem lift_kernel {I J : Type} (A : (I → ℤ) → J → ℤ)
    (dbl : ∀ x j, A (fun i => 2*x i) j = 2*A x j)
    (base : ∀ x, (∀ j, 2 ∣ A x j) → ∀ i, 2 ∣ x i)
    (H : ℕ) (x : I → ℤ) (hx : ∀ j, 2^H ∣ A x j) : ∀ i, 2^H ∣ x i := by
  induction H generalizing x with
  | zero => simp
  | succ H ih =>
    have even := base x (fun j => dvd_trans (dvd_pow_self 2 (Nat.succ_ne_zero H)) (hx j))
    choose y hy using even
    have eq : x = fun i => 2*y i := funext hy
    have h : ∀ j, 2^H ∣ A y j := by
      intro j
      obtain ⟨k,hk⟩ := hx j
      rw [eq, dbl, pow_succ] at hk
      exact ⟨k, by linarith⟩
    intro i
    obtain ⟨k,hk⟩ := ih y h i
    exact ⟨k, by rw [hy, hk, pow_succ]; ring⟩

#print axioms lift_kernel

/-- Two changing odd samples, six fixed samples. Equal doubled samples
leave only the two high bits once the root matrix has been inverted. -/
theorem fibre_bound {X : Type} [Fintype X] (M : ℕ)
    (a b : X → ℕ) (ha : ∀ x, a x < 2*M) (hb : ∀ x, b x < 2*M)
    (da : ∀ x y, 2*a x % (2*M) = 2*a y % (2*M))
    (db : ∀ x y, 2*b x % (2*M) = 2*b y % (2*M))
    (sep : ∀ x y, a x = a y → b x = b y → x = y) :
    Fintype.card X ≤ 4 := by
  let f : X → Bool × Bool := fun x => (decide (a x < M), decide (b x < M))
  have one (u v : ℕ) (hu : u < 2*M) (hv : v < 2*M)
      (eq : 2*u % (2*M) = 2*v % (2*M)) (same : u < M ↔ v < M) : u = v := by
    by_cases h : u < M
    · rw [Nat.mod_eq_of_lt (show 2*u < 2*M by omega),
          Nat.mod_eq_of_lt (show 2*v < 2*M by omega)] at eq
      omega
    · rw [Nat.mod_eq_sub_mod (show 2*M ≤ 2*u by omega),
          Nat.mod_eq_sub_mod (show 2*M ≤ 2*v by omega),
          Nat.mod_eq_of_lt (show 2*u-2*M < 2*M by omega),
          Nat.mod_eq_of_lt (show 2*v-2*M < 2*M by omega)] at eq
      omega
  have inj : Function.Injective f := by
    intro x y h
    simp [f] at h
    exact sep x y (one _ _ (ha x) (ha y) (da x y) h.1)
      (one _ _ (hb x) (hb y) (db x y) h.2)
  simpa using Fintype.card_le_of_injective f inj

/-- A paired position cannot be a leaf. It either halves both candidate
families or spends one probe keeping a whole family and goes solo. -/
inductive Trace : Bool → ℕ → ℕ → Prop
  | leaf {n} : n ≤ 4 → Trace false n 0
  | split {b n m t} : n ≤ 2*m → Trace b m t → Trace b n (t+1)
  | commit {n t} : Trace false n t → Trace true n (t+1)

theorem budget {b n t} (h : Trace b n t) : (if b then 2 else 1)*n ≤ 4*2^t := by
  induction h with
  | leaf h => simp; omega
  | @split b n m t le _ ih =>
    rw [pow_succ, ← mul_assoc]
    cases b <;> simp at * <;> omega
  | commit _ ih => rw [pow_succ, ← mul_assoc]; simp at *; omega

theorem adaptive_lower (H t : ℕ) (hH : 2 ≤ H)
    (h : Trace true (2^(8*(H-1))) t) : 8*H - 7 ≤ 2+t := by
  have e : (2:ℕ)^(1+8*(H-1)) ≤ 2^(2+t) := by
    rw [pow_add, pow_add]
    exact budget h
  have := (Nat.pow_le_pow_iff_right (by decide : 1 < (2:ℕ))).mp e
  omega

/-- The first positive return of a stable record divides the clock size. -/
theorem return_dvd (f : ℕ → ℕ) (n d : ℕ) (pos : 0 < d)
    (period : ∀ x, f (x+d) = f x) (wrap : f n = f 0)
    (first : ∀ j, 0 < j → j < d → f j ≠ f 0) : d ∣ n := by
  have iter (k : ℕ) : f (n%d + d*k) = f (n%d) := by
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.mul_succ, ← Nat.add_assoc, period, ih]
  have a := iter (n/d)
  rw [Nat.mod_add_div, wrap] at a
  exact Nat.dvd_of_mod_eq_zero (by
    by_contra h
    exact first _ (Nat.pos_of_ne_zero h) (Nat.mod_lt _ pos) a.symm)

/-- The two coarse phases use disjoint copies of the return classes.
A collision propagates to a return at the difference of its indices. -/
theorem clock_bound (n d q : ℕ) (f : ℕ → ℕ) (label : Bool → ℕ → Fin q)
    (pos : 0 < d) (period : ∀ x, f (x+d) = f x) (wrap : f n = f 0)
    (first : ∀ j, 0 < j → j < d → f j ≠ f 0) (fine : f 1 ≠ f 0)
    (phase : ∀ b c i j, label b i = label c j → b = c)
    (shift : ∀ b i j, i < j → label b i = label b j → f (j-i) = f 0) :
    2*n.minFac ≤ q := by
  have hd : 2 ≤ d := by
    by_contra bad
    have eq := period 0
    rw [show d = 1 by omega] at eq
    exact fine eq
  have low := Nat.minFac_le_of_dvd hd (return_dvd f n d pos period wrap first)
  let key : Bool × Fin d → Fin q := fun z => label z.1 z.2
  have inj : Function.Injective key := by
    rintro ⟨b,i⟩ ⟨c,j⟩ h
    change label b i = label c j at h
    obtain rfl := phase b c i j h
    have e : i.val = j.val := by
      rcases lt_trichotomy i.val j.val with lt|eq|gt
      · exact (first (j.val-i.val) (by omega) (by omega) (shift b i j lt h)).elim
      · exact eq
      · exact (first (i.val-j.val) (by omega) (by omega) (shift b j i gt h.symm)).elim
    rw [Fin.ext e]
  have size := Fintype.card_le_of_injective key inj
  simp at size
  omega

/-- Disjoint next-symbol sets force a small row. -/
theorem small_row {r q : ℕ} (hr : 0 < r) (S : Fin r → Finset (Fin q))
    (disj : (↑(univ : Finset (Fin r)) : Set (Fin r)).PairwiseDisjoint S) :
    ∃ i, (S i).card ≤ q/r := by
  by_contra! bad
  have h := Finset.card_le_univ (univ.biUnion S)
  rw [card_biUnion disj, Fintype.card_fin] at h
  have k := Finset.sum_le_sum (s := univ) (fun i _ => Nat.succ_le_of_lt (bad i))
  simp only [sum_const, card_univ, Fintype.card_fin] at k
  have lt := (Nat.div_lt_iff_lt_mul hr).mp (Nat.lt_succ_self (q/r))
  change r * (q/r).succ ≤ _ at k
  rw [Nat.mul_comm] at k
  exact (not_lt_of_ge (k.trans h)) lt

/-- One symbol keeps at least ceil(m/a) choices, in division-free form. -/
theorem large_fibre {m q a : ℕ} (hm : 0 < m) (f : Fin m → Fin q)
    (S : Finset (Fin q)) (inside : ∀ i, f i ∈ S) (bound : S.card ≤ a) :
    ∃ y ∈ S, m ≤ a * (univ.filter fun i => f i = y).card := by
  have sum := sum_card_fiberwise_eq_card_filter univ S f
  simp [inside] at sum
  have ne : S.Nonempty := ⟨_, inside ⟨0,hm⟩⟩
  obtain ⟨y,hy,maxi⟩ := S.exists_max_image (fun j => (univ.filter fun i => f i = j).card) ne
  refine ⟨y,hy,?_⟩
  have hh := sum_le_card_nsmul S _ _ maxi
  rw [sum] at hh
  change m ≤ S.card * _ at hh
  exact hh.trans (Nat.mul_le_mul_right _ bound)

/-- Five decimal messages cannot use six base-nine ticks. The row and
fibre inequalities are sufficient for this contradiction. -/
theorem six_ticks (r a : ℕ → ℕ) (init : r 0 = 1)
    (pack : ∀ i < 5, a i * r i ≤ 9)
    (cover : ∀ i < 5, 10 ≤ a i * r (i+1)) : 10 ≤ r 5 := by
  have step (i k b c : ℕ) (hi : i < 5) (lo : k ≤ r i)
      (h : 9 < (b+1)*k) (z : b*c < 10) : c+1 ≤ r (i+1) := by
    have ab : a i ≤ b := by
      by_contra! e
      exact (not_lt_of_ge ((Nat.mul_le_mul e lo).trans (pack i hi))) h
    by_contra! e
    exact (not_lt_of_ge ((cover i hi).trans (Nat.mul_le_mul ab (by omega)))) z
  have h1 := step 0 1 9 1 (by decide) init.ge (by decide) (by decide)
  have h2 := step 1 2 4 2 (by decide) h1 (by decide) (by decide)
  have h3 := step 2 3 3 3 (by decide) h2 (by decide) (by decide)
  have h4 := step 3 4 2 4 (by decide) h3 (by decide) (by decide)
  exact step 4 5 1 9 (by decide) h4 (by decide) (by decide)

#print axioms six_ticks

/-- Transitive reindexing makes the sum over transformations independent
of the chosen query. Sum again over queries and interchange the sums. -/
theorem orbit_bias {G Q : Type} [Fintype G] [Fintype Q]
    (act : G → Q ≃ Q) (t : Q)
    (move : ∀ v, ∃ e : G ≃ G, ∀ g, act g t = act (e g) v)
    (loss : Q → ℕ) (err : G → ℕ) (bias : ℕ)
    (pairs : ∀ g, bias * loss (act g t) ≤ err g) :
    Fintype.card G * (bias * ∑ v, loss v) ≤ Fintype.card Q * ∑ g, err g := by
  have each (v : Q) : (∑ g, bias * loss (act g v)) ≤ ∑ g, err g := by
    obtain ⟨e,he⟩ := move v
    rw [← Fintype.sum_equiv e (fun g => bias * loss (act g t))
      (fun g => bias * loss (act g v)) (fun g => by simp only [he g])]
    exact sum_le_sum fun g _ => pairs g
  have h := Finset.sum_le_sum (s := univ) (fun v _ => each v)
  rw [sum_comm] at h
  have perm (g : G) : (∑ v, bias * loss (act g v)) = bias * ∑ v, loss v := by
    rw [← Finset.mul_sum, Equiv.sum_comp (act g) loss]
  simpa only [perm, sum_const, card_univ] using h

#print axioms fibre_bound
#print axioms adaptive_lower
#print axioms clock_bound
#print axioms small_row
#print axioms large_fibre
#print axioms orbit_bias
end ATG.ReviewBounds
