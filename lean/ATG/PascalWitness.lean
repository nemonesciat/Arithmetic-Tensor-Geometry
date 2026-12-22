import Init

/- Paper XLVI. A history is the restriction of a zero-padded
Pascal evolution to the available prefix at each time. -/
namespace ATG.PascalWitness

abbrev Row := Int → Bool
def step (x : Row) (i : Int) := xor (x i) (x (i-1))
def run (x : Row) : Nat → Row
  | 0 => x
  | t+1 => step (run x t)

def Padded (x : Row) := ∀ i, i < 0 → x i = false

theorem add_time (x : Row) (a b : Nat) :
    run x (a+b) = run (run x a) b := by
  induction b with
  | zero => rfl
  | succ b ih => rw [Nat.add_succ,run,ih,run]

theorem cancel (a b c : Bool) : xor (xor a b) (xor b c) = xor a c := by
  cases a <;> cases b <;> cases c <;> rfl

theorem dyadic (k : Nat) (x : Row) (i : Int) :
    run x (2^k) i = xor (x i) (x (i - (↑(2^k : Nat) : Int))) := by
  induction k generalizing x i with
  | zero => rfl
  | succ k ih =>
    rw [Nat.pow_succ,Nat.mul_two,add_time,ih,ih,ih,cancel]
    congr 2
    omega

theorem read_seed (k : Nat) (x : Row) (h : Padded x) (i : Nat)
    (hi : i < 2^k) : run x (2^k) i = x i := by
  rw [dyadic,h (↑i - (↑(2^k : Nat) : Int)) (by omega)]
  cases x (↑i) <;> rfl

def Fits (slots : Nat → Nat → Prop) (record : Nat → Nat → Option Bool)
    (x : Row) := ∀ k i v, slots k i → record k i = some v → run x (2^k) i = v

def Consistent (slots : Nat → Nat → Prop) (record : Nat → Nat → Option Bool) :=
  ∀ k l i v w, slots k i → slots l i → record k i = some v →
    record l i = some w → v = w

def blank : Nat → Nat → Option Bool := fun _ _ => none

def single (k i : Nat) (v : Bool) (l j : Nat) :=
  if l = k ∧ j = i then some v else none

theorem singleton_ok (slots : Nat → Nat → Prop) (k i : Nat) (v : Bool) :
    Consistent slots (single k i v) := by
  intro a b c y z _ _ h g
  unfold single at h g
  split at h <;> split at g <;> simp_all

def Selector (slots : Nat → Nat → Prop)
    (F : (Nat → Nat → Option Bool) → Row) :=
  ∀ r, Consistent slots r → Padded (F r) ∧ Fits slots r (F r)

/-- If the output at i is determined on a finite blank prefix,
no later optional pin at i is possible. -/
theorem deadline {slots : Nat → Nat → Prop}
    (valid : ∀ k i, slots k i → i < 2^k)
    {F : (Nat → Nat → Option Bool) → Row} (sel : Selector slots F)
    (i d : Nat) (stable : ∀ r, Consistent slots r →
      (∀ l j, l < d → r l j = none) → F r i = F blank i) :
    ∀ k, slots k i → k < d := by
  intro k hk
  by_cases lt : k < d
  · exact lt
  let v := !(F blank i)
  have ok := singleton_ok slots k i v
  obtain ⟨pad,fit⟩ := sel _ ok
  have h := fit k i v hk (by simp [single])
  rw [read_seed k _ pad i (valid k i hk),stable _ ok (by
    intro l j hl
    simp [single,show l ≠ k by omega])] at h
  unfold v at h
  cases e : F blank (↑i) <;> simp [e] at h

/-- Any set of inspected cells determining an output must contain
all its potential pins, even if they were all blank. -/
theorem must_inspect {slots : Nat → Nat → Prop}
    (valid : ∀ k i, slots k i → i < 2^k)
    {F : (Nat → Nat → Option Bool) → Row} (sel : Selector slots F)
    (i : Nat) (seen : Nat → Nat → Bool)
    (stable : ∀ r, Consistent slots r →
      (∀ l j, seen l j = true → r l j = none) → F r i = F blank i) :
    ∀ k, slots k i → seen k i = true := by
  intro k hk
  cases e : seen k i with
  | true => rfl
  | false =>
    let v := !(F blank i)
    have ok := singleton_ok slots k i v
    obtain ⟨pad,fit⟩ := sel _ ok
    have h := fit k i v hk (by simp [single])
    rw [read_seed k _ pad i (valid k i hk),stable _ ok (by
      intro l j hl
      unfold single
      split
      · rename_i a
        rw [a.1,a.2,e] at hl
        contradiction
      · rfl)] at h
    unfold v at h
    cases w : F blank (↑i) <;> simp [w] at h

def scan (S : Nat → Nat → Bool) (D : Nat → Nat)
    (r : Nat → Nat → Option Bool) (j : Int) : Bool :=
  if j < 0 then false else
    (List.range (D j.toNat)).any (fun k =>
      S k j.toNat && (r k j.toNat == some true))

