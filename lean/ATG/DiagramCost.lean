import ATG.JointSelection
import Mathlib.Data.Fintype.Sum

namespace ATG.DiagramCost

/-- The binary face argument gives these bounds on valuations and support.
A block with at most t binary differences can be matched by j pairs. -/
theorem packing (r t u v s : ℕ) (slices : 2^(r-t) ≤ s)
    (sum : r ≤ u+v) (a : r ≤ t+u) (b : r ≤ t+v) :
    ∃ j, 2*j ≤ r ∧ 2^j ≤ s ∧
    70^j * 10^(r-2*j) ≤ 2^t * 5^u * 7^v := by
  let j := min (r-t) (r/2)
  have h : 2*j ≤ r := by unfold j; omega
  refine ⟨j, h, le_trans (Nat.pow_le_pow_right (by decide : 0 < 2)
    (show j ≤ r-t by unfold j; omega)) slices, ?_⟩
  let x := r-j-t
  let y := r-j-x-u
  have hx : x+j ≤ u := by unfold x j; omega
  have hy : j+y ≤ v := by unfold y x j; omega
  have ht : r-j ≤ t+x := by unfold x; omega
  have hu : r-j ≤ u+y := by unfold y x j; omega
  have hx0 : x = 0 ∨ y = 0 := by unfold y x j; omega
  have htwo : 2^(r-j) * 5^(r-j) * 7^j ≤ 2^t * 5^u * 7^v := by
    by_cases e : r-j ≤ t
    · have e1 : r-j ≤ u+y := hu
      calc
        _ ≤ 2^t * 5^(u+y) * 7^j := by gcongr <;> omega
        _ = 2^t * 5^u * (5^y * 7^j) := by rw [pow_add]; ring
        _ ≤ 2^t * 5^u * (7^y * 7^j) := by gcongr; norm_num
        _ ≤ _ := by rw [← pow_add]; gcongr <;> omega
    · have h1 : r-j+x ≤ u+v-j := by unfold x j; omega

      have hv : j+x ≤ v := by unfold x j; omega
      have hv' : j+x+(r-j-u) ≤ v := by unfold x j; omega
      let z := r-j-u
      calc
        _ ≤ 2^(t+x) * 5^(u+z) * 7^j := by unfold z; gcongr <;> omega
        _ = 2^t * 5^u * (2^x * 5^z * 7^j) := by rw [pow_add, pow_add]; ring
        _ ≤ 2^t * 5^u * (7^x * 7^z * 7^j) := by gcongr <;> norm_num
        _ ≤ _ := by rw [← pow_add, ← pow_add]; unfold z; gcongr <;> omega
  have id : 70^j * 10^(r-2*j) = 2^(r-j) * 5^(r-j) * 7^j := by
    rw [show r-j = j+(r-2*j) by omega, pow_add, pow_add]
    rw [show (70 : ℕ) = 2*5*7 by decide, show (10 : ℕ) = 2*5 by decide]
    simp only [mul_pow]
    ring
  exact id.le.trans htwo

def Stable {X Y M : Type*} (f : X → X) (h : X → Y) (m : X → M) : Prop :=
  ∀ x y, h x = h y → m x = m y → h (f x) = h (f y) ∧ m (f x) = m (f y)

theorem iterate {X Y M : Type*} {f : X → X} {h : X → Y} {m : X → M}
    (ok : Stable f h m) (x y : X) (e : h x = h y) (l : m x = m y) (t : ℕ) :
    h (f^[t] x) = h (f^[t] y) ∧ m (f^[t] x) = m (f^[t] y) := by
  induction t with
  | zero => exact ⟨e,l⟩
  | succ t ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact ok _ _ ih.1 ih.2

/-- On a prime cycle a translation-invariant equivalence separating 0 and 1
has singleton classes. -/
theorem primeRigid {p : ℕ} [Fact p.Prime] {M : Type*} (m : ZMod p → M)
    (shift : ∀ x y z, m x = m y → m (x+z) = m (y+z))
    (ne : m 0 ≠ m 1) : Function.Injective m := by
  intro x y e
  by_contra diff
  have d : y-x ≠ 0 := sub_ne_zero.mpr (Ne.symm diff)
  have step : ∀ z, m z = m (z+(y-x)) := by
    intro z
    have a := shift x y (z-x) e
    rw [show x+(z-x) = z by ring, show y+(z-x) = z+(y-x) by ring] at a
    exact a
  have nstep : ∀ n : ℕ, m 0 = m ((n : ZMod p)*(y-x)) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Nat.cast_succ, add_mul, one_mul]
      exact ih.trans (step _)
  have a := nstep ((y-x)⁻¹).val
  rw [ZMod.natCast_zmod_val, inv_mul_cancel₀ d] at a
  exact ne a

