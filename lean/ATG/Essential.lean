import ATG.Crossed

/- Arithmetic certificates for the nine-coordinate cycle and the switched probe. -/
namespace ATG.Essential
abbrev Vec := ℕ × ℕ × ℕ

def next (x : Vec) : Vec :=
  (x.1 + x.2.2, x.2.1 + x.1, x.2.2 + x.2.1 + 1)

def clock (n : ℕ) := next^[n] (0,0,0)

theorem six (m : ℕ) :
    next^[6] (m,m,m) = (64*m+21,64*m+21,64*m+21) := by
  simp only [Function.iterate_succ_apply', Function.iterate_zero_apply, next, Prod.mk.injEq]
  omega

theorem reset (k : ℕ) :
    ∃ m : ℕ, clock (6*k) = (m,m,m) ∧ 3*m+1 = 2^(6*k) := by
  induction k with
  | zero => exact ⟨0,rfl,rfl⟩
  | succ k ih =>
    obtain ⟨m, hm, h⟩ := ih
    refine ⟨64*m+21, ?_, ?_⟩
    · unfold clock at *
      rw [show 6*(k+1)=6+6*k by omega, Function.iterate_add_apply, hm, six]
    · rw [show 6*(k+1)=6*k+6 by omega, pow_add]
      omega

def narrow (x : Vec) : Prop :=
  x.1 ≤ x.2.1+2 ∧ x.2.1 ≤ x.1+2 ∧
  x.1 ≤ x.2.2+2 ∧ x.2.2 ≤ x.1+2 ∧
  x.2.1 ≤ x.2.2+2 ∧ x.2.2 ≤ x.2.1+2

theorem spread (n : ℕ) : narrow (clock n) := by
  obtain ⟨m,hm,_⟩ := reset (n/6)
  unfold clock at *
  rw [show n=n%6+6*(n/6) from (Nat.mod_add_div n 6).symm,
    Function.iterate_add_apply,hm]
  have h := Nat.mod_lt n (by decide : 0 < 6)
  generalize n%6 = i at *
  interval_cases i <;>
    simp only [Function.iterate_succ_apply', Function.iterate_zero_apply, narrow, next] <;>
    omega

/-- An expensive edge cannot tie even if its source is two levels cheaper. -/
theorem margin (a b w : ℕ) (h : a ≤ b+2) (hw : w ≤ 2) :
    a+w < b+5 := by omega

/-- Whether a site has lost its unique least-cost term. Index zero is missing.
    Number the remaining sites by successive distance along the cycle. -/
theorem propagate (lost : ℕ → ℕ → Prop)
    (absent : ∀ n, lost n 0)
    (pass : ∀ n i, lost n i → lost (n+1) (i+1))
    (n i : ℕ) (h : i ≤ n) : lost n i := by
  induction i generalizing n with
  | zero => exact absent _
  | succ i ih =>
    cases n with
    | zero => omega
    | succ n => exact pass _ _ (ih n (by omega))

theorem all_eight (lost : ℕ → ℕ → Prop)
    (absent : ∀ n, lost n 0)
    (pass : ∀ n i, lost n i → lost (n+1) (i+1)) :
    ∀ i : Fin 9, lost 8 i.val := fun i => propagate lost absent pass 8 i.val (by omega)

theorem amplify (d : ℕ → ℕ) (start : 1 ≤ d 8)
    (step : ∀ n, 2*d n ≤ d (n+1)) (k : ℕ) :
    2^k ≤ d (8+k) := by
  induction k with
  | zero => exact start
  | succ k ih =>
    rw [pow_succ, ← Nat.add_assoc]
    have := step (8+k)
    omega

/-- Each bit shifts all three phase costs by the same accumulated integer. -/
def shift (d : ℕ) (x : Vec) := (x.1+d,x.2.1+d,x.2.2+d)
theorem record (x : Vec) (d bit : ℕ) :
    shift bit (next (shift d x)) = shift (2*d+bit) (next x) := by
  simp only [shift,next,Prod.mk.injEq]
  omega

def code : List Bool → ℕ
  | [] => 0
  | b :: l => (if b then 2^l.length else 0) + code l

theorem code_lt (l : List Bool) : code l < 2^l.length := by
  induction l with
  | nil => decide
  | cons b l ih =>
    cases b <;> simp only [code, List.length_cons, pow_succ] <;> simp <;> omega

theorem decode (l r : List Bool) (h : l.length = r.length) (he : code l = code r) :
    l = r := by
  induction l generalizing r with
  | nil => cases r <;> simp_all
  | cons a l ih =>
    cases r with
    | nil => simp at h
    | cons b r =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      have hl := code_lt l
      rw [h] at hl
      have hr := code_lt r
      have hb : a=b := by
        cases a <;> cases b <;> simp [code,h] at he ⊢ <;> omega
      subst b
      simp only [code,h,Nat.add_right_inj] at he
      rw [ih r h he]

theorem append_code (l r : List Bool) :
    code (l ++ r) = code l * 2^r.length + code r := by
  induction l with
  | nil => simp [code]
  | cons b l ih =>
    cases b <;> simp [code,ih,pow_add] <;> ring

/-- Going back three columns shifts a row by the sum of the three signs.
    Encode minus one by two modulo three. -/
theorem full_cycle (a b c : ℕ) (ha : a = 1 ∨ a = 2)
    (hb : b = 1 ∨ b = 2) (hc : c = 1 ∨ c = 2) :
    (a+b+c)%3 = 0 ↔ a=b ∧ b=c := by omega

/-- Strict separation between a missing-coordinate bound and the full limit. -/
theorem deletion_gap (k u : ℕ) (h : 3*u + 1 = 2^(8+k)) :
    (u:ℝ) + 2^k = (1/3+1/256:ℝ)*2^(8+k) - 1/3 := by
  have hh : 3*(u:ℝ)+1=2^(8+k) := by exact_mod_cast h
  rw [pow_add] at hh ⊢
  linarith

/-- Difference of shifted costs on a directed two-site restriction. -/
def diff (z : ℤ) := z + min z (-1)

theorem pair_rule (d k : ℕ) :
    diff^[d+1+k] (d : ℤ) = -(2^k : ℤ) := by
  have zero (i : ℕ) : diff^[i] (i:ℤ) = 0 := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [Function.iterate_succ_apply, show diff ((↑(i+1 : ℕ)) : ℤ) = ↑i by
        unfold diff; omega]
      exact ih
  induction k with
  | zero =>
    rw [Nat.add_zero, Function.iterate_succ_apply', zero]
    decide
  | succ k ih =>
    rw [← Nat.add_assoc, Function.iterate_succ_apply', ih, pow_succ]
    have h : 0 < (2:ℤ)^k := by positivity
    unfold diff
    omega

/-- Fixed length price of recovering the bit schedule. -/
theorem code_concat_inj (a b c d : List Bool)
    (hab : a.length = b.length) (hcd : c.length = d.length)
    (eq : code a * 2^c.length + code c = code b * 2^d.length + code d) :
    a ++ c = b ++ d := by
  apply decode
  · simp [hab,hcd]
  · simpa only [append_code] using eq

#print axioms pair_rule
#print axioms code_concat_inj
#print axioms append_code
#print axioms full_cycle
#print axioms deletion_gap
#print axioms reset
#print axioms spread
#print axioms all_eight
#print axioms amplify
#print axioms record
#print axioms decode
end ATG.Essential
