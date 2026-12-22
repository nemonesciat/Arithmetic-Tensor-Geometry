import Init

/- Paper XLVII. Work over natural lifts. All the identities for the
scanner involve only addition and multiplication and can be reduced
modulo any integer. At site 0 the missing left neighbour is zero. -/
namespace ATG.MovingProbe

abbrev Row := Nat → Nat

def step (x : Row) : Row
  | 0 => x 0
  | i+1 => x (i+1) + x i

def run (x : Row) : Nat → Row
  | 0 => x
  | t+1 => step (run x t)

def traceAt (x : Row) (j t : Nat) := run x (2*j+t) j

def sumTo (f : Row) : Row
  | 0 => 0
  | t+1 => sumTo f t + f t

/-- Impulse coefficients. The column at t = 1 is the Catalan sequence. -/
def coeff : Nat → Row
  | 0 => fun _ => 1
  | j+1 => sumTo (fun r => coeff j (r+2))

def conv (y : Row) (j t : Nat) : Nat :=
  match j with
  | 0 => y 0
  | i+1 => coeff (i+1) t * y 0 + conv (fun n => y (n+1)) i t

theorem conv_zero (j : Nat) (y : Row) : conv y j 0 = y j := by
  induction j generalizing y with
  | zero => rfl
  | succ j ih => rw [conv,coeff,sumTo,Nat.zero_mul,Nat.zero_add,ih]

theorem conv_step (j t : Nat) (y : Row) :
    conv y (j+1) (t+1) = conv y (j+1) t + conv y j (t+2) := by
  induction j generalizing y with
  | zero => simp [conv,coeff,sumTo,Nat.add_mul]; omega
  | succ j ih =>
    have expand (i u : Nat) : conv y (i+1) u =
        coeff (i+1) u * y 0 + conv (fun n => y (n+1)) i u := rfl
    rw [expand,expand (j+1) t,expand j (t+2),ih,coeff,sumTo,Nat.add_mul]
    omega

theorem trace_step (x : Row) (j t : Nat) :
    traceAt x (j+1) (t+1) = traceAt x (j+1) t + traceAt x j (t+2) := by
  unfold traceAt
  rw [← Nat.add_assoc,run,step,show 2*(j+1)+t = 2*j+(t+2) by omega]

/-- The readings at even ticks determine the entire future trace. -/
theorem trace_conv (x : Row) (j t : Nat) :
    traceAt x j t = conv (fun i => traceAt x i 0) j t := by
  induction j generalizing t with
  | zero =>
    induction t with
    | zero => rfl
    | succ t ih => exact ih
  | succ j ih =>
    induction t with
    | zero => rw [conv_zero]
    | succ t ht => rw [trace_step,conv_step,ht,ih]

example : (List.range 8).map (fun j => coeff j 1) =
    [1,1,2,5,14,42,132,429] := by decide

/-- Finite decreasing families of first-block options stabilize. -/
theorem stabilize {A : Type} (xs : List A) (ok : Nat → A → Prop)
    (mono : ∀ n m a, n ≤ m → ok m a → ok n a) :
    ∃ d : Nat, ∀ a ∈ xs, ok d a → ∀ n, ok n a := by
  induction xs with
  | nil => exact ⟨0,by simp⟩
  | cons a xs ih =>
    obtain ⟨d,h⟩ := ih
    by_cases e : ∃ n, ¬ ok n a
    · obtain ⟨k,hk⟩ := e
      refine ⟨d+k,fun b hb ob n => ?_⟩
      rcases List.mem_cons.mp hb with eq | mem
      · subst b
        exact False.elim (hk (mono k _ _ (by omega) ob))
      · exact h b mem (mono d _ _ (by omega) ob) n
    · refine ⟨d,fun b hb ob n => ?_⟩
      rcases List.mem_cons.mp hb with eq | mem
      · subst b
        exact Classical.byContradiction (fun hn => e ⟨n,hn⟩)
      · exact h b mem ob n

/-- Difference and translation of finite solutions transfer a
homogeneous stabilization bound to inhomogeneous first blocks. -/
theorem transfer {A : Type} (d : Nat) (fits zero : Nat → A → Prop)
    (possible : ∀ n, ∃ a, fits n a)
    (mono : ∀ n m a, n ≤ m → fits m a → fits n a)
    (sub add : A → A → A)
    (diff : ∀ n a b, fits n a → fits n b → zero n (sub a b))
    (shift : ∀ n a b, zero n a → fits n b → fits n (add a b))
    (cancel : ∀ a b, add (sub a b) b = a)
    (stable : ∀ a, zero d a → ∀ n, zero n a)
    (a : A) (ha : fits d a) (n : Nat) : fits n a := by
  obtain ⟨b,hb⟩ := possible (d+n)
  have u := stable _ (diff d a b ha (mono d _ _ (by omega) hb)) n
  have v := shift n _ b u (mono n _ _ (by omega) hb)
  rwa [cancel] at v

/-- Abstract dyadic block argument. loss j counts erasures in
[2^j,2^(j+1)). The injection hypothesis is the Hankel step in the paper. -/
def total (loss : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total loss n + loss n

theorem cheap_block (loss : Nat → Nat) (B C : Nat)
    (bound : ∀ n, total loss n ≤ B*n + C) (start : Nat) :
    ∃ j, start ≤ j ∧ loss j ≤ B := by
  have grow (n : Nat) (h : ∀ j, start ≤ j → j < start+n → B < loss j) :
      B*n+n ≤ total loss (start+n) := by
    induction n with
    | zero => simp
    | succ n ih =>
      have u := ih (fun j hj ht => h j hj (by omega))
      have v := h (start+n) (by omega) (by omega)
      rw [Nat.add_succ start n,total,Nat.mul_succ]
      omega
  let n := B*start+C+1
  have aux (k : Nat) :
      (∃ j, start ≤ j ∧ loss j ≤ B) ∨
      (∀ j, start ≤ j → j < start+k → B < loss j) := by
    induction k with
    | zero => exact Or.inr (by intros; omega)
    | succ k ih =>
      rcases ih with found | big
      · exact Or.inl found
      by_cases h : loss (start+k) ≤ B
      · exact Or.inl ⟨start+k,by omega,h⟩
      refine Or.inr (fun j hj ht => ?_)
      by_cases e : j = start+k
      · subst j; omega
      exact big j hj (by omega)
  rcases aux n with h | h
  · exact h
  have u := grow n h
  have v := bound (start+n)
  rw [Nat.mul_add] at v
  omega

theorem prefix_bound (loss count : Nat → Nat) (m B C : Nat) (hm : 0 < m)
    (bound : ∀ n, total loss n ≤ B*n + C)
    (inject : ∀ i j, i ≤ j → count i ≤ m ^ loss j) (i : Nat) :
    count i ≤ m ^ B := by
  obtain ⟨j,h,e⟩ := cheap_block loss B C bound i
  exact Nat.le_trans (inject i j h) (Nat.pow_le_pow_right hm e)

#print axioms cheap_block
#print axioms prefix_bound
#print axioms trace_conv
#print axioms stabilize
#print axioms transfer
end ATG.MovingProbe
