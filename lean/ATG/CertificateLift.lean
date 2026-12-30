import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace ATG.CertificateLift

variable {F V A I O : Type} [Field F] [AddCommGroup V] [Module F V]
  [AddCommGroup A] [Module F A]

inductive Tree (I A O : Type) where
  | done (answer : O)
  | ask (i : I) (next : A → Tree I A O)

variable (p : I → V →ₗ[F] A)

def run (x : V) : Tree I A O → O
  | .done o => o
  | .ask i f => run x (f (p i x))

def path (x : V) : Tree I A O → List I
  | .done _ => []
  | .ask i f => i :: path x (f (p i x))

def hidden (s : List I) (x : V) := ∀ i ∈ s, p i x = 0

theorem replay (T : Tree I A O) (x y : V)
    (h : hidden p (path p x T) (y-x)) : run p x T = run p y T := by
  induction T with
  | done => rfl
  | ask i f ih =>
    have e := h i (by simp [path])
    rw [map_sub, sub_eq_zero] at e
    simp only [run, e]
    exact ih (p i x) (fun j hj => h j (by simp [path, hj]))

variable (B : Submodule F V)

theorem certifies (s : List I) :
    (∀ x y, hidden p s (y-x) → (x ∈ B ↔ y ∈ B)) ↔
    (∀ z, hidden p s z → z ∈ B) := by
  constructor
  · intro h z hz
    exact (h 0 z (by simpa using hz)).mp B.zero_mem
  · intro h x y hxy
    constructor
    · intro hx
      simpa using B.add_mem (h _ hxy) hx
    · intro hy
      simpa using B.sub_mem hy (h _ hxy)

theorem zero_certificate (T : Tree I A Bool)
    (ok : ∀ x, run p x T = true ↔ x ∈ B) :
    ∀ z, hidden p (path p 0 T) z → z ∈ B := by
  intro z hz
  rw [← ok, ← replay p T 0 z (by simpa using hz)]
  exact (ok 0).mpr B.zero_mem

theorem zero_recovery (T : Tree I A V) (ok : ∀ x ∈ B, run p x T = x)
    (z : V) (hz : z ∈ B) (h : hidden p (path p 0 T) z) : z = 0 := by
  have e := replay p T 0 z (by simpa using h)
  rw [ok 0 B.zero_mem, ok z hz] at e
  exact e.symm

theorem combine (s t : List I)
    (cert : ∀ z, hidden p s z → z ∈ B)
    (lift : ∀ z ∈ B, hidden p t z → z = 0) :
    ∀ z, hidden p (s ++ t) z → z = 0 := by
  intro z h
  exact lift z (cert z (fun i hi => h i (by simp [hi]))) (fun i hi => h i (by simp [hi]))

open Module
-- At each price, f is the obstruction map restricted to the invisible space.
theorem area {N : ℕ} (U : Fin N → Type) [∀ i, AddCommGroup (U i)]
    [∀ i, Module F (U i)] [∀ i, FiniteDimensional F (U i)]
    (f : ∀ i, U i →ₗ[F] A) :
    (∑ i, finrank F (LinearMap.range (f i))) +
    (∑ i, finrank F (LinearMap.ker (f i))) = ∑ i, finrank F (U i) := by
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (fun i _ => (f i).finrank_range_add_finrank_ker)

theorem balance (C P J D : ℕ) (area_eq : D + P = J) (upper : J ≤ C + P)
    (mono : C ≤ J) : D ≤ C ∧ J - C + (C - D) = P := by omega

-- For a certificate, H is the obstruction area, V the area it resolves,
-- and R the price still needed for recovery.
theorem allocation (C P J H V R : ℕ) (a : H + P = J) (e : V + R = J)
    (cheap : J ≤ C + R) (reuse : R ≤ P) :
    V ≤ C ∧ H ≤ V ∧ C - H = (C + R - J) + (P - R) := by omega

theorem matched_prices (n : ℕ) (hn : 3 ≤ n) :
    (n - 1) + (n - 1) - n = n - 2 ∧ (n - 1) + 1 - n = 0 := by omega

#print axioms allocation
#print axioms area
#print axioms zero_certificate
#print axioms zero_recovery
end ATG.CertificateLift
