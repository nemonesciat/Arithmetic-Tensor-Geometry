import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ATG.CubicDetection

variable {V : Type}

def link (E : V → V → Prop) (s : Set V) : Set V :=
  {z | ∀ x ∈ s, ¬ E x z}

def Independent (E : V → V → Prop) (s : Set V) :=
  ∀ x ∈ s, ∀ y ∈ s, ¬ E x y

-- Maximal among the links of nonempty independent supports.
def MaxLink (E : V → V → Prop) (s : Set V) :=
  ∀ t : Set V, t.Nonempty → Independent E t →
    link E s ⊆ link E t → link E t ⊆ link E s

theorem recover (E : V → V → Prop) (irr : ∀ i, ¬ E i i)
    (sep : ∀ i j, i ≠ j → ∃ z, ¬ E i z ∧ E j z)
    (s : Set V) (ne : s.Nonempty) :
    MaxLink E s ↔ ∃ i, s = {i} := by
  constructor
  · intro h
    obtain ⟨i, hi⟩ := ne
    have ind : Independent E {i} := by
      simpa [Independent] using irr i
    have sub : link E s ⊆ link E {i} := by
      intro z hz x hx
      rw [Set.mem_singleton_iff.mp hx]
      exact hz i hi
    have back := h {i} ⟨i, rfl⟩ ind sub
    refine ⟨i, Set.Subset.antisymm ?_ (Set.singleton_subset_iff.mpr hi)⟩
    intro j hj
    apply Set.mem_singleton_iff.mpr
    by_contra e
    obtain ⟨z, hz, bad⟩ := sep i j (Ne.symm e)
    have mem : z ∈ link E {i} := by simpa [link] using hz
    exact back mem j hj bad
  · rintro ⟨i, rfl⟩ t ⟨j,hj⟩ _ sub
    have eq : i = j := by
      by_contra e
      obtain ⟨z, hz, bad⟩ := sep i j e
      have mem : z ∈ link E {i} := by simpa [link] using hz
      exact sub mem j hj bad
    intro z hz x hx
    rw [Set.mem_singleton_iff.mp hx, eq]
    exact hz j hj

-- One cross coefficient of the polarised cubic on independent supports.
theorem edgeZero (a b c d : ℝ) (h : a*b = 0) :
    a*d + b*c = 0 ↔ a*d = 0 ∧ b*c = 0 := by
  rcases mul_eq_zero.mp h with h | h <;> simp [h]

variable {R D : Type}
-- L r d means row r loses on test d.
def Decided (L : R → D → Prop) :=
  (∃ r, ∀ d, ¬ L r d) ∨ (∃ d, ∀ r, L r d)

def Detection (L : R → D → Prop) :=
  (∀ r, ∃ d, L r d) → ∃ f : Nat → D, ∀ r, ∃ n, L r (f n)

theorem detect_iff (L : R → D → Prop)
    (panel : (¬ ∃ d, ∀ r, L r d) → ∀ f : Nat → D, ∃ r, ∀ n, ¬ L r (f n)) :
    Detection L ↔ Decided L := by
  classical
  constructor
  · intro det
    by_cases h : ∃ d, ∀ r, L r d
    · exact Or.inr h
    left
    by_contra bad
    have all : ∀ r, ∃ d, L r d := by
      intro r
      by_contra no
      exact bad ⟨r, fun d hd => no ⟨d,hd⟩⟩
    obtain ⟨f,hf⟩ := det all
    obtain ⟨r,hr⟩ := panel h f
    obtain ⟨n,hn⟩ := hf r
    exact hr n hn
  · rintro (⟨r,hr⟩ | ⟨d,hd⟩) all
    · obtain ⟨d,bad⟩ := all r
      exact (hr d bad).elim
    · exact ⟨fun _ => d, fun r => ⟨0,hd r⟩⟩

def mask (P : R → Prop) [DecidablePred P] (v : R → ℝ) (r : R) :=
  if P r then v r else 0

theorem commute (P Q : R → Prop) [DecidablePred P] [DecidablePred Q] (v : R → ℝ) :
    mask P (mask Q v) = mask Q (mask P v) := by
  funext r
  by_cases p : P r <;> by_cases q : Q r <;> simp [mask, p, q]

theorem eliminate (L : R → D → Prop) [∀ d, DecidablePred (fun r => L r d)]
    (trap : ∀ f : Nat → R, ∃ d, ∀ n, L (f n) d)
    (v : R → ℝ) (f : Nat → R) (supp : ∀ r, v r ≠ 0 → ∃ n, f n = r) :
    ∃ d, mask (fun r => L r d) v = v := by
  obtain ⟨d,hd⟩ := trap f
  refine ⟨d, ?_⟩
  funext r
  by_cases h : v r = 0
  · simp [mask,h]
  obtain ⟨n,rfl⟩ := supp r h
  exact if_pos (hd n)

theorem variation (actual target err eps : ℝ)
    (heavy : 1 - eps ≤ actual) (light : target ≤ eps)
    (gap : actual - target ≤ err) : 1 - 2*eps ≤ err := by
  linarith

end ATG.CubicDetection
