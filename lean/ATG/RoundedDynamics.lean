import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace ATG.RoundedDynamics
variable {ι : Type} [Fintype ι] [DecidableEq ι]

-- Signed code, with a final positive reference channel at none.
def word (a : ι) : Option ι → ℤ
  | none => 1
  | some j => if j = a then 1 else -1

def table (f : ι → ι) (s : Option ι → ℤ) : Option ι → ℤ
  | none => s none
  | some j => (∑ i : ι, if f i = j then s (some i) + s none else 0) - s none

theorem transition (f : ι → ι) (a : ι) : table f (word a) = word (f a) := by
  funext j
  cases j with
  | none => rfl
  | some j =>
    simp only [table, word]
    rw [Finset.sum_eq_single a]
    · by_cases h : f a = j
      · subst j; simp
      · simp [h, Ne.symm h]
    · intro b _ hb
      simp [hb]
    · simp

abbrev State (ι : Type) := Option ι → ℤ × ℤ
def readPair (p : ℤ × ℤ) : ℤ := 4*p.1 - 3*p.2
def writePair (u : ℤ) : ℤ × ℤ := (3*u,4*u)
def encode (a : ι) : State ι := fun j => (word a j,word a j)
def raw (f : ι → ι) (s : State ι) : State ι :=
  fun j => writePair (table f (fun k => readPair (s k)) j)

theorem cancel (u : ℤ) : readPair (writePair u) = 0 := by
  simp only [readPair,writePair]
  ring

theorem deadbeat (f : ι → ι) (s : State ι) : raw f (raw f s) = fun _ => (0,0) := by
  funext j
  simp only [raw, cancel]
  cases j <;> simp [table, writePair]

-- Twice-centered integer grid labels. D is the denominator of the small gain.
def quant (D u : ℤ) := 2*((2*D+u)/(2*D))-1
def step (D : ℤ) (f : ι → ι) (s : State ι) : State ι :=
  fun j => (quant D (raw f s j).1,quant D (raw f s j).2)

theorem simulate (D : ℤ) (hd : 4 < D) (f : ι → ι) (a : ι) :
    step D f (encode a) = encode (f a) := by
  have h : (fun k => readPair (encode a k)) = word a := by
    funext k
    simp only [readPair, encode]
    ring
  have pos (u : ℤ) (hu : 0 < u) (hu' : u ≤ 4) : quant D u = 1 := by
    have hq : (2*D+u)/(2*D) = 1 := by
      rw [Int.ediv_eq_iff_of_pos (by omega : 0 < 2*D)]
      constructor <;> omega
    unfold quant
    rw [hq]
    decide
  have neg (u : ℤ) (hu : -4 ≤ u) (hu' : u < 0) : quant D u = -1 := by
    have hq : (2*D+u)/(2*D) = 0 := Int.ediv_eq_zero_of_lt (by omega) (by omega)
    unfold quant
    rw [hq]
    decide
  funext j
  simp only [step, raw, h, transition, writePair]
  simp only [encode]
  have hw : word (f a) j = 1 ∨ word (f a) j = -1 := by
    cases j <;> simp [word]
    exact Classical.em _
  rcases hw with p|p
  · rw [p, pos _ (by decide) (by decide), pos _ (by decide) (by decide)]
  · rw [p, neg _ (by decide) (by decide), neg _ (by decide) (by decide)]

omit [Fintype ι] in
theorem faithful {a b : ι} (h : encode a = encode b) : a = b := by
  have eq := congrArg (fun s : State ι => (s (some a)).1) h
  by_contra ne
  simp [encode, word, ne] at eq

def run {α : Type} (g : α → α) (a : α) : ℕ → α
  | 0 => a
  | k+1 => g (run g a k)

theorem allTimes (D : ℤ) (hd : 4 < D) (f : ι → ι) (a : ι) (k : ℕ) :
    run (step D f) (encode a) k = encode (run f a k) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [run, ih, simulate D hd, run]

/-- At offset r/d with fractional part in [0,1), both neighboring
grid points are fixed by the one-third contraction exactly in the middle half. -/
theorem middle (r d : ℤ) (hd : 0 < d) (hr : 0 ≤ r) (hlt : r < d) :
    ((4*r+3*d)/(6*d) = 0 ∧ (2*d+4*r+3*d)/(6*d) = 1) ↔
      d ≤ 4*r ∧ 4*r < 3*d := by
  rw [Int.ediv_eq_iff_of_pos (by omega : 0 < 6*d),
      Int.ediv_eq_iff_of_pos (by omega : 0 < 6*d)]
  omega

end ATG.RoundedDynamics
#print axioms ATG.RoundedDynamics.middle
#print axioms ATG.RoundedDynamics.faithful
#print axioms ATG.RoundedDynamics.allTimes
#print axioms ATG.RoundedDynamics.simulate
#print axioms ATG.RoundedDynamics.deadbeat
