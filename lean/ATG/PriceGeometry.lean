import ATG.QueryCost

namespace ATG.PriceGeometry
open Filter Topology

/-- Two pinned copies reach every output axis at triple price. -/
theorem axis_cost (g r w : ℚ) (hg : 0 ≤ g) (hw : w = r+r+r-g) :
    w ≤ 3*r := by linarith

/-- Recurrence after removing the common valuation. -/
theorem repeated {S : Type*} (f : S → S) (s : ℕ → S)
    (step : ∀ i, s (i+1) = f (s i)) (a b : ℕ) (same : s a = s b) (n : ℕ) :
    s (a+n) = s (b+n) := by
  induction n with
  | zero => exact same
  | succ n ih => rw [← Nat.add_assoc, ← Nat.add_assoc, step, step, ih]

theorem scaled {S : Type*} (f : S → S) (s : ℕ → S) (cost : S → ℚ) (g : ℕ → ℚ)
    (step : ∀ i, s (i+1) = f (s i)) (pay : ∀ i, g (i+1) = 2*g i + cost (s i))
    (a b : ℕ) (same : s a = s b) (n : ℕ) :
    g (b+n) - g (a+n) = 2^n * (g b - g a) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [← Nat.add_assoc, ← Nat.add_assoc, pay, pay, repeated f s step a b same n]
    rw [pow_succ, mul_comm (2^n), mul_assoc, ← ih]
    ring

/-- A finite normalized orbit and a converging discounted value imply a rational limit. -/
theorem rational_limit {S : Type*} [Finite S] (f : S → S) (s : ℕ → S)
    (cost : S → ℚ) (g : ℕ → ℚ) (L : ℝ)
    (step : ∀ i, s (i+1) = f (s i)) (pay : ∀ i, g (i+1) = 2*g i + cost (s i))
    (lim : Tendsto (fun n => (g n : ℝ)/2^n) atTop (𝓝 L)) :
    ∃ q : ℚ, L = q := by
  have h : ¬ Function.Injective s := by
    intro inj
    letI := Finite.of_injective s inj
    exact not_finite ℕ
  unfold Function.Injective at h
  push Not at h
  obtain ⟨a,b,same,ne⟩ := h
  have shift (i : ℕ) : Tendsto (fun n => (g (i+n) : ℝ)/2^n) atTop (𝓝 (2^i*L)) := by
    have ht := (lim.comp (tendsto_atTop_mono (fun n : ℕ => Nat.le_add_left n i)
      tendsto_id)).const_mul ((2:ℝ)^i)
    apply ht.congr'
    filter_upwards with n
    simp only [Function.comp_apply, pow_add]
    field_simp
  have eq : 2^b*L - 2^a*L = (g b : ℝ)-g a := by
    apply tendsto_nhds_unique ((shift b).sub (shift a))
    apply tendsto_const_nhds.congr'
    filter_upwards with n
    have E := congrArg (fun q : ℚ => (q : ℝ)) (scaled f s cost g step pay a b same n)
    push_cast at E
    rw [← sub_div, E, mul_div_cancel_left₀ _ (by positivity : (2:ℝ)^n ≠ 0)]
  refine ⟨(g b-g a)/(2^b-2^a), ?_⟩
  push_cast
  have nz : (2:ℝ)^b - 2^a ≠ 0 :=
    sub_ne_zero.mpr (fun he => ne ((pow_right_strictMono₀ (by norm_num : (1:ℝ)<2)).injective he.symm))
  apply (eq_div_iff nz).2
  linarith

def tail (d : ℚ) : ℚ := (18+12*d)/7-12/49

theorem ramp (d : ℚ) : 8*tail d = 18+12*d+tail (d-1) := by unfold tail; ring

theorem strict_tail : (2:ℚ)+12/7+96/49 < 6 := by norm_num

theorem corner (u v r t : ℚ) (h : u-r = (v-r)/t) (ht : t ≠ 0) :
    t*(u-r) = v-r := by rw [h]; field_simp

theorem tie (excess : ℚ) (lo : 0 ≤ excess)
    (hi : excess ≤ 2+12/7+96/49) :
    0 < (6-excess)/8 ∧ (6-excess)/8 < 1 := by
  constructor <;> linarith [strict_tail]

/-- Error propagation through the descending phase. -/
theorem phase_error (E : ℕ → ℚ) (η : ℚ)
    (base : E 0 = tail 0 - η)
    (step : ∀ n : ℕ, 8*E (n+1) = 18+12*((n:ℚ)+1)+E n) (n : ℕ) :
    E n = tail n - η/8^n := by
  induction n with
  | zero => simpa using base
  | succ n ih =>
    rw [Nat.cast_succ, pow_succ, ← div_div]
    have hr := ramp ((n:ℚ)+1)
    rw [add_sub_cancel_right] at hr
    linarith [step n]

theorem rounded_error (M grid price debt target η u v : ℝ) (hu : u ≠ 0) (hv : v ≠ 0)
    (h : debt = u*target-M) (e : debt = grid-η*u/v)
    (below : price ≤ debt) (near : grid-price < 1/784)
    (pos : 0 ≤ η*u/v) :
    |392*price-392*grid| < 1/2 ∧ (M+grid)/u - target = η/v := by
  constructor
  · rw [abs_lt]
    constructor <;> linarith
  · have a : grid = u*target-M+η*u/v := by linarith
    rw [a]
    field_simp
    <;> ring

#print axioms phase_error
#print axioms rounded_error
#print axioms rational_limit
#print axioms ramp
end ATG.PriceGeometry
