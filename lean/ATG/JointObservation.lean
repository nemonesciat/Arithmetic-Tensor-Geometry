import Std

namespace ATG.JointObservation

abbrev Support (I : Type) := I → Prop
def sub {I : Type} (T U : Support I) := ∀ i, T i → U i
def visible {I : Type} (S U R : Support I) := ∀ i, R i ↔ S i ∧ U i
def allowed {I : Type} (T U : Support I) (listed : Prop) := sub T U → listed

/-- A pulse tag that is visible on R cannot be evaded by extra hidden coordinates. -/
theorem project {I : Type} (T S U R : Support I) (listed : Prop)
    (h : visible S U R) (a : allowed T U listed) : allowed T R listed :=
  fun tr => a (fun i ti => ((h i).mp (tr i ti)).2)

/-- Projecting the catalogue of admissible supports gives exactly the same local rule.
The external hypotheses that pulses occur and are isolated are separate. -/
theorem catalogue {I : Type} (T S R : Support I) (listed : Prop) (rs : sub R S) :
    (∃ U, visible S U R ∧ allowed T U listed) ↔ allowed T R listed := by
  constructor
  · rintro ⟨u,h,a⟩
    exact project T S u R listed h a
  · exact fun a => ⟨R, fun i => ⟨fun r => ⟨rs i r,r⟩,fun h => h.2⟩, a⟩

theorem marker {I : Type} (T S : Support I) (listed : Prop) (ts : sub T S) :
    (∃ U, visible S U T ∧ allowed T U listed) ↔ listed :=
  (catalogue T S T listed ts).trans ⟨fun a => a (fun _ h => h),fun p _ => p⟩

theorem hidden {I : Type} (T S R : Support I) (listed : Prop)
    (rs : sub R S) (missing : ¬ sub T S) :
    ∃ U, visible S U R ∧ allowed T U listed :=
  (catalogue T S R listed rs).mpr (fun tr => False.elim (missing (fun i ti => rs i (tr i ti))))

/-- Least-cost stopping is not asserted. A bound on all positive occurrences
at a given length suffices for bounded search. -/
theorem bounded {W : Type} (hit : W → Nat → Prop) (len : W → Nat) (b : Nat → Nat)
    (cover : ∀ w, (∃ t, hit w t) → ∃ t, t ≤ b (len w) ∧ hit w t) (w : W) :
    (∃ t, hit w t) ↔ ∃ t, t ≤ b (len w) ∧ hit w t := by
  exact ⟨cover w,fun ⟨t,_,h⟩ => ⟨t,h⟩⟩

/-- A finite list of decidable positive/negative answers admits a simultaneous bound. -/
theorem finiteBound {W : Type} (hit : W → Nat → Prop)
    (answer : ∀ w, Decidable (∃ t, hit w t)) (ws : List W) :
    ∃ b : Nat, ∀ w ∈ ws, (∃ t, hit w t) → ∃ t, t ≤ b ∧ hit w t := by
  induction ws with
  | nil => exact ⟨0, by simp⟩
  | cons v vs ih =>
    obtain ⟨b,hb⟩ := ih
    cases answer v with
    | isFalse no =>
      refine ⟨b, ?_⟩
      intro w hw ex
      rcases List.mem_cons.mp hw with rfl | tail
      · exact (no ex).elim
      · exact hb w tail ex
    | isTrue yes =>
      obtain ⟨s,hs⟩ := yes
      refine ⟨b+s, ?_⟩
      intro w hw ex
      rcases List.mem_cons.mp hw with rfl | tail
      · exact ⟨s,by omega,hs⟩
      · obtain ⟨t,ht,h⟩ := hb w tail ex
        exact ⟨t,by omega,h⟩

/-- Block presentation of a radius-one cellular automaton. -/
def step {Q : Type} (f : Q → Q → Q → Q) (x : Int → Q) (i : Int) :=
  f (x (i-1)) (x i) (x (i+1))
def pairs {Q : Type} (x : Int → Q) (i : Int) := (x i,x (i+1))
def binary {Q : Type} (f : Q → Q → Q → Q) (a b : Q × Q) :=
  (f a.1 a.2 b.1,f a.2 b.1 b.2)
def update {Q : Type} (f : Q → Q → Q → Q) (y : Int → Q × Q) (i : Int) :=
  binary f (y (i-1)) (y (i+1))

theorem intertwine {Q : Type} (f : Q → Q → Q → Q) (x : Int → Q) :
    update f (pairs x) = pairs (step f x) := by
  funext i
  simp [update,binary,pairs,step]

def orbit {A : Type} (f : A → A) (x : A) : Nat → A
  | 0 => x
  | n+1 => f (orbit f x n)

theorem iterate {Q : Type} (f : Q → Q → Q → Q) (x : Int → Q) (t : Nat) :
    orbit (update f) (pairs x) t = pairs (orbit (step f) x t) := by
  induction t with
  | zero => rfl
  | succ n ih => rw [orbit,ih,intertwine,orbit]

theorem sensor {Q : Type} (f : Q → Q → Q → Q) (x : Int → Q)
    (read : Q → Bool) (t : Nat) (i : Int) :
    read (orbit (update f) (pairs x) t i).1 = read (orbit (step f) x t i) := by
  rw [iterate]; rfl
end ATG.JointObservation
