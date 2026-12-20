import ATG.Reconstruction

namespace ATG.InternalCost

/-- Successful basis-valued derivations on the cyclic squaring tensor.
Indices: output, has wrapped, height, leaf count. Mismatched children
give zero in both systems and are not successful derivations. -/
inductive Run (n : ℕ) : ℕ → Bool → ℕ → ℕ → Prop
  | seed : Run n 0 false 0 1
  | step {i h k a b u v} (lt : i+1 < n)
      (x : Run n i u h a) (y : Run n i v k b) :
      Run n (i+1) (u || v) (max h k + 1) (a+b)
  | wrap {i h k a b u v} (eq : i+1 = n)
      (x : Run n i u h a) (y : Run n i v k b) :
      Run n 0 true (max h k + 1) (a+b)

theorem bounds {n i h a : ℕ} {u : Bool} (r : Run n i u h a) :
    i ≤ h ∧ 2^i ≤ a ∧ (u = true → n+i ≤ h ∧ 2^n + 2^i ≤ a+1) := by
  induction r with
  | seed => simp
  | @step i h k a b u v lt x y ih jh =>
    obtain ⟨hx,ha,hu⟩ := ih
    obtain ⟨hy,hb,hv⟩ := jh
    rw [pow_succ]
    refine ⟨by omega, by omega, ?_⟩
    intro e
    rcases Bool.or_eq_true_iff.mp e with e | e
    · have z := hu e
      omega
    · have z := hv e
      omega
  | @wrap i h k a b u v eq x y ih jh =>
    subst n
    rw [pow_succ, pow_zero]
    have hp : 0 < 2^i := by positivity
    omega

theorem ordinary {n i : ℕ} (hi : i < n) : Run n i false i (2^i) := by
  induction i with
  | zero => exact Run.seed
  | succ i ih =>
    have r := ih (by omega)
    simpa [pow_succ, Nat.mul_two] using Run.step hi r r

theorem changed {n i : ℕ} (hn : 0 < n) (hi : i < n) :
    Run n i true (n+i) (2^n + 2^i - 1) := by
  induction i with
  | zero =>
    have e : n-1+1 = n := by omega
    have r := ordinary (show n-1 < n by omega)
    have u := Run.wrap e r r
    have id : 2^n = 2^(n-1) + 2^(n-1) := by
      calc
        _ = 2^(n-1+1) := by rw [e]
        _ = _ := by rw [pow_succ, Nat.mul_two]
    simpa [id, e] using u
  | succ i ih =>
    have r := Run.step hi (ih (by omega)) (ordinary (show i < n by omega))
    rw [max_eq_left (by omega : i ≤ n+i)] at r
    rw [pow_succ, show 2^n + 2^i * 2 - 1 = 2^n + 2^i - 1 + 2^i by
      have : 0 < 2^n := by positivity
      omega]
    exact r

theorem sharp {n : ℕ} (hn : 0 < n) :
    Run n (n-1) true (2*n-1) (3*2^(n-1)-1) := by
  have h := changed hn (show n-1 < n by omega)
  have e : 2^n = 2^(n-1)*2 := by
    rw [← pow_succ, show n-1+1=n by omega]
  rw [show 2*n-1 = n+(n-1) by omega, show 3*2^(n-1)-1 = 2^n+2^(n-1)-1 by omega]
  exact h

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

theorem blind (l : V →ₗ[K] K) (x y : V) (t : K) (h : l x = 0) :
    l (y + t • x) = l y := by simp [map_add, map_smul, h]

theorem pivot (a b c d : K) : (a + b - (c + d)) - b + c = a - d := by abel

/-- A nonzero left ambiguity cannot also be a right ambiguity. -/
theorem twoSides (f g : V → K) (eq : ∀ x y, f x • y = g y • x)
    (apart : ∀ x : V, x ≠ 0 → ∃ y : V, ∀ a b : K, a • y = b • x → a = 0)
    (x y : V) : f x • y = 0 := by
  by_cases hx : x = 0
  · rw [eq, hx, smul_zero]
  obtain ⟨z,hz⟩ := apart x hx
  rw [hz _ _ (eq x z), zero_smul]

#print axioms bounds
#print axioms ordinary
#print axioms changed
#print axioms sharp
#print axioms blind
#print axioms pivot
#print axioms twoSides
end ATG.InternalCost
