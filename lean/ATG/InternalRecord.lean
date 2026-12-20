import ATG.Transverse

namespace ATG.InternalRecord

/-- Only entries below n are used. The last site feeds the first. -/
def prev (n i : ℕ) := if i = 0 then n-1 else i-1
def nextSite (n i : ℕ) := if i+1 = n then 0 else i+1

/-- A full circuit reads all idempotent coefficients from a common seed. -/
theorem circuit (n : ℕ) (hn : 2 ≤ n)
    (b : ℕ → ℚ) (bit : ∀ i, i < n → b i ^ 2 = b i)
    (z r : ℕ → ℕ → ℚ)
    (seed : ∀ i, i < n → z 0 i = if i = 0 then 1 else 0)
    (blank : ∀ i, i < n → r 0 i = 0)
    (move : ∀ t i, i < n → z (t+1) i = z t (prev n i)^2 +
      2*z t i*(z t (nextSite n i)+b i*r t i))
    (write : ∀ t i, i < n → r (t+1) i = r t i^2 + b i*z t i^2)
    (t : ℕ) (ht : t ≤ n) (i : ℕ) (hi : i < n) :
    z t i = (if i = t ∨ (i = 0 ∧ t = n) then 1 else 0) ∧
    r t i = (if i < t then b i else 0) := by
  induction t generalizing i with
  | zero =>
    rw [seed i hi, blank i hi]
    simp [show 0 ≠ n by omega]
  | succ t ih =>
    have cur := ih (by omega) i hi
    have hp : prev n i < n := by unfold prev; split <;> omega
    have hq : nextSite n i < n := by unfold nextSite; split <;> omega
    have back := (ih (by omega) _ hp).1
    have ahead := (ih (by omega) _ hq).1
    have van : 2*z t i*(z t (nextSite n i)+b i*r t i) = 0 := by
      by_cases h : i = t
      · have ne : nextSite n i ≠ t := by unfold nextSite; split <;> omega
        rw [ahead, cur.2]
        simp [ne, show t ≠ n by omega, show ¬ i < t by omega]
      · rw [cur.1, if_neg (by omega)]
        ring
    constructor
    · rw [move t i hi, van, add_zero, back]
      unfold prev
      split_ifs <;> first | omega | norm_num
    · rw [write t i hi, cur.1, cur.2]
      split_ifs <;> first | omega | simp [bit i hi]

theorem contrast (d : ℕ) (a e : ℚ) :
    ((2*a^d*e^d)^2 + 2*(e^(2*d))^2) - 2*(e^(2*d))^2 =
    4*a^(2*d)*e^(2*d) := by
  rw [Nat.mul_comm 2 d, pow_mul, pow_mul]
  ring

theorem fisherLoss (p q a b : ℚ) (hp : p ≠ 0) (hq : q ≠ 0) (hs : p+q ≠ 0) :
    a^2/p + b^2/q - (a+b)^2/(p+q) = (q*a-p*b)^2/(p*q*(p+q)) := by
  field_simp
  ring

/-- A common decoder forces separation of the claimed property. -/
theorem descent {L M P : Type*} (record : L → M) (target : L → P) [Nonempty P] :
    (∃ decode : M → P, ∀ l, decode (record l) = target l) ↔
    (∀ a b, record a = record b → target a = target b) := by
  classical
  constructor
  · rintro ⟨d, hd⟩ a b eq
    rw [← hd a, ← hd b, eq]
  · intro h
    refine ⟨fun m => if he : ∃ a, record a = m then target he.choose
      else Classical.arbitrary P, ?_⟩
    intro l
    have ex : ∃ a, record a = record l := ⟨l, rfl⟩
    simp only [dif_pos ex]
    exact h _ _ ex.choose_spec

/-- All coordinate-subset comparisons occur already on binary laws. -/
theorem views {I : Type*} (s t : Set I) :
    (∀ a b : I → Bool, (∀ i ∈ t, a i = b i) → ∀ i ∈ s, a i = b i) ↔ s ⊆ t := by
  classical
  constructor
  · intro h i hi
    by_contra hn
    have d := h (fun _ => false) (fun j => decide (j = i))
      (by intro j hj; have ne : j ≠ i := by intro e; exact hn (e ▸ hj)
          simp [ne]) i hi
    simp at d
  · intro h a b e i hi
    exact e i (h hi)

/-- A shared possible outcome and equal memory cannot conceal a target difference.
    Conversely this edge condition constructs a decoder on all reachable pairs. -/
theorem preserve {S Y M P : Type*} [Nonempty P] (possible : S → Y → Prop)
    (memory : S → M) (target : S → P) :
    (∃ d : M × Y → P, ∀ s y, possible s y → d (memory s, y) = target s) ↔
    (∀ s t y, possible s y → possible t y → memory s = memory t → target s = target t) := by
  let R := {a : S × Y // possible a.1 a.2}
  let recd : R → M × Y := fun a => (memory a.val.1, a.val.2)
  let val : R → P := fun a => target a.val.1
  constructor
  · rintro ⟨d, h⟩ s t y hs ht eq
    rw [← h s y hs, ← h t y ht, eq]
  · intro h
    have ok : ∀ a b, recd a = recd b → val a = val b := by
      rintro ⟨⟨s,y⟩, hs⟩ ⟨⟨t,z⟩, ht⟩ e
      change (memory s, y) = (memory t, z) at e
      obtain ⟨same, rfl⟩ := Prod.mk.inj e
      exact h s t y hs ht same
    obtain ⟨d, hd⟩ := (descent recd val).mpr ok
    exact ⟨d, fun s y hy => hd ⟨(s,y), hy⟩⟩

#print axioms preserve
#print axioms descent
#print axioms views
#print axioms circuit
#print axioms contrast
#print axioms fisherLoss
end ATG.InternalRecord
