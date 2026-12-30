import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Ring.Prod
import Mathlib.Algebra.Ring.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ATG.IdentityMemory

variable {X B Y : Type}

def Fibre (base : X → B) (ask : X → Y) (b : B) :=
  {y : Y // ∃ x, base x = b ∧ ask x = y}

theorem exactCode (base : X → B) (ask : X → Y) [Nonempty Y]
    [∀ b, Fintype (Fibre base ask b)] (M : Type) [Fintype M] :
    (∃ (write : X → M) (read : B → M → Y), ∀ x, read (base x) (write x) = ask x) ↔
    ∀ b, Fintype.card (Fibre base ask b) ≤ Fintype.card M := by
  classical
  constructor
  · rintro ⟨write, read, ok⟩ b
    have src (y : Fibre base ask b) : ∃ x, base x = b ∧ ask x = y.val := y.property
    choose repr good using src
    have recover (y : Fibre base ask b) : read b (write (repr y)) = y.val := by
      exact (congrArg (fun b' => read b' (write (repr y))) (good y).1.symm).trans
        ((ok _).trans (good y).2)
    apply Fintype.card_le_of_injective (fun y => write (repr y))
    intro u v e
    apply Subtype.ext
    exact (recover u).symm.trans ((congrArg (read b) e).trans (recover v))
  · intro h
    let enc (b : B) := Classical.choice (Function.Embedding.nonempty_of_card_le (h b))
    let dec (b : B) (m : M) : Y :=
      if h' : ∃ y, enc b y = m then (Classical.choose h').val else Classical.arbitrary Y
    have inv (b) (y : Fibre base ask b) : dec b (enc b y) = y.val := by
      have hit : ∃ z, enc b z = enc b y := ⟨y, rfl⟩
      unfold dec
      rw [dif_pos hit, (enc b).injective (Classical.choose_spec hit)]
    exact ⟨fun x => enc (base x) ⟨ask x, x, rfl, rfl⟩, dec,
      fun x => inv (base x) ⟨ask x, x, rfl, rfl⟩⟩

-- An input is one pure summand. Its difference can be placed at any base in two terms.
theorem twoTerms [AddCommGroup B] [AddCommGroup Y]
    (base : X → B) (diff : X → Y) (hit : Function.Surjective diff)
    (reset : ∀ b, ∃ x, base x = b ∧ diff x = 0) :
    ∀ b y, ∃ x z, base x + base z = b ∧ diff x + diff z = y := by
  intro b y
  obtain ⟨x,hx⟩ := hit y
  obtain ⟨z,hb,hz⟩ := reset (b - base x)
  exact ⟨x,z,by rw [hb,add_comm,sub_add_cancel], by rw [hz,add_zero,hx]⟩

-- A decoding question descends to the recorded image iff it is constant on fibres.
theorem safe [Nonempty Y] (base : X → B) (ask : X → Y) :
    (∃ read : B → Y, ∀ x, read (base x) = ask x) ↔
    ∀ x z, base x = base z → ask x = ask z := by
  classical
  constructor
  · rintro ⟨read,h⟩ x z e
    rw [← h x, ← h z, e]
  · intro h
    refine ⟨fun b => if t : ∃ x, base x = b then ask (Classical.choose t)
      else Classical.arbitrary Y, ?_⟩
    intro x
    have ex : ∃ z, base z = base x := ⟨x,rfl⟩
    simp only [dif_pos ex]
    exact h _ _ (Classical.choose_spec ex)

#print axioms exactCode
#print axioms twoTerms
#print axioms safe

-- Coordinates (1,e1,e2,e3,e4,tail). Direct calculation works over any commutative ring.
section Sparse
variable {R J : Type} [CommRing R]
abbrev Vec (R J : Type) := R × R × R × R × R × (J → R)

def mul (x y : Vec R J) : Vec R J :=
  let (a,b,c,d,e,f) := x
  let (g,h,i,j,k,l) := y
  (a*g+b*i, a*h+b*g+b*j, a*i+c*g+b*k, a*j+d*g+c*j, a*k+e*g+c*k,
    fun t => a*l t + f t*g + b*l t + c*l t)

theorem doubleSwap (v : Vec R J) :
    ∃ x y z w : Vec R J, mul x y + mul z w = v ∧ mul y x + mul w z = 0 := by
  obtain ⟨a,b,c,d,e,f⟩ := v
  refine ⟨(0,1,0,0,0,0),(0,0,a,b,c,0),(0,0,1,0,0,0),(0,0,0,d,e,f), ?_⟩
  constructor <;> ext <;> simp [mul]

