import Mathlib.Data.Finsupp.Basic
import Mathlib.Data.Set.Finite.Basic

namespace ATG.ObserverCharge

variable {R I : Type}

noncomputable def mass : (R →₀ ℤ) →+ ℤ :=
  Finsupp.liftAddHom (fun _ => AddMonoidHom.id ℤ)

theorem atom (r : R) (n : ℤ) : mass (Finsupp.single r n) = n := by
  simp [mass, Finsupp.liftAddHom_apply]

-- K i r means the panel i eliminates r.
def Patch (K : I → R → Prop) (b : I → R →₀ ℤ) (g : R →₀ ℤ) :=
  ∀ i r, K i r → b i r = g r

theorem unique (K : I → R → Prop) (kills : ∀ r, ∃ i, K i r)
    (b : I → R →₀ ℤ) {g h : R →₀ ℤ} (u : Patch K b g) (v : Patch K b h) :
    g = h := by
  ext r
  obtain ⟨i, hi⟩ := kills r
  exact (u i r hi).symm.trans (v i r hi)

-- A countable collection of rows can be eliminated together. Agreement
-- on eliminated coordinates then forces the assembled function to be finite.
theorem glue (K : I → R → Prop) (kills : ∀ r, ∃ i, K i r)
    (batch : ∀ f : ℕ → R, ∃ i, ∀ n, K i (f n))
    (b : I → R →₀ ℤ)
    (agree : ∀ i j r, K i r → K j r → b i r = b j r) :
    ∃! g, Patch K b g := by
  classical
  let g := fun r => b (Classical.choose (kills r)) r
  have hp : ∀ i r, K i r → b i r = g r := fun i r h =>
    agree i _ r h (Classical.choose_spec (kills r))
  have finite : (Function.support g).Finite := by
    by_contra inf
    let e := Set.Infinite.natEmbedding (Function.support g) inf
    let f : ℕ → R := fun n => (e n).val
    obtain ⟨i, hi⟩ := batch f
    have sub : Set.range f ⊆ Function.support (b i) := by
      rintro _ ⟨n,rfl⟩
      change b i (f n) ≠ 0
      rw [hp i _ (hi n)]
      exact (e n).property
    have inj : Function.Injective f := fun _ _ h => e.injective (Subtype.ext h)
    exact Set.infinite_range_of_injective inj ((b i).finite_support.subset sub)
  exact ⟨Finsupp.ofSupportFinite g finite, hp, fun _ h => unique K kills b h hp⟩

variable [Preorder I]

def Exact (K : I → R → Prop) (b : I → R →₀ ℤ) :=
  ∃ a : I → R →₀ ℤ, (∀ i, mass (a i) = 0) ∧
    (∀ i r, K i r → a i r = 0) ∧
    ∀ i j, i ≤ j → b j - b i = a j - a i

theorem exact_iff (K : I → R → Prop) (kills : ∀ r, ∃ i, K i r)
    (o : I) (least : ∀ i, o ≤ i) (b : I → R →₀ ℤ)
    (zero : ∀ i, mass (b i) = 0) (g : R →₀ ℤ) (p : Patch K b g) :
    Exact K b ↔ mass g = 0 := by
  constructor
  · rintro ⟨a, ha, supp, eq⟩
    have q : Patch K b (b o - a o) := by
      intro i r h
      have e : b i - a i = b o - a o := by
        have rel := eq o i (least i)
        exact (sub_eq_sub_iff_sub_eq_sub).mp rel
      rw [← e, Finsupp.sub_apply, supp i r h, sub_zero]
    rw [unique K kills b p q, map_sub, zero, ha, sub_zero]
  · intro h
    refine ⟨fun i => b i - g, ?_, ?_, ?_⟩
    · intro i
      rw [map_sub, zero, h, sub_zero]
    · intro i r hi
      rw [Finsupp.sub_apply, p i r hi, sub_self]
    · intro i j _
      rw [sub_sub_sub_cancel_right]

theorem generator (K : I → R → Prop) (kills : ∀ r, ∃ i, K i r)
    (o : I) (least : ∀ i, o ≤ i) (s : I → R) (live : ∀ i, ¬ K i (s i))
    (n : ℤ) :
    Exact K (fun i => Finsupp.single (s o) n - Finsupp.single (s i) n) ↔ n = 0 := by
  classical
  have p : Patch K (fun i => Finsupp.single (s o) n - Finsupp.single (s i) n)
      (Finsupp.single (s o) n) := by
    intro i r hr
    have ne : s i ≠ r := fun h => live i (h.symm ▸ hr)
    simp [Finsupp.single_apply, ne]
  rw [exact_iff K kills o least _ (fun i => by simp [atom]) _ p, atom]

-- For the stage-count table, a finite test list exists iff counts are bounded.
theorem finite_cover (count : ℕ → ℕ) :
    (∃ tests : Finset ℕ, ∀ r, ∃ k ∈ tests, count r ≤ k) ↔
    ∃ k, ∀ r, count r ≤ k := by
  constructor
  · rintro ⟨tests, h⟩
    obtain ⟨j, hj, _⟩ := h 0
    have ne : tests.Nonempty := ⟨j, hj⟩
    refine ⟨tests.max' ne, fun r => ?_⟩
    obtain ⟨k, hk, le⟩ := h r
    exact le.trans (Finset.le_max' _ _ hk)
  · rintro ⟨k, h⟩
    exact ⟨{k}, fun r => ⟨k, by simp, h r⟩⟩

end ATG.ObserverCharge
