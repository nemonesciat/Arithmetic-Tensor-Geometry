import Init

/- Paper XLV. A hidden alternative must be exposed by an actual
non-null answer. The observer can use the full reply at each node. -/
namespace ATG.WitnessGame

inductive Plan (Q R : Type) where
  | stop
  | ask (q : Q) (next : R → Plan Q R)

variable {Q R X : Type}

def spine (z : R) : Plan Q R → List Q
  | .stop => []
  | .ask q next => q :: spine z (next z)

def exposed (z : R) (reply : Q → R) : Plan Q R → Prop
  | .stop => False
  | .ask q next => reply q ≠ z ∨ exposed z reply (next (reply q))

def cost (p : Q → Nat) : List Q → Nat
  | [] => 0
  | q :: qs => p q + cost p qs

def within (p : Q → Nat) : Plan Q R → Nat → Prop
  | .stop, _ => True
  | .ask q next, b => p q ≤ b ∧ ∀ r, within p (next r) (b-p q)

def fixedPlan (R : Type) : List Q → Plan Q R
  | [] => .stop
  | q :: qs => .ask q (fun _ => fixedPlan R qs)

theorem null_path [DecidableEq R] (z : R) (reply : Q → R) (t : Plan Q R) :
    exposed z reply t ↔ ∃ q ∈ spine z t, reply q ≠ z := by
  induction t with
  | stop => simp [spine, exposed]
  | ask q next ih =>
    by_cases h : reply q = z
    · rw [exposed,h,spine]
      constructor
      · intro e
        have k := Or.elim e (fun ne => False.elim (ne rfl)) id
        obtain ⟨a,m,g⟩ := (ih z).mp k
        exact ⟨a,List.mem_cons_of_mem q m,g⟩
      · rintro ⟨a,m,g⟩
        rcases List.mem_cons.mp m with eq | tail
        · exact False.elim (g ((congrArg reply eq).trans h))
        · exact Or.inr ((ih z).mpr ⟨a,tail,g⟩)
    · exact ⟨fun _ => ⟨q, List.mem_cons_self, h⟩, fun _ => Or.inl h⟩

theorem budget (p : Q → Nat) (z : R) (t : Plan Q R) (b : Nat)
    (h : within p t b) : cost p (spine z t) ≤ b := by
  induction t generalizing b with
  | stop => simp [spine,cost]
  | ask q next ih =>
    obtain ⟨hp,hs⟩ := h
    have := ih z _ (hs z)
    rw [spine,cost]
    omega

theorem fixed_budget (p : Q → Nat) (qs : List Q) (b : Nat)
    (h : cost p qs ≤ b) : within p (fixedPlan R qs) b := by
  induction qs generalizing b with
  | nil => trivial
  | cons q qs ih =>
    rw [cost] at h
    exact ⟨by omega, fun _ => ih _ (by omega)⟩

theorem fixed_spine (z : R) (qs : List Q) :
    spine z (fixedPlan R qs) = qs := by
  induction qs <;> simp_all [spine,fixedPlan]

theorem adaptive_iff_cover [DecidableEq R] (z : R) (reply : X → Q → R)
    (p : Q → Nat) (b : Nat) :
    (∃ t : Plan Q R, within p t b ∧ ∀ x, exposed z (reply x) t) ↔
    ∃ qs : List Q, cost p qs ≤ b ∧ ∀ x, ∃ q ∈ qs, reply x q ≠ z := by
  constructor
  · rintro ⟨t,h,e⟩
    exact ⟨spine z t,budget p z t b h,fun x => (null_path _ _ _).mp (e x)⟩
  · rintro ⟨qs,h,e⟩
    refine ⟨fixedPlan R qs,fixed_budget p qs b h,fun x => ?_⟩
    rw [null_path,fixed_spine]
    exact e x

/-- A fixed hidden natural number can evade any finite list of threshold tests. -/
def threshold (x q : Nat) : Bool := decide (x < q)

theorem eventually_visible (x : Nat) : threshold x (x+1) ≠ false := by
  simp [threshold]

theorem no_uniform_list (qs : List Nat) :
    ∃ x, ∀ q ∈ qs, threshold x q = false := by
  induction qs with
  | nil => exact ⟨0,by simp⟩
  | cons a qs ih =>
    obtain ⟨x,h⟩ := ih
    refine ⟨x+a,fun q hq => ?_⟩
    rcases List.mem_cons.mp hq with e | e
    · simp [e,threshold]
    · have := h q e
      simp [threshold] at this ⊢
      omega

theorem no_bounded_plan (t : Plan Nat Bool) :
    ∃ x, ¬ exposed false (threshold x) t := by
  obtain ⟨x,h⟩ := no_uniform_list (spine false t)
  refine ⟨x,fun e => ?_⟩
  obtain ⟨q,m,ne⟩ := (null_path _ _ _).mp e
  exact ne (h q m)

/-- Transfer from abstract spectral atoms to physical designs.
The two inputs are supplied mathematically by the Fourier bound and stripes. -/
theorem transfer [DecidableEq R] {S : Type} (z : R) (reply : X → Q → R)
    (miss : S → Q → Prop)
    (spectral : ∀ x, ∃ s, ∀ q, miss s q → reply x q ≠ z)
    (stripe : ∀ s, ∃ x, ∀ q, reply x q ≠ z → miss s q)
    (p : Q → Nat) (b : Nat) :
    (∃ t : Plan Q R, within p t b ∧ ∀ x, exposed z (reply x) t) ↔
    ∃ qs : List Q, cost p qs ≤ b ∧ ∀ s, ∃ q ∈ qs, miss s q := by
  rw [adaptive_iff_cover]
  constructor
  · rintro ⟨qs,h,e⟩
    refine ⟨qs,h,fun s => ?_⟩
    obtain ⟨x,hx⟩ := stripe s
    obtain ⟨q,m,k⟩ := e x
    exact ⟨q,m,hx q k⟩
  · rintro ⟨qs,h,e⟩
    refine ⟨qs,h,fun x => ?_⟩
    obtain ⟨s,hs⟩ := spectral x
    obtain ⟨q,m,k⟩ := e s
    exact ⟨q,m,hs q k⟩

#print axioms transfer
#print axioms adaptive_iff_cover
#print axioms no_bounded_plan

end ATG.WitnessGame
