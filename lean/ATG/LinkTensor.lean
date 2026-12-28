import Mathlib.Data.List.Basic

namespace ATG.LinkTensor

/-- Expand [ ... [[a,b],c], ... ] over F₂ before collecting equal words. -/
def expand (ws : List (List ℕ)) : List ℕ → List (List ℕ)
  | [] => ws
  | i :: rest => expand (ws.map (fun w => w ++ [i]) ++ ws.map (i :: ·)) rest

def starts (a : ℕ) : List ℕ → Bool
  | [] => false
  | x :: _ => x == a

theorem right_filter (a i : ℕ) (ws : List (List ℕ)) (hi : i ≠ a) :
    (ws.map (fun w => w ++ [i])).filter (starts a) =
    (ws.filter (starts a)).map (fun w => w ++ [i]) := by
  induction ws with
  | nil => rfl
  | cons w ws ih =>
    have e : starts a (w ++ [i]) = starts a w := by
      cases w <;> simp [starts, hi]
    simp only [List.map_cons, List.filter_cons, e, ih]
    split <;> simp

theorem left_filter (a i : ℕ) (ws : List (List ℕ)) (hi : i ≠ a) :
    (ws.map (i :: ·)).filter (starts a) = [] := by
  induction ws with
  | nil => rfl
  | cons w ws ih => simp [List.filter_cons, starts, hi, ih]

theorem anchor (a : ℕ) (tail : List ℕ) (h : a ∉ tail)
    (ws : List (List ℕ)) (w : List ℕ) (hw : ws.filter (starts a) = [w]) :
    (expand ws tail).filter (starts a) = [w ++ tail] := by
  induction tail generalizing ws w with
  | nil => simpa [expand] using hw
  | cons i rest ih =>
    have hi : i ≠ a := fun e => h (by simp [e])
    have hr : a ∉ rest := fun e => h (List.mem_cons_of_mem _ e)
    rw [expand]
    have step : (ws.map (fun x => x ++ [i]) ++ ws.map (i :: ·)).filter (starts a)
        = [w ++ [i]] := by
      rw [List.filter_append, right_filter a i ws hi, left_filter a i ws hi, hw]
      simp
    simpa using ih hr _ _ step

theorem unique_word (a : ℕ) (tail : List ℕ) (h : a ∉ tail) :
    (expand [[a]] tail).filter (starts a) = [a :: tail] := by
  exact anchor a tail h [[a]] [a] (by simp [starts])

/-- All six singleton/two-letter shuffle equations in lexicographic order. -/
def shuffles (a b c d e f : Bool) : Prop :=
  (a ^^ c ^^ d) = false ∧ (b ^^ e ^^ f) = false ∧
  (c ^^ a ^^ b) = false ∧ (d ^^ f ^^ e) = false ∧
  (e ^^ b ^^ a) = false ∧ (f ^^ d ^^ c) = false

theorem fourth (a b c d e f : Bool) :
    shuffles a b c d e f ↔ c = (a ^^ b) ∧ d = b ∧ e = (a ^^ b) ∧ f = a := by
  revert a b c d e f
  unfold shuffles
  decide

end ATG.LinkTensor
