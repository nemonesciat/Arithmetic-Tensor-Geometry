import Std

namespace ATG.ThinBlockers

abbrev Path := Nat → Nat
def Split (x y : Path) (n : Nat) :=
  (∀ i, i < n → x i = y i) ∧ x n ≠ y n

def Red (x y : Path) := ∃ n, n % 2 = 0 ∧ Split x y n

-- A countable family with no red pair inside a single cell.
abbrev Key := Nat × ((n : Nat) × (Fin n → Nat))
def Free (B : Path → Prop) := ∀ x y, B x → B y → ¬Red x y

def Thin (B : Path → Prop) (cost : Path → Nat) :=
  ¬ ∃ (f : Nat → Path) (k : Nat), (∀ i, B (f i) ∧ cost (f i) = k) ∧
    ∀ i j, i < j → Red (f i) (f j)

theorem siblings {x y z : Path} {n m : Nat} (a : Split x y n)
    (b : Split x z m) (lt : n < m) : Split y z n :=
  ⟨fun i h => (a.1 i h).symm.trans (b.1 i (Nat.lt_trans h lt)),
    fun eq => a.2 ((b.1 n lt).trans eq.symm)⟩

theorem cutoff {B : Path → Prop} {cost : Path → Nat} (h : Thin B cost)
    (x : Path) : ∃ N, ∀ n, N ≤ n → n % 2 = 0 →
      ∀ y, B y → cost y = cost x → ¬Split x y n := by
  classical
  apply Classical.byContradiction
  intro bad
  have step : ∀ N : Nat, ∃ n : Nat, ∃ y, N ≤ n ∧ n % 2 = 0 ∧
      B y ∧ cost y = cost x ∧ Split x y n := by
    intro N
    apply Classical.byContradiction
    intro no
    exact bad ⟨N, fun n hn he y hy hc hs => no ⟨n,y,hn,he,hy,hc,hs⟩⟩
  let d := fun i => Classical.choose (step i)
  let y := fun i => Classical.choose (Classical.choose_spec (step i))
  have spec (i : Nat) : i ≤ d i ∧ d i % 2 = 0 ∧ B (y i) ∧
      cost (y i) = cost x ∧ Split x (y i) (d i) :=
    Classical.choose_spec (Classical.choose_spec (step i))
  let p : Nat → Nat := Nat.rec 0 (fun _ a => d a + 1)
  have inc : ∀ i j, i < j → d (p i) < d (p j) := by
    intro i j hij
    induction j with
    | zero => omega
    | succ j ih =>
      have hj : d (p j) < d (p (j+1)) := (spec (p (j+1))).1
      by_cases e : i = j
      · exact e.symm ▸ hj
      · exact Nat.lt_trans (ih (by omega)) hj
  exact h ⟨fun i => y (p i), cost x,
    fun i => ⟨(spec (p i)).2.2.1, (spec (p i)).2.2.2.1⟩,
    fun i j lt => ⟨_, (spec (p i)).2.1,
      siblings (spec (p i)).2.2.2.2 (spec (p j)).2.2.2.2 (inc i j lt)⟩⟩

theorem cover {B : Path → Prop} {cost : Path → Nat} (h : Thin B cost) :
    ∃ cells : Key → Path → Prop, (∀ k, Free (cells k)) ∧
      (∀ x, B x → ∃ k, cells k x) := by
  let cells : Key → Path → Prop := fun k x =>
    B x ∧ cost x = k.1 ∧ (∀ i : Fin k.2.1, x i = k.2.2 i) ∧
    ∀ n, k.2.1 ≤ n → n % 2 = 0 → ∀ y, B y → cost y = cost x → ¬Split x y n
  refine ⟨cells, ?_, ?_⟩
  · intro k x y hx hy pair
    obtain ⟨n, he, hs⟩ := pair
    by_cases hn : n < k.2.1
    · exact hs.2 ((hx.2.2.1 ⟨n,hn⟩).trans (hy.2.2.1 ⟨n,hn⟩).symm)
    · exact hx.2.2.2 n (by omega) he y hy.1 (hy.2.1.trans hx.2.1.symm) hs
  · intro x hx
    obtain ⟨N, hN⟩ := cutoff h x
    exact ⟨⟨cost x, ⟨N, fun i => x i⟩⟩, hx, rfl, fun _ => rfl, hN⟩

-- Along a surviving branch, changing plans permanently rules out one
-- more cover cell. Stabilizing follows a preselected losing continuation.
theorem priority {C : Nat → Path → Prop} {x : Path} (stage : Nat → Nat)
    (esc : ∀ n, ∀ i, i < stage n → ¬C i x)
    (stall : ∀ k, (∀ n, stage n ≤ k) → ∀ i, ¬C i x) :
    ¬ ∃ i, C i x := by
  rintro ⟨i, hi⟩
  exact stall i (fun n => Nat.le_of_not_lt (fun lt => esc n i lt hi)) i hi

end ATG.ThinBlockers
