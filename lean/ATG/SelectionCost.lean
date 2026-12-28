import Std

namespace ATG.SelectionCost
/- A message is determined by the request, never by the point.
The menu below consists of actual witnesses, not just existence claims. -/
variable {W X A M : Type}

def Covers (R : W → A → Prop) (send : W → M) (menu : M → A) : Prop :=
  ∀ w, R w (menu (send w))

def Bad (R : W → A → Prop) (S : W → Prop) : Prop :=
  ¬ ∃ a, ∀ w, S w → R w a

def Proper (R : W → A → Prop) (send : W → M) : Prop :=
  ∀ S, Bad R S → ∀ m, ¬ ∀ w, S w → send w = m

theorem lower {R : W → A → Prop} {send : W → M} {menu : M → A}
    (h : Covers R send menu) : Proper R send := by
  intro S bad m mono
  apply bad
  refine ⟨menu m, ?_⟩
  intro w hw
  rw [← mono w hw]
  exact h w

/-- The converse chooses a witness for every message. This general version
uses choice. The manuscript's finite graph model has explicit finite search. -/
theorem menu_iff (R : W → A → Prop) (send : W → M) :
    (∃ menu, Covers R send menu) ↔ Proper R send := by
  constructor
  · rintro ⟨f,h⟩
    exact lower h
  · intro h
    have fibers : ∀ m, ∃ a, ∀ w, send w = m → R w a := by
      intro m
      apply Classical.byContradiction
      intro bad
      exact h (fun w => send w = m) bad m (fun _ hw => hw)
    exact ⟨fun m => Classical.choose (fibers m),
      fun w => Classical.choose_spec (fibers (send w)) w rfl⟩

/-- For graph labels, adding a vertex difference changes the primitive
by the same potential. The unrestricted obstruction is unchanged. -/
def Solves (E : X → X → Bool → Prop) (f : X → Bool) :=
  ∀ x y d, E x y d → (f x ^^ f y) = d

def switched (E : X → X → Bool → Prop) (g : X → Bool) :=
  fun x y d => E x y (d ^^ (g x ^^ g y))

theorem changeFrame (E : X → X → Bool → Prop) (f g : X → Bool) :
    Solves (switched E g) (fun x => f x ^^ g x) ↔ Solves E f := by
  have law (a b c d t : Bool) : ((a ^^ c) ^^ (b ^^ d)) = t ↔
      (a ^^ b) = (t ^^ (c ^^ d)) := by
    cases a <;> cases b <;> cases c <;> cases d <;> cases t <;> decide
  constructor
  · intro h x y d e
    have undo : (d ^^ (g x ^^ g y) ^^ (g x ^^ g y)) = d := by simp
    have he : switched E g x y (d ^^ (g x ^^ g y)) := by
      unfold switched
      rw [undo]
      exact e
    have r := (law _ _ _ _ _).mp (h x y _ he)
    rwa [undo] at r
  · intro h x y d e
    exact (law _ _ _ _ _).mpr (h x y _ e)

theorem cycle (f : X → Bool) (xs : List X) (x : X) :
    (xs.foldl (fun p y => (y, p.2 ^^ (f p.1 ^^ f y))) (x,false)).2 =
    (f x ^^ f (xs.foldl (fun _ y => y) x)) := by
  suffices aux : ∀ (ys : List X) (z : X) (a : Bool),
      (ys.foldl (fun p y => (y, p.2 ^^ (f p.1 ^^ f y))) (z,a)).2 =
      (a ^^ (f z ^^ f (ys.foldl (fun _ y => y) z))) by
    simpa using aux xs x false
  intro ys
  induction ys with
  | nil => intros; simp
  | cons b bs ih =>
    intro z a
    simp only [List.foldl_cons, ih]
    generalize f z = u
    generalize f b = v
    generalize f (List.foldl (fun _ y => y) b bs) = w
    cases u <;> cases v <;> cases w <;> cases a <;> decide

/-- Passing from a family of responses to their achievable direction sets. -/
theorem transfer {D : Type} (need : W → D → Prop) (works : A → D → Prop)
    (send : W → M) (B : M → D → Prop)
    (fits : ∀ w d, need w d → B (send w) d)
    (build : M → A) (realize : ∀ m d, B m d → works (build m) d) :
    Covers (fun w a => ∀ d, need w d → works a d) send build :=
  fun w d h => realize _ d (fits w d h)

/-- Numerical dimension step after taking the affine restriction.
r = row rank, 2h = internal rank, c = lost direction dimension,
t = rank left on the intersection, p = rank after restriction to U. -/
theorem price {r h c t p k : Nat} (loss : r ≤ t+c)
    (iso : p ≤ h) (ann : t+c ≤ p+k) : r ≤ k+h := by omega

/-- No finite menu whose responses eventually miss the same tail. -/
theorem tail (good : A → Nat → Prop)
    (bounded : ∀ a, ∃ n, ∀ i, n ≤ i → ¬ good a i) (menu : List A) :
    ∃ n, ∀ i, n ≤ i → ∀ a ∈ menu, ¬ good a i := by
  induction menu with
  | nil => exact ⟨0, by simp⟩
  | cons a xs ih =>
    obtain ⟨n,h⟩ := bounded a
    obtain ⟨m,g⟩ := ih
    refine ⟨max n m, ?_⟩
    intro i hi b hb
    rcases List.mem_cons.mp hb with rfl | mem
    · exact h i (by omega)
    · exact g i (by omega) b mem

/-- Explicit finite search avoids any appeal to choice. ok tests an entire
fiber. The caller supplies the proof that each fiber passes some candidate. -/
def pick (ok : A → Bool) (fallback : A) : List A → A
  | [] => fallback
  | a :: xs => if ok a then a else pick ok fallback xs

theorem pick_ok (ok : A → Bool) (fallback : A) (xs : List A)
    (h : ∃ a ∈ xs, ok a = true) : ok (pick ok fallback xs) = true := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    by_cases ha : ok a = true
    · simp [pick,ha]
    · rw [pick, if_neg ha]
      apply ih
      obtain ⟨b,hb,g⟩ := h
      rcases List.mem_cons.mp hb with e | m
      · exact False.elim (ha (e ▸ g))
      · exact ⟨b,m,g⟩

theorem search_menu (R : W → A → Prop) (send : W → M)
    (ok : M → A → Bool) (fallback : A) (xs : List A)
    (sound : ∀ m a, ok m a = true → ∀ w, send w = m → R w a)
    (good : ∀ m, ∃ a ∈ xs, ok m a = true) :
    Covers R send (fun m => pick (ok m) fallback xs) :=
  fun w => sound _ _ (pick_ok _ _ _ (good (send w))) w rfl

end ATG.SelectionCost
