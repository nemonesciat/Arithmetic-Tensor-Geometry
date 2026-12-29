import ATG.RelationDiscovery
namespace ATG.RelationDiscovery.Generated
variable {R : Type} [Ring R]
def op2_0 (A B : R) := (bracket A B)
theorem vanishes2_0 (A B : R) : op2_0 (1 : R) B = 0 ∧ op2_0 A (1 : R) = 0 := by
  simp [op2_0, bracket]
def op3_0 (A B C : R) := (bracket (bracket A B) C)
theorem vanishes3_0 (A B C : R) : op3_0 (1 : R) B C = 0 ∧ op3_0 A (1 : R) C = 0 ∧ op3_0 A B (1 : R) = 0 := by
  simp [op3_0, bracket]
def op3_1 (A B C : R) := (bracket (bracket A C) B)
theorem vanishes3_1 (A B C : R) : op3_1 (1 : R) B C = 0 ∧ op3_1 A (1 : R) C = 0 ∧ op3_1 A B (1 : R) = 0 := by
  simp [op3_1, bracket]
theorem discovered (A B C : R) : (bracket (bracket A B) C) + -(bracket (bracket A C) B) + (bracket (bracket B C) A) = 0 := by
  unfold bracket
  noncomm_ring
#print axioms discovered
def op4_0 (A B C D : R) := (bracket (bracket (bracket A B) C) D)
theorem vanishes4_0 (A B C D : R) : op4_0 (1 : R) B C D = 0 ∧ op4_0 A (1 : R) C D = 0 ∧ op4_0 A B (1 : R) D = 0 ∧ op4_0 A B C (1 : R) = 0 := by
  simp [op4_0, bracket]
def op4_1 (A B C D : R) := (bracket (bracket (bracket A B) D) C)
theorem vanishes4_1 (A B C D : R) : op4_1 (1 : R) B C D = 0 ∧ op4_1 A (1 : R) C D = 0 ∧ op4_1 A B (1 : R) D = 0 ∧ op4_1 A B C (1 : R) = 0 := by
  simp [op4_1, bracket]
def op4_2 (A B C D : R) := (bracket (bracket (bracket A C) B) D)
theorem vanishes4_2 (A B C D : R) : op4_2 (1 : R) B C D = 0 ∧ op4_2 A (1 : R) C D = 0 ∧ op4_2 A B (1 : R) D = 0 ∧ op4_2 A B C (1 : R) = 0 := by
  simp [op4_2, bracket]
def op4_3 (A B C D : R) := (bracket (bracket (bracket A C) D) B)
theorem vanishes4_3 (A B C D : R) : op4_3 (1 : R) B C D = 0 ∧ op4_3 A (1 : R) C D = 0 ∧ op4_3 A B (1 : R) D = 0 ∧ op4_3 A B C (1 : R) = 0 := by
  simp [op4_3, bracket]
def op4_4 (A B C D : R) := (bracket (bracket (bracket A D) B) C)
theorem vanishes4_4 (A B C D : R) : op4_4 (1 : R) B C D = 0 ∧ op4_4 A (1 : R) C D = 0 ∧ op4_4 A B (1 : R) D = 0 ∧ op4_4 A B C (1 : R) = 0 := by
  simp [op4_4, bracket]
def op4_5 (A B C D : R) := (bracket (bracket (bracket A D) C) B)
theorem vanishes4_5 (A B C D : R) : op4_5 (1 : R) B C D = 0 ∧ op4_5 A (1 : R) C D = 0 ∧ op4_5 A B (1 : R) D = 0 ∧ op4_5 A B C (1 : R) = 0 := by
  simp [op4_5, bracket]
def op4_6 (A B C D : R) := ((bracket A B) * (bracket C D))
theorem vanishes4_6 (A B C D : R) : op4_6 (1 : R) B C D = 0 ∧ op4_6 A (1 : R) C D = 0 ∧ op4_6 A B (1 : R) D = 0 ∧ op4_6 A B C (1 : R) = 0 := by
  simp [op4_6, bracket]
def op4_7 (A B C D : R) := ((bracket A C) * (bracket B D))
theorem vanishes4_7 (A B C D : R) : op4_7 (1 : R) B C D = 0 ∧ op4_7 A (1 : R) C D = 0 ∧ op4_7 A B (1 : R) D = 0 ∧ op4_7 A B C (1 : R) = 0 := by
  simp [op4_7, bracket]