theorem minor (x y : Vec R J) :
    let v := mul x y - mul y x
    v.2.1 * v.2.2.2.2.1 - v.2.2.1 * v.2.2.2.1 =
      v.1 * (x.2.2.2.1 * y.2.2.2.2.1 - x.2.2.2.2.1 * y.2.2.2.1) := by
  simp [mul]
  ring

theorem missed [Nontrivial R] (x y : Vec R J) :
    mul x y - mul y x ≠ (0,1,0,0,1,0) := by
  intro h
  have m := minor x y
  dsimp only at m
  rw [h] at m
  simp at m

#print axioms doubleSwap
#print axioms minor
#print axioms missed

def assoc (x y z : Vec R J) := mul (mul x y) z - mul x (mul y z)

theorem doubleAssoc (v : Vec R J) :
    ∃ x y z u w t : Vec R J, assoc x y z + assoc u w t = v := by
  obtain ⟨a,b,c,d,e,f⟩ := v
  refine ⟨(0,-b,-c,-d,-e,-f),(0,1,0,0,0,0),(0,0,1,0,0,0),
    (0,a,0,0,0,0),(0,0,0,1,0,0),(0,0,1,0,0,0), ?_⟩
  ext <;> simp [assoc,mul]

theorem cancellation (x y : Vec R J) :
    mul (0,0,0,1,0,0) x = mul (0,0,0,1,0,0) y ↔ x.1 = y.1 := by
  simp [mul]

#print axioms doubleAssoc
#print axioms cancellation
end Sparse

-- X is one baseline class. An ambiguity changes some endpoint in each colour.
theorem colourPlan {I C : Type} [Fintype I] [Fintype C] [DecidableEq C]
    (paint : I → C) (probe : X → I → Y) (k : ℕ)
    (size : Fintype.card I < Fintype.card C * (k+1))
    (cover : ∀ x z, x ≠ z → ∀ c, ∃ i, paint i = c ∧ probe x i ≠ probe z i) :
    ∃ s : Finset I, s.card ≤ k ∧
      ∀ x z, (∀ i ∈ s, probe x i = probe z i) → x = z := by
  have small : ∃ c, (Finset.univ.filter (fun i => paint i = c)).card < k+1 := by
    by_contra! notSmall
    have e := Finset.sum_card_fiberwise_eq_card_filter Finset.univ Finset.univ paint
    simp only [Finset.mem_univ, Finset.filter_true, Finset.card_univ] at e
    have le := Finset.sum_le_sum (s := Finset.univ) (fun c _ => notSmall c)
    rw [e] at le
    exact (Nat.not_le_of_gt size) (by simpa using le)
  obtain ⟨c,h⟩ := small
  refine ⟨Finset.univ.filter (fun i => paint i = c), Nat.le_of_lt_succ h, ?_⟩
  intro x z agree
  by_contra ne
  obtain ⟨i,hi,diff⟩ := cover x z ne c
  exact diff (agree i (by simp [hi]))

-- A transcript distinguishing the reference from disjoint alternatives
-- must contain a separate probe for each alternative.
theorem disjointBound {I C : Type} [Fintype C] (s : Finset I)
    (reference : I → Y) (alternate : C → I → Y)
    (sep : ∀ c, ∃ i ∈ s, reference i ≠ alternate c i)
    (disj : ∀ c d i, reference i ≠ alternate c i → reference i ≠ alternate d i → c = d) :
    Fintype.card C ≤ s.card := by
  choose pick mem hit using sep
  have inj : Function.Injective (fun c => (⟨pick c,mem c⟩ : s)) := by
    intro c d eq
    have e : pick c = pick d := congrArg Subtype.val eq
    exact disj c d (pick c) (hit c) (by rw [e]; exact hit d)
  simpa using Fintype.card_le_of_injective _ inj

#print axioms colourPlan
#print axioms disjointBound

-- Best residual depth among all interventions with at most s changed ancestors.
def visible (b d s : ℕ) := min b (d-s)

theorem depthSeparation (b maxDepth w : ℕ) (pos : 0 < b) :
    (∀ i j : ℕ, i ≤ maxDepth → j ≤ maxDepth →
      (∀ s ≤ w, visible b i s = visible b j s) → i = j) ↔
    maxDepth - b ≤ w := by
  constructor
  · intro h
    by_contra bad
    have eq := h (maxDepth-1) maxDepth (by omega) le_rfl (by
      intro s hs
      unfold visible
      omega)
    omega
  · intro hw i j hi hj eq
    rcases lt_trichotomy i j with a | a | a
    · have e := eq (i+1-b) (by omega)
      unfold visible at e
      omega
    · exact a
    · have e := eq (j+1-b) (by omega)
      unfold visible at e
      omega

#print axioms depthSeparation
end ATG.IdentityMemory
