import ATG.ReviewBounds
import ATG.Predictive
import Mathlib.Data.Nat.Find

namespace ATG.Protocols
open ATG.ReviewBounds
open Finset

def coarse (x : ℕ) := x % 3 = 2
def fine (n x : ℕ) := if x % (3*n) = 5 then 2 else x % (3*n)

def Stable {A : Type} {B : Sort _} (view : ℕ → B) (label : ℕ → A) :=
  ∀ x y, view x = view y → label x = label y →
    view (x+1) = view (y+1) ∧ label (x+1) = label (y+1)

theorem forward {A : Type} (l : ℕ → A) (s : Stable coarse l) (x y : ℕ)
    (h : coarse x = coarse y) (e : l x = l y) (k : ℕ) : l (x+k) = l (y+k) := by
  suffices coarse (x+k) = coarse (y+k) ∧ l (x+k) = l (y+k) from this.2
  induction k with
  | zero => exact ⟨h,e⟩
  | succ k ih => exact s _ _ ih.1 ih.2

theorem clock_lower {n q : ℕ} (hn : 2 ≤ n) (l : ℕ → Fin q)
    (period : ∀ x, l (x+3*n) = l x)
    (s : Stable coarse l) (u : Stable (fine n) l) : 2*n.minFac ≤ q := by
  let f := fun i => (l (3*i)).val
  have wrap : f n = f 0 := by simp [f, show l (3*n) = l 0 by simpa using period 0]
  have ex : ∃ j, 0 < j ∧ f j = f 0 := ⟨n,by omega,wrap⟩
  let d := Nat.find ex
  obtain ⟨pos,ret⟩ := Nat.find_spec ex
  have pr (x : ℕ) : f (x+d) = f x := by
    have r : l (3*d) = l 0 := Fin.ext ret
    have a := forward l s (3*d) 0 (by simp [coarse]) r (3*x)
    unfold f
    rw [show 3*(x+d) = 3*d+3*x by omega, a,zero_add]
  have first (j : ℕ) (hj : 0 < j) (lt : j < d) : f j ≠ f 0 :=
    fun e => (Nat.find_min ex lt) ⟨hj,e⟩
  have diff : f 1 ≠ f 0 := by
    intro eq
    have e : l 3 = l 0 := Fin.ext eq
    have a : l 5 = l 2 := forward l s 3 0 (by simp [coarse]) e 2
    have v := (u 5 2 (by simp [fine,Nat.mod_eq_of_lt (show 5 < 3*n by omega),
      Nat.mod_eq_of_lt (show 2 < 3*n by omega)]) a).1
    change fine n 6 = fine n 3 at v
    by_cases h : n = 2
    · subst n; exact (by decide : fine 2 6 ≠ fine 2 3) v
    · simp [fine,Nat.mod_eq_of_lt (show 6 < 3*n by omega),
        Nat.mod_eq_of_lt (show 3 < 3*n by omega)] at v
  let label := fun (b : Bool) i => l (3*i+b.toNat)
  apply clock_bound n d q f label pos pr wrap first diff
  · intro b c i j e
    have st := (s (3*i+b.toNat) (3*j+c.toNat)
      (by cases b <;> cases c <;> apply propext <;> unfold coarse <;> simp) e).1
    cases b <;> cases c <;> simp [coarse] at st ⊢ <;> omega
  · intro b i j lt e
    have a := forward l s (3*i+b.toNat) (3*j+b.toNat)
      (by apply propext; unfold coarse; omega) e
    have back (x k : ℕ) : l (x + 3*n*k) = l x := by
      induction k with
      | zero => simp
      | succ k ih => rw [Nat.mul_succ,← Nat.add_assoc,period,ih]
    let m := 3*n*(i+1)
    have hm : 3*i+b.toNat ≤ m := by
      have z := Nat.mul_le_mul_right (i+1) (show 3 ≤ 3*n by omega)
      have hh : b.toNat ≤ 1 := by cases b <;> decide
      unfold m
      omega
    specialize a (m-(3*i+b.toNat))
    rw [show 3*i+b.toNat+(m-(3*i+b.toNat)) = 0 + 3*n*(i+1) by unfold m at *; omega,
        show 3*j+b.toNat+(m-(3*i+b.toNat)) = 3*(j-i)+3*n*(i+1) by unfold m at *; omega,
        back, back] at a
    exact congrArg Fin.val a.symm