def op4_8 (A B C D : R) := ((bracket A D) * (bracket B C))
theorem vanishes4_8 (A B C D : R) : op4_8 (1 : R) B C D = 0 ∧ op4_8 A (1 : R) C D = 0 ∧ op4_8 A B (1 : R) D = 0 ∧ op4_8 A B C (1 : R) = 0 := by
  simp [op4_8, bracket]
def op5_0 (A B C D E : R) := (bracket (bracket (bracket (bracket A B) C) D) E)
theorem vanishes5_0 (A B C D E : R) : op5_0 (1 : R) B C D E = 0 ∧ op5_0 A (1 : R) C D E = 0 ∧ op5_0 A B (1 : R) D E = 0 ∧ op5_0 A B C (1 : R) E = 0 ∧ op5_0 A B C D (1 : R) = 0 := by
  simp [op5_0, bracket]
def op5_1 (A B C D E : R) := (bracket (bracket (bracket (bracket A B) C) E) D)
theorem vanishes5_1 (A B C D E : R) : op5_1 (1 : R) B C D E = 0 ∧ op5_1 A (1 : R) C D E = 0 ∧ op5_1 A B (1 : R) D E = 0 ∧ op5_1 A B C (1 : R) E = 0 ∧ op5_1 A B C D (1 : R) = 0 := by
  simp [op5_1, bracket]
def op5_2 (A B C D E : R) := (bracket (bracket (bracket (bracket A B) D) C) E)
theorem vanishes5_2 (A B C D E : R) : op5_2 (1 : R) B C D E = 0 ∧ op5_2 A (1 : R) C D E = 0 ∧ op5_2 A B (1 : R) D E = 0 ∧ op5_2 A B C (1 : R) E = 0 ∧ op5_2 A B C D (1 : R) = 0 := by
  simp [op5_2, bracket]
def op5_3 (A B C D E : R) := (bracket (bracket (bracket (bracket A B) D) E) C)
theorem vanishes5_3 (A B C D E : R) : op5_3 (1 : R) B C D E = 0 ∧ op5_3 A (1 : R) C D E = 0 ∧ op5_3 A B (1 : R) D E = 0 ∧ op5_3 A B C (1 : R) E = 0 ∧ op5_3 A B C D (1 : R) = 0 := by
  simp [op5_3, bracket]
def op5_4 (A B C D E : R) := (bracket (bracket (bracket (bracket A B) E) C) D)
theorem vanishes5_4 (A B C D E : R) : op5_4 (1 : R) B C D E = 0 ∧ op5_4 A (1 : R) C D E = 0 ∧ op5_4 A B (1 : R) D E = 0 ∧ op5_4 A B C (1 : R) E = 0 ∧ op5_4 A B C D (1 : R) = 0 := by
  simp [op5_4, bracket]
def op5_5 (A B C D E : R) := (bracket (bracket (bracket (bracket A B) E) D) C)
theorem vanishes5_5 (A B C D E : R) : op5_5 (1 : R) B C D E = 0 ∧ op5_5 A (1 : R) C D E = 0 ∧ op5_5 A B (1 : R) D E = 0 ∧ op5_5 A B C (1 : R) E = 0 ∧ op5_5 A B C D (1 : R) = 0 := by
  simp [op5_5, bracket]
def op5_6 (A B C D E : R) := (bracket (bracket (bracket (bracket A C) B) D) E)
theorem vanishes5_6 (A B C D E : R) : op5_6 (1 : R) B C D E = 0 ∧ op5_6 A (1 : R) C D E = 0 ∧ op5_6 A B (1 : R) D E = 0 ∧ op5_6 A B C (1 : R) E = 0 ∧ op5_6 A B C D (1 : R) = 0 := by
  simp [op5_6, bracket]
def op5_7 (A B C D E : R) := (bracket (bracket (bracket (bracket A C) B) E) D)
theorem vanishes5_7 (A B C D E : R) : op5_7 (1 : R) B C D E = 0 ∧ op5_7 A (1 : R) C D E = 0 ∧ op5_7 A B (1 : R) D E = 0 ∧ op5_7 A B C (1 : R) E = 0 ∧ op5_7 A B C D (1 : R) = 0 := by
  simp [op5_7, bracket]
