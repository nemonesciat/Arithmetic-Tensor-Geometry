import ATG.LemmaPlanning
import Mathlib.Data.ZMod.Basic
namespace ATG.LemmaPlanning.Generated
variable {R : Type} [CommRing R]
theorem lemmaLL (x y : R) : run [true, true] (x,y) = (1*x + 2*y, 0*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLLLL (x y : R) : run [true, true, true, true] (x,y) = (1*x + 4*y, 0*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLLLR (x y : R) : run [true, true, true, false] (x,y) = (1*x + 3*y, 1*x + 4*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLLR (x y : R) : run [true, true, false] (x,y) = (1*x + 2*y, 1*x + 3*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLLRL (x y : R) : run [true, true, false, true] (x,y) = (2*x + 5*y, 1*x + 3*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLLRLRR (x y : R) : run [true, true, false, true, false, false] (x,y) = (2*x + 5*y, 5*x + 13*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLLRR (x y : R) : run [true, true, false, false] (x,y) = (1*x + 2*y, 2*x + 5*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLLRRR (x y : R) : run [true, true, false, false, false] (x,y) = (1*x + 2*y, 3*x + 7*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLR (x y : R) : run [true, false] (x,y) = (1*x + 1*y, 1*x + 2*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLRLLR (x y : R) : run [true, false, true, true, false] (x,y) = (3*x + 5*y, 4*x + 7*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLRR (x y : R) : run [true, false, false] (x,y) = (1*x + 1*y, 2*x + 3*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaLRRLR (x y : R) : run [true, false, false, true, false] (x,y) = (3*x + 4*y, 5*x + 7*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRL (x y : R) : run [false, true] (x,y) = (2*x + 1*y, 1*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRLL (x y : R) : run [false, true, true] (x,y) = (3*x + 2*y, 1*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRLRL (x y : R) : run [false, true, false, true] (x,y) = (5*x + 3*y, 3*x + 2*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRLRRR (x y : R) : run [false, true, false, false, false] (x,y) = (2*x + 1*y, 7*x + 4*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRLRRRL (x y : R) : run [false, true, false, false, false, true] (x,y) = (9*x + 5*y, 7*x + 4*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRR (x y : R) : run [false, false] (x,y) = (1*x + 0*y, 2*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRRL (x y : R) : run [false, false, true] (x,y) = (3*x + 1*y, 2*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRRR (x y : R) : run [false, false, false] (x,y) = (1*x + 0*y, 3*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRRRL (x y : R) : run [false, false, false, true] (x,y) = (4*x + 1*y, 3*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRRRLR (x y : R) : run [false, false, false, true, false] (x,y) = (4*x + 1*y, 7*x + 2*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem lemmaRRRR (x y : R) : run [false, false, false, false] (x,y) = (1*x + 0*y, 4*x + 1*y) := by
  apply Prod.ext <;> simp [run, step] <;> ring
theorem reuse54 : run [false, false, true] ((4 : ZMod 11), 10) = (0, 7) := by
  rw [lemmaRRL]
  decide
theorem reuse70 : run [false, false, true] ((6 : ZMod 11), 4) = (0, 5) := by
  rw [lemmaRRL]
  decide
end ATG.LemmaPlanning.Generated
