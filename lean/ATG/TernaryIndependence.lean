import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.NumberTheory.Transcendental.Liouville.Basic
import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Algebraic independence criterion via simultaneous truncations. -/
open Filter Topology
namespace ATG.Sparse
noncomputable section

variable {ι : Type}
abbrev Pt (ι : Type) := ι → ℝ

/-- Integer polynomial functions, with a degree budget. -/
inductive Form : ℕ → (Pt ι → ℝ) → Prop
  | const {n} (a : ℤ) : Form n (fun _ => (a : ℝ))
  | add {n f g} : Form n f → Form n g → Form n (fun x => f x + g x)
  | shift {n f} (i : ι) : Form n f → Form (n+1) (fun x => f x * x i)

variable {n : ℕ} {f : Pt ι → ℝ}

lemma Form.weaken (h : Form n f) : Form (n+1) f := by
  induction h with
  | const a => exact .const a
  | add _ _ hf hg => exact .add hf hg
  | shift i _ hf => exact .shift i hf

lemma Form.cont (h : Form n f) : Continuous f := by
  induction h with
  | const => exact continuous_const
  | add _ _ hf hg => exact hf.add hg
  | shift i _ hf => exact hf.mul (continuous_apply i)

variable [DecidableEq ι]
/-- A polynomial divided difference extends continuously across the diagonal. -/
lemma Form.diff (h : Form n f) (i : ι) :
    ∃ q : Pt ι × Pt ι → ℝ, Continuous q ∧
      (∀ x y : Pt ι, (∀ j, j ≠ i → y j = x j) →
        f y - f x = q (x,y) * (y i - x i)) ∧
      (∀ x, HasDerivAt (fun t => f (Function.update x i t)) (q (x,x)) (x i)) ∧
      Form (n-1) (fun x => q (x,x)) ∧ (n = 0 → ∀ x, q (x,x) = 0) := by
  induction h with
  | @const n a =>
    refine ⟨fun _ => 0, continuous_const, ?_, ?_, ?_, ?_⟩
    · intros; simp
    · intro x; exact hasDerivAt_const _ _
    · simpa using (Form.const (ι := ι) (n := n - 1) 0)
    · intros; rfl
  | add _ _ hf hg =>
    obtain ⟨q,c,e,d,k,z⟩ := hf
    obtain ⟨r,c',e',d',k',z'⟩ := hg
    refine ⟨fun p => q p + r p, c.add c', ?_, fun x => (d x).add (d' x), .add k k', ?_⟩
    · intro x y h; linarith [e x y h, e' x y h]
    · intro h x; simp [z h, z' h]
  | @shift n f j hf ih =>
    obtain ⟨q,c,e,d,k,z⟩ := ih
    have aux : Form n (fun x => q (x,x) * x j) := by
      cases n with
      | zero =>
        simp only [z rfl, zero_mul]
        simpa using (Form.const (ι := ι) (n := 0) 0)
      | succ m => exact .shift j k
    by_cases hj : j = i
    · subst j
      refine ⟨fun p => q p * p.1 i + f p.2,
        (c.mul ((continuous_apply i).comp continuous_fst)).add (hf.cont.comp continuous_snd),
        ?_, ?_, .add aux hf, by simp⟩
      · intro x y h; linear_combination (x i) * e x y h
      · intro x
        have hd := (d x).mul (hasDerivAt_id' (x i))
        simpa [Function.update_eq_self] using hd
    · refine ⟨fun p => q p * p.1 j,
        c.mul ((continuous_apply j).comp continuous_fst), ?_, ?_, aux, by simp⟩
      · intro x y h; simp only [h j hj]; linear_combination (x j) * e x y h
      · intro x
        simpa only [Function.update_of_ne hj] using (d x).mul_const (x j)


variable {x : Pt ι} {a : ℕ → Pt ι}

lemma descent [Fintype ι]
    (conv : Tendsto a atTop (𝓝 x))
    (jumps : ∀ i : ι, ∃ᶠ k in atTop,
      a (k+1) i ≠ a k i ∧ ∀ j, j ≠ i → a (k+1) j = a k j)
    (vanish : ∀ {m g}, Form (ι := ι) m g → g x = 0 → ∀ᶠ k in atTop, g (a k) = 0)
    (hf : Form n f) (hx : f x = 0) (y : Pt ι) : f y = 0 := by
  induction n using Nat.strong_induction_on generalizing f y with
  | h n ih =>
    have hz := vanish hf hx
    have shift : Tendsto (fun k : ℕ => k + 1) atTop atTop := tendsto_add_atTop_nat 1
    have hup (i : ι) (w : Pt ι) (t : ℝ) : f (Function.update w i t) = f w := by
      obtain ⟨q,c,e,d,hq,h0⟩ := hf.diff i
      have hdiag : q (x,x) = 0 := by
        have hlim := (c.tendsto (x,x)).comp (conv.prodMk_nhds (conv.comp shift))
        refine tendsto_nhds_unique_of_frequently_eq hlim
          (tendsto_const_nhds (x := (0 : ℝ))) ?_
        apply ((jumps i).and_eventually (hz.and (shift.eventually hz))).mono
        intro k hk
        have he := e (a k) (a (k+1)) hk.1.2
        rw [hk.2.1, hk.2.2, sub_self] at he
        exact (mul_eq_zero.mp he.symm).resolve_right (sub_ne_zero.mpr hk.1.1)
      have hd (v : Pt ι) : q (v,v) = 0 := by
        by_cases h : n = 0
        · exact h0 h v
        · exact ih (n-1) (by omega) hq hdiag v
      have ht (u : ℝ) : HasDerivAt (fun z => f (Function.update w i z)) 0 u := by
        have h := d (Function.update w i u)
        rw [hd] at h
        simpa using h
      have h := is_const_of_deriv_eq_zero (fun u => (ht u).differentiableAt)
        (fun u => (ht u).deriv) t (w i)
      simpa using h
    have agree (s : Finset ι) (v : Pt ι) (h : ∀ i, i ∉ s → v i = x i) : f v = 0 := by
      induction s using Finset.induction_on generalizing v with
      | empty =>
        have : v = x := funext fun i => h i (by simp)
        exact this.symm ▸ hx
      | @insert i s _ hi =>
        rw [← hup i v (x i)]
        apply hi
        intro j hj
        by_cases hji : j = i
        · subst j; exact Function.update_self _ _ _
        · rw [Function.update_of_ne hji]
          exact h j (by simp [hji, hj])
    exact agree Finset.univ y (by simp)


omit [DecidableEq ι] in
lemma Form.clear (hf : Form n f) {b : ℕ} (y : Pt ι)
    (hy : ∀ i, ∃ a : ℤ, (b : ℝ) * y i = a) :
    ∃ a : ℤ, (b : ℝ)^n * f y = a := by
  induction hf with
  | @const n a => exact ⟨(b : ℤ)^n * a, by push_cast; rfl⟩
  | add _ _ ha hb =>
    obtain ⟨u, hu⟩ := ha
    obtain ⟨v, hv⟩ := hb
    exact ⟨u+v, by rw [mul_add, hu, hv, Int.cast_add]⟩
  | shift i _ ha =>
    obtain ⟨u, hu⟩ := ha
    obtain ⟨v, hv⟩ := hy i
    exact ⟨u*v, by rw [Int.cast_mul, ← hu, ← hv, pow_succ]; ring⟩

omit [DecidableEq ι] in
lemma Form.fast (hf : Form n f) {w : ℕ → ℝ} (conv : Tendsto a atTop (𝓝 x))
    (h : ∀ i : ι, Tendsto (fun k => w k * (a k i - x i)) atTop (𝓝 0)) :
    Tendsto (fun k => w k * (f (a k) - f x)) atTop (𝓝 0) := by
  -- The multiplier is fixed throughout the induction.
  induction hf with
  | const => simp
  | add _ _ ha hb =>
    convert ha.add hb using 2
    · ring
    · ring
  | @shift n g i hg ha =>
    have h1 := ha.mul ((continuous_apply i).continuousAt.tendsto.comp conv)
    have h2 := (h i).mul (tendsto_const_nhds (x := g x))
    convert h1.add h2 using 2
    · simp only [Function.comp_apply]; ring
    · ring

omit [DecidableEq ι] in
lemma of_polynomial (P : MvPolynomial ι ℤ) :
    ∃ n, Form n (fun w : Pt ι => MvPolynomial.aeval w P) := by
  induction P using MvPolynomial.induction_on with
  | C z => exact ⟨0, by simpa using (Form.const (ι := ι) (n := 0) z)⟩
  | add p q hp hq =>
    have up {m f} (h : Form (ι := ι) m f) (n : ℕ) : Form (m+n) f := by
      induction n with
      | zero => exact h
      | succ _ h' => exact h'.weaken
    obtain ⟨m, hm⟩ := hp
    obtain ⟨n, hn⟩ := hq
    have hn' := up hn m
    rw [Nat.add_comm n m] at hn'
    exact ⟨m+n, by simpa using (up hm n).add hn'⟩
  | mul_X p i hp =>
    obtain ⟨m, hm⟩ := hp
    exact ⟨m+1, by simpa using Form.shift i hm⟩

/-- Integer polynomial relations at the limit are identities of functions. -/
theorem sparse_independence [Fintype ι] (b : ℕ → ℕ) (hb : ∀ k, 0 < b k)
    (den : ∀ k i, ∃ u : ℤ, (b k : ℝ) * a k i = u)
    (fast : ∀ n : ℕ, ∀ i, Tendsto (fun k => (b k : ℝ)^n * (a k i - x i)) atTop (𝓝 0))
    (jumps : ∀ i : ι, ∃ᶠ k in atTop,
      a (k+1) i ≠ a k i ∧ ∀ j, j ≠ i → a (k+1) j = a k j)
    (P : MvPolynomial ι ℤ) (rel : MvPolynomial.aeval x P = 0)
    (y : Pt ι) : MvPolynomial.aeval y P = 0 := by
  have conv : Tendsto a atTop (𝓝 x) := by
    apply tendsto_pi_nhds.mpr
    intro i
    simpa using (fast 0 i).add (tendsto_const_nhds (x := x i))
  obtain ⟨n,h⟩ := of_polynomial P
  refine descent conv jumps ?_ h rel y
  intro m g hg hx
  have ht := hg.fast (w := fun k => (b k : ℝ)^m) conv (fast m)
  rw [hx] at ht
  have ht' := (ht.abs.eventually (gt_mem_nhds (show |(0:ℝ)| < 1 by norm_num)))
  filter_upwards [ht'] with k hk
  obtain ⟨u, hu⟩ := hg.clear (a k) (den k)
  simp only [sub_zero, hu] at hk
  have hu' : |u| < 1 := by exact_mod_cast hk
  have zero : u = 0 := by have := abs_lt.mp hu'; omega
  rw [zero, Int.cast_zero] at hu
  exact (mul_eq_zero.mp hu).resolve_left (by have := hb k; positivity)

theorem no_relation [Fintype ι] (b : ℕ → ℕ) (hb : ∀ k, 0 < b k)
    (den : ∀ k i, ∃ u : ℤ, (b k : ℝ) * a k i = u)
    (fast : ∀ n : ℕ, ∀ i, Tendsto (fun k => (b k : ℝ)^n * (a k i - x i)) atTop (𝓝 0))
    (jumps : ∀ i : ι, ∃ᶠ k in atTop,
      a (k+1) i ≠ a k i ∧ ∀ j, j ≠ i → a (k+1) j = a k j)
    (P : MvPolynomial ι ℤ) (rel : MvPolynomial.aeval x P = 0)
    : P = 0 := by
  have hi : Function.Injective (algebraMap ℤ ℝ) := by
    intro m n h
    change (m : ℝ) = (n : ℝ) at h
    exact_mod_cast h
  apply MvPolynomial.map_injective (algebraMap ℤ ℝ) hi
  apply MvPolynomial.funext
  intro y
  simp only [map_zero, MvPolynomial.eval_map]
  exact sparse_independence b hb den fast jumps P rel y

#print axioms no_relation
end
end ATG.Sparse