def op5_8 (A B C D E : R) := (bracket (bracket (bracket (bracket A C) D) B) E)
theorem vanishes5_8 (A B C D E : R) : op5_8 (1 : R) B C D E = 0 ∧ op5_8 A (1 : R) C D E = 0 ∧ op5_8 A B (1 : R) D E = 0 ∧ op5_8 A B C (1 : R) E = 0 ∧ op5_8 A B C D (1 : R) = 0 := by
  simp [op5_8, bracket]
def op5_9 (A B C D E : R) := (bracket (bracket (bracket (bracket A C) D) E) B)
theorem vanishes5_9 (A B C D E : R) : op5_9 (1 : R) B C D E = 0 ∧ op5_9 A (1 : R) C D E = 0 ∧ op5_9 A B (1 : R) D E = 0 ∧ op5_9 A B C (1 : R) E = 0 ∧ op5_9 A B C D (1 : R) = 0 := by
  simp [op5_9, bracket]
def op5_10 (A B C D E : R) := (bracket (bracket (bracket (bracket A C) E) B) D)
theorem vanishes5_10 (A B C D E : R) : op5_10 (1 : R) B C D E = 0 ∧ op5_10 A (1 : R) C D E = 0 ∧ op5_10 A B (1 : R) D E = 0 ∧ op5_10 A B C (1 : R) E = 0 ∧ op5_10 A B C D (1 : R) = 0 := by
  simp [op5_10, bracket]
def op5_11 (A B C D E : R) := (bracket (bracket (bracket (bracket A C) E) D) B)
theorem vanishes5_11 (A B C D E : R) : op5_11 (1 : R) B C D E = 0 ∧ op5_11 A (1 : R) C D E = 0 ∧ op5_11 A B (1 : R) D E = 0 ∧ op5_11 A B C (1 : R) E = 0 ∧ op5_11 A B C D (1 : R) = 0 := by
  simp [op5_11, bracket]
def op5_12 (A B C D E : R) := (bracket (bracket (bracket (bracket A D) B) C) E)
theorem vanishes5_12 (A B C D E : R) : op5_12 (1 : R) B C D E = 0 ∧ op5_12 A (1 : R) C D E = 0 ∧ op5_12 A B (1 : R) D E = 0 ∧ op5_12 A B C (1 : R) E = 0 ∧ op5_12 A B C D (1 : R) = 0 := by
  simp [op5_12, bracket]
def op5_13 (A B C D E : R) := (bracket (bracket (bracket (bracket A D) B) E) C)
theorem vanishes5_13 (A B C D E : R) : op5_13 (1 : R) B C D E = 0 ∧ op5_13 A (1 : R) C D E = 0 ∧ op5_13 A B (1 : R) D E = 0 ∧ op5_13 A B C (1 : R) E = 0 ∧ op5_13 A B C D (1 : R) = 0 := by
  simp [op5_13, bracket]
def op5_14 (A B C D E : R) := (bracket (bracket (bracket (bracket A D) C) B) E)
theorem vanishes5_14 (A B C D E : R) : op5_14 (1 : R) B C D E = 0 ∧ op5_14 A (1 : R) C D E = 0 ∧ op5_14 A B (1 : R) D E = 0 ∧ op5_14 A B C (1 : R) E = 0 ∧ op5_14 A B C D (1 : R) = 0 := by
  simp [op5_14, bracket]
def op5_15 (A B C D E : R) := (bracket (bracket (bracket (bracket A D) C) E) B)
theorem vanishes5_15 (A B C D E : R) : op5_15 (1 : R) B C D E = 0 ∧ op5_15 A (1 : R) C D E = 0 ∧ op5_15 A B (1 : R) D E = 0 ∧ op5_15 A B C (1 : R) E = 0 ∧ op5_15 A B C D (1 : R) = 0 := by
  simp [op5_15, bracket]
def op5_16 (A B C D E : R) := (bracket (bracket (bracket (bracket A D) E) B) C)
theorem vanishes5_16 (A B C D E : R) : op5_16 (1 : R) B C D E = 0 ∧ op5_16 A (1 : R) C D E = 0 ∧ op5_16 A B (1 : R) D E = 0 ∧ op5_16 A B C (1 : R) E = 0 ∧ op5_16 A B C D (1 : R) = 0 := by
  simp [op5_16, bracket]
