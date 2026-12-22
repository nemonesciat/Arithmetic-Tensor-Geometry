import ATG.ProbeFamilies
namespace ATG.ProbeGame
open Finset
variable {h : ℕ}

/-- The columns and rows are indexed by the monomials x², y², xy. -/
abbrev Coeff := I → I → ℤ
abbrev ZPt := ℤ × ℤ
abbrev Query := ZPt × ZPt

def quad (x : ZPt) (a b c : ℤ) := x.1^2*a + x.2^2*b + x.1*x.2*c
def biquad (q : Query) (A : Coeff) :=
  let v := fun i => quad q.2 (A i 0) (A i 1) (A i 2)
  quad q.1 (v 0) (v 1) (v 2)

/-- Capped divisibility defined directly over the integers, including zero. -/
def cost (h : ℕ) (z : ℤ) :=
  ((range (h+1)).filter fun k => (2:ℤ)^k ∣ z).max'
    ⟨0,by simp⟩
def readZ (h : ℕ) (q : Query) (A : Coeff) := cost h (biquad q A)
def solved (h : ℕ) (S : Coeff → Prop) :=
  ∀ A, S A → ∀ B, S B → ∀ q, readZ h q A = readZ h q B
def strategy (h : ℕ) : ℕ → (Coeff → Prop) → Prop
  | 0, S => solved h S
  | n+1, S => solved h S ∨ ∃ q, ∀ d, strategy h n (fun A => S A ∧ readZ h q A = d)

theorem cost_mod (z : ℤ) : cost h z = val (z : R h) := by
  have a : (2:ℤ)^h ∣ (((z : R h).val : ℤ) - z) := by
    have e := ZMod.intCast_zmod_eq_zero_iff_dvd (((z:R h).val : ℤ) - z) (2^h)
    rw [Nat.cast_pow,Nat.cast_ofNat] at e
    exact e.mp (by simp)
  have eq : ((range (h+1)).filter fun k => (2:ℤ)^k ∣ z) = levels (z:R h) := by
    ext k
    simp only [levels,mem_filter,mem_range]
    constructor
    · rintro ⟨lt,d⟩
      have v := (pow_dvd_pow (2:ℤ) (Nat.le_of_lt_succ lt)).trans a
      exact ⟨lt,by simpa using dvd_add v d⟩
    rintro ⟨lt,d⟩
    have v := (pow_dvd_pow (2:ℤ) (Nat.le_of_lt_succ lt)).trans a
    exact ⟨lt,by simpa using dvd_sub d v⟩
  unfold cost val
  congr 1

def rows (A : Coeff) : Coeff := fun i j =>
  if i=2 then A 0 j + A 1 j + A 2 j else A i j
def samples (A : Coeff) : Coeff := fun i j =>
  if j=2 then rows A i 0 + rows A i 1 + rows A i 2 else rows A i j
def tableZ (h : ℕ) (A : Coeff) : Table h := fun i j => ↑(samples A i j)
def ptZ (h : ℕ) (x : ZPt) : Pt h := (↑x.1,↑x.2)
def queryZ (h : ℕ) (q : Query) : Pt h × Pt h := (ptZ h q.1,ptZ h q.2)

theorem ontoTable (T : Table h) : ∃ A, tableZ h A = T := by
  let v : Coeff := fun i j => (T i j).val
  let w : Coeff := fun i j => if j=2 then v i 2 - v i 0 - v i 1 else v i j
  let A : Coeff := fun i j => if i=2 then w 2 j - w 0 j - w 1 j else w i j
  have e : rows A = w := by
    funext i j
    fin_cases i <;> simp [rows,A]
  have f : samples A = v := by
    funext i j
    fin_cases j <;> simp [samples,e,w]
  exact ⟨A,by funext i j; simp [tableZ,f,v]⟩

theorem ontoQuery (q : Pt h × Pt h) : ∃ x, queryZ h x = q :=
  ⟨((q.1.1.val,q.1.2.val),(q.2.1.val,q.2.2.val)),by simp [queryZ,ptZ]⟩

theorem interp (x : ZPt) (a b c : ℤ) :
    L (ptZ h x) (↑a) (↑b) (↑(a+b+c)) = (↑(quad x a b c) : R h) := by
  simp only [L,ptZ,quad,Int.cast_add,Int.cast_mul,Int.cast_pow]
  ring

theorem correct (h : ℕ) (q : Query) (A : Coeff) :
    readZ h q A = ans (@eval h) (queryZ h q) (tableZ h A) := by
  unfold readZ ans
  rw [cost_mod]
  apply congrArg (@val h)
  let v := fun i => quad q.2 (A i 0) (A i 1) (A i 2)
  have s (i : I) : L (ptZ h q.2) (tableZ h A i 0) (tableZ h A i 1) (tableZ h A i 2) =
      ↑(quad q.2 (rows A i 0) (rows A i 1) (rows A i 2)) := by
    simpa [tableZ,samples] using interp (h:=h) q.2 (rows A i 0) (rows A i 1) (rows A i 2)
  have t : quad q.2 (rows A 2 0) (rows A 2 1) (rows A 2 2) = v 0 + v 1 + v 2 := by
    simp [rows,v,quad]; ring
  simp only [eval,queryZ,AddMonoidHom.coe_mk,ZeroHom.coe_mk,s,t]
  exact (interp q.1 (v 0) (v 1) (v 2)).symm


theorem solved_iff (S : Finset (Table h)) :
    solved h (fun A => tableZ h A ∈ S) ↔ Flat (@eval h) S := by
  constructor
  · intro s x hx y hy q
    obtain ⟨A,rfl⟩ := ontoTable x
    obtain ⟨B,rfl⟩ := ontoTable y
    obtain ⟨r,rfl⟩ := ontoQuery q
    rw [← correct,← correct]
    exact s A hx B hy r
  intro f A ha B hb q
  rw [correct,correct]
  exact f _ ha _ hb _

theorem bridge (n : ℕ) (S : Finset (Table h)) :
    strategy h n (fun A => tableZ h A ∈ S) ↔ Win (@eval h) n S := by
  induction n generalizing S with
  | zero => exact solved_iff S
  | succ n ih =>
    rw [strategy,Win,solved_iff]
    have e (q : Query) (d : ℕ) :
        (fun A => tableZ h A ∈ S ∧ readZ h q A = d) =
          (fun A => tableZ h A ∈ cell (@eval h) S (queryZ h q) d) := by
      funext A
      simp [cell,correct]
    apply or_congr Iff.rfl
    constructor
    · rintro ⟨q,k⟩
      refine ⟨queryZ h q,fun d => (ih _).mp ?_⟩
      rw [← e]
      exact k d
    rintro ⟨q,k⟩
    obtain ⟨r,rfl⟩ := ontoQuery q
    refine ⟨r,fun d => ?_⟩
    rw [e]
    exact (ih _).mpr (k d)

/-- Paper VI, Theorem 4. All integer coefficients, all integer questions,
including zero and nonprimitive inputs. Depth counts calls in the worst case. -/
theorem integer_adaptive (u : 1 ≤ h) :
    IsLeast {n | strategy h n (fun _ => True)} (if h = 1 then 9 else 8*h-7) := by
  have eq : {n | strategy h n (fun _ => True)} = {n | Win (@eval h) n univ} := by
    ext n
    simpa using bridge n (univ : Finset (Table h))
  rw [eq]
  split
  next e => subst h; exact one_exact
  exact adaptive_exact (by omega)

#print axioms integer_adaptive

end ATG.ProbeGame
