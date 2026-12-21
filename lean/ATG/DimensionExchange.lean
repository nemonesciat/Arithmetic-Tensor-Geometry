import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.Ring

/-! Arithmetic of exact exchange in Paper XXX. The analytic hypotheses
which produce the closed-walk identities are in the manuscript. -/
namespace ATG.DimensionExchange

theorem clear_common {m b k : ℕ} (hm : 0 < m) (hk : 0 < k)
    (repeats : ∀ n : ℕ, m^n ∣ k * b^n) : m ∣ b := by
  let g := m.gcd b
  have hg : 0 < g := Nat.gcd_pos_of_pos_left b hm
  have em : g * (m/g) = m := Nat.mul_div_cancel' (Nat.gcd_dvd_left m b)
  have eb : g * (b/g) = b := Nat.mul_div_cancel' (Nat.gcd_dvd_right m b)
  have c : Nat.Coprime (m/g) (b/g) := Nat.coprime_div_gcd_div_gcd hg
  have h : g^k * (m/g)^k ∣ g^k * (k * (b/g)^k) := by
    rw [← mul_pow, em, mul_left_comm, ← mul_pow, eb]
    exact repeats k
  have dk : (m/g)^k ∣ k := (c.pow k k).dvd_of_dvd_mul_right
    (Nat.dvd_of_mul_dvd_mul_left (Nat.pow_pos hg) h)
  have small : m/g ≤ 1 := by
    by_contra hh
    have big := Nat.pow_le_pow_left (show 2 ≤ m/g by omega) k
    have lt : k < 2^k := Nat.lt_two_pow_self
    have lim := Nat.le_of_dvd hk dk
    omega
  have one : m/g = 1 := by
    by_contra hn
    have aux : ∀ x : ℕ, x ≤ 1 → x ≠ 1 → x = 0 := by omega
    have z : m/g = 0 := aux _ small hn
    rw [z, Nat.mul_zero] at em
    omega
  rw [one, Nat.mul_one] at em
  exact em ▸ (show g ∣ b from Nat.gcd_dvd_right m b)

theorem period_divides {L B g j k : ℕ} (hL : 0 < L) (hk : 0 < k) (hj : j ≠ 0)
    (repeats : ∀ n : ℕ, (L^j)^n ∣ k * ((B^g)^j)^n) : L ∣ B^g :=
  (Nat.pow_dvd_pow_iff hj).mp (clear_common (Nat.pow_pos hL) hk repeats)

theorem three_from_four (k : ℕ) (hk : 0 < k) :
    ¬ ∀ n : ℕ, 3^n ∣ k * 4^n := by
  intro h
  have bad : 3 ∣ (4 : ℕ) := clear_common (by decide) hk h
  exact (by decide : ¬ 3 ∣ (4 : ℕ)) bad

theorem grouping {L B g n : ℕ} (hn : n ≠ 0) :
    L^n ∣ B^(g*n) ↔ L ∣ B^g := by
  rw [pow_mul, Nat.pow_dvd_pow_iff hn]

theorem phase_budget {r c B total : ℕ} (sum : total = c*r) (split : c ∣ B) :
    total * (B/c) = r * B := by
  rw [sum, mul_comm c, mul_assoc, Nat.mul_div_cancel' split]

theorem edge_balance {r c B s : ℕ} (split : c ∣ B) :
    (s * (B/c)) * (c*r) = s * (r*B) := by
  calc
    _ = s * (r * (B/c*c)) := by ring
    _ = _ := by rw [Nat.div_mul_cancel split]

theorem repeat_witness {m b k : ℕ} (hm : 0 < m) (hk : 0 < k) (bad : ¬ m ∣ b) :
    ∃ n : ℕ, ¬ m^n ∣ k * b^n := by
  by_contra h
  exact bad (clear_common hm hk (fun n => Classical.byContradiction (fun e => h ⟨n,e⟩)))

theorem balanced_counts (m r q : ℕ) (h : r ≤ m) :
    m * (r*(q+1)^2 + (m-r)*q^2) = (m*q+r)^2 + r*(m-r) := by
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [Nat.add_sub_cancel_left]
  ring

theorem prime_budget {p B g m : ℕ} (hp : p.Prime) (hb : B ≠ 0) :
    p^m ∣ B^g ↔ m ≤ g * B.factorization p := by
  rw [hp.pow_dvd_iff_le_factorization (pow_ne_zero g hb), Nat.factorization_pow]
  simp

/-- After the common exponent is written a/b in lowest terms, the
period identity forces its denominator and the input price. -/
theorem rational_constraint {p B g L a b : ℕ} (hp : p.Prime)
    (hb : B ≠ 0) (hg : 0 < g) (cop : b.Coprime a)
    (scale : L^b = p^(a*g)) (budget : L ∣ B^g) :
    b ∣ g ∧ a ≤ b * B.factorization p := by
  have v : b * L.factorization p = a*g := by
    have e := congrArg (fun n : ℕ => n.factorization p) scale
    simp only [Nat.factorization_pow,
      Finsupp.smul_apply, smul_eq_mul, hp.factorization_self, mul_one] at e
    exact e
  have le : a*g ≤ g*b * B.factorization p := by
    apply (prime_budget hp hb).mp
    rw [← scale, pow_mul]
    exact pow_dvd_pow_of_dvd budget b
  constructor
  · exact cop.dvd_of_dvd_mul_left ⟨_,v.symm⟩
  · rw [mul_comm a, mul_assoc] at le
    exact Nat.le_of_mul_le_mul_left le hg

theorem shared_period {b g h : ℕ} (one : b ∣ g) (two : b ∣ h) :
    b ∣ g.gcd h := Nat.dvd_gcd one two

end ATG.DimensionExchange
