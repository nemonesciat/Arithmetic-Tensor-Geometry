import ATG.DimensionExchange

/-! Integer potentials on weighted graphs, and arithmetic consequences
of an exact exchange law. Parallel edges may carry different costs. -/
namespace ATG.ExchangeReconstruction

variable {V : Type} {E : V → V → ℤ → Prop}

inductive Walk (E : V → V → ℤ → Prop) : V → V → ℤ → Prop
  | nil (x) : Walk E x x 0
  | step {x y z u v} (p : Walk E x y u) (e : E y z v) : Walk E x z (u+v)

theorem join_walks {x y z : V} {u v : ℤ}
    (p : Walk E x y u) (q : Walk E y z v) : Walk E x z (u+v) := by
  induction q with
  | nil => simpa using p
  | step _ e ih => rw [← add_assoc]; exact Walk.step ih e

def Valid (E : V → V → ℤ → Prop) (d : V → ℤ) :=
  ∀ x y w, E x y w → d y ≤ d x + w

theorem telescope {d : V → ℤ} (h : Valid E d) {x y : V} {w : ℤ}
    (p : Walk E x y w) : d y ≤ d x + w := by
  induction p with
  | nil => omega
  | step _ e ih =>
    have := h _ _ _ e
    omega

theorem least_walk (root v : V) (reach : ∀ i j, ∃ w, Walk E i j w)
    (nonneg : ∀ i w, Walk E i i w → 0 ≤ w) :
    ∃ d, Walk E root v d ∧ ∀ w, Walk E root v w → d ≤ w := by
  classical
  obtain ⟨b, back⟩ := reach v root
  have lower : ∀ w, Walk E root v w → 0 ≤ w + b :=
    fun w p => nonneg root _ (join_walks p back)
  let P : ℕ → Prop := fun n => ∃ w, Walk E root v w ∧ (w+b).toNat = n
  have existsP : ∃ n, P n := by
    obtain ⟨w,p⟩ := reach root v
    exact ⟨_,w,p,rfl⟩
  obtain ⟨d,p,ed⟩ := Nat.find_spec existsP
  refine ⟨d,p,?_⟩
  intro w q
  have h := Nat.find_min' existsP (show P (w+b).toNat from ⟨w,q,rfl⟩)
  have := lower w q
  omega

theorem potential_iff (root : V) (reach : ∀ i j, ∃ w, Walk E i j w) :
    (∀ i w, Walk E i i w → 0 ≤ w) ↔ ∃ d, Valid E d := by
  constructor
  · intro h
    choose d hd using fun v => least_walk root v reach h
    exact ⟨d, fun x y w e => (hd y).2 _ (Walk.step (hd x).1 e)⟩
  · rintro ⟨d,h⟩ i w p
    have := telescope h p
    omega

/-- Repeated cylinders clear the fixed denominator of any rational seed. -/
theorem cycle_integral {a b B l K : ℕ} (hb : 0 < b) (hk : 0 < K)
    (cop : b.Coprime a) (h : ∀ n : ℕ, b^n ∣ K * (a*B^l)^n) :
    b ∣ B^l :=
  cop.dvd_of_dvd_mul_left (ATG.DimensionExchange.clear_common hb hk h)

theorem block_test {p B l t b : ℕ} (hp : p.Prime) (hB : B ≠ 0) :
    p^(t*b) ∣ B^l ↔ t*b ≤ l * B.factorization p :=
  ATG.DimensionExchange.prime_budget hp hB

/-- The denominator divides the leading numerator power after clearing
a monic integer recurrence evaluated at a/b. -/
theorem monic_obstruction {a b n : ℕ} (cop : b.Coprime a)
    (lower : ℤ) (h : (a : ℤ)^n + (b : ℤ)*lower = 0) : b = 1 := by
  have d : (b : ℤ) ∣ ((a^n : ℕ) : ℤ) := by
    refine ⟨-lower,?_⟩
    rw [Int.natCast_pow, mul_neg]
    omega
  have dn : b ∣ a^n := by exact_mod_cast d
  exact Nat.dvd_one.mp ((cop.pow_right n).dvd_of_dvd_mul_left (by simpa using dn : b ∣ a^n * 1))

/-- Local count identity for uniform preparation and uniform next copy. -/
theorem copy_equation (B r s a b k : ℕ) (h : B*r*a = k*b*s) :
    (k*s)*b = a*(B*r) := by
  rw [mul_right_comm k s b, ← h, mul_comm a]

/-- A loop traversed on t synchronized copies has t times the deficit. -/
theorem deficit_bound (ell d t m : ℤ) :
    0 ≤ ell*m + t*(-d) ↔ t*d ≤ ell*m := by
  rw [mul_neg]
  omega

end ATG.ExchangeReconstruction