def code (d : ℕ) (hd : 2 ≤ d) (x : ℕ) : Bool × Fin d :=
  (decide (x % 3 = 1), ⟨(x/3)%d,Nat.mod_lt _ (by omega)⟩)

theorem code_mod {d : ℕ} (hd : 2 ≤ d) (x k : ℕ) (hk : 0 < k) (dv : d ∣ k) :
    code d hd (x%(3*k)) = code d hd x := by
  have h : x%(3*k)/3 = x/3 % k := by
    have z := Nat.mod_add_div x (3*k)
    have y : x/3 = x%(3*k)/3 + k*(x/(3*k)) := by
      rw [show k*(x/(3*k)) = 3*k*(x/(3*k))/3 by
        rw [Nat.mul_assoc,Nat.mul_div_cancel_left _ (by decide : 0<3)]]
      have t : 3*k*(x/(3*k)) = 3*(k*(x/(3*k))) := by ring
      rw [t] at z ⊢
      omega
    rw [y,Nat.add_mul_mod_self_left]
    exact (Nat.mod_eq_of_lt (show x%(3*k)/3 < k by
      have := Nat.mod_lt x (show 0 < 3*k by
        have := Nat.le_of_dvd (show 0 < k by omega) dv
        omega)
      omega)).symm
  simp [code,h,Nat.mod_mod_of_dvd _ dv,Nat.mod_mod_of_dvd x (show 3 ∣ 3*k by simp)]

theorem clock_upper {n : ℕ} (hn : 2 ≤ n) :
    ∃ l : ℕ → Bool × Fin n.minFac, (∀ x, l (x+3*n) = l x) ∧
      Stable coarse l ∧ Stable (fine n) l := by
  let d := n.minFac
  have hd : 2 ≤ d := (Nat.minFac_prime (by omega : n ≠ 1)).two_le
  have red := fun x => code_mod hd x n (by omega) (Nat.minFac_dvd n)
  refine ⟨code d hd,?_,?_,?_⟩
  · intro x
    rw [← red (x+3*n),Nat.add_mod_right,red]
  · intro x y a b
    have p := congrArg Prod.fst b
    have t := congrArg (fun z : Bool × Fin d => z.2.val) b
    simp [code] at p t
    have e : x%3 = y%3 := by unfold coarse at a; rw [eq_iff_iff] at a; omega
    refine ⟨by apply propext; unfold coarse; omega,Prod.ext ?_ (Fin.ext ?_)⟩
    · simp [code]; omega
    · change ((x+1)/3)%d = ((y+1)/3)%d
      by_cases k : x%3 = 2
      · rw [show (x+1)/3 = x/3+1 by omega,show (y+1)/3 = y/3+1 by omega,
          Nat.add_mod, t,← Nat.add_mod]
      · rw [show (x+1)/3 = x/3 by omega,show (y+1)/3 = y/3 by omega,t]
  · intro x y a b
    rw [← red x,← red y] at b
    have diff : code d hd 2 ≠ code d hd 5 := by
      intro bad
      have := congrArg (fun z : Bool × Fin d => z.2.val) bad
      simp [code, Nat.mod_eq_of_lt (show 1 < d by omega)] at this
    have eq : x%(3*n) = y%(3*n) := by
      unfold fine at a
      split_ifs at a with hx hy hy
      · exact hx.trans hy.symm
      · rw [hx,← a] at b
        exact (diff b.symm).elim
      · rw [hy,a] at b
        exact (diff b).elim
      · exact a
    have step : (x+1)%(3*n) = (y+1)%(3*n) := by rw [Nat.add_mod,eq,← Nat.add_mod]
    exact ⟨by unfold fine; rw [step],by rw [← red (x+1),step,red]⟩

#print axioms clock_lower
#print axioms clock_upper