def op5_17 (A B C D E : R) := (bracket (bracket (bracket (bracket A D) E) C) B)
theorem vanishes5_17 (A B C D E : R) : op5_17 (1 : R) B C D E = 0 ∧ op5_17 A (1 : R) C D E = 0 ∧ op5_17 A B (1 : R) D E = 0 ∧ op5_17 A B C (1 : R) E = 0 ∧ op5_17 A B C D (1 : R) = 0 := by
  simp [op5_17, bracket]
def op5_18 (A B C D E : R) := (bracket (bracket (bracket (bracket A E) B) C) D)
theorem vanishes5_18 (A B C D E : R) : op5_18 (1 : R) B C D E = 0 ∧ op5_18 A (1 : R) C D E = 0 ∧ op5_18 A B (1 : R) D E = 0 ∧ op5_18 A B C (1 : R) E = 0 ∧ op5_18 A B C D (1 : R) = 0 := by
  simp [op5_18, bracket]
def op5_19 (A B C D E : R) := (bracket (bracket (bracket (bracket A E) B) D) C)
theorem vanishes5_19 (A B C D E : R) : op5_19 (1 : R) B C D E = 0 ∧ op5_19 A (1 : R) C D E = 0 ∧ op5_19 A B (1 : R) D E = 0 ∧ op5_19 A B C (1 : R) E = 0 ∧ op5_19 A B C D (1 : R) = 0 := by
  simp [op5_19, bracket]
def op5_20 (A B C D E : R) := (bracket (bracket (bracket (bracket A E) C) B) D)
theorem vanishes5_20 (A B C D E : R) : op5_20 (1 : R) B C D E = 0 ∧ op5_20 A (1 : R) C D E = 0 ∧ op5_20 A B (1 : R) D E = 0 ∧ op5_20 A B C (1 : R) E = 0 ∧ op5_20 A B C D (1 : R) = 0 := by
  simp [op5_20, bracket]
def op5_21 (A B C D E : R) := (bracket (bracket (bracket (bracket A E) C) D) B)
theorem vanishes5_21 (A B C D E : R) : op5_21 (1 : R) B C D E = 0 ∧ op5_21 A (1 : R) C D E = 0 ∧ op5_21 A B (1 : R) D E = 0 ∧ op5_21 A B C (1 : R) E = 0 ∧ op5_21 A B C D (1 : R) = 0 := by
  simp [op5_21, bracket]
def op5_22 (A B C D E : R) := (bracket (bracket (bracket (bracket A E) D) B) C)
theorem vanishes5_22 (A B C D E : R) : op5_22 (1 : R) B C D E = 0 ∧ op5_22 A (1 : R) C D E = 0 ∧ op5_22 A B (1 : R) D E = 0 ∧ op5_22 A B C (1 : R) E = 0 ∧ op5_22 A B C D (1 : R) = 0 := by
  simp [op5_22, bracket]
def op5_23 (A B C D E : R) := (bracket (bracket (bracket (bracket A E) D) C) B)
theorem vanishes5_23 (A B C D E : R) : op5_23 (1 : R) B C D E = 0 ∧ op5_23 A (1 : R) C D E = 0 ∧ op5_23 A B (1 : R) D E = 0 ∧ op5_23 A B C (1 : R) E = 0 ∧ op5_23 A B C D (1 : R) = 0 := by
  simp [op5_23, bracket]
def op5_24 (A B C D E : R) := ((bracket A B) * (bracket (bracket C D) E))
theorem vanishes5_24 (A B C D E : R) : op5_24 (1 : R) B C D E = 0 ∧ op5_24 A (1 : R) C D E = 0 ∧ op5_24 A B (1 : R) D E = 0 ∧ op5_24 A B C (1 : R) E = 0 ∧ op5_24 A B C D (1 : R) = 0 := by
  simp [op5_24, bracket]
def op5_25 (A B C D E : R) := ((bracket (bracket A B) C) * (bracket D E))
theorem vanishes5_25 (A B C D E : R) : op5_25 (1 : R) B C D E = 0 ∧ op5_25 A (1 : R) C D E = 0 ∧ op5_25 A B (1 : R) D E = 0 ∧ op5_25 A B C (1 : R) E = 0 ∧ op5_25 A B C D (1 : R) = 0 := by
  simp [op5_25, bracket]
