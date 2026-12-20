import ATG.InternalRecord

namespace ATG.LocalWorlds

variable {I : Type*} [DecidableEq I]

def flip (j : I) (s : Finset I) : Finset I :=
  if j ∈ s then s.erase j else insert j s

theorem involution (j : I) (s : Finset I) : flip j (flip j s) = s := by
  by_cases h : j ∈ s
  · simp [flip, h, Finset.insert_erase h]
  · simp [flip, h]

theorem outside (i j : I) (h : i ≠ j) (s : Finset I) :
    i ∈ flip j s ↔ i ∈ s := by
  unfold flip
  split <;> simp [h]

theorem parity (j : I) (s : Finset I) :
    (flip j s).card % 2 + s.card % 2 = 1 := by
  unfold flip
  split
  next h =>
    rw [Finset.card_erase_of_mem h]
    have := Finset.card_pos.mpr ⟨j,h⟩
    omega
  next h =>
    rw [Finset.card_insert_of_notMem h]
    omega

/- One unknown root suffices if its membership bits are synchronized. -/
omit [DecidableEq I] in
theorem noCommonRoot (s t : Finset I) (he : s.card % 2 = 0)
    (ho : t.card % 2 = 1) (agree : ∀ i, i ∈ s ↔ i ∈ t) : False := by
  have eq : s = t := Finset.ext agree
  rw [eq, ho] at he
  contradiction

/-- The divisibility readout of a marked coordinate with cofactor d. -/
theorem cleared (p d : ℕ) (h : ¬ p ∣ d) (b : Bool) :
    p ∣ d * (if b then p else 1) ↔ b = true := by
  cases b <;> simp [h]

theorem multipleBound (m x : ℤ) (hm : 1 < m) (h : m ∣ x) (ne : x ≠ 0) :
    x ≤ -m ∨ m ≤ x := by
  obtain ⟨k, rfl⟩ := h
  have hk : k ≠ 0 := by intro e; simp [e] at ne
  rcases lt_or_gt_of_ne hk with a | a
  · left
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ m by omega)
      (show k+1 ≤ 0 by omega)]
  · right
    nlinarith [mul_nonneg (show 0 ≤ m by omega) (show 0 ≤ k-1 by omega)]

/-- Below height m-1 each coordinate of a prime-power idempotent lifts rigidly. -/
theorem smallLift (m x : ℤ) (hm : 1 < m)
    (h : m ∣ x ∨ m ∣ x-1) (lo : 1-m < x) (hi : x < m-1) :
    x = 0 ∨ x = 1 := by
  by_contra bad
  rcases h with h | h
  · have := multipleBound m x hm h (by omega)
    omega
  · have := multipleBound m (x-1) hm h (by omega)
    omega

theorem impostor (m : ℤ) : (1-m)^2 - (1-m) = m*(m-1) := by ring

/-- A finite protocol with history-based control transfers along a matched state.
    The output labels are shared, the hidden states may have different types. -/
theorem transfer {A B U Y : Type*} (f : A → U → A) (g : B → U → B)
    (readA : A → Y) (readB : B → Y) (R : A → B → Prop)
    (out : ∀ a b, R a b → readA a = readB b)
    (step : ∀ a b u, R a b → R (f a u) (g b u))
    (control : Y → U) (x : ℕ → A) (y : ℕ → B)
    (start : R (x 0) (y 0))
    (fx : ∀ t, x (t+1) = f (x t) (control (readA (x t))))
    (gy : ∀ t, y (t+1) = g (y t) (control (readB (y t))))
    (t : ℕ) : readA (x t) = readB (y t) := by
  suffices R (x t) (y t) from out _ _ this
  induction t with
  | zero => exact start
  | succ t ih =>
    rw [fx, gy, out _ _ ih]
    exact step _ _ _ ih

/-- The odd three-prime order, in vertex order 100,010,001,111. -/
def Star (a b c d : ℤ) : Prop := 2 ∣ a-d ∧ 3 ∣ b-d ∧ 5 ∣ c-d

theorem bit (a : ℤ) (ha : a^2 = a) : a = 0 ∨ a = 1 := by
  have : a * (a-1) = 0 := by linear_combination ha
  rcases mul_eq_zero.mp this with e | e <;> omega

