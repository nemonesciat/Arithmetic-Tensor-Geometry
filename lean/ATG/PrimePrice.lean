import ATG.DimensionSearch
import Mathlib.Tactic.Ring

namespace ATG.PrimePrice
open ATG.DimensionSearch

variable {X Q : Type}

/-- Bound the product down every path, measured in integer units. -/
inductive Paid (read : Q → X → ℕ) (cost : Q → ℕ) : Set X → ℕ → Prop where
  | done {S : Set X} {b : ℕ} (one : S.Subsingleton) (unit : 1 ≤ b) : Paid read cost S b
  | ask {S : Set X} {b r : ℕ} (q : Q) (price : cost q * r ≤ b)
      (sub : ∀ j, Paid read cost {x | x ∈ S ∧ read q x = j} r) : Paid read cost S b

/-- Strip constant queries on a hard chart. A cheap tree on this
chart would give a short ordinary tree. -/
theorem expensive {read : Q → X → ℕ} {cost : Q → ℕ}
    (positive : ∀ q, 1 ≤ cost q) {S : Set X} {b : ℕ}
    (tree : Paid read cost S b) {a : ℕ} (ha : 1 < a)
    (locality : ∀ q, cost q < a → ∀ x ∈ S, ∀ y ∈ S, read q x = read q y) :
    ∃ n, a^n ≤ b ∧ Learns read S n := by
  induction tree with
  | done h u => exact ⟨0,by simpa using u,.done h⟩
  | @ask S b r q price sub ih =>
    have child := fun j => ih j (fun t h x hx y hy => locality t h x hx.1 y hy.1)
    have rb : r ≤ b := (Nat.le_mul_of_pos_left r (positive q)).trans price
    by_cases low : cost q < a
    · by_cases ne : S.Nonempty
      · obtain ⟨x,hx⟩ := ne
        obtain ⟨n,hn,t⟩ := child (read q x)
        have e : {y | y ∈ S ∧ read q y = read q x} = S := by
          ext y
          exact ⟨fun h => h.1,fun h => ⟨h,locality q low y h x hx⟩⟩
        rw [e] at t
        exact ⟨n,hn.trans rb,t⟩
      · obtain ⟨n,hn,_⟩ := child 0
        exact ⟨n,hn.trans rb,.done (fun _ h => (ne ⟨_,h⟩).elim)⟩
    ·   have ar : 1 < a := ha
        obtain ⟨n,hn,_⟩ := child 0
        let m := Nat.findGreatest (fun k => a^k ≤ r) r
        have maxn : ∀ k, a^k ≤ r → k ≤ m := by
          intro k hk
          exact Nat.le_findGreatest (Nat.le_of_lt ((Nat.lt_pow_self ar).trans_le hk)) hk
        have mr : a^m ≤ r := Nat.findGreatest_spec (P := fun k => a^k ≤ r)
          (Nat.le_of_lt ((Nat.lt_pow_self ar).trans_le hn)) hn
        refine ⟨m+1,?_,.ask q ?_⟩
        · rw [pow_succ']
          exact (Nat.mul_le_mul (Nat.le_of_not_gt low) mr).trans price
        · intro j
          obtain ⟨k,hk,t⟩ := child j
          have weaken : ∀ {U i}, Learns read U i → ∀ l, i ≤ l → Learns read U l := by
            intro U i w
            induction w with
            | done h => exact fun _ _ => .done h
            | ask u _ step =>
              intro l le
              cases l with
              | zero => omega
              | succ l => exact .ask u (fun t => step t l (by omega))
          exact weaken t m (maxn k hk)

theorem exchange (a b s t : ℕ) (hb : 1 ≤ b) (h : t ≤ s) :
    max (a*s) (a*b*t) ≤ max (b*t) (b*a*s) := by
  have h₁ : a*s ≤ b*a*s := Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_left _ (by omega : 0 < b))
  have h₂ : a*b*t ≤ b*a*s := by rw [Nat.mul_comm a b]; exact Nat.mul_le_mul_left _ h
  exact (max_le h₁ h₂).trans (le_max_right _ _)

theorem central_difference {R : Type} [CommRing R] (c x y u v : R) :
    c*x*v - c*u*y = c*(x*v-y*u) := by ring

/-- Exact minimax over the order in which four blocks are entered.
A job (a,s) costs a to miss and a*s to resolve on a hit. -/
def feasible : ℕ → List (ℕ × ℕ) → ℕ → Bool
  | 0, jobs, _ => jobs.isEmpty
  | n+1, jobs, budget =>
      jobs.any fun j =>
        decide (j.1*j.2 ≤ budget) &&
          feasible n (jobs.erase j) (budget / j.1)

def exampleJobs : List (ℕ × ℕ) := [(7,83),(3,41),(2,13),(23,29)]

theorem schedule_check :
    feasible 4 exampleJobs 14007 = true ∧ feasible 4 exampleJobs 14006 = false := by
  decide

end ATG.PrimePrice