theorem disjointBound {X M : Type*} [Fintype X] [Fintype M]
    (a b : X → M) (ha : Function.Injective a) (hb : Function.Injective b)
    (cross : ∀ x y, a x ≠ b y) : 2 * Fintype.card X ≤ Fintype.card M := by
  let g : X ⊕ X → M := Sum.elim a b
  have inj : Function.Injective g := by
    intro x y h
    cases x <;> cases y
    · exact congrArg Sum.inl (ha h)
    · exact False.elim (cross _ _ h)
    · exact False.elim (cross _ _ h.symm)
    · exact congrArg Sum.inr (hb h)
  have n : Fintype.card (X ⊕ X) ≤ Fintype.card M := Fintype.card_le_of_injective (f := g) inj
  simpa [two_mul] using n

/-- Phase implications of the coarse decoder. The fine decoder forces
the separation on the last phase. Together these require at least 2p labels. -/
theorem clockBound {p : ℕ} [Fact p.Prime] {M : Type*} [Fintype M]
    (a b c : ZMod p → M)
    (ab : ∀ x y, a x = a y → b x = b y)
    (bc : ∀ x y, b x = b y → c x = c y)
    (ca : ∀ x y, c x = c y → a (x+1) = a (y+1))
    (cross : ∀ x y, a x ≠ b y)
    (fine : c 0 ≠ c 1) : 2*p ≤ Fintype.card M := by
  have shift : ∀ x y z, c x = c y → c (x+z) = c (y+z) := by
    intro x y z e
    have aux : ∀ k : ℕ, c (x+k) = c (y+k) := by
      intro k
      induction k with
      | zero => simpa using e
      | succ k ih =>
        rw [Nat.cast_succ, ← add_assoc, ← add_assoc]
        exact bc _ _ (ab _ _ (ca _ _ ih))
    simpa using aux z.val
  have ci := primeRigid c shift fine
  have bi : Function.Injective b := fun _ _ e => ci (bc _ _ e)
  have ai : Function.Injective a := fun _ _ e => bi (ab _ _ e)
  simpa using disjointBound a b ai bi cross

theorem noiseThreshold (rho : ℚ) :
    9800 * (1+rho) < 10000 ↔ rho < 1/49 := by
  constructor <;> intro h <;> linarith

/-- One tick on three phases of a prime-sized clock. -/
def tick {p : ℕ} (x : Fin 3 × ZMod p) : Fin 3 × ZMod p :=
  if x.1 = 0 then (1,x.2) else if x.1 = 1 then (2,x.2) else (0,x.2+1)

def coarse {p : ℕ} (x : Fin 3 × ZMod p) : Bool := decide (x.1 = 2)

def fine {p : ℕ} (x : Fin 3 × ZMod p) : Fin 3 × ZMod p :=
  if x.1 = 2 ∧ x.2 = 1 then (2,0) else x

theorem primeClock {p : ℕ} [Fact p.Prime] {M : Type*} [Fintype M]
    (m : Fin 3 × ZMod p → M)
    (h : Stable tick coarse m) (k : Stable tick fine m) :
    2*p ≤ Fintype.card M := by
  apply clockBound (fun x => m (0,x)) (fun x => m (1,x)) (fun x => m (2,x))
  · intro x y e
    simpa [tick] using (h (0,x) (0,y) rfl e).2
  · intro x y e
    simpa [tick] using (h (1,x) (1,y) rfl e).2
  · intro x y e
    simpa [tick] using (h (2,x) (2,y) rfl e).2
  · intro x y e
    have bad := (h (0,x) (1,y) rfl e).1
    simp [tick, coarse] at bad
  · intro e
    have same : fine ((2,0) : Fin 3 × ZMod p) = fine (2,1) := by simp [fine]
    have bad := (k (2,0) (2,1) same e).1
    simp [tick, fine] at bad

theorem pentagon (x y : ZMod 5)
    (hx : x=0 ∨ x=1 ∨ x= -1) (hy : y=0 ∨ y=1 ∨ y= -1)
    (eq : y=2*x) : x=0 ∧ y=0 := by
  rcases hx with rfl|rfl|rfl <;> rcases hy with rfl|rfl|rfl <;>
    revert eq <;> decide

theorem nextPair (rho : ℚ) (j : ℕ) :
    49*(1-rho+rho*2^(j+1)) < 50*(1-rho+rho*2^j) ↔
      rho*(1+48*2^j) < 1 := by
  rw [pow_succ]
  constructor <;> intro h <;> linarith

#print axioms primeClock
#print axioms pentagon
#print axioms nextPair
#print axioms clockBound
#print axioms noiseThreshold
#print axioms packing
#print axioms iterate
#print axioms primeRigid
#print axioms disjointBound
end ATG.DiagramCost
