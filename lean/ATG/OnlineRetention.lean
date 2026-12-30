import ATG.ProgressiveRecord
import Mathlib.Data.Finset.Max

namespace ATG.OnlineRetention
open Module
variable {F V : Type} [Field F] [AddCommGroup V] [Module F V] [FiniteDimensional F V]
abbrev Space (F V : Type) [Field F] [AddCommGroup V] [Module F V] := Submodule F V

theorem monoDim {A B : Space F V} (h : A ≤ B) : finrank F A ≤ finrank F B := by
  rcases h.eq_or_lt with e | l
  · rw [e]
  · exact (Submodule.finrank_lt_finrank_of_lt l).le

-- A summary either spans everything available modulo E or saturates k.
def Tracks (k : ℕ) (E W U : Space F V) : Prop :=
  W ≤ U ∧ (U ≤ E ⊔ W ∨ finrank F E + k ≤ finrank F (E ⊔ W : Space F V))

variable {k l : ℕ} {E W U T : Space F V}

theorem Tracks.full (h : Tracks k E W U) (d : finrank F W ≤ k) :
    finrank F (E ⊔ W : Space F V) =
      min (finrank F (E ⊔ U : Space F V)) (finrank F E + k) := by
  have lo := monoDim (sup_le_sup_left h.1 E)
  have hi := E.finrank_add_le_finrank_add_finrank W
  rcases h.2 with e | e
  · have back := monoDim (show E ⊔ U ≤ E ⊔ W from sup_le le_sup_left e)
    omega
  · omega

theorem Tracks.insert (h : Tracks k E W U) (X : Space F V) :
    Tracks k E (W ⊔ X) (U ⊔ X) := by
  refine ⟨sup_le_sup_right h.1 X, ?_⟩
  rcases h.2 with e | e
  · exact Or.inl (sup_le (e.trans (sup_le_sup_left le_sup_left E))
      (le_sup_right.trans le_sup_right))
  · exact Or.inr (e.trans (monoDim (sup_le_sup_left le_sup_left E)))

theorem Tracks.merge {B Y : Space F V} (h : Tracks k E W U) (g : Tracks k E B Y) :
    Tracks k E (W ⊔ B) (U ⊔ Y) := by
  refine ⟨sup_le_sup h.1 g.1, ?_⟩
  rcases h.2 with e | e
  · rcases g.2 with f | f
    · exact Or.inl (sup_le (e.trans (sup_le_sup_left le_sup_left E))
        (f.trans (sup_le_sup_left le_sup_right E)))
    · exact Or.inr (f.trans (monoDim (sup_le_sup_left le_sup_right E)))
  · exact Or.inr (e.trans (monoDim (sup_le_sup_left le_sup_left E)))

theorem Tracks.trim (h : Tracks k E W U) (g : Tracks l E T W) (lk : l ≤ k) :
    Tracks l E T U := by
  refine ⟨g.1.trans h.1, ?_⟩
  rcases g.2 with f | f
  · have e : E ⊔ W ≤ E ⊔ T := sup_le le_sup_left f
    rcases h.2 with u | u
    · exact Or.inl (u.trans e)
    · exact Or.inr ((Nat.add_le_add_left lk _).trans (u.trans (monoDim e)))
  · exact Or.inr f