/-- The channel at the cut has seen input i by tick i (zero-based).
The deadline requires decoding it by tick i+1. -/
abbrev Msg (m : ℕ) := ℕ → Fin m
variable {m q : ℕ} (send : ℕ → Msg m → Fin q)
def Causal := ∀ t (x y : Msg m), (∀ j ≤ t, x j = y j) → send t x = send t y
def Deadline (i : ℕ) :=
  ∀ x y, (∀ t ≤ i+1, send t x = send t y) → x i = y i
def Pool (i r : ℕ) :=
  ∃ w : Fin r → Msg m, (∀ a b t, t < i → send t (w a) = send t (w b)) ∧
    Function.Injective (fun a => w a (i-1))

theorem next_pool (hm : 0 < m) (ca : Causal send) {i r : ℕ} (hr : 0 < r)
    (prev : i = 0 → r = 1) (due : 0 < i → Deadline send (i-1))
    (pool : Pool send i r) :
    ∃ s, Pool send (i+1) s ∧ m ≤ (q/r)*s := by
  obtain ⟨w,agree,inj⟩ := pool
  let extn := fun a (z : Fin m) (j : ℕ) => if j=i then z else w a j
  have pre (a b z u t) (ht : t < i) :
      send t (extn a z) = send t (extn b u) := by
    rw [ca t (extn a z) (w a) (fun j hj => by simp [extn,show j ≠ i by omega]),
        ca t (extn b u) (w b) (fun j hj => by simp [extn,show j ≠ i by omega]),agree a b t ht]
  let out := fun a z => send i (extn a z)
  let S := fun a => univ.image (out a)
  have dis : (↑(univ : Finset (Fin r)) : Set (Fin r)).PairwiseDisjoint S := by
    intro a _ b _ ab
    apply disjoint_left.mpr
    intro y ha hb
    obtain ⟨z,_,ez⟩ := mem_image.mp ha
    obtain ⟨u,_,eu⟩ := mem_image.mp hb
    by_cases h : i = 0
    · have := prev h
      exact ab (Fin.ext (by omega))
    have eq := due (by omega) (extn a z) (extn b u) (by
      intro t ht
      by_cases e : t=i
      · subst t; exact ez.trans eu.symm
      exact pre a b z u t (by omega))
    exact ab (inj (by simpa [extn,show i-1 ≠ i by omega] using eq))
  obtain ⟨a,ha⟩ := ReviewBounds.small_row hr S dis
  obtain ⟨y,_,hy⟩ := ReviewBounds.large_fibre hm (out a) (S a)
    (fun z => mem_image.mpr ⟨z,mem_univ _,rfl⟩) ha
  let U := univ.filter (fun z => out a z = y)
  let e := (Fintype.equivFin (↥U)).symm
  refine ⟨Fintype.card (↥U),⟨fun j => extn a (e j).val,?_,?_⟩,?_⟩
  · intro b c t ht
    by_cases h : t=i
    · subst t
      exact (mem_filter.mp (e b).property).2.trans (mem_filter.mp (e c).property).2.symm
    exact pre _ _ _ _ _ (by omega)
  · intro b c h
    exact e.injective (Subtype.ext (by simpa [extn] using h))
  · rw [Fintype.card_coe]; exact hy

theorem final_pool {i r : ℕ} (hi : 0 < i) (due : Deadline send (i-1))
    (pool : Pool send i r) : r ≤ q := by
  obtain ⟨w,agree,inj⟩ := pool
  have f : Function.Injective (fun a => send i (w a)) := by
    intro a b h
    apply inj
    apply due
    intro t ht
    by_cases e : t=i
    · subst t; exact h
    exact agree a b t (by omega)
  simpa using Fintype.card_le_of_injective _ f

#print axioms next_pool
#print axioms final_pool