theorem connected (a b c d : ℤ) (h : Star a b c d)
    (ha : a^2=a) (hb : b^2=b) (hc : c^2=c) (hd : d^2=d) :
    a=d ∧ b=d ∧ c=d := by
  have := bit a ha
  have := bit b hb
  have := bit c hc
  have := bit d hd
  unfold Star at h
  omega

theorem starHeight (a b c d m : ℤ) (hm : 1 < m) (h : Star a b c d)
    (near : ∀ x : ℤ, x=a ∨ x=b ∨ x=c ∨ x=d →
      (m ∣ x ∨ m ∣ x-1) ∧ 1-m < x ∧ x < m-1) :
    a=d ∧ b=d ∧ c=d := by
  have aux : ∀ x : ℤ, x=a ∨ x=b ∨ x=c ∨ x=d → x^2=x := by
    intro x hx
    obtain ⟨e,l,u⟩ := near x hx
    rcases smallLift m x hm e l u with rfl | rfl <;> norm_num
  exact connected _ _ _ _ h (aux _ (by tauto)) (aux _ (by tauto))
    (aux _ (by tauto)) (aux _ (by tauto))

theorem starUpper (m : ℤ) (odd : 2 ∣ m-1) :
    Star (1-m) 0 0 0 ∧ Star (m-1) 0 0 0 ∧ (1-m)^2-(1-m)=m*(m-1) := by
  refine ⟨?_, ?_, impostor m⟩ <;> unfold Star <;> omega

theorem starSingleton (d : ℤ) : Star d 0 0 0 ↔ 2 ∣ d := by
  simp [Star]

/-- For a multiplier separating two sites, their scalar outputs supply a cut. -/
theorem cut (p D a b : ℤ) (ne : a ≠ b) (ha : a^2=a) (hb : b^2=b) :
    p ∣ D*a-D*b ↔ p ∣ D := by
  rcases bit a ha with rfl | rfl <;> rcases bit b hb with rfl | rfl <;>
    simp_all

/-- Numerical consequences of slicing a nonempty mask. A full slice step
selects a smallest slice. A boundary step selects one next to an empty slice.
The proof that lattice membership supplies these steps is in the paper. -/
inductive Slice : ℕ → ℕ → ℕ → Prop
  | base (d : ℕ) (h : 0 < d) : Slice 0 d 1
  | full {r d s t} : Slice r d t → 4*t ≤ s → Slice (r+1) d s
  | boundary {r d e s t} : Slice r e t → 2*e ≤ d → t ≤ s → Slice (r+1) d s

theorem trade {r d s : ℕ} (h : Slice r d s) (k : ℕ) (lim : d < 2^(k+1)) :
    4^r ≤ s * 4^k := by
  induction h generalizing k with
  | base d hd =>
    simp only [pow_zero, one_mul]
    have p : 0 < (4:ℕ)^k := by positivity
    omega
  | @full r d s t h le ih =>
    calc
      4^(r+1) = 4 * 4^r := by ring
      _ ≤ 4 * (t * 4^k) := Nat.mul_le_mul_left _ (ih k lim)
      _ = (4*t) * 4^k := by ring
      _ ≤ s * 4^k := Nat.mul_le_mul_right _ le
  | @boundary r d e s t h cost le ih =>
    cases k with
    | zero =>
      have pos : 0 < e := by
        clear ih lim cost le
        induction h with
        | base _ hp => exact hp
        | full _ _ hp => exact hp
        | boundary _ _ _ hp => omega
      norm_num at lim
      omega
    | succ j =>
      have small : e < 2^(j+1) := by rw [pow_succ] at lim; omega
      calc
        4^(r+1) = 4^r * 4 := pow_succ _ _
        _ ≤ (t * 4^j) * 4 := Nat.mul_le_mul_right _ (ih j small)
        _ = t * 4^(j+1) := by ring
        _ ≤ s * 4^(j+1) := Nat.mul_le_mul_right _ le

#print axioms trade
#print axioms cut
#print axioms starSingleton
#print axioms connected
#print axioms starHeight
#print axioms starUpper
#print axioms involution
#print axioms outside
#print axioms parity
#print axioms noCommonRoot
#print axioms cleared
#print axioms smallLift
#print axioms impostor
#print axioms transfer
end ATG.LocalWorlds
