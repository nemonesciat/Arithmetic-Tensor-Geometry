import Std

namespace ATG.RestrictionCost

/- Arithmetic after the pencil classification. u and v are ordinary source
weights. At least one must go to an ordinary target of weight m = u*v. -/
def Fits (u v k : Nat) : Prop :=
  (u*k ∣ u*v ∧ v*k ∣ (u*v)*(u*v) ∧ k ∣ u*v) ∨
  (v*k ∣ u*v ∧ u*k ∣ (u*v)*(u*v) ∧ k ∣ u*v) ∨
  (u*k ∣ u*v ∧ v*k ∣ u*v ∧ k ∣ (u*v)*(u*v))

theorem branches {u v k : Nat} (hu : 0 < u) (hv : 0 < v) :
    Fits u v k ↔ k ∣ v ∨ k ∣ u := by
  have a : u*k ∣ u*v ↔ k ∣ v := Nat.mul_dvd_mul_iff_left hu
  have b : v*k ∣ u*v ↔ k ∣ u := by
    rw [Nat.mul_comm u v, Nat.mul_dvd_mul_iff_left hv]
  constructor
  · rintro (h | h | h)
    · exact Or.inl (a.mp h.1)
    · exact Or.inr (b.mp h.1)
    · exact Or.inl (a.mp h.1)
  · rintro (h | h)
    · obtain ⟨t, ht⟩ := h
      left
      refine ⟨a.mpr ⟨t, ht⟩, ⟨u*u*t, ?_⟩, ⟨u*t, ?_⟩⟩ <;> rw [ht] <;> ac_rfl
    · obtain ⟨t, ht⟩ := h
      right; left
      refine ⟨b.mpr ⟨t, ht⟩, ⟨v*v*t, ?_⟩, ⟨v*t, ?_⟩⟩ <;> rw [ht] <;> ac_rfl

def attainable (u v d : Nat) : Prop :=
  ∃ k, 0 < k ∧ Fits u v k ∧ d*k = (u*v)*(u*v)*(u*v)

theorem minimum {u v : Nat} (hu : 0 < u) (hv : 0 < v) (h : u ≤ v) :
    let best := (u*v)*(u*v)*u
    attainable u v best ∧ ∀ d, attainable u v d → best ≤ d := by
  dsimp
  constructor
  · exact ⟨v, hv, (branches hu hv).mpr (.inl (Nat.dvd_refl v)), by ac_rfl⟩
  · rintro d ⟨k, _, fit, eq⟩
    have hk : k ≤ v := by
      rcases (branches hu hv).mp fit with a | b
      · exact Nat.le_of_dvd hv a
      · exact Nat.le_trans (Nat.le_of_dvd hu b) h
    apply Nat.le_of_mul_le_mul_right _ hv
    calc
      _ = d*k := by rw [eq]; ac_rfl
      _ ≤ d*v := Nat.mul_le_mul_left _ hk

theorem example_gap : Nat.gcd 72 108 = 36 ∧ 36 < 72 ∧
    attainable 2 3 72 ∧ ∀ d, attainable 2 3 d → 72 ≤ d :=
  ⟨by decide, by decide, minimum (u:=2) (v:=3) (by decide) (by decide) (by decide)⟩

/-- Greatest common divisor of all attainable indices, under coprimality. -/
theorem common {u v : Nat} (hu : 0 < u) (hv : 0 < v) (h : Nat.gcd u v = 1) :
    let m := u*v
    (∀ d, attainable u v d → m*m ∣ d) ∧
    (∀ c, (∀ d, attainable u v d → c ∣ d) → c ∣ m*m) := by
  dsimp
  constructor
  · rintro d ⟨k, hk, fit, eq⟩
    apply Nat.dvd_of_mul_dvd_mul_right hk
    rw [eq]
    apply Nat.mul_dvd_mul_left
    rcases (branches hu hv).mp fit with a | b
    · exact Nat.dvd_trans a (Nat.dvd_mul_left v u)
    · exact Nat.dvd_trans b (Nat.dvd_mul_right u v)
  · intro c all
    have a : attainable u v (u*v*(u*v)*u) :=
      ⟨v,hv,(branches hu hv).mpr (.inl (Nat.dvd_refl v)),by ac_rfl⟩
    have b : attainable u v (u*v*(u*v)*v) :=
      ⟨u,hu,(branches hu hv).mpr (.inr (Nat.dvd_refl u)),by ac_rfl⟩
    have g := Nat.dvd_gcd (all _ a) (all _ b)
    rw [Nat.gcd_mul_left, h, Nat.mul_one] at g
    exact g

end ATG.RestrictionCost
