import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Module.Basic
import Mathlib.Algebra.Module.NatInt
import Mathlib.Data.Finset.Card

namespace ATG.PrimeLoss
variable {X Y O B : Type}

abbrev Fiber (f : X → Y) (y : Y) := { x // f x = y }

/-- A reversible implementation cannot erase distinctions between preimages. -/
theorem liftEmbedding (f : X → X) (π : Y → X) (F : Y → Y)
    (onto : Function.Surjective π) (rev : Function.Injective F)
    (comm : ∀ y, π (F y) = f (π y)) (x : X) :
    Nonempty (Fiber f x ↪ Fiber π x) := by
  choose s hs using onto
  refine ⟨⟨fun z => ⟨F (s z.val), by rw [comm, hs, z.property]⟩, ?_⟩⟩
  intro a b h
  have e : s a.val = s b.val := rev (congrArg Subtype.val h)
  exact Subtype.ext (by simpa only [hs] using congrArg π e)

/-- A transcript on the hidden fiber can recover every joint observation
exactly iff the joint source fiber embeds in the message alphabet. -/
theorem reportIff [Nonempty Y] (f : X → X) (π : Y → X) (F : Y → Y)
    (onto : Function.Surjective π) (rev : Function.Bijective F)
    (comm : ∀ y, π (F y) = f (π y)) (x : X)
    (g : X → O) (sep : Function.Injective g) [Nonempty O] :
    (∃ send : Fiber π x → B, ∃ read : B → O,
      ∀ y : Fiber π x, read (send y) = g (π (Function.invFun F y.val))) ↔
    Nonempty (Fiber f x ↪ B) := by
  classical
  let back : Fiber π x → Fiber f x := fun y =>
    ⟨π (Function.invFun F y.val), by
      rw [← comm, Function.rightInverse_invFun rev.2, y.property]⟩
  have sur : Function.Surjective back := by
    intro z
    obtain ⟨y,hy⟩ := onto z.val
    refine ⟨⟨F y, by rw [comm, hy, z.property]⟩, Subtype.ext ?_⟩
    change π (Function.invFun F (F y)) = z.val
    rw [Function.leftInverse_invFun rev.1, hy]
  constructor
  · rintro ⟨send, read, ok⟩
    choose s hs using sur
    refine ⟨⟨fun a => send (s a), ?_⟩⟩
    intro a b h
    have e : g (back (s a)).val = g (back (s b)).val :=
      (ok (s a)).symm.trans ((congrArg read h).trans (ok (s b)))
    rw [hs,hs] at e
    exact Subtype.ext (sep e)
  · rintro ⟨e⟩
    refine ⟨fun y => e (back y), Function.extend e (fun z => g z.val)
      (fun _ => Classical.arbitrary O), ?_⟩
    intro y
    exact e.injective.extend_apply _ _ _

theorem bezoutPair {G : Type} [AddCommGroup G] (a b u v : ℤ)
    (h : u*a + v*b = 1) :
    Function.Injective (fun z : G => (a • z, b • z)) := by
  have recover (z : G) : u • (a • z) + v • (b • z) = z := by
    rw [← mul_smul, ← mul_smul, ← add_smul, h, one_smul]
  intro x y e
  rw [← recover x, ← recover y, show a • x = a • y from congrArg Prod.fst e,
      show b • x = b • y from congrArg Prod.snd e]

/-- Two readings suffice for the containment comparison of finite kernels. -/
theorem meetTest {T : Type} [DecidableEq T] (a b : Finset T) :
    (a ∩ b).card = a.card ↔ a ⊆ b := by
  constructor
  · intro h
    have e := Finset.eq_of_subset_of_card_le
      (Finset.inter_subset_left : a ∩ b ⊆ a) h.ge
    exact e ▸ (Finset.inter_subset_right : a ∩ b ⊆ b)
  · intro h
    rw [Finset.inter_eq_left.mpr h]

/-- A complete family of singleton supports makes the pure probes
recognizable from pairwise overlap alone. -/
theorem pureProbe {I P : Type} (S : I → P → Prop)
    (cover : ∀ p, ∃ i, ∀ q, S i q ↔ q = p) (x : I) :
    ((∃ p, S x p) ∧ ∀ i j, (∃ p, S x p ∧ S i p) →
      (∃ q, S x q ∧ S j q) → ∃ r, S i r ∧ S j r) ↔
    ∃ p, ∀ q, S x q ↔ q = p := by
  constructor
  · rintro ⟨⟨p,hp⟩,h⟩
    refine ⟨p, fun q => ⟨fun hq => ?_, fun e => e.symm ▸ hp⟩⟩
    obtain ⟨i,hi⟩ := cover p
    obtain ⟨j,hj⟩ := cover q
    obtain ⟨r,ri,rj⟩ := h i j ⟨p,hp,(hi p).mpr rfl⟩ ⟨q,hq,(hj q).mpr rfl⟩
    exact ((hj r).mp rj).symm.trans ((hi r).mp ri)
  · rintro ⟨p,h⟩
    refine ⟨⟨p,(h p).mpr rfl⟩, ?_⟩
    rintro i j ⟨q,hq,hi⟩ ⟨r,hr,hj⟩
    exact ⟨p, (h q).mp hq ▸ hi, (h r).mp hr ▸ hj⟩

#print axioms pureProbe
#print axioms meetTest
#print axioms liftEmbedding
#print axioms reportIff
#print axioms bezoutPair
end ATG.PrimeLoss