theorem impossible (s : ℕ → Msg 10 → Fin 9) (ca : Causal s)
    (due : ∀ i < 5, Deadline s i) : False := by
  have start : Pool s 0 1 :=
    ⟨fun _ _ => 0,fun _ _ _ _ => rfl,fun _ _ _ => Subsingleton.elim _ _⟩
  have step (i k a c : ℕ) (hi : i < 5) (hk : 0 < k)
      (ha : 9 < (a+1)*k) (hc : a*c < 10)
      (p : ∃ r, k ≤ r ∧ Pool s i r ∧ (i = 0 → r = 1)) :
      ∃ r, c+1 ≤ r ∧ Pool s (i+1) r ∧ (i+1 = 0 → r = 1) := by
    obtain ⟨r,lo,pool,h⟩ := p
    obtain ⟨t,pt,cover⟩ := next_pool s (by decide) ca (hk.trans_le lo) h
      (fun _ => due _ (by omega)) pool
    have le : 9/r < a+1 := (Nat.div_lt_iff_lt_mul (hk.trans_le lo)).mpr
      (ha.trans_le (Nat.mul_le_mul_left _ lo))
    refine ⟨t,?_,pt,by omega⟩
    by_contra! e
    exact hc.not_ge (cover.trans (Nat.mul_le_mul (by omega) (by omega)))
  have p1 := step 0 1 9 1 (by decide) (by decide) (by decide) (by decide) ⟨1,le_rfl,start,fun _ => rfl⟩
  have p2 := step 1 2 4 2 (by decide) (by decide) (by decide) (by decide) p1
  have p3 := step 2 3 3 3 (by decide) (by decide) (by decide) (by decide) p2
  have p4 := step 3 4 2 4 (by decide) (by decide) (by decide) (by decide) p3
  obtain ⟨r,lo,p,_⟩ := step 4 5 1 9 (by decide) (by decide) (by decide) (by decide) p4
  have := final_pool s (by decide : 0 < 5) (due 4 (by decide)) p
  omega
#print axioms impossible


open ATG.Predictive
/-- Uniform masks are used separately at each endpoint. The maps from
masks to states can be any two permutations satisfying opposite answers. -/
theorem pairCost {X C : Type} [Fintype X] [DecidableEq C] (E : X → C)
    (read : C → Bool) (truth : X → Bool) (u v : X ≃ X)
    (opp : ∀ a, truth (v a) = !(truth (u a))) (sim : X → C) (bias : ℕ)
    (score : Fintype.card X + bias ≤ 2 * ∑ x, yes (read (E x) == truth x)) :
    bias ≤ ∑ a, (yes (E (u a) != sim a) + yes (E (v a) != sim a)) := by
  let hit := fun x => yes (read (E x) == truth x)
  have adv : Fintype.card X + bias ≤
      ∑ a, (yes (read (E (u a)) == truth (u a)) +
        yes (read (E (v a)) == !(truth (u a)))) := by
    simp_rw [← opp]
    change _ ≤ ∑ a, (hit (u a) + hit (v a))
    rw [sum_add_distrib,Equiv.sum_comp u hit,Equiv.sum_comp v hit,← two_mul]
    exact score
  have mono (x y : C) : yes (read x != read y) ≤ yes (x != y) := by
    by_cases eq : x=y
    · simp [eq]
    simp [yes,eq]; split <;> omega
  exact (paired_masks (fun a => read (E (u a))) (fun a => read (E (v a)))
    (fun a => truth (u a)) (fun a => read (sim a)) bias adv).trans
      (sum_le_sum fun _ _ => Nat.add_le_add (mono _ _) (mono _ _))
#print axioms pairCost

