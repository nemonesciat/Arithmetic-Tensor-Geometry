import Init

/- Paper XLIV. A binary assignment on the cycle is represented by
a periodic sequence on the naturals. Cuts include the closing edge. -/
namespace ATG.WindowCost

def block (f : Nat → Nat) (i : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => block f i n + f (i+n)

def Per (f : Nat → Nat) (n : Nat) := ∀ i, f (i+n) = f i
def Balanced (f : Nat → Nat) (r : Nat) := ∀ i, 2 * block f i r = r
def cut (f : Nat → Nat) (i : Nat) := if f i = f (i+1) then 0 else 1
def up (f : Nat → Nat) (i : Nat) := if f i < f (i+1) then 1 else 0

variable {f : Nat → Nat} {n r : Nat}

theorem splitBlock (f : Nat → Nat) (i a b : Nat) :
    block f i (a+b) = block f i a + block f (i+a) b := by
  induction b with
  | zero => simp [block]
  | succ b ih => rw [Nat.add_succ,block,ih,block,Nat.add_assoc i,Nat.add_assoc]

theorem slide (b : Balanced f r) : Per f r := by
  intro i
  have h := splitBlock f i 1 r
  rw [Nat.add_comm 1 r,block,block,block,Nat.zero_add,Nat.add_zero] at h
  have := b i
  have := b (i+1)
  omega

theorem multiple (p : Per f r) (k : Nat) : Per f (r*k) := by
  intro i
  induction k with
  | zero => simp
  | succ k ih => rw [Nat.mul_succ,← Nat.add_assoc,p,ih]

theorem common (a : Per f n) (b : Per f r) : Per f (Nat.gcd n r) := by
  induction n,r using Nat.gcd.induction with
  | H0 n => simpa using b
  | H1 n r _ ih =>
    rw [Nat.gcd_rec]
    apply ih _ a
    intro i
    have h := multiple a (r/n) (i+r%n)
    rw [Nat.add_assoc,Nat.mod_add_div,b] at h
    exact h.symm

theorem repeatBlock (a : Per f n) (i k : Nat) :
    block f i (n*k) = k*block f i n := by
  induction k with
  | zero => simp [block]
  | succ k ih =>
    have same (j) : block f (i+n*k) j = block f i j := by
      induction j with
      | zero => rfl
      | succ j hj =>
        rw [block,block,hj,show i+n*k+j=i+j+n*k by omega,multiple a k]
    rw [Nat.mul_succ,splitBlock,ih,same,Nat.succ_mul]

theorem reduceWindow (a : Per f n) (b : Balanced f r) (hr : 0 < r) :
    Balanced f (Nat.gcd n r) := by
  obtain ⟨k,e⟩ := Nat.gcd_dvd_right n r
  have pos : 0 < k := Nat.pos_of_ne_zero (by intro z; rw [z,Nat.mul_zero] at e; omega)
  intro i
  have t := b i
  have step := repeatBlock (common a (slide b)) i k
  rw [← e] at step
  rw [step,← Nat.mul_assoc,Nat.mul_comm 2 k,Nat.mul_assoc] at t
  exact Nat.eq_of_mul_eq_mul_left pos (t.trans (e.trans (Nat.mul_comm _ _)))

theorem twoCuts (binary : ∀ i, f i ≤ 1) (a : Per f n) (b : Balanced f n)
    (hn : 0 < n) : 2 ≤ block (cut f) 0 n := by
  have telescope (k) : block (cut f) 0 k + f k = 2*block (up f) 0 k + f 0 := by
    induction k with
    | zero => simp [block]
    | succ k ih =>
      rw [block,block,Nat.zero_add]
      have := binary k
      have := binary (k+1)
      unfold cut up at ih ⊢
      split <;> split <;> omega
  have t := telescope n
  rw [show f n = f 0 by simpa using a 0] at t
  by_cases bad : 2 ≤ block (cut f) 0 n
  · exact bad
  have z : block (cut f) 0 n = 0 := by omega
  have same (k) (hk : block (cut f) 0 k = 0) :
      f k = f 0 ∧ block f 0 k = k*f 0 := by
    induction k with
    | zero => simp [block]
    | succ k ih =>
      rw [block,Nat.zero_add] at hk
      obtain ⟨l,s⟩ := ih (by omega)
      have e : cut f k = 0 := by omega
      unfold cut at e
      have e : f k = f (k+1) := by split at e <;> first | assumption | contradiction
      rw [block,Nat.zero_add,s,Nat.succ_mul,e.symm,l]; exact ⟨rfl,rfl⟩
  have x := b 0
  rw [(same n z).2] at x
  have q := binary 0
  rcases (show f 0 = 0 ∨ f 0 = 1 by omega) with e|e <;> rw [e] at x <;> simp at x <;> omega

/-- Necessity and sharp lower bound, in a form without division. -/
theorem cycle_bound (binary : ∀ i, f i ≤ 1) (a : Per f n) (b : Balanced f r)
    (hn : 0 < n) (hr : 0 < r) :
    2 ∣ Nat.gcd n r ∧ 2*n ≤ Nat.gcd n r * block (cut f) 0 n := by
  have g := common a (slide b)
  have bg := reduceWindow a b hr
  have z := twoCuts binary g bg (Nat.gcd_pos_of_pos_left r hn)
  have c : Per (cut f) (Nat.gcd n r) := by
    intro i
    unfold cut
    rw [g,show i + Nat.gcd n r + 1 = i+1+Nat.gcd n r by omega,g]
  obtain ⟨k,hk⟩ := Nat.gcd_dvd_left n r
  have t := repeatBlock c 0 k
  rw [← hk] at t
  refine ⟨⟨_,(bg 0).symm⟩,?_⟩
  rw [t,← Nat.mul_assoc,← hk,Nat.mul_comm 2]
  exact Nat.mul_le_mul_left _ z

#print axioms cycle_bound

theorem fullPeriod (a : Per f n) (b : 2*block f 0 n = n) : Balanced f n := by
  intro i
  induction i with
  | zero => exact b
  | succ i ih =>
    have h := splitBlock f i 1 n
    rw [Nat.add_comm 1 n,block,block,block,Nat.zero_add,Nat.add_zero,a] at h
    omega

def stripe (k i : Nat) : Nat := if i%(2*k) < k then 1 else 0

theorem attain (k : Nat) (hk : 0 < k) (dn : 2*k ∣ n) (dr : 2*k ∣ r) :
    Per (stripe k) n ∧ Balanced (stripe k) r ∧
      (2*k)*block (cut (stripe k)) 0 n = 2*n := by
  have p : Per (stripe k) (2*k) := by intro i; simp [stripe,Nat.add_mod_right]
  have lo (i) (h : i < k) : stripe k i = 1 := by
    simp [stripe,Nat.mod_eq_of_lt (by omega : i < 2*k),h]
  have hi (i) (h : k ≤ i) (t : i < 2*k) : stripe k i = 0 := by
    simp [stripe,Nat.mod_eq_of_lt t,Nat.not_lt_of_ge h]
  have ones (i) (h : i ≤ k) : block (stripe k) 0 i = i := by
    induction i with
    | zero => rfl
    | succ i ih => rw [block,Nat.zero_add,ih (by omega),lo i h]
  have rest (i) (h : i ≤ k) : block (stripe k) k i = 0 := by
    induction i with
    | zero => rfl
    | succ i ih => rw [block,ih (by omega),hi _ (by omega) (by omega)]
  have half : block (stripe k) 0 (2*k) = k := by
    rw [Nat.two_mul,splitBlock,ones k (Nat.le_refl _),Nat.zero_add,rest k (Nat.le_refl _),Nat.add_zero]
  have cp : Per (cut (stripe k)) (2*k) := by
    intro i
    unfold cut
    rw [p,show i + 2*k + 1 = i+1+2*k by omega,p]
  have flat (i a) (h : ∀ j, j ≤ i → stripe k (a+j) = stripe k a) :
      block (cut (stripe k)) a i = 0 := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [block,ih (fun j hj => h j (by omega)),cut]
      simp [Nat.add_assoc,h i (by omega),h (i+1) (Nat.le_refl _)]
  have first : block (cut (stripe k)) 0 k = 1 := by
    have e := flat (k-1) 0 (by intro j hj; rw [lo _ (by omega),lo _ hk])
    have t : cut (stripe k) (0+(k-1)) = 1 := by
      rw [cut,lo _ (by omega),hi _ (by omega) (by omega)]; decide
    have z := show block (cut (stripe k)) 0 (k-1+1) = 1 by rw [block,e,t]
    rwa [Nat.sub_add_cancel hk] at z
  have last : block (cut (stripe k)) k k = 1 := by
    have e := flat (k-1) k (by intro j hj; rw [hi _ (by omega) (by omega),hi _ (Nat.le_refl _) (by omega)])
    have t : cut (stripe k) (k+(k-1)) = 1 := by
      rw [cut,hi _ (by omega) (by omega),show k+(k-1)+1=0+2*k by omega,p,lo _ hk]; decide
    have z := show block (cut (stripe k)) k (k-1+1) = 1 by rw [block,e,t]
    rwa [Nat.sub_add_cancel hk] at z
  have count : block (cut (stripe k)) 0 (2*k) = 2 := by
    rw [Nat.two_mul,splitBlock,first,Nat.zero_add,last]
  obtain ⟨a,rfl⟩ := dn
  obtain ⟨b,rfl⟩ := dr
  refine ⟨multiple p a,fullPeriod (multiple p b) ?_,?_⟩
  · rw [repeatBlock p,half]; ac_rfl
  rw [repeatBlock cp,count]; ac_rfl

#print axioms attain

end ATG.WindowCost
