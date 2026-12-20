import ATG.LocalWorlds

namespace ATG.JointSelection

/-- With a common reference, transporting an operation to the observed domain
is possible exactly if it respects the fibers. -/
theorem transport {X Y : Type*} [Nonempty Y] (h : X → Y) (f : X → X) :
    (∃ g : Y → Y, ∀ x, g (h x) = h (f x)) ↔
    (∀ x y, h x = h y → h (f x) = h (f y)) :=
  ATG.InternalRecord.descent h (fun x => h (f x))

/-- The two paths through a translated composite also agree. -/
theorem compose {X Y : Type*} (h : X → Y) (f g : X → X) (u v : Y → Y)
    (hf : ∀ x, h (f x) = u (h x)) (hg : ∀ x, h (g x) = v (h x)) (x : X) :
    h (g (f x)) = v (u (h x)) := by rw [hg,hf]

/-- Indicator values at a,b and one other vertex. The full graph
has one 2-edge and cliques excluding b and a at 5 and 7. -/
theorem cut (a b c : ℤ) (d : ℤ) (ab : a ≠ b ∨ a ≠ c ∨ b ≠ c)
    (ha : a^2=a) (hb : b^2=b) (hc : c^2=c)
    (e : 2 ∣ d*a-d*b) (f : 5 ∣ d*a-d*c) (g : 7 ∣ d*b-d*c) :
    10 ∣ d ∨ 14 ∣ d ∨ 35 ∣ d := by
  rcases ATG.LocalWorlds.bit a ha with rfl | rfl <;>
    rcases ATG.LocalWorlds.bit b hb with rfl | rfl <;>
    rcases ATG.LocalWorlds.bit c hc with rfl | rfl <;>
    simp_all <;> omega

def Boundary (d p : ℕ) := 10*p ∣ d ∨ 14*p ∣ d ∨ 35*p ∣ d

/-- An occupied slice next to an empty one has a one-copy price
after division by the edge label. These conditions rule out rank below
N for price below 70, once all nonempty slices are proper. -/
theorem support {I : Type*} (a b c : I) (hc : c ≠ a)
    (live : I → Prop) (on : ∃ i, live i) (off : ∃ i, ¬live i)
    (d : ℕ) (pos : 0 < d)
    (two : ¬ (live a ↔ live b) → Boundary d 2)
    (five : ¬ (live a ↔ live c) → Boundary d 5)
    (seven : ∀ i, i ≠ a → ¬ (live b ↔ live i) → Boundary d 7) :
    70 ≤ d := by
  by_contra low
  have eq : ∀ i, i ≠ a → (live b ↔ live i) := by
    intro i hi
    by_contra h
    have e := seven i hi h
    norm_num [Boundary] at e
    omega
  have ne : ¬ (live a ↔ live b) := by
    intro e
    have all : ∀ i, live b ↔ live i := by
      intro i
      by_cases hi : i = a
      · subst i; exact e.symm
      · exact eq i hi
    obtain ⟨i, hi⟩ := on
    obtain ⟨j, hj⟩ := off
    exact hj ((all j).mp ((all i).mpr hi))
  have e := two ne
  have f := five (fun h => ne (h.trans (eq c hc).symm))
  norm_num [Boundary] at e f
  omega

theorem mask (a b x y : ℤ) :
    (10*a)*(5*x+7*y)+(5*a+7*b)*(10*x)-(10*a)*(10*x) =
    70*(a*y+b*x) := by ring

theorem maskPrice (d : ℕ) (h : 0 < d) (e : 2 ∣ d) (f : 5 ∣ d) (g : 7 ∣ d) :
    70 ≤ d := by omega

theorem strict : 70^2 * 2 < (100:ℕ)^2 := by norm_num

theorem repeated (r : ℕ) (hr : 0 < r) :
    (70^2 * 2 : ℕ)^r < (100^2 : ℕ)^r := by
  exact Nat.pow_lt_pow_left strict (by omega)

theorem balance (d s n : ℕ) (h : d^2 * s = n) (r : ℕ) :
    (d^r)^2 * s^r = n^r := by rw [← h, mul_pow]; ring

theorem parallelogram (x y : ℚ) :
    (x+y)^2 + (x-y)^2 = 2*x^2+2*y^2 := by ring

/-- Two diagonal readings of variance v force zero cross term if
their sum still has twice that variance. -/
theorem white (v c : ℚ) (e : v + v + 2*c = 2*v) : c = 0 := by linarith

/-- One step of a scalar covariance recursion and its stationary value. -/
theorem stationary (a w v : ℚ) (h : (1-a^2)*v=w) :
    a^2*v+w=v := by linear_combination -h

theorem geometric (a w v : ℚ) (h : (1-a^2)*v=w)
    (f : ℕ → ℚ) (start : f 0=0) (step : ∀ k, f (k+1)=a^2*f k+w) (k : ℕ) :
    f k = v*(1-(a^2)^k) := by
  induction k with
  | zero => rw [start]; ring
  | succ k ih =>
    rw [step, ih, pow_succ]
    linear_combination -h

theorem quantumSign (s : ℚ) (hs : s^2=1) :
    ((1+s)^2-(1-s)^2)/8 = s/2 ∧ ((1+s)^2+(1-s)^2)/8 = 1/2 := by
  constructor
  · ring
  · linear_combination hs/4

#print axioms white
#print axioms stationary
#print axioms geometric
#print axioms quantumSign
#print axioms transport
#print axioms compose
#print axioms cut
#print axioms support
#print axioms mask
#print axioms maskPrice
#print axioms strict
#print axioms repeated
#print axioms balance
#print axioms parallelogram
end ATG.JointSelection
