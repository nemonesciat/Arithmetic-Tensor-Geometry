import ATG.DiscoveryGuard
namespace ATG.GeneratedBank
variable {M : Type} [Monoid M]
def t2 (L R : M) : M := L * R
theorem rule2 (L R : M) : t2 L R = L * R := by
  simp only [t2]
#print axioms rule2
def t3 (L R : M) : M := (t2 L R) * (t2 L R)
theorem rule3 (L R : M) : t3 L R = L * R * L * R := by
  simp only [t3, t2, mul_assoc]
#print axioms rule3
def t4 (L R : M) : M := (t3 L R) * (t3 L R)
theorem rule4 (L R : M) : t4 L R = L * R * L * R * L * R * L * R := by
  simp only [t4, t3, t2, mul_assoc]
#print axioms rule4
def t5 (L R : M) : M := (t4 L R) * (t4 L R)
theorem rule5 (L R : M) : t5 L R = L * R * L * R * L * R * L * R * L * R * L * R * L * R * L * R := by
  simp only [t5, t4, t3, t2, mul_assoc]
#print axioms rule5
end ATG.GeneratedBank
