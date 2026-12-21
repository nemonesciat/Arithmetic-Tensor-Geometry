import ATG.WireFrame

namespace ATG.MeshRadix

-- d input pins, f flips in each source bundle.
theorem repair (d f z e : ℤ)
    (lo : -(d*f) ≤ e) (hi : e ≤ d*f) :
    (0 ≤ (2*z+1)*(2*d*f+1)+2*e) ↔ 0 ≤ z := by
  apply ATG.WireFrame.margin
  · nlinarith
  · linarith
  · linarith

theorem mesh_cut {M B T C : ℕ}
    (trace : (Fin M → Bool) → (Fin B → Bool) × (Fin T → Fin C → Bool))
    (inj : Function.Injective trace) :
    2^M ≤ 2^B * (2^C)^T := by
  simpa using Fintype.card_le_of_injective trace inj

lemma sq_res (x : ℤ) : ∃ k : ℤ, x^2 = 4*k + x%2 := by
  have he : x = 2*(x/2)+x%2 := by omega
  have hr : (x%2)^2 = x%2 := by
    rcases (show x%2 = 0 ∨ x%2 = 1 by omega) with h|h <;> rw [h] <;> norm_num
  refine ⟨(x/2)^2 + (x/2)*(x%2), ?_⟩
  calc
    x^2 = (2*(x/2)+x%2)^2 := congrArg (fun t : ℤ => t^2) he
    _ = _ := by linarith only [hr]

theorem dyadic_column (n : ℕ) (x y z : ℤ)
    (h : x^2 + y^2 + z^2 = (2^n : ℤ)^2) :
    (2^n : ℤ) ∣ x := by
  induction n generalizing x y z with
  | zero => simp
  | succ n ih =>
    obtain ⟨a,ha⟩ := sq_res x
    obtain ⟨b,hb⟩ := sq_res y
    obtain ⟨c,hc⟩ := sq_res z
    rw [pow_succ (2 : ℤ) n, mul_pow] at h
    have hx : x = 2*(x/2) := by omega
    have hy : y = 2*(y/2) := by omega
    have hz : z = 2*(z/2) := by omega
    rw [hx,hy,hz] at h
    obtain ⟨k,hk⟩ := ih (x/2) (y/2) (z/2) (by linarith only [h])
    refine ⟨k, ?_⟩
    calc
      x = 2*(x/2) := hx
      _ = _ := by rw [hk, pow_succ]; ring

#print axioms repair
#print axioms dyadic_column
#print axioms mesh_cut
end ATG.MeshRadix