-- Pick from the actual candidate pool, one rank increment at a time.
theorem selectRows (A : ℕ → Space F V) (inc : Monotone A) (n k : ℕ)
    (U : Space F V) (pool : Set V) (gen : Submodule.span F pool = U) :
    ∃ W : Space F V, W ≤ U ∧ finrank F W ≤ k ∧
      (∀ i < n, Tracks k (A i) W U) ∧
      ∃ S : Finset V, (S : Set V) ⊆ pool ∧ S.card ≤ k ∧ Submodule.span F (S : Set V) = W := by
  classical
  induction k with
  | zero =>
    refine ⟨⊥,bot_le,by simp,fun i _ => ⟨bot_le, Or.inr ?_⟩, ∅,by simp,by simp,by simp⟩
    simpa using (monoDim (show A i ≤ A i ⊔ ⊥ from le_sup_left))
  | succ k ih =>
    obtain ⟨W,wu,dim,good,S,sub,num,sw⟩ := ih
    let bad := (Finset.range n).filter fun i => ¬ U ≤ A i ⊔ W
    by_cases ex : bad.Nonempty
    · obtain ⟨j,hj,maximal⟩ := Finset.exists_max_image bad id ex
      have fail := (Finset.mem_filter.mp hj).2
      have miss : ∃ x ∈ pool, x ∉ A j ⊔ W := by
        by_contra! h
        exact fail (gen ▸ (Submodule.span_le.mpr h : Submodule.span F pool ≤ A j ⊔ W))
      obtain ⟨x,hx,out⟩ := miss
      have xU : x ∈ U := by rw [← gen]; exact Submodule.subset_span hx
      have spanU : Submodule.span F {x} ≤ U :=
        Submodule.span_le.mpr (Set.singleton_subset_iff.mpr xU)
      let Z := W ⊔ Submodule.span F {x}
      have wz : W ≤ Z := le_sup_left
      have zu : Z ≤ U := sup_le wu spanU
      have xw : x ∉ W := fun h => out (Submodule.mem_sup_right h)
      refine ⟨Z,zu,?_,?_,insert x S,?_,?_,?_⟩
      · dsimp [Z]
        rw [ATG.ProgressiveRecord.grow W x xw]
        omega
      · intro i hi
        refine ⟨zu,?_⟩
        rcases (good i hi).2 with e | e
        · exact Or.inl (e.trans (sup_le_sup_left wz _))
        by_cases solved : U ≤ A i ⊔ W
        · exact Or.inl (solved.trans (sup_le_sup_left wz _))
        have ij : i ≤ j := maximal i (Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hi,solved⟩)
        have xi : x ∉ A i ⊔ W := fun h => out ((sup_le_sup_right (inc ij) W) h)
        right
        dsimp [Z]
        rw [← sup_assoc, ATG.ProgressiveRecord.grow _ _ xi]
        omega
      · simpa using (Set.insert_subset hx sub)
      · exact (Finset.card_insert_le _ _).trans (by omega)
      · rw [Finset.coe_insert, Submodule.span_insert, sw, sup_comm]
    · refine ⟨W,wu,by omega,?_,S,sub,by omega,sw⟩
      intro i hi
      refine ⟨wu,Or.inl ?_⟩
      by_contra e
      exact ex ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hi,e⟩⟩


-- Avoid at most q proper subspaces of a finite vector space.
theorem escape [Fintype F] [Fintype V] (s : Finset ℕ) (bound : s.card ≤ Fintype.card F)
    (B : ℕ → Space F V) (proper : ∀ i ∈ s, B i ≠ ⊤) :
    ∃ x : V, ∀ i ∈ s, x ∉ B i := by
  classical
  by_cases ne : s.Nonempty
  swap
  · exact ⟨0,fun i hi => (ne ⟨i,hi⟩).elim⟩
  have less (i) (h : i ∈ s) : finrank F (B i) < finrank F V := by
    simpa using Submodule.finrank_lt_finrank_of_lt (lt_top_iff_ne_top.mpr (proper i h))
  obtain ⟨i,hi⟩ := ne
  obtain ⟨n,hn⟩ := Nat.exists_eq_succ_of_ne_zero
    (show finrank F V ≠ 0 by have := less i hi; omega)
  let S := fun j => ((B j : Set V).toFinset).erase 0
  have q : 1 < Fintype.card F := Fintype.one_lt_card
  have sz (j) (hj : j ∈ s) : (S j).card ≤ Fintype.card F ^ n - 1 := by
    have e : (S j).card + 1 = (B j : Set V).toFinset.card :=
      Finset.card_erase_add_one (by simp)
    rw [Set.toFinset_card] at e
    change (S j).card + 1 = Fintype.card (B j) at e
    rw [Module.card_eq_pow_finrank (K := F)] at e
    have a := less j hj
    have := Nat.pow_le_pow_right (n := Fintype.card F) (by omega)
      (show finrank F (B j) ≤ n by omega)
    omega
  have card : (s.biUnion S).card < ((Finset.univ : Finset V).erase 0).card := by
    calc
      _ ≤ ∑ j ∈ s, (S j).card := Finset.card_biUnion_le
      _ ≤ ∑ _j ∈ s, (Fintype.card F ^ n - 1) := Finset.sum_le_sum sz
      _ = s.card * (Fintype.card F ^ n - 1) := by simp
      _ ≤ Fintype.card F * (Fintype.card F ^ n - 1) := Nat.mul_le_mul_right _ bound
      _ < _ := by
        have e := Finset.card_erase_add_one (show (0 : V) ∈ Finset.univ by simp)
        rw [Finset.card_univ,Module.card_eq_pow_finrank (K := F),hn,pow_succ'] at e
        rw [Nat.mul_sub, Nat.mul_one]
        have hpos : 0 < Fintype.card F ^ n := pow_pos (by omega) _
        have g := Nat.mul_le_mul_left (Fintype.card F) (show 1 ≤ Fintype.card F ^ n by omega)
        rw [Nat.mul_one] at g
        omega
  obtain ⟨x,hx,no⟩ := Finset.exists_mem_notMem_of_card_lt_card card
  exact ⟨x,fun j hj h => no (Finset.mem_biUnion.mpr
    ⟨j,hj,Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hx).1,by simpa using h⟩⟩)⟩

