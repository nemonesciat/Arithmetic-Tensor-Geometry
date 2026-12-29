import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Paper LXXX-B. Integer dimension accounting, conditional on the two
filtration descriptions and their endpoint constraints. -/
namespace ATG.KnowledgeValue

def defect (a b j d : ℤ) := d + j - a - b

theorem euler (a b j d meet join : ℤ) (h : meet + join = a + b) :
    defect a b j d = (d - join) - (meet - j) := by
  unfold defect
  omega

theorem band {a b j d n : ℤ} (j0 : 0 ≤ j) (ja : j ≤ a) (jb : j ≤ b)
    (ad : a ≤ d) (bd : b ≤ d) (dn : d ≤ n) :
    -n ≤ defect a b j d ∧ defect a b j d ≤ n := by
  unfold defect
  omega

theorem endpoint {a b j d meet join : ℤ} (h : meet + join = a + b)
    (hj : j ≤ meet) (hd : join ≤ d) :
    (join = d → defect a b j d ≤ 0) ∧ (meet = j → -defect a b j d ≤ 0) := by
  rw [euler _ _ _ _ _ _ h]
  omega

structure Profile (h n z : ℤ) where
  rest : List ℤ
  edge : ℤ
  count : (rest.length : ℤ) + 1 = h
  total : rest.sum + edge = z
  bounds : ∀ a ∈ rest, -n ≤ a ∧ a ≤ n
  boundary : -n ≤ edge ∧ edge ≤ 0

theorem limits {h n z : ℤ} (p : Profile h n z) :
    -(h*n) ≤ z ∧ z ≤ (h-1)*n := by
  have aux (l : List ℤ) (hl : ∀ a ∈ l, -n ≤ a ∧ a ≤ n) :
      -((l.length : ℤ)*n) ≤ l.sum ∧ l.sum ≤ (l.length : ℤ)*n := by
    induction l with
    | nil => simp
    | cons a l ih =>
      have ha := hl a (by simp)
      have hb := ih (fun b h' => hl b (by simp [h']))
      simp only [List.sum_cons, List.length_cons, Nat.cast_add, Nat.cast_one, add_mul, one_mul]
      omega
  have hr := aux p.rest p.bounds
  have he := p.boundary
  have count := p.count
  have e : h*n = (p.rest.length : ℤ)*n+n := by
    exact (congrArg (fun x : ℤ => x*n) count.symm).trans (by simp [add_mul])
  have e' : (h-1)*n = (p.rest.length : ℤ)*n := by
    exact congrArg (fun x : ℤ => x*n) (show h-1 = (p.rest.length : ℤ) by omega)
  have et := p.total
  rw [e, e']
  omega

theorem pooling {ι : Type} (s : Finset ι) (h : ℤ) (f g z : ι → ℤ)
    (left : ∀ t ∈ s, Profile h (f t) (z t))
    (right : ∀ t ∈ s, Profile h (g t) (z t)) :
    -(h * ∑ t ∈ s, min (f t) (g t)) ≤ ∑ t ∈ s, z t ∧
    (∑ t ∈ s, z t) ≤ (h-1) * ∑ t ∈ s, min (f t) (g t) := by
  have both (t) (ht : t ∈ s) :
      -(h * min (f t) (g t)) ≤ z t ∧ z t ≤ (h-1)*min (f t) (g t) := by
    rcases le_total (f t) (g t) with e | e
    · rw [min_eq_left e]; exact limits (left t ht)
    · rw [min_eq_right e]; exact limits (right t ht)
  rw [Finset.mul_sum, ← Finset.sum_neg_distrib, Finset.mul_sum]
  exact ⟨Finset.sum_le_sum fun t ht => (both t ht).1,
    Finset.sum_le_sum fun t ht => (both t ht).2⟩

theorem extremes (h a b : ℤ) :
    defect (h*a) (h*a) a (h*a+(h-1)*b) = (h-1)*(b-a) ∧
    defect (h*b) (h*b) 0 (h*(a+b)) = -(h*(b-a)) := by
  unfold defect
  constructor <;> ring

#print axioms pooling
#print axioms extremes
end ATG.KnowledgeValue
