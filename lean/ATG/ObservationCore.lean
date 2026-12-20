import Std

/-! Deterministic observation profiles and the parity threshold rule. -/
namespace ATG.ObservationCore

variable {X Q A S : Type}

def Core (f : X → Q → A) := { r : Q → A // ∃ x, f x = r }

def row (f : X → Q → A) (x : X) : Core f := ⟨f x, x, rfl⟩

structure Model (f : X → Q → A) (S : Type) where
  encode : X → S
  readout : S → Q → A
  reachable : ∀ s, ∃ x, encode x = s
  correct : ∀ x q, readout (encode x) q = f x q

variable {f : X → Q → A}

def project (m : Model f S) (s : S) : Core f :=
  ⟨m.readout s, by
    obtain ⟨x, rfl⟩ := m.reachable s
    exact ⟨x, funext fun q => (m.correct x q).symm⟩⟩

theorem factors (m : Model f S) (x : X) :
    project m (m.encode x) = row f x :=
  Subtype.ext (funext (m.correct x))

theorem onto (m : Model f S) (r : Core f) : ∃ s, project m s = r := by
  obtain ⟨_, x, rfl⟩ := r
  exact ⟨m.encode x, factors m x⟩

theorem unique (m : Model f S) (g : S → Core f)
    (hg : ∀ x, g (m.encode x) = row f x) : g = project m := by
  funext s
  obtain ⟨x, rfl⟩ := m.reachable s
  exact (hg x).trans (factors m x).symm

theorem transition (m : Model f S) (u : X → X) (v : S → S)
    (lift : ∀ x, v (m.encode x) = m.encode (u x))
    (pull : Q → Q) (compat : ∀ x q, f (u x) q = f x (pull q))
    (s : S) (q : Q) :
    (project m (v s)).val q = (project m s).val (pull q) := by
  obtain ⟨x, rfl⟩ := m.reachable s
  change m.readout (v (m.encode x)) q = m.readout (m.encode x) (pull q)
  rw [lift, m.correct, m.correct, compat]

/-- Off the diagonal of depths, the strong triangle law forces the minimum. -/
theorem threshold (d k a : Nat) (law : d ≠ k → a = min d k)
    (opp : d % 2 ≠ k % 2) : a % 2 = d % 2 ↔ d < k := by
  have ne : d ≠ k := by omega
  rw [law ne]
  omega

/-- A batch constant on an interval can gain at most one extra class by
isolating one point. Counting is done in the manuscript. -/
theorem sameParityProbe (d k a : Nat) (law : d ≠ k → a = min d k)
    (same : d % 2 = k % 2) (diff : a % 2 ≠ k % 2) : d = k := by
  by_cases e : d = k
  · exact e
  rw [law e] at diff
  omega

theorem separates (d e a : Nat) (lt : d < e) (same : d % 2 = e % 2)
    (law : e ≠ d+1 → a = min e (d+1)) : a % 2 ≠ d % 2 := by
  have h : e ≠ d+1 := by omega
  rw [law h]
  omega

end ATG.ObservationCore
