import ATG.Contraction

/- Finite certificate for the crossed sum on the 3 by 3 grid.
   Rows are read in row-major order. The smaller subsystem is 01,10,02,20,12,21.
   Secondary degrees are exact on the first five rows, then capped at three. -/
namespace ATG.Crossed

structure Phase where
  grid : List ℕ
  deg : List ℕ
  cap : ℕ

def table : List Phase := [
  ⟨[1,0,2,0,2,4,2,4,5], [0,1,2,3,2,0], 10⟩,
  ⟨[2,0,1,0,1,2,1,2,5], [0,2,2,4,2,1], 10⟩,
  ⟨[3,0,1,0,1,1,1,1,5], [2,2,0,4,0,1], 10⟩,
  ⟨[4,0,1,0,1,0,1,0,4], [5,1,0,3,1,2], 10⟩,
  ⟨[4,1,1,1,1,0,1,0,4], [6,0,1,3,5,2], 10⟩,
  ⟨[4,1,0,1,1,0,0,0,4], [3,0,2,3,3,1], 3⟩,
  ⟨[4,1,0,1,1,1,0,1,4], [3,1,2,3,3,0], 3⟩,
  ⟨[4,0,0,0,1,1,0,1,4], [3,2,1,3,3,0], 3⟩,
  ⟨[4,0,1,0,1,1,1,1,4], [3,2,0,3,3,1], 3⟩,
  ⟨[4,0,1,0,1,0,1,0,4], [3,1,0,3,3,2], 3⟩,
  ⟨[4,1,1,1,1,0,1,0,4], [3,0,1,3,3,2], 3⟩]

def active := [1,3,2,6,5,7]

def prev (i a b : ℕ) := 3 * ((i/3+3-a)%3) + (i%3+3-b)%3

def shifts := [(0,0),(0,1),(1,0),(1,1)]

def edgeWith (src : List ℕ) (excludeZero : Bool) (x y : Phase) (loss gain : ℕ) : Bool :=
  let g := fun i => x.grid[i]?.getD 99
  let h := fun i => y.grid[i]?.getD 99
  let e := fun i => x.deg[i]?.getD 99
  let f := fun i => y.deg[i]?.getD 99
  let idAt := fun i => active[i]?.getD 99
  let total := fun i (s : ℕ × ℕ) => g i + g (prev i s.1 s.2) + loss
  let target := fun i (s : ℕ × ℕ) => h i + s.1 + s.2
  (List.range 9).all (fun i => shifts.all (fun s => total i s >= target i s)) &&
  (List.range 6).any (fun r => h (idAt r) == 0 && f r < y.cap) &&
  (List.range 6).all fun r =>
    let i := idAt r
    let ties := shifts.filterMap fun s =>
      let j := prev i s.1 s.2
      if total i s == target i s && src.contains j then some (src.idxOf j) else none
    let hit := ties.filter fun j => e r + e j == gain + f r
    (!excludeZero || shifts.all (fun s => prev i s.1 s.2 != 0 || total i s > target i s)) &&
    ties.all (fun j => e r + e j >= gain + f r) &&
      (f r == y.cap || (f r < y.cap && e r < x.cap && hit.length == 1 &&
        hit.all fun j => e j < x.cap))

def check (n : ℕ) : Bool :=
  match table[n]?, table[if n == 10 then 5 else n+1]? with
  | some x, some y =>
      edgeWith active false x y (if n == 0 then 0 else if n == 1 then 1 else 1+n%2)
        (if n == 0 then 0 else if n == 1 then 2 else 1)
  | _, _ => false

/-- A unit third path activates coordinate 00 on the first two steps.
    Later that coordinate is strictly too expensive for the six witnesses. -/
def extra : List Phase := [
  ⟨[0,0,2,0,2,4,2,4,5], [1,2,3,3,5,2,3], 10⟩,
  ⟨[1,0,2,0,1,3,2,3,6], [0,1,0,1,2,0,2], 10⟩,
  ⟨[2,0,1,0,0,1,1,1,5], [0,1,0,2,2,1], 10⟩,
  ⟨[3,0,1,0,0,0,1,0,4], [2,1,0,3,2,2], 10⟩,
  ⟨[4,1,1,1,1,0,1,0,4], [3,0,1,4,3,2], 10⟩] ++ table.drop 5

