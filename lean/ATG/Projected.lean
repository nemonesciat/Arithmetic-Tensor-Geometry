import ATG.GroupSurvey
import ATG.TernaryGrowth

/- Group by C₁₁ tag. On a fiber of C₃ the two active coefficients
   are both x, in positions 0 and 1. -/
namespace ATG.Projected
variable {R : Type} [CommRing R]
abbrev Triple (R : Type) := R × R × R
abbrev State (R : Type) := ℕ → Triple R

def pack (x : R) : Triple R := (x,x,0)
def enc (v : Triple R) : State R := fun i =>
  if i = 1 then pack v.1 else if i = 3 then pack v.2.1 else
  if i = 8 then pack v.2.2 else (0,0,0)

def total (x : Triple R) := x.1+x.2.1+x.2.2
def readout (s : State R) : Triple R :=
  ((s 1).1 + total (s 2) + (s 9).1,
   (s 3).1 + total (s 6) + (s 4).1,
   (s 8).1 + total (s 5) + (s 0).1)
def proj (s : State R) := enc (readout s)

theorem retract (v : Triple R) : readout (enc v) = v := by
  simp [readout, enc, total, pack]

theorem idem (s : State R) : proj (proj s) = proj s := by
  simp [proj, retract]

def fiber (x y : Triple R) : Triple R :=
  (x.1*y.1+x.2.1*y.2.2+x.2.2*y.2.1,
   x.1*y.2.1+x.2.1*y.1+x.2.2*y.2.2,
   x.1*y.2.2+x.2.1*y.2.1+x.2.2*y.1)
def add3 (a b c : Triple R) : Triple R :=
  (a.1+b.1+c.1, a.2.1+b.2.1+c.2.1, a.2.2+b.2.2+c.2.2)

/-- Sparse cyclic square. Only left tags 1, 3, 8 can contribute. -/
def sq (v : Triple R) : State R := fun k =>
  add3 (fiber (pack v.1) (enc v ((k+10)%11)))
       (fiber (pack v.2.1) (enc v ((k+8)%11)))
       (fiber (pack v.2.2) (enc v ((k+3)%11)))

def step (v : Triple R) : Triple R :=
  let (x,y,z) := v
  (2*x*(2*x+z), 2*y*(2*y+x), 2*z*(2*z+y))

theorem decode (v : Triple R) : readout (sq v) = step v := by
  rcases v with ⟨x,y,z⟩
  norm_num [step, readout, sq, add3, fiber, enc, pack, total]
  exact ⟨by ring, by ring, by ring⟩

def scale (c : R) (v : Triple R) : Triple R := (c*v.1,c*v.2.1,c*v.2.2)
def lattice (b : R) (v : Triple R) : Triple R := (v.1,4*v.2.1,b*v.2.2)
def paper (b : R) (v : Triple R) : Triple R :=
  let (x,y,z) := v
  (x*(2*x+b*z),y*(8*y+x),z*(2*b*z+4*y))

theorem transfer (b c : R) (v : Triple R) :
    readout (sq (scale c (lattice b v))) =
    scale (2*c^2) (lattice b (paper b v)) := by
  rw [decode]
  rcases v with ⟨x,y,z⟩
  simp [step, paper, scale, lattice]
  exact ⟨by ring, by ring, by ring⟩

def factor : ℕ → R
  | 0 => 1
  | n+1 => 2 * (factor n)^2

theorem iter (b : R) (v : Triple R) (n : ℕ) :
    (fun w => readout (sq w))^[n] (lattice b v) =
      scale (factor n) (lattice b ((paper b)^[n] v)) := by
  induction n with
  | zero => simp [factor, scale]
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih, transfer, Function.iterate_succ_apply', factor]

theorem factor_pow (n : ℕ) : (factor n : R) = 2^(2^n-1 : ℕ) := by
  induction n with
  | zero => simp [factor]
  | succ n ih =>
    have hn : 0 < (2:ℕ)^n := by positivity
    have h : 2^(n+1)-1 = 1+(2^n-1)*2 := by rw [pow_succ]; omega
    rw [factor, ih, h, pow_add, pow_one, pow_mul]

theorem table_test {G : Type} [Group G] (x y z : G) :
    x*y*z⁻¹ = 1 ↔ x*y = z := mul_inv_eq_one

#print axioms factor_pow
#print axioms idem
#print axioms iter
end ATG.Projected