/-- The pair bounds add without charging a single update twice.
L and R are the disjoint sets of left and right endpoints. -/
theorem pairedCost {X C : Type} [Fintype X] [DecidableEq C]
    (E : X → C) (read : C → Bool) (truth : X → Bool)
    (move : X → X ≃ X) (update : X → C → C)
    (L : Finset X) (mate : X → X) (inj : Set.InjOn mate L)
    (dis : ∀ x ∈ L, mate x ∉ L) (same : ∀ x ∈ L, E (mate x) = E x)
    (opp : ∀ x ∈ L, ∀ a, truth (move (mate x) a) = !(truth (move x a)))
    (bias : ℕ) (score : Fintype.card X + bias ≤ 2 * ∑ x, yes (read (E x) == truth x)) :
    bias * L.card ≤ ∑ x, ∑ a, yes (E (move x a) != update a (E x)) := by
  classical
  let cost (x : X) := ∑ a, yes (E (move x a) != update a (E x))
  have per (x : X) (hx : x ∈ L) : bias ≤ cost x + cost (mate x) := by
    have h := pairCost E read truth (move x) (move (mate x)) (opp x hx)
      (fun a => update a (E x)) bias score
    rw [sum_add_distrib] at h
    unfold cost
    rw [same x hx]
    exact h
  have d : Disjoint L (L.image mate) := by
    apply disjoint_left.mpr
    intro y hy h
    obtain ⟨x,hx,rfl⟩ := mem_image.mp h
    exact dis x hx hy
  calc
    bias * L.card = ∑ _x ∈ L, bias := by rw [sum_const,nsmul_eq_mul,mul_comm,Nat.cast_id]
    _ ≤ ∑ x ∈ L, (cost x + cost (mate x)) := sum_le_sum per
    _ = ∑ x ∈ L ∪ L.image mate, cost x := by rw [sum_union d,sum_image inj,sum_add_distrib]
    _ ≤ ∑ x, cost x := sum_le_sum_of_subset_of_nonneg (subset_univ _) (by intros; omega)
#print axioms pairedCost

/-- Any finite collection of group elements acting transitively by
permutations, with the query reindexing induced by right or left multiplication. -/
theorem orbit_cost {G Q X C : Type} [Fintype G] [Fintype Q] [Fintype X] [DecidableEq C]
    (E : X → C) (read : C → Bool) (truth : X → Bool)
    (move : G → X → X ≃ X) (update : G → X → C → C)
    (act : G → Q ≃ Q) (t : Q)
    (reindex : ∀ v, ∃ e : G ≃ G, ∀ g, act g t = act (e g) v)
    (L : Q → Finset X) (mate : Q → X → X)
    (inj : ∀ v, Set.InjOn (mate v) (L v)) (dis : ∀ v x, x ∈ L v → mate v x ∉ L v)
    (same : ∀ v x, x ∈ L v → E (mate v x) = E x)
    (opp : ∀ g x, x ∈ L (act g t) → ∀ a,
      truth (move g (mate (act g t) x) a) = !(truth (move g x a)))
    (bias : ℕ) (score : Fintype.card X + bias ≤ 2 * ∑ x, yes (read (E x) == truth x)) :
    Fintype.card G * (bias * ∑ v, (L v).card) ≤
      Fintype.card Q * ∑ g, ∑ x, ∑ a, yes (E (move g x a) != update g a (E x)) := by
  apply ReviewBounds.orbit_bias act t reindex
  intro g
  exact pairedCost E read truth (move g) (update g) (L (act g t)) (mate (act g t))
    (inj _) (dis _) (same _) (opp g) bias score

/-- Exact common alphabet for the clock, phrased as stable records
on the periodic lift to natural time. -/
def Shared (n q : ℕ) :=
  ∃ l : ℕ → Fin q, (∀ x, l (x+3*n) = l x) ∧ Stable coarse l ∧ Stable (fine n) l

theorem clock_exact {n : ℕ} (hn : 2 ≤ n) :
    IsLeast {q | Shared n q} (2*n.minFac) := by
  constructor
  · obtain ⟨l,period,s,f⟩ := clock_upper hn
    let e := Fintype.equivFinOfCardEq (show Fintype.card (Bool × Fin n.minFac) = 2*n.minFac by simp)
    refine ⟨fun x => e (l x),fun x => congrArg e (period x),?_,?_⟩
    · intro x y a b
      exact ⟨(s x y a (e.injective b)).1,congrArg e (s x y a (e.injective b)).2⟩
    · intro x y a b
      exact ⟨(f x y a (e.injective b)).1,congrArg e (f x y a (e.injective b)).2⟩
  · rintro q ⟨l,p,s,f⟩
    exact clock_lower hn l p s f

#print axioms clock_exact
#print axioms orbit_cost

end ATG.Protocols
