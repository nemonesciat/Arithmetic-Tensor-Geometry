import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring

namespace ATG.BranchMemory

-- The obstruction needs only a finite monoid, not a field.
theorem bothCancel {M : Type} [Monoid M] [Finite M] (u : M)
    (pair : Function.Injective (fun x : M => (u*x,x*u))) :
    Function.Injective (fun x : M => u*x) ∧ Function.Injective (fun x : M => x*u) := by
  let C := {x : M // u*x=x*u}
  letI : Finite C := Finite.of_injective (fun a : C => a.val) Subtype.val_injective
  let f : C → C := fun x => ⟨u*x.val, by rw [mul_assoc, x.property]⟩
  have inj : Function.Injective f := by
    intro x y h
    have e : u*x.val = u*y.val := congrArg Subtype.val h
    apply Subtype.ext
    apply pair
    exact Prod.ext e (x.property.symm.trans (e.trans y.property))
  obtain ⟨v,hv⟩ := Finite.surjective_of_injective inj (⟨1,by simp⟩ : C)
  have r : u*v.val = 1 := congrArg Subtype.val hv
  have l : v.val*u = 1 := v.property.symm.trans r
  constructor
  · intro a b e
    have eq : v.val*(u*a) = v.val*(u*b) := congrArg (v.val * ·) e
    simpa [← mul_assoc, l] using eq
  · intro a b e
    have eq : (a*u)*v.val = (b*u)*v.val := congrArg (· * v.val) e
    simpa [mul_assoc,r] using eq

-- If the pair is onto, any x can be split between the two kernels.
theorem split {A : Type} [Ring A] (u : A)
    (surj : Function.Surjective (fun x : A => (u*x,x*u))) :
    ∀ x : A, u*x*u=0 := by
  intro x
  obtain ⟨y,hy⟩ := surj (u*x,0)
  have l : u*y = u*x := congrArg Prod.fst hy
  have r : y*u = 0 := congrArg Prod.snd hy
  rw [← l, mul_assoc,r,mul_zero]

-- This weaker hypothesis is what the boundary proof uses.
theorem blind {A : Type} [Ring A] (u : A)
    (decomp : ∀ x : A, ∃ a b, x=a+b ∧ u*a=0 ∧ b*u=0) :
    ∀ x : A, u*x*u=0 ∧ u*(u*x)=0 ∧ x*u*u=0 := by
  have z (x : A) : u*x*u=0 := by
    obtain ⟨a,b,rfl,l,r⟩ := decomp x
    rw [mul_add,l,zero_add,mul_assoc,r,mul_zero]
  have sq : u*u=0 := by simpa using z 1
  intro x
  exact ⟨z x, by rw [← mul_assoc,sq,zero_mul], by rw [mul_assoc,sq,mul_zero]⟩

variable {R : Type} [CommRing R]
def op (x y : R × R × R) : R × R × R :=
  (x.1*y.1 + x.2.1*y.2.1 + x.2.2*y.2.1,
   x.1*y.2.1 + x.2.1*y.1, x.1*y.2.2+x.2.2*y.1)

theorem read (a b h : R) :
    op (0,1,0) (a,b,h) = (b,a,0) ∧ op (a,b,h) (0,1,0) = (b+h,a,0) := by
  simp [op]

theorem nonassoc [Nontrivial R] :
    op (op (0,1,0) (0,1,0)) ((0,0,1) : R × R × R) ≠
    op (0,1,0) (op (0,1,0) (0,0,1)) := by
  simp [op]

theorem replay (a b c d p q s h : R) :
    a+p*b+p*q*c+s*((1-h)+h*(p*q))*d =
    (1-h)*(a+p*(b+q*c)+s*d)+h*(a+p*(b+q*(c+s*d))) := by ring

#print axioms bothCancel
#print axioms split
#print axioms blind
#print axioms read
#print axioms nonassoc
#print axioms replay

-- X is the left kernel, Y the image of the right observation on it.
theorem exchange {X Y : Type} [AddCommGroup X] [AddCommGroup Y]
    [Fintype X] [Fintype Y] (f : X →+ Y) (onto : Function.Surjective f)
    [Fintype {x : X // f x = 0}] :
    Fintype.card X = Fintype.card Y * Fintype.card {x : X // f x = 0} := by
  choose s hs using onto
  let e : X ≃ Y × {x : X // f x = 0} :=
    { toFun := fun x => (f x, ⟨x - s (f x), by rw [map_sub,hs,sub_self]⟩)
      invFun := fun p => p.2.val + s p.1
      left_inv := fun x => sub_add_cancel x (s (f x))
      right_inv := by
        rintro ⟨y,⟨x,hx⟩⟩
        apply Prod.ext
        · simp [hx,hs]
        · apply Subtype.ext
          simp [hx,hs] }
  rw [← Fintype.card_prod]
  exact Fintype.card_congr e

#print axioms exchange

theorem joint :
    Function.Injective (fun x : R × R × R => (op (0,1,0) x,op x (0,1,0))) := by
  rintro ⟨a,b,h⟩ ⟨c,d,j⟩ e
  have l : (b,a,(0:R)) = (d,c,0) := (read a b h).1.symm.trans
    ((congrArg Prod.fst e).trans (read c d j).1)
  have r : (b+h,a,(0:R)) = (d+j,c,0) := (read a b h).2.symm.trans
    ((congrArg Prod.snd e).trans (read c d j).2)
  have bd : b = d := congrArg Prod.fst l
  have ac : a = c := congrArg (fun t => t.2.1) l
  have hj : b + h = d + j := congrArg Prod.fst r
  rw [bd] at hj
  rw [bd,ac,add_left_cancel hj]

#print axioms joint
end ATG.BranchMemory
