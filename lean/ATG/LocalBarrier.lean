import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Set.Basic
import Mathlib.Data.Nat.Find
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi

namespace ATG.LocalBarrier

variable {V : Type} (f : Set V → ℕ) (budget : ℕ)

/-- Reachability by additions, allowing redundant insertions. -/
inductive Growing : Set V → Prop
  | start : f ∅ ≤ budget → Growing ∅
  | add {S : Set V} (v : V) : Growing S → f (insert v S) ≤ budget → Growing (insert v S)

/-- One insertion or an arbitrary deletion per move. -/
inductive Walk : Set V → Prop
  | start : f ∅ ≤ budget → Walk ∅
  | add {S : Set V} (v : V) : Walk S → f (insert v S) ≤ budget → Walk (insert v S)
  | drop {S A : Set V} : Walk S → A ⊆ S → f A ≤ budget → Walk A

def Submodular : Prop :=
  ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B

variable {f budget}

theorem Growing.bound {U : Set V} (h : Growing f budget U) : f U ≤ budget := by
  cases h with
  | start h => exact h
  | add _ _ h => exact h

/-- Intersect an increasing path with an interval minimizer. -/
theorem trim (sub : Submodular f) {U M : Set V} (path : Growing f budget U)
    (low : ∀ T, M ⊆ T → T ⊆ U ∪ M → f M ≤ f T) :
    Growing f budget (U ∩ M) := by
  induction path with
  | start h => simpa using Growing.start (f := f) (budget := budget) h
  | @add S v p h ih =>
    have earlier := ih (fun T a b => low T a (b.trans
      (Set.union_subset_union (Set.subset_insert v S) (Set.Subset.refl M))))
    by_cases hv : v ∈ M
    · have e : insert v S ∩ M = insert v (S ∩ M) := by
        ext x
        simp only [Set.mem_inter_iff, Set.mem_insert_iff]
        by_cases hx : x = v <;> simp [hx, hv]
      rw [e]
      apply Growing.add v earlier
      rw [← e]
      have b := low (insert v S ∪ M) Set.subset_union_right (Set.Subset.refl _)
      have c := sub (insert v S) M
      omega
    · have e : insert v S ∩ M = S ∩ M := by
        ext x
        simp only [Set.mem_inter_iff, Set.mem_insert_iff]
        by_cases hx : x = v <;> simp [hx, hv]
      rw [e]
      exact earlier

theorem shrink (sub : Submodular f) {A U : Set V} (path : Growing f budget U)
    (inc : A ⊆ U) : ∃ M, A ⊆ M ∧ Growing f budget M ∧ f M ≤ f A := by
  classical
  let P := fun n => ∃ M, A ⊆ M ∧ M ⊆ U ∧ f M = n
  have ex : ∃ n, P n := ⟨_, _, Set.Subset.refl _, inc, rfl⟩
  obtain ⟨M, a, c, e⟩ := Nat.find_spec ex
  have low : ∀ T, A ⊆ T → T ⊆ U → f M ≤ f T := by
    intro T t u
    rw [e]
    exact Nat.find_min' ex ⟨T,t,u,rfl⟩
  have k := trim (M := M) sub path (fun T t u =>
    low T (a.trans t) (u.trans (Set.union_subset (Set.Subset.refl U) c)))
  rw [Set.inter_eq_self_of_subset_right c] at k
  exact ⟨M,a,k,low _ (Set.Subset.refl _) inc⟩

theorem envelope (sub : Submodular f) {S : Set V} (p : Walk f budget S) :
    ∃ U, S ⊆ U ∧ Growing f budget U ∧ f U ≤ f S := by
  classical
  induction p with
  | start h => exact ⟨∅, Set.Subset.refl _, .start h, le_rfl⟩
  | @add S v _ h ih =>
    obtain ⟨U, su, path, b⟩ := ih
    by_cases hv : v ∈ U
    · exact shrink sub path (Set.insert_subset hv su)
    · have a : U ∩ insert v S = S := by
        ext x
        simp only [Set.mem_inter_iff, Set.mem_insert_iff]
        constructor
        · rintro ⟨u, rfl | s⟩
          · exact (hv u).elim
          · exact s
        · exact fun s => ⟨su s, Or.inr s⟩
      have c : U ∪ insert v S = insert v U := by
        ext x
        simp only [Set.mem_union, Set.mem_insert_iff]
        exact ⟨fun h => h.elim Or.inr (fun k => k.imp_right (fun s => su s)),
          fun h => h.elim (fun e => Or.inr (Or.inl e)) Or.inl⟩
      have z := sub U (insert v S)
      rw [a,c] at z
      exact ⟨insert v U, Set.insert_subset_insert su, .add v path (by omega), by omega⟩
  | @drop S A _ small _ ih =>
    obtain ⟨U, su, path, _⟩ := ih
    exact shrink sub path (small.trans su)

theorem monotone (sub : Submodular f) (p : Walk f budget Set.univ) :
    Growing f budget Set.univ := by
  obtain ⟨U, h, k, _⟩ := envelope sub p
  rwa [Set.univ_subset_iff.mp h] at k

open Classical in
noncomputable def crossing (e : V × V) (S : Set V) : ℕ :=
  if (e.1 ∈ S ↔ e.2 ∈ S) then 0 else 1

theorem edge_submod (e : V × V) : Submodular (crossing e) := by
  classical
  intro A B
  by_cases a : e.1 ∈ A <;> by_cases b : e.2 ∈ A <;>
    by_cases c : e.1 ∈ B <;> by_cases d : e.2 ∈ B <;>
    simp [crossing, a, b, c, d]

noncomputable def cut (edges : List (V × V)) (S : Set V) :=
  (edges.map (fun e => crossing e S)).sum

theorem cut_submod (edges : List (V × V)) : Submodular (cut edges) := by
  induction edges with
  | nil => intro A B; simp [cut]
  | cons e es ih =>
    intro A B
    have h := ih A B
    have k := edge_submod e A B
    simp only [cut, List.map_cons, List.sum_cons] at h ⊢
    omega

theorem cut_monotone (edges : List (V × V)) (b : ℕ)
    (p : Walk (cut edges) b Set.univ) : Growing (cut edges) b Set.univ :=
  monotone (cut_submod edges) p

/-- Choose one pivot site. An arbitrary assignment on the other sites
determines its unique bit for odd total parity. -/
def pivotEquiv (I : Type) (parity : (I → Bool) → Bool) :
    {p : Bool × (I → Bool) // p.1 != parity p.2} ≃ (I → Bool) where
  toFun p := p.val.2
  invFun x := ⟨(!parity x, x), by simp⟩
  left_inv := by
    rintro ⟨⟨u,x⟩,h⟩
    apply Subtype.ext
    change (!parity x, x) = (u,x)
    change (u != parity x) = true at h
    cases u <;> cases e : parity x <;> simp_all
  right_inv _ := rfl

theorem odd_count (I : Type) [Fintype I] [DecidableEq I] (parity : (I → Bool) → Bool) :
    Fintype.card {p : Bool × (I → Bool) // p.1 != parity p.2} =
      2 ^ Fintype.card I := by
  rw [Fintype.card_congr (pivotEquiv I parity), Fintype.card_fun, Fintype.card_bool]

end ATG.LocalBarrier