theorem scan_selector (S : Nat → Nat → Bool) (D : Nat → Nat)
    (valid : ∀ k i, S k i = true → i < 2^k)
    (bound : ∀ k i, S k i = true → k < D i) :
    Selector (fun k i => S k i = true) (scan S D) := by
  intro r ok
  have pad : Padded (scan S D r) := by
    intro j h
    simp [scan,h]
  refine ⟨pad,?_⟩
  intro k i v slot value
  rw [read_seed _ _ pad i (valid k i slot)]
  cases v with
  | true =>
    simp [scan,List.any_eq_true]
    exact ⟨k,bound k i slot,slot,value⟩
  | false =>
    simp [scan]
    intro l hl hs
    intro h
    have := ok k l i false true slot hs value h
    contradiction

/-- A pair of samples at one auxiliary site reads a distant bit. -/
theorem relay (x : Row) (pad : Padded x) (i s k : Nat)
    (h : i + 2^s < 2^k) :
    xor (run x (2^k) (↑(i + 2^s : Nat)))
        (run x (2^k+2^s) (↑(i + 2^s : Nat))) = x (↑i) := by
  rw [add_time,dyadic s (run x (2^k)),show (↑(i + 2^s : Nat) : Int) - ↑(2^s : Nat) = ↑i by omega,
    read_seed k x pad i (Nat.lt_of_le_of_lt (Nat.le_add_right _ _) h)]
  generalize run x (2^k) (↑(i + 2^s : Nat)) = a
  cases a <;> cases x (↑i) <;> rfl

/-- One observation at a site only depends on earlier bits and
the bit at that site, which enters with coefficient one. -/
theorem triangular (t : Nat) (x y : Row) (i : Int)
    (h : ∀ j, j < i → x j = y j) :
    xor (run x t i) (run y t i) = xor (x i) (y i) := by
  induction t generalizing i with
  | zero => rfl
  | succ t ih =>
    have a := ih i h
    have b := ih (i-1) (fun j hj => h j (by omega))
    rw [h (i-1) (by omega)] at b
    rw [run,run]
    unfold step
    rw [← a]
    generalize run x t i = u, run y t i = v,
      run x t (i-1) = r, run y t (i-1) = s, y (i-1) = z at *
    cases r <;> cases s <;> cases z <;> cases u <;> cases v <;> first | rfl | contradiction

abbrev Table := Nat → Option (Nat × Bool)
def extend (r : Table) : Nat → Row
  | 0 => fun _ => false
  | n+1 =>
    let y := extend r n
    fun j => if j = ↑n then
      match r n with
      | none => false
      | some (t,b) => xor (xor (run y t n) (y n)) b
    else y j

def solution (r : Table) (i : Int) := extend r (i.toNat+1) i

theorem stable (r : Table) (n : Nat) (j : Int) (h : j < ↑n) :
    solution r j = extend r n j := by
  induction n with
  | zero =>
    unfold solution
    rw [show j.toNat = 0 by omega]
    simp [extend,show j ≠ 0 by omega]
  | succ n ih =>
    by_cases e : j = ↑n
    · subst j
      simp [solution]
    · simp [extend,e,ih (by omega)]

theorem one_read (r : Table) : Padded (solution r) ∧
    ∀ i t b, r i = some (t,b) → run (solution r) t (↑i) = b := by
  constructor
  · intro j h
    exact stable r 0 j h
  intro i t b e
  have u := triangular t (solution r) (extend r i) (↑i) (stable r i)
  have v : solution r (↑i) =
      xor (xor (run (extend r i) t i) (extend r i i)) b := by
    simp [solution,extend,e]
  rw [v] at u
  generalize run (solution r) t (↑i) = a, run (extend r i) t (↑i) = c,
    extend r i (↑i) = d at *
  cases a <;> cases b <;> cases c <;> cases d <;> first | rfl | contradiction

/-- The two dyadic times D and 2D suffice at site i+D. -/
theorem pair_read (x : Row) (pad : Padded x) (i s : Nat) (hi : i < 2^s) :
    xor (run x (2^s) (↑(i + 2^s : Nat)))
        (run x (2^(s+1)) (↑(i + 2^s : Nat))) = x (↑i) := by
  have h : i + 2^s < 2^(s+1) := by
    rw [Nat.pow_succ,Nat.mul_two]
    exact Nat.add_lt_add_right hi _
  rw [read_seed (s+1) x pad _ h,dyadic s,
    show (↑(i + 2^s : Nat) : Int) - ↑(2^s : Nat) = ↑i by omega]
  cases x (↑(i + 2^s : Nat)) <;> cases x (↑i) <;> rfl

#print axioms pair_read
#print axioms one_read
#print axioms triangular
#print axioms relay
#print axioms scan_selector
#print axioms must_inspect
#print axioms read_seed
#print axioms deadline
end ATG.PascalWitness
