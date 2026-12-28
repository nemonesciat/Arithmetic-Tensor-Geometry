import Mathlib.Data.Set.Subsingleton
import Mathlib.Data.Nat.Find
import Mathlib.Data.List.Basic

namespace ATG.DimensionSearch

variable {X Q : Type}

/-- A deterministic decision tree with an arbitrary natural-valued reply.
Only the feasible candidates at a node must be identified. -/
inductive Learns (read : Q → X → ℕ) : Set X → ℕ → Prop where
  | done {S : Set X} {n : ℕ} (h : S.Subsingleton) : Learns read S n
  | ask {S : Set X} {n : ℕ} (q : Q)
      (children : ∀ j, Learns read {x | x ∈ S ∧ read q x = j} n) :
      Learns read S (n+1)

/-- A threshold certificate for the survivor. -/
def Isolates (read : Q → X → ℕ) (S : Set X) (x : X) (l : List Q) : Prop :=
  ∀ y ∈ S, y ≠ x → ∃ q ∈ l, read q x < read q y

/-- Follow the smallest attainable answer at every node. On the chosen
path, every rival is discarded by one strict upper-level set. -/
theorem minimumPath {read : Q → X → ℕ} {S : Set X} {n : ℕ}
    (tree : Learns read S n) (nonempty : S.Nonempty) :
    ∃ x ∈ S, ∃ l : List Q, l.length ≤ n ∧ Isolates read S x l := by
  classical
  induction tree with
  | done h =>
    obtain ⟨x,hx⟩ := nonempty
    exact ⟨x,hx,[],Nat.zero_le _,fun y hy ne => (ne (h hy hx)).elim⟩
  | @ask S n q children ih =>
    have ex : ∃ j, ∃ x ∈ S, read q x = j := by
      obtain ⟨x,hx⟩ := nonempty
      exact ⟨_,x,hx,rfl⟩
    obtain ⟨w,hw,eq⟩ := Nat.find_spec ex
    obtain ⟨x,⟨hx,he⟩,l,hlen,cert⟩ := ih (Nat.find ex) ⟨w,hw,eq⟩
    refine ⟨x,hx,q::l,Nat.succ_le_succ hlen,?_⟩
    intro y hy ne
    by_cases e : read q y = Nat.find ex
    · obtain ⟨r,hr,lt⟩ := cert y ⟨hy,e⟩ ne
      exact ⟨r,List.mem_cons_of_mem _ hr,lt⟩
    · have le : Nat.find ex ≤ read q y := Nat.find_min' ex ⟨y,hy,rfl⟩
      exact ⟨q,List.mem_cons_self,by rw [he]; exact lt_of_le_of_ne le (Ne.symm e)⟩

/-- A chart on which the first reply is constant costs one extra probe.
The lower bound for covering each chart is an explicit hypothesis. -/
theorem chartBound {read : Q → X → ℕ} {S : Set X} {n b : ℕ}
    (tree : Learns read S n) (many : ¬ S.Subsingleton)
    (chart : ∀ q, ∃ j, ∃ T : Set X, T.Nonempty ∧
      T ⊆ {x | x ∈ S ∧ read q x = j} ∧
      ∀ x ∈ T, ∀ l, Isolates read T x l → b ≤ l.length) :
    b + 1 ≤ n := by
  cases tree with
  | done h => exact (many h).elim
  | ask q children =>
    obtain ⟨j,T,ne,sub,cost⟩ := chart q
    have aux : ∀ {U : Set X} {m}, Learns read U m → ∀ V ⊆ U, Learns read V m := by
      intro U m h
      induction h with
      | done e => exact fun V s => .done (fun _ ha _ hb => e (s ha) (s hb))
      | ask r _ ih =>
        intro V s
        exact .ask r (fun k => ih k _ (fun _ h => ⟨s h.1,h.2⟩))
    obtain ⟨x,hx,l,le,cert⟩ := minimumPath (aux (children j) T sub) ne
    exact Nat.succ_le_succ ((cost x hx l cert).trans le)

theorem dimension_injective (p h d e : ℕ) (hp : 1 < p) (hh : 0 < h)
    (hd : 1 ≤ d) (he : 1 ≤ e)
    (same : 1 + (p-1)*h*(d-1) = 1 + (p-1)*h*(e-1)) : d = e := by
  have hpos : 0 < (p-1)*h := Nat.mul_pos (by omega) hh
  have hsub := Nat.eq_of_mul_eq_mul_left hpos (Nat.add_left_cancel same)
  omega

/-- In a normalized chart strict improvement over the survivor is
exactly the vanishing of the next residue (a coset when affine). -/
theorem discarded {Y : Type} (read : Y → ℕ) (zeroAt : Y → ℕ → Prop)
    (law : ∀ y j, zeroAt y j ↔ j ≤ read y) (x y : Y) :
    read x < read y ↔ zeroAt y (read x + 1) :=
  (law y _).symm

def digits (h : ℕ) (caps : List ℕ) : ℕ :=
  (caps.map (fun s => min h s)).sum

def alive (h : ℕ) (caps : List ℕ) : ℕ :=
  (caps.filter (fun s => decide (h ≤ s))).length

/-- One step of the cost curve counts precisely the factors still present. -/
theorem increment (h : ℕ) (caps : List ℕ) :
    digits (h+1) caps = digits h caps + alive (h+1) caps := by
  induction caps with
  | nil => simp [digits,alive]
  | cons a l ih =>
    simp only [digits,alive,List.map_cons,List.sum_cons,List.filter_cons] at *
    by_cases he : h+1 ≤ a
    · simp only [he,decide_true,if_true,List.length_cons]
      omega
    · simp [he]
      omega

theorem price_step (p h r : ℕ) (caps : List ℕ) :
    (p-1) * ((h+1)*r + digits (h+1) caps) =
    (p-1) * (h*r + digits h caps) + (p-1) * (r + alive (h+1) caps) := by
  rw [increment, Nat.succ_mul, ← Nat.left_distrib (p-1) (h*r + digits h caps)]
  exact congrArg ((p-1) * ·) (by omega)

end ATG.DimensionSearch