theorem several [Fintype F] [Fintype V] (A : ℕ → ℕ → Space F V)
    (inc : ∀ i, Monotone (A i)) (m n k : ℕ) (mq : m ≤ Fintype.card F)
    (U : Space F V) :
    ∃ W : Space F V, W ≤ U ∧ finrank F W ≤ k ∧
      ∀ i < m, ∀ j < n, Tracks k (A i j) W U := by
  classical
  induction k with
  | zero =>
    refine ⟨⊥,bot_le,by simp,fun i _ j _ => ⟨bot_le, Or.inr ?_⟩⟩
    simpa using (monoDim (show A i j ≤ A i j ⊔ ⊥ from le_sup_left))
  | succ k ih =>
    obtain ⟨W,wu,dim,good⟩ := ih
    let bad := fun i => (Finset.range n).filter fun j => ¬ U ≤ A i j ⊔ W
    let s := (Finset.range m).filter fun i => (bad i).Nonempty
    let last := fun i => if h : (bad i).Nonempty then (bad i).max' h else 0
    let B := fun i => (A i (last i) ⊔ W : Space F V).comap U.subtype
    have proper : ∀ i ∈ s, B i ≠ ⊤ := by
      intro i hi e
      have h := (Finset.mem_filter.mp hi).2
      have hlast : last i ∈ bad i := by simpa [last,h] using Finset.max'_mem (bad i) h
      apply (Finset.mem_filter.mp hlast).2
      intro v hv
      have inB : (⟨v,hv⟩ : U) ∈ B i := by rw [e]; trivial
      exact inB
    have size : s.card ≤ Fintype.card F :=
      (Finset.card_filter_le _ _).trans (by simpa using mq)
    obtain ⟨x,hx⟩ := escape s size B proper
    let Z := W ⊔ Submodule.span F {(x : V)}
    have wz : W ≤ Z := le_sup_left
    have xu : (x : V) ∈ U := x.property
    have zu : Z ≤ U := sup_le wu (Submodule.span_le.mpr (Set.singleton_subset_iff.mpr xu))
    by_cases ex : s.Nonempty
    · obtain ⟨a,ha⟩ := ex
      have xw : (x : V) ∉ W := fun h => hx a ha (Submodule.mem_sup_right h)
      refine ⟨Z,zu,?_,?_⟩
      · dsimp [Z]
        rw [ATG.ProgressiveRecord.grow W x xw]
        omega
      intro i hi j hj
      refine ⟨zu,?_⟩
      by_cases e : U ≤ A i j ⊔ W
      · exact Or.inl (e.trans (sup_le_sup_left wz _))
      have h := (good i hi j hj).2.resolve_left e
      have mem : j ∈ bad i := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hj,e⟩
      have ne : (bad i).Nonempty := ⟨j,mem⟩
      have l : j ≤ last i := by simpa [last,ne] using Finset.le_max' (bad i) j mem
      have his : i ∈ s := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hi,ne⟩
      have out : (x : V) ∉ A i j ⊔ W :=
        fun he => hx i his ((sup_le_sup_right (inc i l) W) he)
      right
      dsimp [Z]
      rw [← sup_assoc, ATG.ProgressiveRecord.grow _ _ out]
      omega
    · refine ⟨W,wu,by omega,?_⟩
      intro i hi j hj
      refine ⟨wu,Or.inl ?_⟩
      by_contra e
      exact ex ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hi,
        ⟨j,Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hj,e⟩⟩⟩⟩

#print axioms several

#print axioms selectRows
#print axioms Tracks.merge
#print axioms Tracks.trim
end ATG.OnlineRetention
