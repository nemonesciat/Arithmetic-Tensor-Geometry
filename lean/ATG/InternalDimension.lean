import Std

/-! Promise-exact streaming memory for downward closed observations.
No finiteness assumption is needed for the injection; count finite profiles
in the paper. The relation R is the prerequisite relation. -/
namespace ATG.InternalDimension
open scoped Classical
noncomputable section

variable {P : Type} {R : P → P → Prop} {f : Nat}

structure Report (R : P → P → Prop) where
  has : P → Prop
  down : ∀ {x y}, R x y → has y → has x

structure Profile (R : P → P → Prop) (f : Nat) where
  c : P → Nat
  cap : ∀ x, c x ≤ f+1
  mono : ∀ {x y}, R x y → c x ≤ c y

def lost (ok : Report R → Prop) : List (Report R) → Nat
  | [] => 0
  | r :: rs => (if ok r then 0 else 1) + lost ok rs

theorem lost_append (ok : Report R → Prop) (a b : List (Report R)) :
    lost ok (a ++ b) = lost ok a + lost ok b := by
  induction a with
  | nil => simp [lost]
  | cons r rs ih => simp [lost, ih, Nat.add_assoc]

theorem lost_order {a b : Report R → Prop} (h : ∀ r, b r → a r)
    (w : List (Report R)) : lost a w ≤ lost b w := by
  induction w with
  | nil => exact Nat.le_refl _
  | cons r rs ih =>
    simp only [lost]
    have := h r
    split <;> split <;> first | omega | contradiction | solve_by_elim

def Valid (f : Nat) (w : List (Report R)) (d : Report R) : Prop :=
  lost (fun r => ∀ x, d.has x → r.has x) w ≤ f ∧
  ∀ x, ¬ d.has x → f < lost (fun r => r.has x) w

def summary (f : Nat) (w : List (Report R)) : Profile R f where
  c x := min (f+1) (lost (fun r => r.has x) w)
  cap _ := Nat.min_le_left _ _
  mono := by
    intro x y h
    have e := lost_order (R := R) (a := fun r => r.has x) (b := fun r => r.has y)
      (fun r => r.down h) w
    omega

def update (s : Profile R f) (r : Report R) : Profile R f where
  c x := min (f+1) (s.c x + if r.has x then 0 else 1)
  cap _ := Nat.min_le_left _ _
  mono := by
    intro x y h
    have e := s.mono h
    have imp : r.has y → r.has x := r.down h
    split <;> split <;> first | omega | contradiction | solve_by_elim

theorem profile_ext {s t : Profile R f} (e : ∀ x, s.c x = t.c x) : s = t := by
  cases s; cases t
  congr
  exact funext e

theorem online (w : List (Report R)) (r : Report R) :
    summary f (w ++ [r]) = update (summary f w) r := by
  apply profile_ext
  intro x
  simp only [summary, update, lost_append, lost]
  omega

theorem reads {w : List (Report R)} {d : Report R} (v : Valid f w d) (x : P) :
    (summary f w).c x ≤ f ↔ d.has x := by
  simp only [summary]
  constructor
  · intro hx
    apply Classical.byContradiction
    intro hn
    have := v.2 x hn
    omega
  · intro hx
    have e := lost_order (a := fun r : Report R => r.has x)
      (b := fun r => ∀ y, d.has y → r.has y) (fun _ h => h x hx) w
    have := v.1
    omega

def cut (s : Profile R f) (n : Nat) : Report R where
  has x := s.c x ≤ n
  down h e := Nat.le_trans (s.mono h) e

def chain (s : Profile R f) : Nat → List (Report R)
  | 0 => []
  | n+1 => cut s n :: chain s n

theorem chain_loss (s : Profile R f) (x : P) (n : Nat) :
    lost (fun r => r.has x) (chain s n) = min n (s.c x) := by
  induction n with
  | zero => simp [chain, lost]
  | succ n ih =>
    simp only [chain, lost, cut] at *
    rw [ih]
    split <;> omega

theorem chain_bad (s : Profile R f) (n k : Nat) :
    lost (fun r => ∀ x, (cut s k).has x → r.has x) (chain s n) ≤ min n k := by
  induction n with
  | zero => simp [chain, lost]
  | succ n ih =>
    rw [chain, lost]
    split
    · omega
    · rename_i no
      have lt : n < k := by
        apply Classical.byContradiction
        intro ge
        apply no
        intro x hx
        exact Nat.le_trans hx (by omega : k ≤ n)
      omega

def blank (R : P → P → Prop) : Report R := ⟨fun _ => False, fun _ h => h⟩

theorem blank_bound (ok : Report R → Prop) (n : Nat) :
    lost ok (List.replicate n (blank R)) ≤ n := by
  induction n with
  | zero => simp [lost]
  | succ n ih => rw [List.replicate_succ, lost]; split <;> omega

theorem blank_loss (x : P) (n : Nat) :
    lost (fun r => r.has x) (List.replicate n (blank R)) = n := by
  induction n with
  | zero => simp [lost]
  | succ n ih =>
    rw [List.replicate_succ, lost, ih]
    simp [blank, Nat.add_comm]

theorem promised_suffix (s : Profile R f) (k : Nat) (hk : k ≤ f) :
    Valid f (chain s (f+1) ++ List.replicate (f-k) (blank R)) (cut s k) := by
  constructor
  · rw [lost_append]
    have a := chain_bad s (f+1) k
    have b := blank_bound (fun r : Report R => ∀ x, (cut s k).has x → r.has x) (f-k)
    omega
  · intro x hx
    rw [lost_append, chain_loss, blank_loss]
    change ¬ s.c x ≤ k at hx
    omega

