import Std

/- Paper LIV. Fixed-path transcript necessity and the exact binary count game.
   The graph reduction, arbitrary alphabet and probability arguments are on paper. -/
namespace ATG.ObstructionCost

inductive Probe (I A : Type) where
  | halt (answer : Bool)
  | ask (i : I) (next : A → Probe I A)

variable {I A : Type}

def run (x : I → A) : Probe I A → Bool
  | .halt b => b
  | .ask i f => run x (f (x i))

def traceOn (x : I → A) : Probe I A → List I
  | .halt _ => []
  | .ask i f => i :: traceOn x (f (x i))

theorem same_path (p : Probe I A) (x y : I → A)
    (h : ∀ i ∈ traceOn x p, x i = y i) : run x p = run y p := by
  induction p with
  | halt => rfl
  | ask i f ih =>
    have hi : x i = y i := h i (by simp [traceOn])
    simp only [run, ← hi]
    exact ih (x i) (fun j hj => h j (by simp [traceOn, hj]))

theorem must_separate (p : Probe I A) (x : I → A) (bad : (I → A) → Prop)
    (good : run x p = true) (reject : ∀ y, bad y → run y p = false)
    (y : I → A) (hy : bad y) : ¬ ∀ i ∈ traceOn x p, x i = y i := by
  intro h
  have he := same_path p x y h
  rw [good, reject y hy] at he
  contradiction

/- x observed ones, y observed ones after editing, z final ones after
   completing m-k unseen bits. -/
def Edit (k r x y : Nat) : Prop := y ≤ k ∧ y ≤ x + r ∧ x ≤ y + r

def loss (m z : Nat) := min z (m-z)

def Ensures (m k r t : Nat) : Prop :=
  ∀ x ≤ k, ∃ y, Edit k r x y ∧ ∀ z, y ≤ z → z ≤ y + (m-k) → loss m z ≤ t

def value (m k r : Nat) :=
  min (m/2) (m - min k ((k+1)/2 + r))

theorem upper (m k r : Nat) (hk : k ≤ m) : Ensures m k r (value m k r) := by
  intro x hx
  by_cases h : x ≤ k/2
  · refine ⟨x-r, ?_, ?_⟩
    · unfold Edit
      omega
    · intro z hz hu
      unfold loss value
      omega
  · refine ⟨min k (x+r), ?_, ?_⟩
    · unfold Edit
      omega
    · intro z hz hu
      unfold loss value
      omega

theorem balanced_lower (m k r : Nat) (hk : k ≤ m) (y : Nat)
    (he : Edit k r (k/2) y) :
    ∃ z, y ≤ z ∧ z ≤ y + (m-k) ∧ value m k r ≤ loss m z := by
  unfold Edit at he
  refine ⟨max y (value m k r), ?_⟩
  unfold loss value
  omega

theorem exact_budget (m k r t : Nat) (hk : k ≤ m) :
    Ensures m k r t ↔ value m k r ≤ t := by
  constructor
  · intro h
    obtain ⟨y, he, bound⟩ := h (k/2) (by omega)
    obtain ⟨z, lo, hi, hw⟩ := balanced_lower m k r hk y he
    exact Nat.le_trans hw (bound z lo hi)
  · intro h x hx
    obtain ⟨y, he, bound⟩ := upper m k r hk x hx
    exact ⟨y, he, fun z lo hi => Nat.le_trans (bound z lo hi) h⟩

theorem budget_frontier (m k r t : Nat) (hk : k ≤ m) (ht : t < m/2) :
    Ensures m k r t ↔ m ≤ k+t ∧ m ≤ (k+1)/2+r+t := by
  rw [exact_budget m k r t hk]
  unfold value
  omega

/- Uniform read costs are unnecessary. k counts fully read paths. -/
def FarHidden (m k d : Nat) : Prop :=
  ∃ z, z ≤ m-k ∧ d ≤ loss m z

theorem hidden_iff (m k d : Nat) :
    FarHidden m k d ↔ d ≤ m-k ∧ 2*d ≤ m := by
  unfold FarHidden loss
  constructor
  · rintro ⟨z, hz, h⟩
    omega
  · intro h
    exact ⟨d, by omega⟩

/- An input agreeing on the constant path inherits its acceptance. -/
def compatible (x : I → Bool) (S : List I) (a : Bool) : Prop :=
  ∀ i ∈ S, x i = a

theorem constant_accept (p : Probe I Bool) (a : Bool)
    (ha : run (fun _ => a) p = true) (x : I → Bool)
    (h : compatible x (traceOn (fun _ => a) p) a) : run x p = true := by
  rw [← same_path p (fun _ => a) x (fun i hi => (h i hi).symm)]
  exact ha

/- Binary completion radius for a specific transcript. -/
def radius (m k y : Nat) := min (m/2) (m - max y (k-y))

theorem radius_exact (m k y t : Nat) (hk : k ≤ m) (hy : y ≤ k) :
    (∀ z, y ≤ z → z ≤ y + (m-k) → loss m z ≤ t) ↔ radius m k y ≤ t := by
  unfold radius loss
  constructor
  · intro h
    specialize h (max y (min (m/2) (m - max y (k-y)))) (by omega) (by omega)
    omega
  · intro h z hz hu
    omega

end ATG.ObstructionCost
