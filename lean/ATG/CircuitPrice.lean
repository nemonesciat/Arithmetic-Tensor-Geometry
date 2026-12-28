import Std

/- Walsh calculation and budget argument of Paper LXXII. The reduction from
   Boolean circuits to this four-way restriction certificate is in the paper.
   Scores are signed agreement counts, never floating point. -/
namespace ATG.CircuitPrice

structure Block where
  quad : Bool
  left : Bool
  right : Bool

def sign (x : Bool) : Int := if x then -1 else 1

def value (b : Block) (x y : Bool) : Bool :=
  ((b.quad && x && y) ^^ (b.left && x)) ^^ (b.right && y)

def sum4 (f : Bool → Bool → Int) : Int :=
  f false false + f false true + f true false + f true true

def factor (b : Block) : Int := sum4 fun x y => sign (value b x y)
def cap (q : Bool) : Nat := if q then 2 else 4

theorem one (b : Block) : (factor b).natAbs ≤ cap b.quad := by
  rcases b with ⟨q,x,y⟩
  cases q <;> cases x <;> cases y <;> decide

def walsh : List Block → Int
  | [] => 1
  | b :: bs => sum4 fun x y => sign (value b x y) * walsh bs

def ceiling : List Bool → Nat
  | [] => 1
  | q :: qs => cap q * ceiling qs

theorem bound (bs : List Block) :
    (walsh bs).natAbs ≤ ceiling (bs.map Block.quad) := by
  induction bs with
  | nil => decide
  | cons b bs ih =>
    have h : walsh (b :: bs) = factor b * walsh bs := by
      simp only [walsh, factor, sum4, Int.add_mul]
    rw [h, Int.natAbs_mul]
    exact Nat.mul_le_mul (one b) ih

def plain (q : Bool) : Block := ⟨q,false,false⟩

theorem tight (qs : List Bool) : walsh (qs.map plain) = (ceiling qs : Int) := by
  induction qs with
  | nil => decide
  | cons q qs ih =>
    have h : factor (plain q) = (cap q : Int) := by cases q <;> decide
    have f : walsh (plain q :: qs.map plain) = factor (plain q) * walsh (qs.map plain) := by
      simp only [walsh, factor, sum4, Int.add_mul]
    rw [List.map_cons, f, h, ih, ceiling, Int.natCast_mul]

/-- All rows share the same coordinate deletion. Remaining coordinates are
labelled by their original indices. A score is a sum of correlations scaled
to the original domain (four copies per deleted pair). -/
abbrev Masks := List (Nat → Bool)

def optimumAt (rows : Masks) (s : List Nat) : Int :=
  (rows.map fun r => (ceiling (s.map r) : Int)).sum

def score (rs : List (Bool × List Block)) : Int :=
  (rs.map fun r => sign r.1 * walsh r.2).sum

inductive Matches (s : List Nat) : Masks → List (Bool × List Block) → Prop
  | nil : Matches s [] []
  | cons {f fs c bs rest} (h : bs.map Block.quad = s.map f) (tail : Matches s fs rest) :
    Matches s (f :: fs) ((c,bs) :: rest)

theorem leaf {s rows rs} (h : Matches s rows rs) : score rs ≤ optimumAt rows s := by
  induction h with
  | nil => exact Int.le_refl _
  | @cons f fs c bs rest h _ ih =>
    have hw := bound bs
    rw [h] at hw
    apply Int.add_le_add _ ih
    change sign c * walsh bs ≤ (ceiling (s.map f) : Int)
    cases c <;> simp [sign] <;> omega

inductive Reach : List Nat → Nat → List Nat → Prop
  | stop (s k) : Reach s k s
  | step {a b t k} (i : Nat) (rest : Reach (a ++ b) k t) :
      Reach (a ++ i :: b) (k+1) t

theorem reachSize {s k t} (h : Reach s k t) :
    t.length ≤ s.length ∧ s.length ≤ t.length + k := by
  induction h with
  | stop => omega
  | step _ _ ih => simp at ih ⊢; omega

inductive Cert (rows : Masks) : List Nat → Nat → Int → Prop
  | done {s k rs} (h : Matches s rows rs) : Cert rows s k (score rs)
  | split {a b k w x y z} (i : Nat) (c₀ : Cert rows (a++b) k w)
      (c₁ : Cert rows (a++b) k x) (c₂ : Cert rows (a++b) k y)
      (c₃ : Cert rows (a++b) k z) : Cert rows (a ++ i :: b) (k+1) (w+x+y+z)

/-- Some fixed omitted set does at least as well as an adaptive certificate. -/
theorem prune {rows s k n} (cert : Cert rows s k n) :
    ∃ t, Reach s k t ∧ n ≤ 4^(s.length - t.length) * optimumAt rows t := by
  induction cert with
  | @done s k rs h =>
    refine ⟨s, .stop s k, ?_⟩
    simpa using leaf h
  | @split a b k w x y z i _ _ _ _ hw hx hy hz =>
    have lift (v : Int) (hv : ∃ t, Reach (a++b) k t ∧
        v ≤ 4^((a++b).length - t.length) * optimumAt rows t)
        (big : w+x+y+z ≤ 4*v) :
        ∃ t, Reach (a ++ i :: b) (k+1) t ∧
        w+x+y+z ≤ 4^((a ++ i :: b).length - t.length) * optimumAt rows t := by
      obtain ⟨t, ht, price⟩ := hv
      refine ⟨t, .step i ht, ?_⟩
      have len : t.length ≤ (a++b).length := (reachSize ht).1
      have eq : (a ++ i :: b).length - t.length = (a++b).length - t.length + 1 := by
        simp at len ⊢; omega
      rw [eq, Int.pow_succ, Int.mul_comm _ 4, Int.mul_assoc]
      omega
    by_cases e : w+x+y+z ≤ 4*w
    · exact lift w hw e
    by_cases f : w+x+y+z ≤ 4*x
    · exact lift x hx f
    by_cases g : w+x+y+z ≤ 4*y
    · exact lift y hy g
    exact lift z hz (by omega)

/-- The four-way restriction is invertible over a fixed assignment of
the remaining bits. L = x xor (a and y) xor rest. -/
def pivot (l y a rest : Bool) := l ^^ (a && y) ^^ rest

theorem split_bijection (x y a rest : Bool) :
    pivot (pivot x y a rest) y a rest = x := by
  cases x <;> cases y <;> cases a <;> cases rest <;> decide

/-- On such a part the discarded product is affine in rest. -/
theorem pivot_product (l y a rest : Bool) :
    (pivot l y a rest && y) =
      ((pivot l y a false && y) ^^ (rest && y)) := by
  cases l <;> cases y <;> cases a <;> cases rest <;> decide

/-- Exact allocation threshold in eighths of a wrong coordinate.
The common incidence term is independent of the chosen vertices. -/
theorem clique_threshold (commonTerm edges capEdges : Int) (h : edges ≤ capEdges) :
    commonTerm - edges ≤ commonTerm - capEdges ↔ edges = capEdges := by omega

end ATG.CircuitPrice