def op5_26 (A B C D E : R) := ((bracket A B) * (bracket (bracket C E) D))
theorem vanishes5_26 (A B C D E : R) : op5_26 (1 : R) B C D E = 0 ∧ op5_26 A (1 : R) C D E = 0 ∧ op5_26 A B (1 : R) D E = 0 ∧ op5_26 A B C (1 : R) E = 0 ∧ op5_26 A B C D (1 : R) = 0 := by
  simp [op5_26, bracket]
def op5_27 (A B C D E : R) := ((bracket (bracket A B) D) * (bracket C E))
theorem vanishes5_27 (A B C D E : R) : op5_27 (1 : R) B C D E = 0 ∧ op5_27 A (1 : R) C D E = 0 ∧ op5_27 A B (1 : R) D E = 0 ∧ op5_27 A B C (1 : R) E = 0 ∧ op5_27 A B C D (1 : R) = 0 := by
  simp [op5_27, bracket]
def op5_28 (A B C D E : R) := ((bracket (bracket A B) E) * (bracket C D))
theorem vanishes5_28 (A B C D E : R) : op5_28 (1 : R) B C D E = 0 ∧ op5_28 A (1 : R) C D E = 0 ∧ op5_28 A B (1 : R) D E = 0 ∧ op5_28 A B C (1 : R) E = 0 ∧ op5_28 A B C D (1 : R) = 0 := by
  simp [op5_28, bracket]
def op5_29 (A B C D E : R) := ((bracket A C) * (bracket (bracket B D) E))
theorem vanishes5_29 (A B C D E : R) : op5_29 (1 : R) B C D E = 0 ∧ op5_29 A (1 : R) C D E = 0 ∧ op5_29 A B (1 : R) D E = 0 ∧ op5_29 A B C (1 : R) E = 0 ∧ op5_29 A B C D (1 : R) = 0 := by
  simp [op5_29, bracket]
def op5_30 (A B C D E : R) := ((bracket (bracket A C) B) * (bracket D E))
theorem vanishes5_30 (A B C D E : R) : op5_30 (1 : R) B C D E = 0 ∧ op5_30 A (1 : R) C D E = 0 ∧ op5_30 A B (1 : R) D E = 0 ∧ op5_30 A B C (1 : R) E = 0 ∧ op5_30 A B C D (1 : R) = 0 := by
  simp [op5_30, bracket]
def op5_31 (A B C D E : R) := ((bracket A C) * (bracket (bracket B E) D))
theorem vanishes5_31 (A B C D E : R) : op5_31 (1 : R) B C D E = 0 ∧ op5_31 A (1 : R) C D E = 0 ∧ op5_31 A B (1 : R) D E = 0 ∧ op5_31 A B C (1 : R) E = 0 ∧ op5_31 A B C D (1 : R) = 0 := by
  simp [op5_31, bracket]
def op5_32 (A B C D E : R) := ((bracket (bracket A C) D) * (bracket B E))
theorem vanishes5_32 (A B C D E : R) : op5_32 (1 : R) B C D E = 0 ∧ op5_32 A (1 : R) C D E = 0 ∧ op5_32 A B (1 : R) D E = 0 ∧ op5_32 A B C (1 : R) E = 0 ∧ op5_32 A B C D (1 : R) = 0 := by
  simp [op5_32, bracket]
def op5_33 (A B C D E : R) := ((bracket (bracket A C) E) * (bracket B D))
theorem vanishes5_33 (A B C D E : R) : op5_33 (1 : R) B C D E = 0 ∧ op5_33 A (1 : R) C D E = 0 ∧ op5_33 A B (1 : R) D E = 0 ∧ op5_33 A B C (1 : R) E = 0 ∧ op5_33 A B C D (1 : R) = 0 := by
  simp [op5_33, bracket]
def op5_34 (A B C D E : R) := ((bracket A D) * (bracket (bracket B C) E))
theorem vanishes5_34 (A B C D E : R) : op5_34 (1 : R) B C D E = 0 ∧ op5_34 A (1 : R) C D E = 0 ∧ op5_34 A B (1 : R) D E = 0 ∧ op5_34 A B C (1 : R) E = 0 ∧ op5_34 A B C D (1 : R) = 0 := by
  simp [op5_34, bracket]