/-- A state after a prefix determines all future states. No correctness
is assumed outside the promise. -/
theorem minimum_memory {S : Type} (run : List (Report R) → S) (out : S → P → Prop)
    (future : ∀ a b, run a = run b → ∀ w, run (a ++ w) = run (b ++ w))
    (correct : ∀ w d, Valid f w d → ∀ x, out (run w) x ↔ d.has x)
    (s t : Profile R f)
    (e : run (chain s (f+1)) = run (chain t (f+1))) : s = t := by
  apply profile_ext
  intro x
  have cuts : ∀ k, k ≤ f → (s.c x ≤ k ↔ t.c x ≤ k) := by
    intro k hk
    have a := correct _ _ (promised_suffix s k hk) x
    have b := correct _ _ (promised_suffix t k hk) x
    rw [future _ _ e] at a
    exact a.symm.trans b
  have a := s.cap x
  have b := t.cap x
  by_cases hs : s.c x ≤ f
  · have le := (cuts _ hs).mp (Nat.le_refl _)
    have ht : t.c x ≤ f := by omega
    have := (cuts _ ht).mpr (Nat.le_refl _)
    omega
  · by_cases ht : t.c x ≤ f
    · have := (cuts _ ht).mpr (Nat.le_refl _)
      omega
    · omega

/- Reversible case. Lists below have the most recent report first. -/
def trail (s : Profile R f) (k : Nat) : Nat → List (Report R)
  | 0 => []
  | n+1 => cut s k :: trail s (k+1) n

theorem trail_answer (s : Profile R f) (k n : Nat) (x : P) :
    (∀ r ∈ trail s k (n+1), r.has x) ↔ s.c x ≤ k := by
  constructor
  · intro h
    exact h (cut s k) (by simp [trail])
  · intro h
    induction n generalizing k with
    | zero =>
      simp only [trail, List.mem_singleton]
      intro r hr
      subst r
      exact h
    | succ n ih =>
      rw [trail]
      intro r hr
      rcases List.mem_cons.mp hr with e | e
      · subst r; exact h
      · exact ih (k+1) (by omega) r e

theorem reversible_cuts {S : Type} (run : List (Report R) → S)
    (cancel : ∀ r u v, run (r::u) = run (r::v) → run u = run v)
    (exactRead : ∀ u v, u.length ≤ f+1 → v.length ≤ f+1 → run u = run v →
      ∀ x, (∀ r ∈ u, r.has x) ↔ (∀ r ∈ v, r.has x))
    (s t : Profile R f) (n k : Nat) (hn : n ≤ f+1)
    (e : run (trail s k n) = run (trail t k n)) :
    ∀ j, k ≤ j → j < k+n → ∀ x, s.c x ≤ j ↔ t.c x ≤ j := by
  have len : ∀ (z : Profile R f) (m i : Nat), (trail z i m).length = m := by
    intro z m
    induction m with
    | zero => simp [trail]
    | succ m ih => intro i; rw [trail, List.length_cons, ih]
  induction n generalizing k with
  | zero => intro j lo hi; omega
  | succ n ih =>
    have h := exactRead _ _ (by rw [len]; exact hn) (by rw [len]; exact hn) e
    have eq : ∀ x, s.c x ≤ k ↔ t.c x ≤ k := fun x =>
      (trail_answer s k n x).symm.trans ((h x).trans (trail_answer t k n x))
    intro j lo hi
    by_cases z : j = k
    · subst j; exact eq
    have same : cut s k = cut t k := by
      have he : (cut s k).has = (cut t k).has := funext fun x => propext (eq x)
      have ext : ∀ a b : Report R, a.has = b.has → a = b := by
        rintro ⟨a,ha⟩ ⟨b,hb⟩ hab
        change a = b at hab
        subst b
        rfl
      exact ext _ _ he
    rw [trail, trail, same] at e
    exact ih (k+1) (by omega) (cancel _ _ _ e) j (by omega) (by omega)

/-- For a fixed horizon, a common padding determined by prefix length
recovers the newest report at every nonempty prefix. Latest symbol first. -/
def Exposed (f : Nat) (pad : Nat → List (Report R)) : List (Report R) → Prop
  | [] => True
  | r :: w => Valid f (pad (w.length+1) ++ (r::w)) r ∧ Exposed f pad w

theorem reversible_faults {S : Type} (run : List (Report R) → S)
    (cancel : ∀ r u v, run (r::u) = run (r::v) → run u = run v)
    (future : ∀ u v, run u = run v → ∀ z, run (z ++ u) = run (z ++ v))
    (pad : Nat → List (Report R))
    (read : ∀ k r s u v, Valid f (pad k ++ u) r → Valid f (pad k ++ v) s →
      u.length = k → v.length = k →
      run (pad k ++ u) = run (pad k ++ v) → r = s)
    (u v : List (Report R)) (lu : Exposed f pad u) (lv : Exposed f pad v)
    (len : u.length = v.length) (e : run u = run v) : u = v := by
  induction u generalizing v with
  | nil => cases v <;> simp_all
  | cons r u ih =>
    cases v with
    | nil => simp at len
    | cons s v =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      rw [Exposed] at lu lv
      rw [← len] at lv
      have eq := read _ _ _ _ _ lu.1 lv.1 rfl (by simp [len]) (future _ _ e _)
      subst s
      exact congrArg (List.cons r) (ih v lu.2 lv.2 len (cancel _ _ _ e))

end
end ATG.InternalDimension
