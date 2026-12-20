import ATG.Learning
import Mathlib.Data.Finset.Card

namespace ATG.Singular

variable {A : Type} {f : A → A → ℕ} {n : ℕ}

/-- An adaptive identification strategy on S with at most n questions.
    The first argument of f is the probe, the second is the secret. -/
inductive Can (f : A → A → ℕ) : ℕ → (A → Prop) → Prop where
  | stop {n S} (one : ∀ x y, S x → S y → x = y) : Can f n S
  | ask {n S} (q : A) (next : ∀ j, Can f n (fun x => S x ∧ f q x = j)) :
      Can f (n+1) S

theorem narrow {S T : A → Prop} (h : Can f n S) (sub : ∀ x, T x → S x) :
    Can f n T := by
  induction h generalizing T with
  | stop one => exact .stop fun x y a b => one x y (sub x a) (sub y b)
  | ask q _ ih => exact .ask q fun j => ih j fun x hx => ⟨sub x hx.1,hx.2⟩

variable {b : ℕ}
def prependDigit (b : ℕ) (f : A → A → ℕ) (q x : Fin b × A) :=
  if q.1 = x.1 then f q.2 x.2 + 1 else 0

/-- Restrict the experiment to one known first digit. -/
theorem restrict {S : Fin b × A → Prop} (h : Can (prependDigit b f) n S) (i : Fin b) :
    Can f n (fun x => S (i,x)) := by
  induction h with
  | stop one => exact .stop fun x y a b => congrArg Prod.snd (one (i,x) (i,y) a b)
  | ask q _ ih =>
    refine .ask q.2 fun j => narrow (ih (if q.1 = i then j+1 else 0)) ?_
    intro x hx
    exact ⟨hx.1, by simp [prependDigit,hx.2]⟩

/-- The suffix strategy works on every subset of one branch. -/
theorem liftBranch {T : A → Prop} (h : Can f n T) (i : Fin b)
    {S : Fin b × A → Prop} (sub : ∀ x, S x → x.1 = i ∧ T x.2) :
    Can (prependDigit b f) n S := by
  induction h generalizing S with
  | stop one =>
    exact .stop fun x y a b => Prod.ext ((sub x a).1.trans (sub y b).1.symm)
      (one _ _ (sub x a).2 (sub y b).2)
  | ask q _ ih =>
    refine .ask (i,q) fun j => ih (j-1) ?_
    intro x hx
    have a := sub x hx.1
    have e := hx.2
    simp [prependDigit,a.1] at e
    exact ⟨a.1,a.2,by omega⟩

/-- All but one child can be tested in turn. -/
theorem upper [Nonempty A] (base : Can f n (fun _ => True)) (s : Finset (Fin b))
    (ne : s.Nonempty) : Can (prependDigit b f) (n + (s.card-1)) (fun x => x.1 ∈ s) := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    obtain ⟨i, hi⟩ := ne
    by_cases hs : (s.erase i).Nonempty
    · have rest := ih (s.erase i) (Finset.erase_ssubset hi) hs
      have card := Finset.card_pos.mpr hs
      rw [Finset.card_erase_of_mem hi] at rest card
      rw [show n+(s.card-1) = (n+(s.card-1-1))+1 by omega]
      refine .ask (i,Classical.arbitrary A) fun j => ?_
      by_cases hz : j = 0
      · apply narrow rest
        intro x hx
        have he := hx.2
        refine Finset.mem_erase.mpr ⟨?_,hx.1⟩
        intro h
        simp [prependDigit,h,hz] at he
      · have extra : Can f (n+(s.card-1-1)) (fun _ => True) := by
          apply narrow (restrict rest (Classical.choose hs))
          exact fun _ _ => Classical.choose_spec hs
        apply liftBranch extra i
        intro x hx
        have he := hx.2
        by_contra bad
        have h : i ≠ x.1 := fun e => bad ⟨e.symm,trivial⟩
        simp [prependDigit,h] at he
        exact hz he.symm
    · have he := Finset.not_nonempty_iff_eq_empty.mp hs
      have hc := Finset.card_erase_of_mem hi
      rw [he,Finset.card_empty] at hc
      rw [← hc, Nat.add_zero]
      apply liftBranch base i
      intro x hx
      exact ⟨by
        by_contra hn
        exact hs ⟨x.1,Finset.mem_erase.mpr ⟨hn,hx⟩⟩,trivial⟩