def op5_35 (A B C D E : R) := ((bracket (bracket A D) B) * (bracket C E))
theorem vanishes5_35 (A B C D E : R) : op5_35 (1 : R) B C D E = 0 ∧ op5_35 A (1 : R) C D E = 0 ∧ op5_35 A B (1 : R) D E = 0 ∧ op5_35 A B C (1 : R) E = 0 ∧ op5_35 A B C D (1 : R) = 0 := by
  simp [op5_35, bracket]
def op5_36 (A B C D E : R) := ((bracket A D) * (bracket (bracket B E) C))
theorem vanishes5_36 (A B C D E : R) : op5_36 (1 : R) B C D E = 0 ∧ op5_36 A (1 : R) C D E = 0 ∧ op5_36 A B (1 : R) D E = 0 ∧ op5_36 A B C (1 : R) E = 0 ∧ op5_36 A B C D (1 : R) = 0 := by
  simp [op5_36, bracket]
def op5_37 (A B C D E : R) := ((bracket (bracket A D) C) * (bracket B E))
theorem vanishes5_37 (A B C D E : R) : op5_37 (1 : R) B C D E = 0 ∧ op5_37 A (1 : R) C D E = 0 ∧ op5_37 A B (1 : R) D E = 0 ∧ op5_37 A B C (1 : R) E = 0 ∧ op5_37 A B C D (1 : R) = 0 := by
  simp [op5_37, bracket]
def op5_38 (A B C D E : R) := ((bracket (bracket A D) E) * (bracket B C))
theorem vanishes5_38 (A B C D E : R) : op5_38 (1 : R) B C D E = 0 ∧ op5_38 A (1 : R) C D E = 0 ∧ op5_38 A B (1 : R) D E = 0 ∧ op5_38 A B C (1 : R) E = 0 ∧ op5_38 A B C D (1 : R) = 0 := by
  simp [op5_38, bracket]
def op5_39 (A B C D E : R) := ((bracket A E) * (bracket (bracket B C) D))
theorem vanishes5_39 (A B C D E : R) : op5_39 (1 : R) B C D E = 0 ∧ op5_39 A (1 : R) C D E = 0 ∧ op5_39 A B (1 : R) D E = 0 ∧ op5_39 A B C (1 : R) E = 0 ∧ op5_39 A B C D (1 : R) = 0 := by
  simp [op5_39, bracket]
def op5_40 (A B C D E : R) := ((bracket (bracket A E) B) * (bracket C D))
theorem vanishes5_40 (A B C D E : R) : op5_40 (1 : R) B C D E = 0 ∧ op5_40 A (1 : R) C D E = 0 ∧ op5_40 A B (1 : R) D E = 0 ∧ op5_40 A B C (1 : R) E = 0 ∧ op5_40 A B C D (1 : R) = 0 := by
  simp [op5_40, bracket]
def op5_41 (A B C D E : R) := ((bracket A E) * (bracket (bracket B D) C))
theorem vanishes5_41 (A B C D E : R) : op5_41 (1 : R) B C D E = 0 ∧ op5_41 A (1 : R) C D E = 0 ∧ op5_41 A B (1 : R) D E = 0 ∧ op5_41 A B C (1 : R) E = 0 ∧ op5_41 A B C D (1 : R) = 0 := by
  simp [op5_41, bracket]
def op5_42 (A B C D E : R) := ((bracket (bracket A E) C) * (bracket B D))
theorem vanishes5_42 (A B C D E : R) : op5_42 (1 : R) B C D E = 0 ∧ op5_42 A (1 : R) C D E = 0 ∧ op5_42 A B (1 : R) D E = 0 ∧ op5_42 A B C (1 : R) E = 0 ∧ op5_42 A B C D (1 : R) = 0 := by
  simp [op5_42, bracket]
def op5_43 (A B C D E : R) := ((bracket (bracket A E) D) * (bracket B C))
theorem vanishes5_43 (A B C D E : R) : op5_43 (1 : R) B C D E = 0 ∧ op5_43 A (1 : R) C D E = 0 ∧ op5_43 A B (1 : R) D E = 0 ∧ op5_43 A B C (1 : R) E = 0 ∧ op5_43 A B C D (1 : R) = 0 := by
  simp [op5_43, bracket]
end ATG.RelationDiscovery.Generated