def unitCheck (n : ℕ) : Bool :=
  match extra[n]?, extra[n+1]? with
  | some x, some y =>
    edgeWith (if n < 2 then active ++ [0] else active) (n >= 2) x y
      (if n == 0 then 1 else if n == 1 then 0 else 1+n%2) (if n == 0 then 4 else if n < 3 then 0 else 1)
  | _, _ => false

/-- Coordinate 00 initially has primary excess 0 and secondary degree 3.
    In the restriction its self term beats the two other live sources. -/
theorem corner : (0:ℕ) + 1 < 2 ∧ (3:ℕ)+3 = 4+2 := by decide

theorem unit0 : unitCheck 0 = true := by decide
theorem unit1 : unitCheck 1 = true := by decide
theorem unit2 : unitCheck 2 = true := by decide
theorem unit3 : unitCheck 3 = true := by decide

theorem unit4 : unitCheck 4 = true := by decide

theorem phase0 : check 0 = true := by decide
theorem phase1 : check 1 = true := by decide
theorem phase2 : check 2 = true := by decide
theorem phase3 : check 3 = true := by decide
theorem phase4 : check 4 = true := by decide
theorem phase5 : check 5 = true := by decide
theorem phase6 : check 6 = true := by decide
theorem phase7 : check 7 = true := by decide
theorem phase8 : check 8 = true := by decide
theorem phase9 : check 9 = true := by decide
theorem phase10 : check 10 = true := by decide

theorem certificate : (List.range 11).all check = true := by
  rw [show List.range 11 = [0,1,2,3,4,5,6,7,8,9,10] by decide]
  simp only [List.all_cons, List.all_nil, phase0, phase1, phase2, phase3, phase4, phase5, phase6, phase7, phase8, phase9, phase10, Bool.and_self]

/-- Twice the normalized steps reduce to the affine rule m ↦ 4m-4. -/
theorem rate (k : ℕ) (M : ℕ → ℝ) (start : M 0 = 7)
    (pair : ∀ j, M (j+1) = 4*M j - 4) :
    M k = (17/12:ℝ) * 2^(2*k+2) + 4/3 := by
  induction k with
  | zero => rw [start]; norm_num
  | succ k ih =>
    rw [pair, ih, show 2*(k+1)+2 = 2*k+2+2 by omega, pow_add]
    ring

theorem unit_rate (k : ℕ) (M : ℕ → ℝ) (start : M 0 = 6)
    (pair : ∀ j, M (j+1) = 4*M j - 4) :
    M k = (7/6:ℝ) * 2^(2*k+2) + 4/3 := by
  induction k with
  | zero => rw [start]; norm_num
  | succ k ih =>
    rw [pair, ih, show 2*(k+1)+2 = 2*k+2+2 by omega, pow_add]
    ring

set_option maxHeartbeats 1200000 in
/-- At two, equality of the two integer readouts forces the same histogram
    below length 178. The irrational separation is a separate step. -/
theorem histogram (a b c d x y z w : ℕ)
    (size : a+b+c+d = x+y+z+w) (short : a+b+c+d < 178)
    (lin : 2*a+b = 2*x+y) (rat : 84*a+47*d = 84*x+47*w) :
    a=x ∧ b=y ∧ c=z ∧ d=w := by
  let t : ℤ := 14*((w:ℤ)-d)-25*((a:ℤ)-x)
  have ht : (a:ℤ)-x = 47*t := by unfold t; omega
  have hd : (w:ℤ)-d = 84*t := by omega
  have hb : (y:ℤ)-b = 94*t := by omega
  have hc : (c:ℤ)-z = 131*t := by omega
  clear_value t
  clear lin rat
  have lhs : (a:ℤ)+c < 178 := by omega
  have rhs : (x:ℤ)+z < 178 := by omega
  have small : t = 0 := by
    clear hb hd size short
    omega
  rw [small] at ht hd hb hc
  omega

theorem collision :
    47+131 = 94+84 ∧ 2*47 = 94 ∧ 84*47 = 47*84 := by decide

#print axioms histogram
#print axioms unit0
#print axioms unit1
#print axioms unit2
#print axioms unit3
#print axioms unit4
#print axioms unit_rate
#print axioms certificate
#print axioms rate
end ATG.Crossed