/-- Mismatch answers eliminate at most one complete branch. -/
theorem lower [Nonempty A] {d : ℕ}
    (base : ∀ k, Can f k (fun _ => True) → d ≤ k)
    {S : Fin b × A → Prop} (h : Can (prependDigit b f) n S)
    (s : Finset (Fin b)) (ne : s.Nonempty) (full : ∀ x, x.1 ∈ s → S x) :
    d + (s.card-1) ≤ n := by
  induction h generalizing s with
  | @stop n S one =>
    obtain ⟨i,hi⟩ := ne
    have hb := base n (narrow (restrict (Can.stop one : Can (prependDigit b f) n S) i)
      (fun _ _ => full _ hi))
    have hc : s.card ≤ 1 := by
      apply Finset.card_le_one.mpr
      intro x hx y hy
      let a := Classical.arbitrary A
      exact congrArg Prod.fst (one (x,a) (y,a) (full _ hx) (full _ hy))
    omega
  | @ask n S q next ih =>
    by_cases hs : (s.erase q.1).Nonempty
    · have hrest := ih 0 (s.erase q.1) hs (by
        intro x hx
        obtain ⟨hn,hm⟩ := Finset.mem_erase.mp hx
        exact ⟨full _ hm,by simp [prependDigit,Ne.symm hn]⟩)
      have hc : s.card ≤ (insert q.1 (s.erase q.1)).card := by
        apply Finset.card_le_card
        intro i hi
        by_cases e : i = q.1
        · simp [e]
        · exact Finset.mem_insert_of_mem (Finset.mem_erase.mpr ⟨e,hi⟩)
      have hu := Finset.card_insert_le q.1 (s.erase q.1)
      omega
    · obtain ⟨i,hi⟩ := ne
      have hb := base (n+1) (narrow (restrict (Can.ask q next : Can (prependDigit b f) (n+1) S) i)
        (fun _ _ => full _ hi))
      have hc : s.card ≤ 1 := Finset.card_le_one.mpr (by
        intro x hx y hy
        have only : ∀ z ∈ s, z = q.1 := fun z hz => by
          by_contra hn
          exact hs ⟨z,Finset.mem_erase.mpr ⟨hn,hz⟩⟩
        exact (only x hx).trans (only y hy).symm)
      omega

theorem premium (p : ℕ) (hp : 1 ≤ p) :
    p*p-1 = 2*(p-1)+(p-1)*(p-1) := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hp
  simp only [Nat.add_sub_cancel_left]
  rw [show (1+k)*(1+k) = 1+(2*k+k*k) by ring, Nat.add_sub_cancel_left]

def Exact (g : A → A → ℕ) (d : ℕ) :=
  Can g d (fun _ => True) ∧ ∀ k, Can g k (fun _ => True) → d ≤ k

theorem branch [Nonempty A] (d : ℕ) (h : Exact f d) (m : ℕ) :
    Exact (prependDigit (m+1) f) (d+m) := by
  let s : Finset (Fin (m+1)) := Finset.univ
  have ne : s.Nonempty := ⟨0,Finset.mem_univ _⟩
  have hc : s.card-1 = m := by simp [s]
  constructor
  · have t := upper h.1 s ne
    rw [hc] at t
    exact narrow t (fun _ _ => Finset.mem_univ _)
  · intro k t
    have e := lower h.2 t s ne (fun _ _ => trivial)
    rwa [hc] at e

def leaf : Unit → Unit → ℕ := fun _ _ => 0
theorem terminal : Exact leaf 0 :=
  ⟨.stop (fun _ _ _ _ => Subsingleton.elim _ _),fun _ _ => Nat.zero_le _⟩

theorem separate : Exact (prependDigit 3 (prependDigit 3 (prependDigit 3 leaf))) 6 :=
  branch 4 (branch 2 (branch 0 terminal 2) 2) 2

theorem together : Exact (prependDigit 3 (prependDigit 9 leaf)) 10 :=
  branch 8 (branch 0 terminal 8) 2

#print axioms branch
#print axioms separate
#print axioms together
#print axioms upper
#print axioms lower
#print axioms premium
end ATG.Singular
