import Lean
import ATG.Bias
import ATG.Memory

/-! Run in the ATG lean directory with the pinned toolchain.
Change the declaration at the end to inspect another theorem in the imported environment. -/
open Lean Meta

namespace TensorView

def pretty (e : Expr) : MetaM String := do
  return (← ppExpr e).pretty 100

/-- Retain explicit arguments, real constant names and types.
Unsupported nodes stop at their pretty-printed expression. -/
partial def expression (e : Expr) (depth : Nat) : MetaM Json := do
  let fn := e.getAppFn
  let mut children := #[]
  let mut omitted := false
  if e.isApp then
    let args := e.getAppArgs
    if depth > 0 && args.size ≤ 12 then
      let info ← getFunInfo fn (some args.size)
      for h : i in [:args.size] do
        if let some p := info.paramInfo[i]? then
          if p.binderInfo == .default then
            children := children.push (← expression args[i] (depth-1))
        else
          omitted := true
    else
      omitted := true
  return Json.mkObj [
    ("head", toJson (if fn.isConst then fn.constName!.toString else "expression")),
    ("text", toJson (← pretty e)), ("type", toJson (← pretty (← inferType e))),
    ("cut", toJson omitted), ("args", Json.arr children)]

def describe (n : Name) : MetaM Json := do
  let .thmInfo th ← getConstInfo n | throwError "Expected a theorem"
  let used := th.value.getUsedConstants
  let mut refs := #[]
  for dep in used do
    if n.getRoot.isPrefixOf dep && dep != n then
      if let some (.thmInfo d) := (← getEnv).find? dep then
        if refs.size < 32 then
          refs := refs.push (Json.mkObj [("name", toJson dep.toString), ("type", toJson (← pretty d.type))])
  let axioms ← collectAxioms n
  forallTelescope th.type fun xs conclusion => do
    let params ← xs.mapM fun x => do
      return Json.mkObj [("name", toJson (← pretty x)), ("type", toJson (← pretty (← inferType x)))]
    return Json.mkObj [
      ("format", toJson "lean.statement/1"), ("lean", toJson Lean.versionString),
      ("name", toJson n.toString), ("params", Json.arr params),
      ("goal", ← expression conclusion 6), ("references", Json.arr refs),
      ("axioms", toJson (axioms.map Name.toString))]

end TensorView

run_meta do
  let names := if (← IO.getEnv "ATG_VIEW") == some "memory" then
    [``ATG.Memory.recover_entry, ``ATG.Memory.squared, ``ATG.Essential.all_eight]
    else [``ATG.gen_tensor]
  for name in names do
    let data ← TensorView.describe name
    IO.println data.compress
