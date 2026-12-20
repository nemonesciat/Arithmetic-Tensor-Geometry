import ATG.Projected

namespace ATG.Realization

/- Flattened coordinates on the two-step truncated tensor algebra.
    b is the pure tensor pairing and t is the linear readout. -/
variable {V W V' W' : Type} [AddCommGroup V] [AddCommGroup W]
  [AddCommGroup V'] [AddCommGroup W']

def host (b : V → V → W) (x y : V × W) : V × W := (0, b x.1 y.1)
def project (t : W →+ V) (x : V × W) : V × W := (x.1 + t x.2,0)

theorem assoc (b : V → V → W) (l : ∀ x, b 0 x = 0) (r : ∀ x, b x 0 = 0)
    (x y z : V × W) : host b (host b x y) z = host b x (host b y z) := by
  simp [host, l, r]

theorem idem (t : W →+ V) (x : V × W) :
    project t (project t x) = project t x := by simp [project]

theorem realize (b : V → V → W) (t : W →+ V) (x y : V) :
    project t (host b (x,0) (y,0)) = (t (b x y),0) := by simp [project, host]

theorem natural (t : W →+ V) (s : W' →+ V') (f : V →+ V') (g : W →+ W')
    (h : ∀ w, f (t w) = s (g w)) (x : V × W) :
    Prod.map f g (project t x) = project s (Prod.map f g x) := by
  simp [project, h]

/-- Binary tag law on two registers with the swap action. -/
def mul (x y : (V × V) × Bool) : (V × V) × Bool :=
  (x.1 + (if x.2 then y.1.swap else y.1), xor x.2 y.2)

theorem tags (i j : V) : mul ((i,0),true) ((j,0),true) = ((i,j),false) := by
  simp [mul]

#print axioms natural
#print axioms tags
end ATG.Realization
